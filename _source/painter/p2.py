import sys
import allD
from allD import *
OUT2=OUTDIR
import os;os.makedirs(OUT2,exist_ok=True)
CFG=dict(k=20,med=41,up=20,dn=34,ms=(13,26),sm=2.8,keep=.3,fine=0,ln=0,sat=1.2,br=8,pc=70)
OV={'miso-black-cod':dict(sm=1.6,k=24,sat=1.05,ms=(10,22),ln=.6),'golden-soup':dict(k=24,sm=1.6,med=9,ms=(6,10),keep=.6,sat=1.05,br=4,pc=99),'tartare':dict(k=20,sm=3.4,up=16,dn=26,med=51,br=14,sat=1.25),'donburi':dict(sm=3.6,up=14,dn=26,med=61,br=14,sat=1.25),'creme-brulee':dict(k=14,sm=5,keep=.5,pc=90),'bonito-crudo':dict(k=30,sm=1.5,med=21,up=16,dn=30,ms=(9,20),keep=.4,fine=1,ln=.8,sat=1.1),'fried-chicken':dict(k=22,sm=2.6,sat=1.1,ln=.5),'beurre-blanc':dict(k=30,sm=1.5,med=21,up=16,dn=30,ms=(9,20),keep=.4,fine=1,ln=.8,sat=1.15),'octopus':dict(k=30,sm=1.5,med=21,up=16,dn=30,ms=(9,20),keep=.4,fine=1,ln=.8,sat=1.1),'seafood-pasta':dict(k=30,sm=1.5,med=21,up=16,dn=30,ms=(9,20),keep=.4,fine=1,ln=.8,sat=1.1),'squash-salad':dict(k=30,sm=1.5,med=21,up=16,dn=30,ms=(9,20),keep=.4,fine=1,ln=.8,sat=1.1),'pizzetta':dict(k=30,sm=1.5,med=21,up=16,dn=30,ms=(9,20),keep=.4,fine=1,ln=.8,sat=1.1),'ny-strip':dict(k=30,sm=1.5,med=21,up=16,dn=30,ms=(9,20),keep=.4,fine=1,ln=.8,sat=1.1)}
def spl(p,m=160):
    p=np.array(p,float);t=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))]);from scipy.interpolate import PchipInterpolator as PI
    u=np.linspace(0,t[-1],m);return np.stack([PI(t,p[:,0])(u),PI(t,p[:,1])(u)],1)
SOUP=[[(440,960),(500,870),(620,805),(760,790),(880,850),(960,960),(1100,1090),(1240,1205),(1380,1335),(1500,1440)],[(440,960),(448,1150),(468,1320),(505,1430),(590,1475),(738,1470)],[(738,1290),(765,1250),(850,1230),(930,1270),(1000,1345),(1100,1405),(1250,1490),(1390,1640),(1405,1730)],[(735,1290),(752,1450),(800,1600),(880,1755),(960,1895),(1050,1955),(1108,1900),(1112,1770),(1170,1700)],[(1100,1085),(1135,1055),(1200,1060),(1245,1115),(1310,1205),(1420,1300),(1500,1390)],[(150,820),(200,815),(250,850),(270,785),(350,770),(400,805),(425,890),(440,960)],[(148,850),(180,920),(240,1000),(315,1085),(395,1105),(432,1030)],[(260,870),(300,960),(330,1050)],[(345,800),(365,900),(385,1010)],[(880,1290),(905,1350),(960,1380)],[(620,900),(760,930),(900,1010)],[(560,1180),(620,1260),(700,1310)]]
sp=lambda L:[np.array(spl(q))-np.array([0,420]) for q in L]
dn=lambda q:[((x+156)*.7987,(y-319)*.7987) for x,y in q]
def ell_(cx,cy,a,b,r=0,t0=0,t1=360):
    t=np.radians(np.linspace(t0,t1,120));q=np.radians(r);return np.stack([cx+a*np.cos(t)*np.cos(q)-b*np.sin(t)*np.sin(q),cy+a*np.cos(t)*np.sin(q)+b*np.sin(t)*np.cos(q)],1)
def hand(name):
    if name=='golden-soup':
        P=soup_parts();ins_=lambda q,p:np.array([cv2.pointPolygonTest(np.float32(p).reshape(-1,1,2),(float(x),float(y)),False)>0 for x,y in q])
        def vis(q,cov):
            h=np.zeros(len(q),bool)
            for p in cov:h|=ins_(q,p)
            k=np.flatnonzero(h);q=np.roll(q,-(k[-1]+1),0) if len(k) else q;h=np.roll(h,-(k[-1]+1)) if len(k) else h;v,m=nd.label(~h);return [q[v==i] for i in range(1,m+1) if (v==i).sum()>12]
        return sum([vis(w,[P['body']]+P['legs']) for w in P['wings']],[])+vis(P['body'],P['legs'])+P['legs']+sum([vis(k,P['legs']) for k in P['knob']],[])+[lc(spl([(0,-250),(6,-90),(0,60),(-4,190)])),lc(spl([(-60,-290),(0,-262),(60,-290)])),ell_(744,782,742*.916,778*.916),ell_(744,782,742*.897,778*.897),ell_(744,850,668,640,0,-154,-26)]
    if name=='donburi':return [np.array(dn(ell_(890,842,186,128,8))),np.array(dn(ell_(835,872,328,196,6,20,200)))]
    if name=='creme-brulee':
        g=lambda p:(np.array(p)-np.array([10,570]))*(1500/1580);L=[g(ell_(802,1068,732,427,-14.5)),g(ell_(812,1098,668,372,-14.5))]
        for a in range(8,172,7):
            t=np.radians(a);q=np.radians(-14.5);x=802+732*np.cos(t)*np.cos(q)-427*np.sin(t)*np.sin(q);y=1068+732*np.cos(t)*np.sin(q)+427*np.sin(t)*np.cos(q);L.append(g(np.stack([np.linspace(x,802+(x-802)*.93,14),np.linspace(y+30,y+185*np.sin(t)**.5,14)],1)))
        return L
    return []
RT=np.radians(24)
def lc(p,k=1.04,c=(748,770)):
    p=np.array(p,float)*k;return np.stack([c[0]+p[:,0]*np.cos(RT)-p[:,1]*np.sin(RT),c[1]+p[:,0]*np.sin(RT)+p[:,1]*np.cos(RT)],1)
def closed(p):
    p=np.array(p+p[:3],float);q=nd.gaussian_filter1d(np.repeat(p,30,axis=0),16,axis=0);return q[30:-60]
BODY=[(0,-335),(120,-325),(235,-245),(295,-95),(290,80),(235,235),(120,300),(0,315),(-120,300),(-235,235),(-290,80),(-295,-95),(-235,-245),(-120,-325)]
LEG=[(300,95),(322,215),(262,335),(165,415),(112,452),(72,418),(100,340),(98,235),(150,130),(230,75)]
WING=[(262,-215),(352,-150),(408,-20),(398,95),(340,170),(318,95),(332,0),(290,-90)]
mir=lambda p:[(-x,y) for x,y in p]
def soup_parts():
    return dict(body=lc(closed(BODY)),legs=[lc(closed(q)) for q in(LEG,mir(LEG))],wings=[lc(closed(q)) for q in(WING,mir(WING))],knob=[lc(ell_(x,462,40,30,r)) for x,r in((88,-35),(-88,35))])
def soup_img(H,W):
    yy,xx=np.mgrid[:H,:W].astype('f4');rgb=lambda c:np.array(c[::-1],'f4')/255;o=np.ones((H,W,3),'f4')*rgb((44,36,40))
    E=lambda cy,a,b:np.sqrt(((xx-744)/a)**2+((yy-cy)/b)**2);d=E(782,742,778)
    def put(m,c,bl=2):
        nonlocal o;m=cv2.GaussianBlur(m.astype('f4'),(0,0),bl)[...,None];o=o*(1-m)+c*m
    L=E(850,668,640);r=np.random.default_rng(5);put(L<1,np.clip(rgb((244,204,120))*(1.04-.16*L[...,None]**3),0,1))
    P=soup_parts();fillm=lambda p:cv2.fillPoly(np.zeros((H,W),'uint8'),[np.int32(p)],1)
    allm=np.zeros((H,W),'uint8')
    for p in[P['body']]+P['legs']+P['wings']+P['knob']:allm|=fillm(p)
    hz=cv2.GaussianBlur(cv2.dilate(allm,el(45)).astype('f4'),(0,0),20);sh=np.roll(np.roll(hz,26,0),-14,1)[...,None]*(1-allm[...,None])*(L<1)[...,None];o=o*(1-.5*sh)+rgb((176,112,40))*.5*sh
    for _ in range(46):
        a=r.uniform(0,6.28);k=r.uniform(.72,.95);x,y=744+668*k*np.cos(a),850+640*k*np.sin(a);R_=r.uniform(7,24)
        if y<330 or cv2.dilate(allm,el(31))[int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))]:continue
        q=np.sqrt((xx-x)**2+((yy-y)*1.1)**2);put(q<R_,rgb((250,178,44)),1.5);put((q<R_*.45),rgb((255,222,130)),1.5)
    def part(p,base,hl,hk):
        m=fillm(p);dt=cv2.distanceTransform(m,cv2.DIST_L2,5);t=np.clip(dt/70,0,1)[...,None];lx=((xx-748)*-.5+(yy-770)*-.8)[...,None]/700
        c=rgb((178,102,34))*(1-t**.6)+rgb(base)*t**.6;c=c*(1+.20*lx);
        for h in hl:
            q=lc([h[:2]])[0];w=np.exp(-(((xx-q[0])/h[2])**2+((yy-q[1])/h[3])**2))[...,None]*hk;c=c*(1-w)+rgb((255,226,150))*w
        put(m,np.clip(c,0,1),1.2)
    for p,sx in zip(P['wings'],(1,-1)):part(p,(238,170,74),[(sx*362,-40,36,70)],.7)
    part(P['body'],(243,178,78),[(105,-110,85,120),(-105,-110,85,120)],.75)
    for p,q,sx in zip(P['legs'],P['knob'],(1,-1)):
        put(fillm(q),rgb((250,234,204)),1.5);part(p,(240,170,70),[(sx*215,190,60,70)],.75)
    put((d>.915)&(d<1.03),rgb((178,38,44))[None,None]*(1.16-.4*np.clip((xx-744)/742.*.5+(yy-782)/778.*.5+.5,0,1))[...,None],1.5);put((d>.897)&(d<.917),rgb((240,222,204)),1.2)
    return np.clip(o,0,1)
def pre(name,T):
    if name=='golden-soup':return T
    H,W=T.shape[:2];o=T
    def fill(poly,col,k,blur=5,lb_=.5):
        nonlocal o;m=np.zeros((H,W),'uint8');cv2.fillPoly(m,[np.int32(poly)],1);m=cv2.GaussianBlur(m.astype('f4'),(0,0),blur)[...,None]*k;l=cv2.GaussianBlur(cv2.cvtColor(o.astype('f4'),cv2.COLOR_BGR2GRAY),(0,0),9)[...,None];c=np.array(col[::-1],'f4')/255;o=o*(1-m)+np.clip(c*(lb_+(1.22-lb_)*l),0,1)*m
    if name=='golden-soup':
        h=[q*(1500/1512) for q in sp(SOUP)];o=o.astype('f4');liq=np.zeros((H,W),'uint8');cv2.fillPoly(liq,[np.int32(np.array([(0,640),(150,490),(400,360),(750,312),(1100,375),(1350,535),(1512,720),(1512,1590),(0,1590)])*.992)],1)
        fill([(0,640),(150,490),(400,360),(750,312),(1100,375),(1350,535),(1500,715),(1500,1590),(0,1590)],(244,212,150),.62,5,.62)
        body=np.concatenate([h[0],[[1500,1590],[1100,1590]],h[1][::-1]]);fill(body,(236,160,52),.62,5,.5);fill(np.concatenate([h[2],h[3][::-1]]),(246,184,92),.6,5,.5);fill(np.concatenate([h[5],h[6][::-1]]),(240,200,160),.6)
        # drawn shade under wing and body
        for q,w,k in((h[1],60,.30),(h[3],58,.34),(h[4],26,.2)):
            m=np.zeros((H,W),np.float32);cv2.polylines(m,[np.int32(q+np.array([-w*.45,w*.25]))],False,1,w,cv2.LINE_AA);m=cv2.GaussianBlur(m,(0,0),15)[...,None]*k;o=o*(1-m)+np.array([40,92,140],'f4')/255*m
        yy,xx=np.mgrid[:H,:W];d=np.sqrt(((xx-744)/742.)**2+((yy-782)/778.)**2)
        for lo,hi_,col in((.925,1.02,(172,38,44)),(.905,.925,(236,214,196))):
            m=cv2.GaussianBlur(((d>lo)&(d<hi_)).astype('f4'),(0,0),1.5)[...,None];sh=(1.12-.32*np.clip((xx-744)/742.*.5+(yy-782)/778.*.5+.5,0,1))[...,None];o=o*(1-m)+np.clip(np.array(col[::-1],'f4')/255*sh,0,1)*m
    if name=='donburi':
        fill(dn(ell_(835,872,325,195,6)),(240,186,92),.5);fill(dn(ell_(890,842,186,128,8)),(250,146,30),.9,3,.9)
        q=np.array(dn(ell_(890,842,150,96,8,20,150)));m=np.zeros((H,W),np.float32);cv2.polylines(m,[np.int32(q)],False,1,34,cv2.LINE_AA);m=cv2.GaussianBlur(m,(0,0),12)[...,None]*.4;o=o*(1-m)+np.array([18,74,190],'f4')/255*m
    return o.astype('f4')
FLECK={'donburi':((890+156)*.7987,(842-319)*.7987,170,120,70),'tartare':None}
def el(k):return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
def simplify(f,n,c):
    b=(np.clip(f,0,1)*255).astype('uint8');lab=cv2.cvtColor(b,cv2.COLOR_BGR2LAB);L=lab[...,0]
    b0=cv2.GaussianBlur(cv2.medianBlur(L,c['med']),(0,0),5).astype(int);lab[...,0]=np.clip(np.clip(cv2.GaussianBlur(L,(0,0),1.5).astype(int),b0-c['dn'],b0+c['up']),0,255).astype('uint8')
    for i in(1,2):lab[...,i]=cv2.medianBlur(lab[...,i],7)
    s=cv2.pyrMeanShiftFiltering(cv2.cvtColor(lab,cv2.COLOR_LAB2BGR),*c['ms']);sl=cv2.cvtColor(s,cv2.COLOR_BGR2LAB).astype('f4')
    m=n>.5;px=sl[m];r=np.random.default_rng(1);cv2.setRNGSeed(3);px=px[r.choice(len(px),min(60000,len(px)),replace=False)]*np.array([1,1.7,1.7],'f4')
    _,_,ce=cv2.kmeans(px,c['k'],None,(3,40,.5),3,cv2.KMEANS_PP_CENTERS)
    Z=sl*np.array([1,1.7,1.7],'f4');best=None;H,W=n.shape;score=np.full((H,W),-1,'f4');lb=np.zeros((H,W),int);d=np.stack([((Z-x)**2).sum(2) for x in ce],0);a=d.argmin(0)
    for i in range(len(ce)):
        g=cv2.GaussianBlur((a==i).astype('f4'),(0,0),c['sm']);u=g>score;score[u]=g[u];lb[u]=i
    ce=ce/np.array([1,1.7,1.7],'f4');Q=ce[lb];sm=cv2.GaussianBlur(sl,(0,0),14);Q=Q*(1-c['keep'])+sm*c['keep']
    Q[...,0]=np.clip(128+(Q[...,0]-128)*1.08+c['br'],0,255);Q[...,1:]=128+(Q[...,1:]-128)*c['sat']
    return cv2.cvtColor(np.clip(Q,0,255).astype('uint8'),cv2.COLOR_LAB2BGR).astype('f4')/255,lb,L
def lay2(P,ang,col,N,L,w,r,jit=.07):
    H,W=P.shape;q=cv2.resize(P.astype('f4'),(W//3,H//3),interpolation=cv2.INTER_AREA).ravel().astype('f8').clip(0);s=q.sum();A=np.zeros((H,W),'uint8');C=(np.clip(col,0,1)*255).astype('uint8').copy();C0=C.astype(int)
    if s<1:return C/255.,A/255.
    N=int(min(N,N*s/(q.size*.12)));i=r.choice(q.size,N,p=q/s);X=(i%(W//3))*3+r.uniform(0,3,N);Y=(i//(W//3))*3+r.uniform(0,3,N)
    for x,y,l,j,o,v,h in zip(X,Y,L*r.uniform(.5,1.3,N),r.normal(0,.16,N),r.uniform(.6,1,N),r.normal(0,jit,N),r.normal(0,jit*70,(N,3))):
        yi,xi=min(int(y),H-1),min(int(x),W-1);t=ang[yi,xi]+j;c,s_=np.cos(t),np.sin(t);b=r.normal(0,.1)*l;u=np.array([-.5,-.17,.17,.5])*l;v2=np.array([0,b,b,0])
        k=np.clip(C0[yi,xi]*(1+v)+h,0,255).astype(int).tolist();p=np.int32(np.stack([x+u*c-v2*s_,y+u*s_+v2*c],1)*8);ww=max(1,int(w*r.uniform(.7,1.3)))
        cv2.polylines(C,[p],False,k,ww,cv2.LINE_AA,3);cv2.polylines(A,[p],False,int(255*o),ww,cv2.LINE_AA,3)
    return C.astype('f4')/255,A.astype('f4')/255
def draw(f,e,n,name,seed=4,shape=None,paper=(205,187,161),hi=1.,chalk=1.):
    c={**CFG,**OV.get(name,{})}
    if name=='golden-soup':
        y_,x_=np.mgrid[:f.shape[0],:f.shape[1]];d_=np.sqrt(((x_-744)/742.)**2+((y_-782)/778.)**2);shape=np.clip((1.0-d_)/.006,0,1).astype('f4');f=soup_img(*f.shape[:2]);n=np.ones(n.shape,'f4')
    r=np.random.default_rng(seed);H,W=f.shape[:2];n=n.astype('f4');drawn=name in('goat-cheese-danbing','sicilian-coffee','matcha-latte','rice-pudding')
    if name=='fried-chicken':
        b_=(np.clip(f,0,1)*255).astype('uint8');h_=cv2.cvtColor(b_,cv2.COLOR_BGR2HSV);m_=cv2.dilate(((b_[...,0].astype(int)>b_[...,2].astype(int)+4)&(h_[...,2]>70)).astype('uint8'),el(25));f=cv2.inpaint(b_,m_,9,cv2.INPAINT_TELEA).astype('f4')/255
    T,lb,L0=simplify(f,n,c) if not drawn else (tone(f,.06,.74,1.2).astype('f4'),None,None)
    T=pre(name,T)
    pc=np.array(paper[::-1],'f4')/255;C=np.ones((H,W,3),'f4')*pc;an,co=orient(cv2.GaussianBlur(T,(0,0),4),16);M=soft(n,3,1.5)
    yy,xx=np.mgrid[:H,:W].astype('f4');g=cv2.cvtColor(cv2.GaussianBlur(f.astype('f4'),(0,0),7),cv2.COLOR_BGR2GRAY)
    if shape is None:dd=np.sqrt(((xx-e[0])/e[2])**2+((yy-e[1])/e[3])**2);ins=np.clip((1.012-dd)/.01,0,1);lit=np.clip(.5-((xx-e[0])/e[2]*.5+(yy-e[1])/e[3]*.5),0,1)*np.clip((dd-.35)*2.2,0,1);out=np.clip((1.03-dd)/.012,0,1)
    else:ins=shape.astype('f4');lit=np.full((H,W),.6,'f4');out=cv2.GaussianBlur(cv2.dilate(ins,np.ones((5,5))),(0,0),1.2)
    M=M*ins;pl=np.clip((g-.88)/.1,0,1)*(1-M)*(ins>.5)*(.3+.7*lit);t=tooth(H,W,r,1.25)
    W1=np.ones((H,W,3),'f4')*np.array([.95,.98,1.],'f4');fx=np.full((H,W),np.radians(-46),'f4')
    for w,l,N,k in[(8,120,4200,.62),(6,80,4200,.6)]:
        C1,A=lay2(pl,fx,W1,N,l,w,r,.0);D=(dep(A,t,1.15)*k*chalk*(1-M)*ins)[...,None];C=C*(1-D)+C1*D
    # cast shadow, drawn not copied
    if not drawn or shape is None:
        z=cv2.GaussianBlur((n>.5).astype('f4'),(0,0),4);sh=np.clip(cv2.warpAffine(z,np.float32([[1,0,-16],[0,1,22]]),(W,H))-z,0,1)*ins;_,A=lay2(sh,fx,W1,2600,60,7,r);C=rub(C,dep(A,t,1.2)*.5*np.clip(sh*2.5,0,1),(120,97,84))
    if drawn: S=[(12000,60,6),(16000,44,5),(18000,32,4),(18000,22,3)]
    else: S=[(5200,120,15),(7000,90,12),(9000,66,10),(11000,48,8),(15000,34,6),(16000,24,4)]+([(20000,18,3)]*2 if c['fine'] else [])
    for i,(N,l,w) in enumerate(S):
        t=tooth(H,W,r,1.35);df=np.abs(T-cv2.GaussianBlur(C,(0,0),4)).max(2);a=np.where((co>.4)&(i>0),an,np.radians([-48,-40,-50,-30,-52,-46,-50,-44][i]))
        C1,A=lay2((.12 if i<3 else 0)*M+np.clip(df-.06,0,1)**.7*M,a,T,N,l,w,r,.055 if not drawn else .03);far=np.abs(C1-T).max(2);D=(dep(A,t,1.35)*.94*M*(1-np.clip((far-.13)*6,0,.9)))[...,None];C=C*(1-D)+C1*D
    if drawn:
        t=tooth(H,W,r);C=rubc(C,dep(lines(f,n,r)*np.clip(.1+n,0,1)*ins,t*.7,1.3)*.75,lcol(f,.4))
    else:
        # contour: silhouette plus strong plane changes only
        G=cv2.GaussianBlur(cv2.cvtColor(T,cv2.COLOR_BGR2LAB),(0,0),2.2);gm=np.sqrt(sum(cv2.Sobel(G[...,i],5,1,0)**2+cv2.Sobel(G[...,i],5,0,1)**2 for i in range(3)))
        b=np.zeros((H,W),'uint8');b[:,1:]|=(lb[:,1:]!=lb[:,:-1]);b[1:]|=(lb[1:]!=lb[:-1]);th=np.percentile(gm[(b>0)&(n>.5)],c['pc']);q=((b>0)&(gm>th)&(n>.6))
        q=q|((cv2.dilate((n>.5).astype('uint8'),np.ones((3,3)))>0)&(n<=.5)&(ins>.97))
        if name in SCN:q=q&(noise(H,W,[(120,1),(50,.4)],r)>.95)
        v,k=nd.label(q,np.ones((3,3)));bx=nd.find_objects(v);ln=np.array([0]+[np.hypot(a.stop-a.start,d.stop-d.start) for a,d in bx]);q=(ln[v]>70).astype('f4')
        q=cv2.remap(cv2.GaussianBlur(cv2.dilate(q,el(4 if W<2000 else 5)),(0,0),1.1),xx+noise(H,W,[(70,1),(24,.5)],r)*2.4,yy+noise(H,W,[(70,1),(24,.5)],r)*2.4,cv2.INTER_LINEAR)
        q*=np.clip(.62+noise(H,W,[(80,1),(30,.6)],r)*.42,0,1);t=tooth(H,W,r);C=rubc(C,dep(q*ins,t*.8,1.45)*.8,np.clip(sat(cv2.GaussianBlur(T,(0,0),6),1.25,1)*.36+.04,0,1))
        if c['ln']:
            t=tooth(H,W,r);C=rubc(C,dep(lines(T,n,r,1.6,gain=60,minlen=34,warp=1.8)*np.clip(n,0,1)*ins,t*.75,1.35)*c['ln'],np.clip(sat(cv2.GaussianBlur(T,(0,0),5),1.2,1)*.34+.03,0,1))
        HL=np.zeros((H,W),np.float32)
        for qi,q in enumerate(hand(name)):
            if len(q)<8 and name!='creme-brulee':continue
            q=q+np.stack([nd.gaussian_filter1d(r.normal(0,1,len(q)),6)*7 for _ in(0,1)],1)
            for a_ in range(0,len(q)-3,3):
                tp_=min(1,min(a_,len(q)-a_)/26.) if name in SCN else 1
                cv2.polylines(HL,[np.int32(q[a_:a_+5]*8)],False,float(r.uniform(.6,1)*(.35+.65*tp_)),max(1,int(r.integers(3,7)*(.35+.65*tp_))),cv2.LINE_AA,3)
        t=tooth(H,W,r);C=rubc(C,dep(HL*M,t*.7,1.5)*.82,np.array([.09,.16,.27],'f4'))
        if FLECK.get(name) and name!='donburi':
            x0,y0,a_,b_,N_=FLECK[name];F_=np.zeros((H,W),np.float32)
            for _ in range(N_):
                u=r.uniform(0,6.28);v=np.sqrt(r.uniform(0,.8));x=x0+a_*.8*v*np.cos(u);y=y0+b_*.8*v*np.sin(u);cv2.line(F_,(int(x),int(y)),(int(x+r.uniform(-7,7)),int(y+r.uniform(-4,4))),1,int(r.integers(2,5)),cv2.LINE_AA)
            C=rub(C,F_*.75,(52,40,30))
        # a few deliberate chalk lights
        l0=cv2.GaussianBlur(L0.astype('f4'),(0,0),5)-cv2.GaussianBlur(L0.astype('f4'),(0,0),34);hp=np.clip((l0-np.percentile(l0[n>.5],95))/12,0,1)*(cv2.erode((n>.5).astype('uint8'),el(15))>0)
        tl=np.clip(T*.45+np.array([.86,.95,1.],'f4')*.6,0,1);P=hp/max(hp.sum(),1);cnt=int(np.clip((n>.5).sum()/9000,25,110));C1,A=lay2(hp,np.where(co>.4,an,fx),tl,0,1,1,r) if hp.sum()<9 else (None,None)
        if C1 is None:
            idx=r.choice(H*W,cnt,p=(P/P.sum()).ravel().astype('f8')/(P/P.sum()).ravel().astype('f8').sum());A=np.zeros((H,W),'uint8')
            for ii in idx:
                y,x=divmod(ii,W);th_=(an[y,x] if co[y,x]>.4 else np.radians(-46))+r.normal(0,.12);l=r.uniform(16,46);dx,dy=np.cos(th_)*l/2,np.sin(th_)*l/2;cv2.line(A,(int(x-dx),int(y-dy)),(int(x+dx),int(y+dy)),int(r.uniform(150,255)),int(r.integers(4,9)),cv2.LINE_AA)
            D=(dep(A.astype('f4')/255,t,1.2)*.8*M)[...,None];C=C*(1-D)+tl*D
    if shape is None:C=rub(C,dep(rim(H,W,e,r,3,4,4),t*.7,1.4)*.75,(92,68,56))
    o=np.dstack([np.clip(C,0,1)[...,::-1],out]);Image.fromarray((o*255).astype('uint8'),'RGBA').resize((1300,round(H*1300/W)),Image.LANCZOS).save(OUT2+name+'.webp',quality=80,method=6);print(name,flush=True)
import scenes2
SCN={}
_simplify,_hand,_pre=simplify,hand,pre
def simplify(f,n,c):
    return _simplify(f,n,c)
def hand(name):return SCN[name] if name in SCN else _hand(name)
def pre(name,T):return T if name in SCN else _pre(name,T)
_draw=draw
def draw(f,e,n,name,**k):
    if name in scenes2.SC2:
        f,n,L=scenes2.SC2[name](f.astype('f4'),n.astype('f4'));SCN[name]=L
    return _draw(f,e,n,name,**k)
for q_ in('beurre-blanc','donburi'):OV[q_]=dict(k=30,sm=1.3,med=9,up=60,dn=70,ms=(5,9),keep=.35,fine=1,ln=0,sat=1.06,br=5,pc=99.5)
allD.draw=draw
if __name__=='__main__':
    for k in (sys.argv[1:] or K): allD.go(k)
