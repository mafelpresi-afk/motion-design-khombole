import sys, numpy as np, cv2
from PIL import Image
SP=sys.argv[1]
im=np.asarray(Image.open('/root/.claude/uploads/c4fafaa6-4a96-5655-beb7-0ae49f2bcb9a/069e7715-image.png').convert('RGB'))
x0,y0,x1,y1=900,328,2104,944
c=im[y0:y1,x0:x1].copy()
f=c.astype(np.float32)
lum=f.mean(2)
mask=((lum>110)&(np.abs(f[...,0]-f[...,1])<40)).astype(np.uint8)  # white text
mask|=((f[...,0]>150)&(f[...,2]<120)).astype(np.uint8)  # gold bits
mask=cv2.dilate(mask,np.ones((7,7),np.uint8))
print('mask frac',mask.mean())
bgr=cv2.cvtColor(c,cv2.COLOR_RGB2BGR)
inp=cv2.inpaint(bgr,mask*255,9,cv2.INPAINT_TELEA)
out=cv2.cvtColor(inp,cv2.COLOR_BGR2RGB)
Image.fromarray(out).save(SP+'/img/bg_plate.png'); Image.fromarray(mask*255).save(SP+'/img/bg_mask.png')
Image.fromarray(out).resize((800,int(800*out.shape[0]/out.shape[1]))).save(SP+'/img/bg_plate_s.png')
