"""Transcription v3 : Whisper large-v3 (int8, sherpa-onnx), prétraitement léger (coupe-bas 90 Hz + normalisation),
segments VAD ≤ 12 s. Sortie JSON + texte lisible.
Usage : python3 transcribe_v3.py <modeles> <sortie.json> <clip1.mov> [...]"""
import sys, os, json, subprocess, numpy as np, sherpa_onnx
MOD, OUT, files = sys.argv[1], sys.argv[2], sys.argv[3:]
L = MOD + '/sherpa-onnx-whisper-large-v3/'
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=L + 'large-v3-encoder.int8.onnx', decoder=L + 'large-v3-decoder.int8.onnx',
                                                 tokens=L + 'large-v3-tokens.txt', language='fr', task='transcribe', num_threads=4)
cfg = sherpa_onnx.VadModelConfig(); cfg.silero_vad.model = MOD + '/silero_vad.onnx'
cfg.silero_vad.min_silence_duration = 0.4; cfg.silero_vad.min_speech_duration = 0.25; cfg.silero_vad.threshold = 0.45
cfg.silero_vad.max_speech_duration = 12; cfg.sample_rate = 16000
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
for f in files:
    b = os.path.basename(f)[:-4]
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '1', '-ar', '16000', '-af', 'highpass=f=90,loudnorm=I=-20:TP=-2',
                                      '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
    vad = sherpa_onnx.VoiceActivityDetector(cfg, buffer_size_in_seconds=120); w = cfg.silero_vad.window_size; segs = []
    for i in range(0, len(x), w):
        vad.accept_waveform(x[i:i + w])
        while not vad.empty(): segs.append((vad.front.start, len(vad.front.samples))); vad.pop()
    vad.flush()
    while not vad.empty(): segs.append((vad.front.start, len(vad.front.samples))); vad.pop()
    out = []
    for st, n in segs:
        s = rec.create_stream(); s.accept_waveform(16000, x[max(0, st - 4800):st + n + 4800]); rec.decode_stream(s)
        out.append({'t0': round(st / 16000, 2), 't1': round((st + n) / 16000, 2), 'text': s.result.text.strip()})
        print(f"{b} {st/16000:6.2f}-{(st+n)/16000:6.2f} | {s.result.text.strip()}", flush=True)
    res[b] = out
    json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)
