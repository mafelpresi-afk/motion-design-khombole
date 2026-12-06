"""Transcription v2 : voix nettoyée (coupe-bas, débruitage FFT, normalisation dynamique), segments VAD ≤ 8 s,
deux modèles Whisper (turbo et small) pour recouper les passages douteux.
Usage : python3 transcribe_v2.py <modeles> <sortie.json> <clip1.mov> [clip2.mov ...]"""
import sys, os, json, subprocess, numpy as np, sherpa_onnx
MOD, OUT, files = sys.argv[1], sys.argv[2], sys.argv[3:]
T = MOD + '/sherpa-onnx-whisper-turbo/'; S = MOD + '/sherpa-onnx-whisper-small/'
mk = lambda e, d, t: sherpa_onnx.OfflineRecognizer.from_whisper(encoder=e, decoder=d, tokens=t, language='fr', task='transcribe', num_threads=4)
recs = {'turbo': mk(T + 'turbo-encoder.int8.onnx', T + 'turbo-decoder.int8.onnx', T + 'turbo-tokens.txt'),
        'small': mk(S + 'small-encoder.int8.onnx', S + 'small-decoder.int8.onnx', S + 'small-tokens.txt')}
cfg = sherpa_onnx.VadModelConfig(); cfg.silero_vad.model = MOD + '/silero_vad.onnx'
cfg.silero_vad.min_silence_duration = 0.25; cfg.silero_vad.min_speech_duration = 0.2; cfg.silero_vad.threshold = 0.4
cfg.silero_vad.max_speech_duration = 8; cfg.sample_rate = 16000
AF = 'highpass=f=100,lowpass=f=7500,afftdn=nr=18:nf=-30:tn=1,dynaudnorm=f=150:g=7:p=0.9'
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
for f in files:
    b = os.path.basename(f)[:-4]
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '1', '-ar', '16000', '-af', AF, '-f', 'f32le', '-'],
                                     capture_output=True, check=True).stdout, np.float32).copy()
    vad = sherpa_onnx.VoiceActivityDetector(cfg, buffer_size_in_seconds=120); w = cfg.silero_vad.window_size; segs = []
    for i in range(0, len(x), w):
        vad.accept_waveform(x[i:i + w])
        while not vad.empty(): segs.append((vad.front.start, len(vad.front.samples))); vad.pop()
    vad.flush()
    while not vad.empty(): segs.append((vad.front.start, len(vad.front.samples))); vad.pop()
    out = []
    for st, n in segs:
        seg = x[max(0, st - 2400):st + n + 2400]; r = {}
        for k, rec in recs.items():
            s = rec.create_stream(); s.accept_waveform(16000, seg); rec.decode_stream(s); r[k] = s.result.text.strip()
        out.append({'t0': round(st / 16000, 2), 't1': round((st + n) / 16000, 2), **r})
        print(f"{b} {st/16000:6.2f}-{(st+n)/16000:6.2f}\n   T: {r['turbo']}\n   S: {r['small']}", flush=True)
    res[b] = out
    json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)
