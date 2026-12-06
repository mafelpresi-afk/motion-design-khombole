import sys, numpy as np, soundfile as sf, sherpa_onnx, subprocess
M = sys.argv[2]
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'/turbo-encoder.int8.onnx', decoder=M+'/turbo-decoder.int8.onnx', tokens=M+'/turbo-tokens.txt', language='fr', task='transcribe', num_threads=4)
raw = subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout
x = np.frombuffer(raw, np.float32)
for s in range(0, int(len(x)/16000), 20):
    st = rec.create_stream(); st.accept_waveform(16000, x[s*16000:(s+20)*16000]); rec.decode_stream(st)
    print(f'{s:4d}-{s+20:4d}s | {st.result.text.strip()}', flush=True)
