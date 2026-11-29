import sys, numpy as np, cv2
from PIL import Image, ImageFilter, ImageDraw
SP=sys.argv[1]
im=Image.open('/root/.claude/uploads/c4fafaa6-4a96-5655-beb7-0ae49f2bcb9a/069e7715-image.png').convert('RGB')
cx,cy,R=199.5,1319.5,87.5
# radial check for ring
A=np.asarray(im).astype(float)
yy,xx=np.mgrid[0:2160,0:2160]; d=np.sqrt((xx-cx)**2+(yy-cy)**2)
for rr in range(74,90): print(rr, A[(d>=rr)&(d<rr+1)].mean(0).astype(int))
r_in=82
box=(int(cx-r_in-4),int(cy-r_in-4),int(cx+r_in+4),int(cy+r_in+4))
crop=im.crop(box)
bgr=cv2.cvtColor(np.asarray(crop),cv2.COLOR_RGB2BGR)
sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel(SP+'/models/TF-LapSRN_LapSRN_x4.pb'); sr.setModel('lapsrn',4)
up=sr.upsample(bgr)
up=cv2.cvtColor(up,cv2.COLOR_BGR2RGB)
upI=Image.fromarray(up).filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=2))
S=upI.size[0]
mask=Image.new('L',(S*2,S*2),0); ImageDraw.Draw(mask).ellipse((2*4*4,2*4*4,2*S-2*4*4,2*S-2*4*4),fill=255); mask=mask.resize((S,S),Image.LANCZOS)
out=upI.convert('RGBA'); out.putalpha(mask); out.save(SP+'/img/trophy_up.png'); print(out.size)
Image.fromarray(np.asarray(crop)).resize((S,S),Image.BICUBIC).save(SP+'/img/trophy_bicubic.png')
