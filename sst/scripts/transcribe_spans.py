"""Transcrit des intervalles précis (pour caler les coupes au mot près).
Usage : python3 transcribe_spans.py <modeles> <turbo|large-v3> <clip.mov> t0-t1 [t0-t1 ...]"""
import sys, subprocess, numpy as np, sherpa_onnx
MOD, which, f, spans = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
d = MOD + f'/sherpa-onnx-whisper-{which}/'
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d + f'{which}-encoder.int8.onnx', decoder=d + f'{which}-decoder.int8.onnx',
                                                 tokens=d + f'{which}-tokens.txt', language='fr', task='transcribe', num_threads=4)
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '1', '-ar', '16000', '-af', 'highpass=f=90,loudnorm=I=-20:TP=-2',
                                  '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
for sp in spans:
    a, b = map(float, sp.split('-'))
    s = rec.create_stream(); s.accept_waveform(16000, x[int(a * 16000):int(b * 16000)]); rec.decode_stream(s)
    print(f'{a:6.2f}-{b:6.2f} | {s.result.text.strip()}', flush=True)
