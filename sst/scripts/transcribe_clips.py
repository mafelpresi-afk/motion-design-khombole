"""Transcription horodatée de chaque rush : VAD Silero puis Whisper turbo (français), via sherpa-onnx.
Usage : python3 transcribe_clips.py <dossier_videos> <dossier_modeles> <sortie.json>"""
import sys, glob, os, json, subprocess, numpy as np, sherpa_onnx
VID, MOD, OUT = sys.argv[1:4]
T = MOD + '/sherpa-onnx-whisper-turbo/'
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=T + 'turbo-encoder.int8.onnx', decoder=T + 'turbo-decoder.int8.onnx',
                                                 tokens=T + 'turbo-tokens.txt', language='fr', task='transcribe', num_threads=4)
cfg = sherpa_onnx.VadModelConfig(); cfg.silero_vad.model = MOD + '/silero_vad.onnx'
cfg.silero_vad.min_silence_duration = 0.35; cfg.silero_vad.min_speech_duration = 0.25; cfg.silero_vad.threshold = 0.45
cfg.silero_vad.max_speech_duration = 14; cfg.sample_rate = 16000
res = {}
for f in sorted(glob.glob(VID + '/*.mov')):
    b = os.path.basename(f)[:-4]
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '1', '-ar', '16000', '-af', 'highpass=f=80', '-f', 'f32le', '-'],
                                     capture_output=True, check=True).stdout, np.float32).copy()
    vad = sherpa_onnx.VoiceActivityDetector(cfg, buffer_size_in_seconds=120)
    w = cfg.silero_vad.window_size
    segs = []
    for i in range(0, len(x), w):
        vad.accept_waveform(x[i:i + w])
        while not vad.empty():
            segs.append((vad.front.start, vad.front.samples)); vad.pop()
    vad.flush()
    while not vad.empty(): segs.append((vad.front.start, vad.front.samples)); vad.pop()
    out = []
    for st, smp in segs:
        a = max(0, st - 1600); seg = x[a:st + len(smp) + 1600]
        s = rec.create_stream(); s.accept_waveform(16000, seg); rec.decode_stream(s)
        txt = s.result.text.strip()
        rms = float(20 * np.log10(np.sqrt(np.mean(np.asarray(smp) ** 2)) + 1e-9))
        out.append({'t0': round(st / 16000, 2), 't1': round((st + len(smp)) / 16000, 2), 'rms_db': round(rms, 1), 'text': txt})
        print(f'{b} {st/16000:6.2f}-{(st+len(smp))/16000:6.2f} [{rms:5.1f} dB] {txt}', flush=True)
    res[b] = out
json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)
