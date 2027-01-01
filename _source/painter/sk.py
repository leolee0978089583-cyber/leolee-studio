# Set these two before running. Photos are private and aren't kept in this repository.
PHOTOS='photos/';OUTDIR='out/'
import cv2,numpy as np
from PIL import Image,ImageOps
U=PHOTOS+'%s.jpg'
def load(f,ell,pad,full=0,W=1500):
    im=np.array(ImageOps.exif_transpose(Image.open(U%f)).convert('RGB'))[...,::-1]
    im=cv2.copyMakeBorder(im,pad,pad,pad,pad,cv2.BORDER_REPLICATE) if full else cv2.copyMakeBorder(im,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=(252,252,252));cx,cy,a,b=ell;cx+=pad;cy+=pad;m=46
    y0,y1,x0,x1=[int(v) for v in(max(0,cy-b-m),min(im.shape[0],cy+b+m),max(0,cx-a-m),min(im.shape[1],cx+a+m))]
    im=im[y0:y1,x0:x1];s=W/im.shape[1];im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    e=((cx-x0)*s,(cy-y0)*s,a*s,b*s);H=im.shape[0];yy,xx=np.mgrid[:H,:W].astype('f4')
    d=np.sqrt(((xx-e[0])/e[2])**2+((yy-e[1])/e[3])**2);f=im.astype('f4')/255
    if full:
        q=(d>full+.02)&(d<.97);gm=np.array([np.percentile(f[...,i][q],80) for i in range(3)]);f=np.clip(f/gm,0,1)
    else:
        hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);w=((d<.98)&(hsv[...,1]<.13)&(hsv[...,2]>.45)).astype('f4')
        k=(0,0);sg=W/9;den=cv2.GaussianBlur(w,k,sg)+1e-3;g=np.stack([cv2.GaussianBlur(f[...,i]*w,k,sg)/den for i in range(3)],2)
        gm=np.array([np.median(f[...,i][w>0]) for i in range(3)]);mix=np.clip(den/.12,0,1)[...,None];f=np.clip(f/(g*mix+gm*(1-mix))*1.0,0,1)
    inn=np.clip((1-d)/.012,0,1)
    h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);n=np.clip((h[...,1]-.10)/.12,0,1);n=np.maximum(n,np.clip((.55-h[...,2])/.2,0,1));n=cv2.GaussianBlur(n,(0,0),3)
    if full:n=np.maximum(n*(d<full),np.clip((full-d)/.01,0,1))
    pl=f**.55;pl=np.clip(pl*1.04,0,1)
    f=pl*(1-n[...,None])+f*n[...,None]
    return 1-(1-f)*inn[...,None],e,n*inn
def noise(H,W,sig,r):
    o=np.zeros((H,W),'f4')
    for k,a in sig:
        q=r.standard_normal((int(H/k)+4,int(W/k)+4)).astype('f4');q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC);o+=a*q
    o-=o.mean();return o/o.std()
def tooth(H,W,r,c=1.):
    t=noise(H,W,[(1.0,.55),(2.2*c,.9),(5*c,.5)],r);return np.clip(.5+t*.2,0,1)
def orient(f,s=5):
    g=cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(0,0),1.6);x,y=cv2.Sobel(g,5,1,0),cv2.Sobel(g,5,0,1);G=lambda z:cv2.GaussianBlur(z,(0,0),s)
    a,b,c=G(x*x),G(x*y),G(y*y);return .5*np.arctan2(2*b,a-c)+np.pi/2,np.sqrt((a-c)**2+4*b*b)/(a+c+1e-5)*np.clip((a+c)*220,0,1)
def lay(P,ang,col,N,L,w,r,al=(.55,1),bend=.12):
    H,W=P.shape;q=cv2.resize(P,(W//3,H//3),interpolation=cv2.INTER_AREA).ravel().astype("f8").clip(0);s=q.sum()
    A=np.zeros((H,W),'uint8');C=(np.clip(col,0,1)*255).astype('uint8').copy();C0=C.copy()
    if s<=1:return C0/255.,A/255.
    N=int(min(N,N*s/(q.size*.12)));i=r.choice(q.size,N,p=q/s);X=(i%(W//3))*3+r.uniform(0,3,N);Y=(i//(W//3))*3+r.uniform(0,3,N)
    ln=L*r.uniform(.5,1.35,N);jit=r.normal(0,.09,N);bd=r.normal(0,bend,N);aa=r.uniform(*al,N)
    for x,y,l,j,b,o in zip(X,Y,ln,jit,bd,aa):
        yi,xi=min(int(y),H-1),min(int(x),W-1);t=ang[yi,xi]+j;c,s_=np.cos(t),np.sin(t);u=np.array([-.5,-.17,.17,.5])*l;v=b*l*(u*u/(l*l)*4-.5)*.5
        p=np.int32(np.stack([x+u*c-v*s_,y+u*s_+v*c],1)*8);k=C0[yi,xi].tolist()
        cv2.polylines(C,[p],False,k,w,cv2.LINE_AA,3);cv2.polylines(A,[p],False,int(255*o),w,cv2.LINE_AA,3)
    return C.astype('f4')/255,A.astype('f4')/255
def edges(f,s=1.5,k=2.2,gain=38,th=.004,warp=0,r=None):
    g=cv2.cvtColor(cv2.bilateralFilter((f*255).astype('uint8'),9,45,7),cv2.COLOR_BGR2GRAY).astype('f4')/255
    d=cv2.GaussianBlur(g,(0,0),s)-cv2.GaussianBlur(g,(0,0),s*k);e=np.clip((-d-th)*gain,0,1)
    if warp:
        H,W=g.shape;yy,xx=np.mgrid[:H,:W].astype('f4');e=cv2.remap(e,xx+noise(H,W,[(90,1),(30,.4)],r)*warp,yy+noise(H,W,[(90,1),(30,.4)],r)*warp,cv2.INTER_LINEAR)
    return e
def rim(H,W,e,r,n=3,w=3,am=4):
    o=np.zeros((H,W),'uint8');z=np.zeros((H,W),'f4')
    for i in range(n):
        for q,(da,db) in enumerate([(0,0),(-20*W/1500,-22*W/1500)]):
            t0=r.uniform(0,6.28);t=np.linspace(t0,t0+r.uniform(3.2,6.6)*(1 if q==0 else .7),700);ph=r.uniform(0,6.28,3)
            wob=am*(np.sin(t*2+ph[0])+.5*np.sin(5*t+ph[1]));o[:]=0
            cv2.polylines(o,[np.int32(np.stack([e[0]+(e[2]+da+wob)*np.cos(t),e[1]+(e[3]+db+wob)*np.sin(t)-(4 if q else 0)],1)*8)],False,255,w if q==0 else max(1,w-1),cv2.LINE_AA,3);z=np.maximum(z,o/255.*r.uniform(.55,1)*(1 if q==0 else .6))
    return z
def sat(f,s,g=1.):
    h=cv2.cvtColor(np.clip(f,0,1).astype('f4'),cv2.COLOR_BGR2HSV);h[...,1]=np.clip(h[...,1]*s,0,1);h[...,2]=np.clip(h[...,2],0,1)**g;return cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
def rub(C,o,col): return C*(1-o[...,None]*(1-np.array(col[::-1],'f4')/255))
def dep(A,t,p): return np.clip((A*p-t)/.42,0,1)
def tone(f,lo=.14,g=.62,sa=1.15): return lo+(1-lo)*sat(f,sa,g)
def lines(f,n,r,s=1.35,th=.010,gain=55,warp=1.2,ms=True,minlen=26):
    from scipy import ndimage as nd
    b=(np.clip(f,0,1)*255).astype('uint8')
    if ms:b=cv2.pyrMeanShiftFiltering(b,7,20)
    b=cv2.GaussianBlur(b,(0,0),1.1);H,W=f.shape[:2];o=np.zeros((H,W),'f4')
    for ch in(cv2.cvtColor(b,cv2.COLOR_BGR2GRAY),cv2.cvtColor(b,cv2.COLOR_BGR2LAB)[...,1]):
        g=ch.astype('f4')/255;d=cv2.GaussianBlur(g,(0,0),s)-cv2.GaussianBlur(g,(0,0),s*1.6);o=np.maximum(o,np.clip((-d-th*.6)*gain,0,1))
    q=o>.3;lb,k=nd.label(q,np.ones((3,3)));bx=nd.find_objects(lb);ln=np.array([0]+[np.hypot(a.stop-a.start,c.stop-c.start) for a,c in bx]);o=o*np.clip(cv2.dilate((ln[lb]>minlen).astype('f4'),np.ones((3,3))),0,1)
    yy,xx=np.mgrid[:H,:W].astype('f4');return cv2.remap(o,xx+noise(H,W,[(90,1),(30,.4)],r)*warp,yy+noise(H,W,[(90,1),(30,.4)],r)*warp,cv2.INTER_LINEAR)
def lcol(f,k=.42):
    m=cv2.erode((np.clip(f,0,1)*255).astype('uint8'),np.ones((7,7)));return np.clip(sat(cv2.GaussianBlur(m,(0,0),4).astype('f4')/255,1.25,1)*k+.05,0,1)
def rubc(C,o,L): return C*(1-o[...,None]*(1-L))
def plate(C,f,n,r,t,k=.3,ang=-48,c=(120,118,128)):
    H,W=n.shape;g=cv2.cvtColor(f.astype('f4'),cv2.COLOR_BGR2GRAY);P=np.clip((.955-g)*5,0,1)*(1-np.clip(n*1.6,0,1));_,A=lay(P,np.full((H,W),np.radians(ang),'f4'),np.zeros((H,W,3),'f4'),9000,52,3,r,(.45,.8));return rub(C,dep(A,t,1.15)*k*np.clip(P*2,0,1),c)
def hold(D,C,C1,T,m=.10,k=5.,mx=.88): return D*(1-np.clip(np.clip((T-C*C1).max(2)-m,0,1)*k,0,mx))
def soft(n,d=5,s=2.2):
    m=(n>.45).astype('uint8');m=cv2.dilate(m,np.ones((d,d)));return cv2.GaussianBlur(m.astype('f4'),(0,0),s)
def pencil(f,e,n,seed=1):
    r=np.random.default_rng(seed);H,W=f.shape[:2];T=tone(cv2.bilateralFilter(f.astype('f4'),9,.1,6),.1,.66,1.2);C=np.ones((H,W,3),'f4');an,co=orient(f);M=soft(n)
    for i in range(10):
        t=tooth(H,W,r)*(.95 if i<5 else .75);a=np.where((co>.3)&(i>=3),an,np.radians([-50,-44,-56,-50,-30,-50,-62,-50,-40,-50][i]))
        R=np.clip(cv2.GaussianBlur(T,(0,0),1.1)/np.maximum(cv2.GaussianBlur(C,(0,0),3.2),.03),0,1);need=1-R.min(2);col=np.clip(R,.05,1)**(.9 if i<3 else 1.1)
        C1,A=lay(np.clip(need-.03,0,1)**.7*M,a,col,[14000,16000,20000,26000,26000,30000,30000,34000,34000,34000][i],[74,64,52,40,34,30,26,22,18,16][i],[4,4,3,3,3,3,2,2,2,2][i],r,(.5,1))
        D=hold(dep(A,t,1.3)*M,C,C1,T);C=C*(1-D[...,None]*(1-C1))
    t=tooth(H,W,r);C=plate(C,f,n,r,t);C=rubc(C,dep(lines(f,n,r)*np.clip(.1+n,0,1),t*.6,1.35)*.85,lcol(f))
    return rub(C,dep(rim(H,W,e,r,3,2,4),t*.8,1.35)*.75,(96,90,92))
def wash(f,e,n,seed=2):
    from scipy import ndimage as nd
    r=np.random.default_rng(seed);H,W=f.shape[:2];b=cv2.pyrMeanShiftFiltering((np.clip(f,0,1)*255).astype('uint8'),18,34);b=cv2.medianBlur(b,15).astype('f4')/255
    yy,xx=np.mgrid[:H,:W].astype('f4');d1,d2=noise(H,W,[(110,1),(40,.5)],r),noise(H,W,[(110,1),(40,.5)],r);mv=lambda z:cv2.remap(z.astype('f4'),xx+d1*4-6,yy+d2*4+4,cv2.INTER_LINEAR)
    m=mv(np.clip((cv2.GaussianBlur((n>.45).astype('f4'),(0,0),4)-.4)/.2,0,1));c=mv(tone(b,.30,.58,1.4));bl=noise(H,W,[(150,1),(60,.7),(16,.12)],r)
    c=np.clip(c,.02,1)**(1+.3*np.clip(bl,-2,2)+.9*np.exp(-(nd.distance_transform_edt(m>.5)/4)**2))[...,None];C=1-(1-c)*m[...,None]
    t=tooth(H,W,r);g=cv2.cvtColor(f.astype('f4'),cv2.COLOR_BGR2GRAY);Z=np.zeros((H,W,3),'f4')
    for lo,ag,k in[(.42,-48,.36),(.26,-42,.36),(.15,-66,.4),(.08,28,.4)]:
        _,A=lay(np.clip((lo-g)/.16,0,1)*soft(n),np.full((H,W),np.radians(ag),'f4'),Z,12000,44,2,r,(.45,.95),.05);C=rub(C,dep(A,t,1.35)*k*np.clip((lo+.06-g)/.08,.12,1)*soft(n,9,3),(58,57,64))
    C=plate(C,f,n,r,t,.34,-48,(105,104,112))
    l=np.maximum(lines(f,n,r,warp=1.2),.55*lines(f,n,r,warp=4,minlen=60));C=rub(C,dep(l*np.clip(.1+n,0,1),t*.6,1.4)*.85,(50,48,54));return rub(C,dep(rim(H,W,e,r,4,2,5),t*.75,1.4)*.8,(82,80,86))
def penhatch(f,e,n,seed=3):
    r=np.random.default_rng(seed);H,W=f.shape[:2];T=tone(cv2.GaussianBlur(f.astype('f4'),(0,0),5),.2,.5,1.45);C=np.ones((H,W,3),'f4');an,co=orient(f,9);M=soft(n,3,1.6);need=1-T.min(2);t=tooth(H,W,r)*.5
    for i,(ag,th,w,N,L) in enumerate([(-50,.05,4,5200,95),(-50,.35,4,5200,70),(-34,.55,3,5200,58),(32,.68,3,5200,46)]):
        a=np.where((co>.5)&(i==1),an,np.radians(ag));C1,A=lay(np.clip((need-th)/.2,0,1)*M,a,np.clip(T,.05,1)**[.75,.7,.7,.6][i],N,L,w,r,(.75,1),.05);D=dep(A,t,1.5)*M*[.85,.7,.6,.5][i];D=hold(D,C,C1,T,.14);C=C*(1-D[...,None]*(1-C1))
    g=cv2.cvtColor(cv2.GaussianBlur(f.astype('f4'),(0,0),2),cv2.COLOR_BGR2GRAY);Z=np.zeros((H,W,3),'f4')
    for lo,ag in[(.24,-48),(.12,40)]:
        _,A=lay(np.clip((lo-g)/.08,0,1)*M,np.full((H,W),np.radians(ag),'f4'),Z,3800,40,1,r,(.8,1),.03);C=rub(C,A*.8,(30,26,28))
    P=np.clip((.93-g)*6,0,1)*(1-np.clip(n*1.8,0,1));_,A=lay(P,np.full((H,W),np.radians(-48),'f4'),Z,1500,50,1,r,(.7,1),.03);C=rub(C,A*.55,(30,26,28))
    l=lines(f,n,r,1.6,gain=90,minlen=48,warp=2);C=rub(C,np.clip(l*1.3,0,1)*np.clip(.1+n,0,1)*.95,(28,24,26));return rub(C,rim(H,W,e,r,2,2,3)*.95,(28,24,26))
def toned(f,e,n,seed=4,paper=(205,187,161)):
    r=np.random.default_rng(seed);H,W=f.shape[:2];pc=np.array(paper[::-1],'f4')/255;C=np.ones((H,W,3),'f4')*pc*(1+.018*noise(H,W,[(1.5,1),(6,.6)],r))[...,None];T=tone(f,.06,.74,1.22).astype('f4');an,co=orient(f);M=soft(n)
    yy,xx=np.mgrid[:H,:W].astype('f4');dd=np.sqrt(((xx-e[0])/e[2])**2+((yy-e[1])/e[3])**2);g=cv2.cvtColor(f.astype('f4'),cv2.COLOR_BGR2GRAY)
    lit=np.clip(.5-((xx-e[0])/e[2]*.5+(yy-e[1])/e[3]*.5),0,1);pl=np.clip((cv2.GaussianBlur(g,(0,0),6)-.9)/.1,0,1)*(1-M)*(dd<.985)*(.25+.75*lit*np.clip((dd-.35)*2.2,0,1));t=tooth(H,W,r,1.25)
    for w,L,N,k in[(6,110,5200,.6),(5,70,5200,.6)]:
        C1,A=lay(pl,np.full((H,W),np.radians(-46),'f4'),np.ones((H,W,3),'f4')*np.array([.95,.98,1.],'f4'),N,L,w,r,(.4,.9),.08);D=(dep(A,t,1.15)*k*(1-M)*np.clip((1.012-dd)/.01,0,1))[...,None];C=C*(1-D)+C1*D
    sh=np.clip((.93-g)*5,0,1)*(1-np.clip(n*1.6,0,1));_,A=lay(sh,np.full((H,W),np.radians(-46),'f4'),C,7000,50,4,r,(.5,.9));C=rub(C,dep(A,t,1.2)*.4*np.clip(sh*2,0,1),(110,88,76))
    for i in range(9):
        t=tooth(H,W,r,1.25);df=np.abs(T-cv2.GaussianBlur(C,(0,0),3)).max(2);a=np.where((co>.35)&(i>1),an,np.radians([-50,-38,-50,-65,10,-50,-30,-50,-60][i]))
        C1,A=lay(np.clip(df-.05,0,1)**.7*M,a,T,20000,[70,56,46,40,34,28,24,20,16][i],[5,5,4,4,4,3,3,3,2][i],r,(.55,1));D=(dep(A,t,1.3)*.92*M)[...,None];C=C*(1-D)+C1*D
    t=tooth(H,W,r);C=rubc(C,dep(lines(f,n,r)*np.clip(.1+n,0,1),t*.7,1.3)*.75,lcol(f,.4));hi=np.clip((g-cv2.GaussianBlur(g,(0,0),9)-.10)*8,0,1)*n;D=dep(hi,t*.6,1.4)[...,None]*.9;C=C*(1-D)+D*np.array([.95,.98,1.],'f4')
    return rub(C,dep(rim(H,W,e,r,3,3,4),t*.7,1.4)*.75,(92,68,56))
def save(C,p,q=92): cv2.imwrite(p,(np.clip(C,0,1)*255).astype('uint8'),[1,q])
D={'strip':('4c59c4b9',(765,1303,800,614),70),'crudo':('6dde3f28',(738,1420,775,550),70,.925),'pasta':('65117f8a',(965,1712,1010,845),90)}
