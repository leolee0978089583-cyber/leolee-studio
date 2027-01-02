# Finishes a pizzetta that the photo cut off on the right. python3 whole.py IN.webp OUT.webp
# The missing side is the same pizzetta turned half round, so the rim and the strokes match.
import sys,numpy as np,cv2
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype('f4')/255;h,w=a.shape[:2];W,H=1470,1540;cx,cy=870.,1018.
A=np.zeros((H,W,4),'f4');A[:h,:w]=a;A[...,:3]*=A[...,3:]
B=cv2.warpAffine(A,np.float32([[-1,0,2*cx],[0,-1,2*cy]]),(W,H),flags=cv2.INTER_CUBIC)
yy,xx=np.mgrid[:H,:W].astype('f4');B*=(((xx-cx)/580)**2+((yy-cy)/500)**2<1)[...,None];n=cv2.resize(np.random.default_rng(3).standard_normal((60,60)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)
edge=1185+26*n;k=np.clip((xx-edge)/34+.5,0,1)*(yy>560+.10*(xx-1180))                          # 0 = the photo, 1 = the turned side
k=k*(xx>1000);k=cv2.GaussianBlur(k,(0,0),3)[...,None]
o=np.clip(A*(1-k)+B*k,0,1);al=o[...,3:];o[...,:3]=np.where(al>.01,o[...,:3]/np.maximum(al,.01),0)
im=Image.fromarray((np.clip(o,0,1)*255).astype('uint8'));bb=im.getchannel('A').point(lambda v:255*(v>20)).getbbox();print('box',bb)
im=im.crop((0,0,min(W,bb[2]+36),min(H,bb[3]+20)));print(im.size);k=1300/im.width;im.resize((1300,round(im.height*k)),Image.LANCZOS).save(sys.argv[2],quality=90,method=6);print('scale',k)
