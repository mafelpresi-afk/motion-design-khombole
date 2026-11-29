import sys, numpy as np, soundfile as sf, onnxruntime as ort
model, inp, out = sys.argv[1], sys.argv[2], sys.argv[3]
n_fft=6144; hop=1024; dim_f=3072; dim_t=256; comp=1.022
n_bins=n_fft//2+1; chunk=hop*(dim_t-1); trim=n_fft//2; gen=chunk-2*trim
win = 0.5-0.5*np.cos(2*np.pi*np.arange(n_fft)/n_fft)  # periodic hann
def stft(x):  # x: [C, chunk]
    pad = np.pad(x, ((0,0),(n_fft//2,n_fft//2)), mode='reflect')
    frames = np.stack([pad[:, i*hop:i*hop+n_fft]*win for i in range(dim_t)], axis=1)  # C,T,n_fft
    S = np.fft.rfft(frames, axis=-1)  # C,T,bins
    S = S.transpose(0,2,1)  # C,bins,T
    X = np.stack([S.real, S.imag], axis=1)  # C,2,bins,T
    return X.reshape(4, n_bins, dim_t)[:, :dim_f].astype(np.float32)
def istft(X):  # 4,dim_f,T
    X = np.concatenate([X, np.zeros((4, n_bins-dim_f, dim_t), np.float32)], axis=1).reshape(2,2,n_bins,dim_t)
    S = (X[:,0]+1j*X[:,1]).transpose(0,2,1)  # C,T,bins
    fr = np.fft.irfft(S, n=n_fft, axis=-1)*win
    L = n_fft + hop*(dim_t-1)
    y = np.zeros((2,L)); wsum=np.zeros(L)
    for i in range(dim_t):
        y[:, i*hop:i*hop+n_fft] += fr[:, i]; wsum[i*hop:i*hop+n_fft] += win**2
    y = y/np.maximum(wsum,1e-8)
    return y[:, n_fft//2:n_fft//2+chunk]
x, sr = sf.read(inp, dtype='float32'); x = x.T
if x.shape[0]==1: x=np.vstack([x,x])
n = x.shape[1]
pad_r = gen - n%gen
mix = np.concatenate([np.zeros((2,trim),np.float32), x, np.zeros((2,pad_r),np.float32), np.zeros((2,trim),np.float32)],1)
sess = ort.InferenceSession(model, providers=['CPUExecutionProvider'])
outs=[]
for i in range(0, n+pad_r, gen):
    w = mix[:, i:i+chunk]
    spec = stft(w)[None]
    pred = sess.run(None, {'input': spec})[0][0]
    y = istft(pred)
    outs.append(y[:, trim:-trim])
    print(i/(n+pad_r), flush=True)
res = np.concatenate(outs,1)[:, :n]*comp
sf.write(out, res.T, sr, subtype='PCM_24')
voc = x - res
sf.write(out.replace('.wav','_vocals.wav'), voc.T, sr, subtype='PCM_24')
