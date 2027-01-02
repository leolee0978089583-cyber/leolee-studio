# Matcha Christmas tree cookie, traced from a photo (cookie.png, not in this repository). The cookie is the photo; the wooden tree board is finished by hand where the frame cuts it.
#   python3 photos3.py [raw]
import sys,numpy as np,cv2
import p2
from photos2 import fillp,put,rgb
from scenes3 import path
from scenes import closed
W,H=1500,1330
AP,AX=np.array([1440.,735.]),np.array([-.394,.919])              # the board's tip in the photo, and the way down the tree
def keep(m):
    n,l,s,_=cv2.connectedComponentsWithStats(m);return (l==1+s[1:,4].argmax()).astype('uint8')
def masks(im):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
    g=((h[...,0]>22)&(h[...,0]<50)&(h[...,1]>80)&(h[...,2]>20)&(h[...,2]<168)).astype('uint8');g[:1050]=0;g[:,:480]=0;g=keep(cv2.morphologyEx(cv2.morphologyEx(g,cv2.MORPH_OPEN,k(7)),cv2.MORPH_CLOSE,k(61)))
    b=((h[...,2]<125)&((h[...,0]<14)|(h[...,0]>165))&(h[...,1]>70)).astype('uint8');b[:1600]=0;b[:,:600]=0;b[:,880:]=0;b[1900:]=0;b=keep(cv2.morphologyEx(b,cv2.MORPH_CLOSE,k(31)))
    return g,b&(1-g)
def edge(m,s=9):
    from scipy import ndimage as nd
    c=max(cv2.findContours((m>.5).astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0].astype(float);return nd.gaussian_filter1d(c,s,axis=0,mode='wrap')
def cookie():
    im=cv2.imread('cookie.png');g,b=masks(im);ys,xs=np.nonzero(g|b);c=np.array([(xs.min()+xs.max())/2,(ys.min()+ys.max())/2])
    t=np.radians(np.degrees(np.arctan2(AX[0],AX[1]))+5);z=.98;R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])*z;A=np.column_stack([R,np.array([742,655])-R@c])
    go=lambda q:(np.asarray(q,float)@A[:,:2].T)+A[:,2];wp=lambda m,i=cv2.INTER_AREA,b=cv2.BORDER_CONSTANT:cv2.warpAffine(m,A,(W,H),flags=i,borderMode=b)
    f=wp(im.astype('f4')/255,cv2.INTER_CUBIC,cv2.BORDER_REFLECT);G=(cv2.GaussianBlur(wp(g.astype('f4')),(0,0),3)>.5).astype('f4');B=(cv2.GaussianBlur(wp(b.astype('f4')),(0,0),3)>.5).astype('f4')*(1-G);yy,xx=np.mgrid[:H,:W].astype('f4')
    # the board: left side read from the photo, right side mirrored
    L=[(0,70),(302,425),(418,388),(748,756),(869,680),(1321,950),(1392,912),(1452,300),(1640,284)];k=.745;ct=go(c)
    d=R@AX/z;n=np.array([-d[1],d[0]]);o0=ct-d*815*k*z-n*46
    P=[o0+d*u*k*z+n*v*k*z for u,v in L]+[o0+d*u*k*z-n*v*k*z for u,v in L[::-1]];bd=closed(P,11);M=fillp(H,bd,1.2);side=fillp(H,bd+[7,24],1.2)
    sh=np.clip(M+side+G+B,0,1);o=np.ones((H,W,3),'f4')*rgb((205,187,161));o=put(o,side,rgb((140,98,58)))
    r=np.random.default_rng(31);w=rgb((226,196,150))*(1.06-.16*np.clip((xx+yy)/(W+H),0,1))[...,None];q=(xx*n[0]+yy*n[1]);al=(xx*d[0]+yy*d[1])
    gr=np.sin(q/17+1.5*np.sin(al/190)+.9*np.sin(q/61+al/330))*.5+np.sin(q/7+.9*np.sin(al/120))*.25;w=np.clip(w*(1+.05*gr)[...,None],0,1)
    for _ in range(9):
        p=ct+r.normal(0,330,2);w=put(w,np.exp(-(((xx-p[0])*n[0]+(yy-p[1])*n[1])/46)**2-(((xx-p[0])*d[0]+(yy-p[1])*d[1])/190)**2)*.35,rgb((196,150,96)))
    o=put(o,M,w)
    for _ in range(70):
        p=ct+r.uniform(-640,640,2);l=r.uniform(40,130);m=np.zeros((H,W),'f4');s=np.linspace(-1,1,12)[:,None];cv2.polylines(m,[np.int32((p+d*s*l+n*(4*np.sin(s*2.2+r.uniform(0,6))))*8)],False,1,int(r.integers(3,7)),cv2.LINE_AA,3);o=put(o,cv2.GaussianBlur(m,(0,0),1.3)*M*.5,rgb((158,112,66) if r.uniform()<.65 else (246,226,188)))
    # soft shadow under the cookie
    F=np.clip(G+B,0,1);z_=cv2.warpAffine(cv2.GaussianBlur(F,(0,0),11),np.float32([[1,0,12],[0,1,18]]),(W,H))*(1-F)*M;o=o*(1-.55*z_[...,None])+rgb((92,58,34))*.55*z_[...,None]
    # the cookie itself: photo colour, lifted, with the piped ridges made clearer
    l=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);rg=cv2.GaussianBlur(l,(0,0),3)-cv2.GaussianBlur(l,(0,0),30)
    def skin(m,c0,c1,gain):
        v=l[m>.5];lo,hi=np.percentile(v,4),np.percentile(v,97);u=np.clip((cv2.GaussianBlur(l,(0,0),2.2)-lo)/(hi-lo)+rg*gain,0,1)[...,None];return np.clip(f*1.25,0,1)*.5+(rgb(c0)*(1-u)+rgb(c1)*u)*.5
    for m,c0,c1,gn in((G,(60,70,32),(150,158,88),2.3),(B,(52,26,20),(138,88,66),2.0)):
        dt=cv2.distanceTransform((m>.5).astype('uint8'),cv2.DIST_L2,5);o=put(o,cv2.GaussianBlur(m,(0,0),1.1),np.clip(skin(m,c0,c1,gn)*(1-.28*np.exp(-dt/13.))[...,None],0,1))
    def part(e,a,b_):n_=len(e);return np.roll(e,-int(n_*a),0)[:int(n_*((b_-a)%1))]
    low=lambda e,s:max((np.roll(e,-i,0)[:int(len(e)*s)] for i in range(0,len(e),12)),key=lambda q_:(q_[:,0]*.5+q_[:,1]).mean())
    eg,eb=edge(G),edge(B);ln=[low(eg,.34),low(eb,.40)]+[bd[int(len(bd)*u):int(len(bd)*v)] for u,v in((.52,.60),(.64,.72),(.77,.86),(.90,.95),(.20,.27),(.40,.47))]
    return o.astype('f4'),np.ones((H,W),'f4'),ln,sh.astype('f4'),None
p2.OV['cookie']=dict(k=34,sm=1.4,med=9,up=46,dn=60,ms=(6,11),keep=.3,fine=1,ln=.5,sat=1.06,br=4,pc=98)
if __name__=='__main__':
    f,n,ln,sh,e=cookie();cv2.imwrite('/tmp/raw-cookie.png',(np.clip(f,0,1)*255).astype('uint8'))
    if 'raw' not in sys.argv:p2.SCN['cookie']=ln;p2.draw(f,e,n,'cookie',seed=11,shape=sh)
