import sys, numpy as np, soundfile as sf
from scipy.signal import stft
SP=sys.argv[1]
m,sr=sf.read(SP+'/audio/music44k.wav'); m=m.mean(1)
hop=441  # 10ms
f,t,Z=stft(m,sr,nperseg=4096,noverlap=4096-hop,boundary=None)
mag=np.abs(Z)
# chroma
freqs=f[1:]; pc=np.round(12*np.log2(freqs/440.0))%12
ch=np.zeros((12,mag.shape[1]))
for k in range(12): ch[k]=mag[1:][pc==k].sum(0)
ch/=np.linalg.norm(ch,axis=0,keepdims=True)+1e-9
# spectral band energies (timbre)
bands=np.logspace(np.log10(40),np.log10(16000),25)
be=np.stack([np.log1p(mag[(f>=bands[i])&(f<bands[i+1])].sum(0)) for i in range(24)])
be=(be-be.mean(1,keepdims=True))/(be.std(1,keepdims=True)+1e-9)
feat=np.vstack([ch*3, be*0.5])
fps=sr/hop
def win(c, L=1.5):
    a=int((c-L)*fps); b=int((c+L)*fps); return feat[:,a:b]
best=[]
for a in np.arange(13.0,32.0,0.01):
    for d in np.arange(72.0,73.6,0.01):
        pass
# faster: compute similarity matrix over candidate grid with 10ms steps using correlation of windows
A=np.arange(int(12*fps),int(36*fps)); 
res=[]
L=int(1.2*fps)
for d in range(int(71.64*fps), int(71.80*fps)):
    # score for every a: mean cosine similarity of feat[:,a-L:a+L] vs feat[:,a+d-L:a+d+L]
    X=feat[:, A[0]-L:A[-1]+L]; Y=feat[:, A[0]-L+d:A[-1]+L+d]
    sim=(X*Y).sum(0)/(np.linalg.norm(X,axis=0)*np.linalg.norm(Y,axis=0)+1e-9)
    cs=np.convolve(sim,np.ones(2*L)/(2*L),'valid')[:len(A)]
    k=np.argmax(cs); res.append((cs[k], A[k]/fps, d/fps))
res.sort(reverse=True)
for r in res[:12]: print('score %.4f  a=%.2f  d=%.2f'%r, ' b=%.2f'%(r[1]+r[2]))
print('--- profile for d=71.71')
d=int(round(71.71*fps))
X=feat[:, A[0]-L:A[-1]+L]; Y=feat[:, A[0]-L+d:A[-1]+L+d]
sim=(X*Y).sum(0)/(np.linalg.norm(X,axis=0)*np.linalg.norm(Y,axis=0)+1e-9)
cs=np.convolve(sim,np.ones(2*L)/(2*L),'valid')[:len(A)]
for s in np.arange(12,36,1.0):
    k=int((s-12)*fps); print(f'{s:5.1f} {cs[k:k+int(fps)].max():.3f} at {A[k+np.argmax(cs[k:k+int(fps)])]/fps:.2f}')
