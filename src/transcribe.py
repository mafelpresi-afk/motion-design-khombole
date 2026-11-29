import sys, numpy as np, soundfile as sf, sherpa_onnx
SP=sys.argv[1]
M=SP+'/models/sherpa-onnx-whisper-small/'
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'small-encoder.int8.onnx', decoder=M+'small-decoder.int8.onnx', tokens=M+'small-tokens.txt', language='fr', task='transcribe', num_threads=4)
x, sr = sf.read(SP+'/audio/vo16k.wav', dtype='float32')
# energy-based segmentation: find pauses >= 0.25s
hop=160; win=400
e = np.array([np.sqrt(np.mean(x[i:i+win]**2)+1e-12) for i in range(0, len(x)-win, hop)])
db = 20*np.log10(e+1e-9)
thr = db.max()-38
voiced = db>thr
# segments
segs=[]; i=0; n=len(voiced)
while i<n:
    if voiced[i]:
        j=i
        while j<n and voiced[j]: j+=1
        segs.append([i,j]); i=j
    else: i+=1
# merge gaps < 0.22s
merged=[]
for s in segs:
    if merged and (s[0]-merged[-1][1])*hop/sr < 0.22: merged[-1][1]=s[1]
    else: merged.append(s)
merged=[s for s in merged if (s[1]-s[0])*hop/sr>0.08]
print('pauses/segments:')
for a,b in merged:
    t0=a*hop/sr; t1=b*hop/sr
    st=rec.create_stream(); st.accept_waveform(sr, x[max(0,int(t0*sr)-1600):int(t1*sr)+1600]); rec.decode_stream(st)
    print(f'{t0:6.2f} - {t1:6.2f} | {st.result.text.strip()}')
