import sys, numpy as np, cv2
from PIL import Image
SP=sys.argv[1]
C=np.asarray(Image.open(SP+'/img/people_rgb.png')).astype(np.float32)
r,g,b=C[...,0],C[...,1],C[...,2]
gr=g-np.maximum(r,b)
gr=cv2.GaussianBlur(gr,(0,0),0.7)
alpha=np.clip((12.0-gr)/(12.0-5.0),0,1)
# remove gold frame line (x≈2112 orig -> 2112-660=1452 in crop): goldish thin pixels
H,W=alpha.shape
hard=(alpha>0.5).astype(np.uint8)
n,lab,stats,_=cv2.connectedComponentsWithStats(hard,8)
keep=np.zeros_like(hard)
for i in range(1,n):
    if stats[i,cv2.CC_STAT_AREA]>40000: keep[lab==i]=1
print('components kept', [stats[i,cv2.CC_STAT_AREA] for i in range(1,n) if stats[i,cv2.CC_STAT_AREA]>40000])
# frame line: columns 1440..1465, pixels that are gold & thin
band=np.zeros_like(hard); band[:,1435:1470]=1
gold=(r>120)&(g>95)&(b<110)&(r-b>40)
# thin vertical line test: horizontal neighbors 6px away are background
bgl=np.roll(gr,6,1)>10; bgr=np.roll(gr,-6,1)>10
line=band.astype(bool)&((gold&(bgl|bgr))|(bgl&bgr))
keep[line]=0
# re-run components after line removal
n,lab,stats,_=cv2.connectedComponentsWithStats(keep,8)
k2=np.zeros_like(keep)
for i in range(1,n):
    if stats[i,cv2.CC_STAT_AREA]>40000: k2[lab==i]=1
# fill holes
inv=(1-k2).astype(np.uint8); n,lab,stats,_=cv2.connectedComponentsWithStats(inv,4)
for i in range(1,n):
    x,y,w,h,a=stats[i]
    if a<3000 and x>0 and y>0 and x+w<W: k2[lab==i]=1
region=cv2.dilate(k2,np.ones((5,5),np.uint8))
alpha=alpha*region
alpha[k2.astype(bool)&(alpha<1)] = np.maximum(alpha[k2.astype(bool)&(alpha<1)], 0)  # keep soft edges
# interior: force opaque where hard mask eroded
inner=cv2.erode(k2,np.ones((7,7),np.uint8)).astype(bool)
alpha[inner]=1.0
# slight edge choke to reduce poster halo
alpha=np.clip((alpha-0.15)/0.85,0,1)
alpha=cv2.GaussianBlur(alpha,(0,0),0.6)
alpha[inner]=1.0
# despill green on edges
out=C.copy()
lim=np.maximum(r,b)
spill=(g>lim)&(alpha<0.999)
out[...,1]=np.where(spill, lim+(g-lim)*0.25, g)
rgba=np.dstack([out,alpha*255]).clip(0,255).astype(np.uint8)
Image.fromarray(rgba,'RGBA').save(SP+'/img/people_cut.png')
# check composites
for name,col in [('dark',(10,30,24)),('mag',(220,40,220)),('white',(245,240,230))]:
    bg=Image.new('RGBA',(W,H),col+(255,)); bg.alpha_composite(Image.fromarray(rgba,'RGBA'))
    bg.convert('RGB').save(SP+f'/img/cut_{name}.png')
