import numpy as np,cv2
from scipy import ndimage as nd
rgb=lambda c:np.array(c[::-1],'f4')/255
def closed(p,s=11):
    p=np.array(list(p)+list(p)[:3],float);q=nd.gaussian_filter1d(np.repeat(p,30,axis=0),s,axis=0,mode='nearest');return q[30:-60]
class S:
    def __init__(s,H,W,base):
        s.H,s.W=H,W;s.o=np.ones((H,W,3),'f4')*rgb(base);s.n=np.zeros((H,W),'f4');s.P=[];s.r=np.random.default_rng(7);s.yy,s.xx=np.mgrid[:H,:W].astype('f4');s.X=[]
    def fill(s,p):return cv2.fillPoly(np.zeros((s.H,s.W),'uint8'),[np.int32(np.array(p)*8)],1,cv2.LINE_8,3)
    def put(s,m,c,bl=1.3):
        m=cv2.GaussianBlur(m.astype('f4'),(0,0),bl)[...,None];s.o=s.o*(1-m)+c*m
    def shadow(s,m,k=.62,d=(7,13),b=11,col=(66,22,16)):
        z=cv2.GaussianBlur(cv2.warpAffine(cv2.dilate(m,np.ones((9,9),'uint8')).astype('f4'),np.float32([[1,0,d[0]],[0,1,d[1]]]),(s.W,s.H)),(0,0),b)*(cv2.GaussianBlur(s.n,(0,0),2)>.5);z=(z*k)[...,None];s.o=s.o*(1-z)+rgb(col)*z
    def add(s,p,m,ink=True):
        s.n=np.maximum(s.n,m.astype('f4'));s.P.append((p,m>0,ink))
    def line(s,p,w,c,k=1.,bl=1.2,clip=None):
        m=np.zeros((s.H,s.W),'f4');cv2.polylines(m,[np.int32(np.array(p)*8)],False,1,w,cv2.LINE_AA,3)
        if clip is not None:m*=clip
        s.put(m*k,rgb(c),bl)
    def slice(s,p,crust,ax,wc=17,wf=12,tone=1.,pink=(214,104,104),edge=(196,128,108),shade=True):
        """beef slice: p closed curve, crust=(i0,i1) index range that carries the sear, ax=unit grain direction"""
        m=s.fill(p)
        if shade:s.shadow(m)
        dt=cv2.distanceTransform(m,cv2.DIST_L2,5);t=np.clip(dt/52,0,1)[...,None]**.8
        c=rgb(edge)*(1-t)+rgb(pink)*t
        i0,i1=crust;q=np.take(p,range(i0,i1),axis=0,mode='wrap');u=np.full((s.H,s.W),1,'uint8');cv2.polylines(u,[np.int32(q)],False,0,1);dc=cv2.distanceTransform(u,cv2.DIST_L2,5)
        # fade the band at both ends so it tapers
        e=np.minimum(np.hypot(s.xx-q[0,0],s.yy-q[0,1]),np.hypot(s.xx-q[-1,0],s.yy-q[-1,1]));tp=np.clip(e/60,.35,1)
        c=c*(1+.10*np.sin((s.xx*-ax[1]+s.yy*ax[0])/8.5+1.6*np.sin((s.xx*ax[0]+s.yy*ax[1])/60)))[...,None]
        k=1/(1+np.exp((dc-(wc+wf)*tp)/2.2))[...,None];c=c*(1-k)+rgb((240,206,160))*k
        k=1/(1+np.exp((dc-wc*tp)/2.2))[...,None];c=c*(1-k)+rgb((104,54,32))*k
        s.put(m,np.clip(c*tone,0,1),1.1);s.add(p,m)
        ctr=p.mean(0);a=np.array(ax);b=np.array([-a[1],a[0]]);er=(dt>26)&(dc>wc+wf+12)
        for _ in range(3):   # marbling
            o=ctr+b*s.r.uniform(-60,60)+a*s.r.uniform(-50,50);L=s.r.uniform(26,58);z=np.linspace(-1,1,16);s.line(o+a*(z*L)[:,None]+b*(5*np.sin(z*2.4+s.r.uniform(0,6)))[:,None],int(s.r.integers(4,7)),(246,196,180),.8,1.1,er)
    def blob(s,p,c0,c1,sh=.5,ink=True,hl=None):
        m=s.fill(p);s.shadow(m,sh,(5,9),7,(60,34,24));dt=cv2.distanceTransform(m,cv2.DIST_L2,5);t=np.clip(dt/max(dt.max(),1),0,1)[...,None]**.8;s.put(m,rgb(c0)*(1-t)+rgb(c1)*t,1.);s.add(p,m,ink)
        if hl:s.put(((s.xx-hl[0])**2+(s.yy-hl[1])**2<hl[2]**2),rgb((255,214,204)),1.)
    def ink(s):
        """lost-and-found line: each part keeps only a share k of its visible edge, on the shadow side"""
        L=[]
        for i,(p,m,k) in enumerate(s.P):
            k=float(k)
            if k<=0:continue
            cov=np.zeros((s.H,s.W),bool)
            for _,m2,_2 in s.P[i+1:]:cov|=m2
            x=np.clip(p[:,0].round().astype(int),0,s.W-1);y=np.clip(p[:,1].round().astype(int),0,s.H-1);h=cov[y,x]
            if h.any():
                j=np.flatnonzero(h)[-1]+1;q=np.roll(p,-j,0);h=np.roll(h,-j);v,c=nd.label(~h);V=[q[v==a] for a in range(1,c+1) if (v==a).sum()>9]
            elif k>=1:L.append(np.concatenate([p,p[:1]]));continue
            else:V=[np.concatenate([p,p])]
            if k>=1:L+=V;continue
            n=int(k*(len(p) if not h.any() else sum(map(len,V))))
            best=None
            for q in V:
                w=min(n,len(q))
                for a in range(0,max(1,len(q)-w+1),6):
                    z=q[a:a+w];sc=w*.4+((z[:,0]*.5+z[:,1]).mean()-(p[:,0]*.5+p[:,1]).mean())
                    if best is None or sc>best[0]:best=(sc,z)
            if best is not None and len(best[1])>12:
                z=best[1];L.append(z)
                if len(z)>150:   # lift the pencil once on a long run
                    c=int(len(z)*s.r.uniform(.55,.7));L.pop();L+=[z[:c-8],z[c+8:]]
        return L+s.X
def petal(cx,cy,a,b,rot,sq=.92,r=None,p=2.5):
    """slice shape. local x = tangential, local -y = outward (seared) side"""
    t=np.linspace(0,2*np.pi,240,endpoint=False);x=a*np.sign(np.cos(t))*np.abs(np.cos(t))**(2/p);y=b*np.sign(np.sin(t))*np.abs(np.sin(t))**(2/p)
    if r is not None:
        j=nd.gaussian_filter1d(r.normal(0,1,240),13,mode='wrap')*16;x=x*(1+j/110);y=y*(1+j/110)
    y=y+ .16*b*(x/a)**2   # bow
    c,s_=np.cos(rot),np.sin(rot);return np.stack([cx+x*c-y*s_,cy+(x*s_+y*c)*sq],1)
def beurre(H,W):
    s=S(H,W,(248,243,232));r=np.random.default_rng(21);C=(690,520)
    chant(s,[(130,505),(165,488),(205,508),(222,474),(262,484),(300,508),(296,528),(262,530),(300,565),(350,600),(385,680),(412,752),(384,766),(352,690),(302,618),(246,588),(180,576),(142,545)],(92,58,40),(168,108,58),[[(262,540),(325,612),(378,720)],[(240,560),(312,628),(366,735)],[(150,520),(205,540),(258,535)]])
    chant(s,[(960,405),(1010,398),(1060,430),(1090,436),(1132,470),(1112,506),(1050,500),(1000,508),(972,540),(950,480)],(98,74,48),(170,128,72),[[(985,480),(1040,455),(1105,478)],[(980,505),(1030,480),(1090,490)]])
    chant(s,[(395,310),(405,262),(455,236),(500,262),(520,310),(480,350),(420,345)],(92,58,40),(164,104,56),[[(420,325),(450,285),(490,275)],[(440,335),(470,300),(505,300)]])
    def ring(n,R,a,b,off,sq=.9,skip=(),tone=1.,wc=17,wf=12,pk=(214,104,104)):
        for i in range(n):
            if i in skip:continue
            th=off+2*np.pi*i/n+r.uniform(-.05,.05);rot=th+np.pi/2+.20;x=C[0]+R*np.cos(th);y=C[1]+R*sq*np.sin(th);p=petal(x,y,a*r.uniform(.94,1.06),b*r.uniform(.94,1.06),rot,.95,r)
            s.slice(p,(112,248),(np.cos(rot),np.sin(rot)),wc=wc,wf=wf,tone=tone*r.uniform(.96,1.05),pink=pk)
    ring(7,248,150,96,np.radians(-200),tone=.98)
    ring(5,142,126,82,np.radians(-150),tone=1.0,wc=15,wf=11,pk=(222,108,110))
    ring(3,58,86,60,np.radians(-60),tone=1.02,wc=13,wf=9,pk=(226,104,108))
    # curl at the heart
    p=petal(694,508,46,36,np.radians(-20),.95,r);s.slice(p,(112,248),(.94,-.34),wc=10,wf=7,pink=(206,82,90))
    chant(s,[(705,655),(745,622),(800,592),(826,628),(822,682),(850,735),(842,800),(815,828),(765,806),(712,790),(690,720)],(84,50,34),(158,96,50),[[(765,800),(770,730),(800,625)],[(735,780),(740,715),(765,640)],[(800,800),(805,735),(815,660)]])
    for x,y,R in[(250,628,34),(300,652,27),(430,488,25),(568,828,28),(705,640,22),(958,588,27),(1058,636,24),(1110,424,24),(876,792,27),(540,455,24),(735,378,20),(505,240,24)]:pom(s,x,y,R,r)
    for x,y,a,b,q in[(1078,590,38,24,-10),(1018,792,34,15,15),(335,692,24,18,0),(312,448,18,13,0),(560,868,22,11,0)]:
        p=petal(x,y,a,b,np.radians(q),1,r,2);s.blob(p,(104,146,34),(160,200,60),.18)
    for x,y in[(570,255),(690,245),(748,300),(620,440),(710,520),(500,560),(530,615),(660,605),(630,652),(860,658),(888,594),(610,735),(560,715),(370,588),(935,440),(950,390),(1022,612),(925,772),(515,765),(865,522)]:
        q=r.uniform(0,3.1);p=petal(x,y,11,7,q,1,r,3);s.blob(p,(58,108,36),(96,150,52),.2)
    return np.clip(s.o,0,1),s.n,s.ink()
def chant(s,pts,c0,c1,gills):
    p=closed(pts,8);m=s.fill(p);s.blob(p,c0,c1,.55,.4)
    for g in gills:
        g=np.array(g,float);z=np.linspace(0,len(g)-1,40);q=np.stack([np.interp(z,range(len(g)),g[:,i]) for i in(0,1)],1);q=nd.gaussian_filter1d(q,5,axis=0,mode='nearest');s.line(q,7,(62,36,26),.75,1.2,m);s.line(q+np.array([7,-4]),4,(214,158,92),.7,1.2,m)
def pom(s,x,y,R,r):
    p=petal(x,y,R,R*.82,r.uniform(0,3),1,r,2.4);s.blob(p,(140,14,30),(216,40,52),.45,.45,(x-R*.28,y-R*.3,R*.2))
def donburi(H,W):
    s=S(H,W,(248,243,232));r=np.random.default_rng(5);C=np.array([765.,600.])
    def shallot(cx,cy,n,sp):
        for _ in range(n):
            x,y=cx+r.normal(0,sp),cy+r.normal(0,sp*.62);p=petal(x,y,r.uniform(17,26),r.uniform(11,16),r.uniform(0,3.1),1,r,3);s.blob(p,(226,150,120),(252,216,186),.32)
    shallot(262,690,26,38)
    # slices fan round the egg, each lapped on the next. angles run so the front slices land on top
    N=13;A=[-90+ (180/6.5)*k*((-1)**k)*.5 for k in range(N)]
    A=sorted([(-90+360*i/N) for i in range(N)],key=lambda q:np.sin(np.radians(q)))
    for i,q in enumerate(A):
        th=np.radians(q+r.uniform(-3,3));u=np.array([np.cos(th),np.sin(th)]);R=np.array([330,262]);x,y=C+R*u
        L=r.uniform(196,212);w=r.uniform(112,122);rot=np.arctan2(u[1]*.86,u[0])+np.pi/2
        lean=.16*(1 if np.cos(th)>=0 else -1)
        p=petal(x,y,w,L*(.86+.14*abs(u[0])),rot+lean,.95,r,3.0)
        s.slice(p,(104,300) if np.cos(th)<0 else (58,256),(np.cos(rot+np.pi/2),np.sin(rot+np.pi/2)),wc=19,wf=12,tone=r.uniform(.96,1.05),pink=(206,84,92),edge=(188,112,98))
    shallot(960,985,34,46)
    # onsen egg
    E=lambda cx,cy,a,b,q:petal(cx,cy,a,b,np.radians(q),1,None,2)
    p=E(785,452,268,158,4);m=s.fill(p);s.shadow(m,.6);dt=np.clip(cv2.distanceTransform(m,cv2.DIST_L2,5)/90,0,1)[...,None];s.put(m,rgb((214,140,40))*(1-dt)+rgb((246,196,96))*dt,1.4);s.add(p,m)
    s.line(E(785,448,236,130,4)[130:200],12,(255,232,176),.75,2.)
    p=E(838,428,150,104,6);m=s.fill(p);s.shadow(m,.45,(4,10),9,(150,70,10));dt=np.clip(cv2.distanceTransform(m,cv2.DIST_L2,5)/70,0,1)[...,None];s.put(m,rgb((222,98,18))*(1-dt)+rgb((252,158,40))*dt,1.3);s.add(p,m)
    s.line(E(830,418,108,66,6)[135:172],13,(255,226,160),.85,2.)
    for cx,cy,a,b,n in[(838,428,125,82,75),(785,500,215,80,30)]:
        for _ in range(n):
            t=r.uniform(0,6.28);v=np.sqrt(r.uniform(0,1));x,y=cx+a*v*np.cos(t),cy+b*v*np.sin(t);s.put((np.hypot((s.xx-x),(s.yy-y)*1.2)<r.uniform(2.2,4.4)),rgb((54,38,28)),.8)
    return np.clip(s.o,0,1),s.n,s.ink()
SC={'beurre-blanc':beurre,'donburi':donburi}
if __name__=='__main__':
    import sys
    for k,h in(('beurre-blanc',1209),('donburi',1256)):
        o,n,L=SC[k](h,1500);b=(o*255).astype('uint8').copy();cv2.polylines(b,[np.int32(q) for q in L],False,(20,30,50),4,cv2.LINE_AA);cv2.imwrite(f's_{k}.png',b)
    a=cv2.imread('s_beurre-blanc.png');c=cv2.imread('s_donburi.png')[:1209];cv2.imwrite('s2.jpg',cv2.resize(np.hstack([a,c]),None,fx=.6,fy=.6))
