# Plates drawn from the recipe, with no photo. Same pastel tools and the same broken line as the plates drawn from photos.
import sys,numpy as np,cv2
from scipy import ndimage as nd
from scenes import S as S0,petal,closed,rgb
import p2,scenes2
W=1500
def E(cx,cy,a,b,q=0,p=2,r=None):
    t=np.linspace(0,2*np.pi,240,endpoint=False);x=a*np.sign(np.cos(t))*np.abs(np.cos(t))**(2/p);y=b*np.sign(np.sin(t))*np.abs(np.sin(t))**(2/p)
    if r is not None:j=nd.gaussian_filter1d(r.normal(0,1,240),13,mode='wrap')*.14;x=x*(1+j);y=y*(1+j)
    c,s_=np.cos(np.radians(q)),np.sin(np.radians(q));return np.stack([cx+x*c-y*s_,cy+x*s_+y*c],1)
def path(pts,n=60,s=3):
    g=np.array(pts,float);z=np.linspace(0,len(g)-1,n);return nd.gaussian_filter1d(np.stack([np.interp(z,range(len(g)),g[:,i]) for i in(0,1)],1),s,axis=0,mode='nearest')
def band(pts,w,w1=None,n=60,s=3):
    q=path(pts,n,s);d=np.gradient(q,axis=0);d/=np.hypot(*d.T)[:,None]+1e-6;nr=np.stack([-d[:,1],d[:,0]],1);h=np.linspace(w,w if w1 is None else w1,n)[:,None]/2
    return np.concatenate([q+nr*h,(q-nr*h)[::-1]])
class S(S0):
    def __init__(s,H,base=(248,243,232)):super().__init__(H,W,base)
    def roi(s,p,pad=46):
        x0,y0=np.floor(p.min(0)).astype(int)-pad;x1,y1=np.ceil(p.max(0)).astype(int)+pad;return max(x0,0),max(y0,0),min(x1,s.W),min(y1,s.H)
    def b(s,p,c0,c1,sh=.5,ink=.4,lit=.16,d=(6,11),bl=8,pw=.8,rim=60,soft=1.1,clip=None):
        """one solid shape: colour c0 at the edge to c1 inside, lit from the upper left, with a soft shadow on what lies under it"""
        p=np.asarray(p,float);x0,y0,x1,y1=s.roi(p);o=s.o[y0:y1,x0:x1]
        m=cv2.fillPoly(np.zeros((y1-y0,x1-x0),'uint8'),[np.int32((p-[x0,y0])*8)],1,cv2.LINE_8,3)
        if clip is not None:m=m&clip[y0:y1,x0:x1]
        if sh:
            z=cv2.warpAffine(cv2.dilate(m,np.ones((5,5),'uint8')).astype('f4'),np.float32([[1,0,d[0]],[0,1,d[1]]]),(m.shape[1],m.shape[0]));z=(cv2.GaussianBlur(z,(0,0),bl)*sh*(s.n[y0:y1,x0:x1]>.5))[...,None];o=o*(1-z)+o*np.array([.42,.36,.40],'f4')*z
        dt=cv2.distanceTransform(m,cv2.DIST_L2,5);t=np.clip(dt/min(max(dt.max(),1),rim),0,1)[...,None]**pw;c=rgb(c0)*(1-t)+rgb(c1)*t
        yy,xx=np.mgrid[y0:y1,x0:x1].astype('f4');ct=(p.min(0)+p.max(0))/2;sz=np.maximum((p.max(0)-p.min(0))/2,1);l=-((xx-ct[0])/sz[0]*.5+(yy-ct[1])/sz[1]*.85);c=np.clip(c*(1+lit*l[...,None]),0,1)
        k=cv2.GaussianBlur(m.astype('f4'),(0,0),soft)[...,None];s.o[y0:y1,x0:x1]=o*(1-k)+c*k
        f=np.zeros((s.H,s.W),'uint8');f[y0:y1,x0:x1]=m;s.add(p,f,ink);return f
    def dot(s,x,y,R,c,k=.9,bl=1.,clip=None,rot=0,sq=.8):
        p=E(x,y,R,R*sq,rot);x0,y0,x1,y1=s.roi(p,8)
        if x1<=x0 or y1<=y0:return
        m=cv2.fillPoly(np.zeros((y1-y0,x1-x0),'uint8'),[np.int32((p-[x0,y0])*8)],1,cv2.LINE_8,3).astype('f4')
        if clip is not None:m*=clip[y0:y1,x0:x1]
        m=(cv2.GaussianBlur(m,(0,0),bl)*k)[...,None];s.o[y0:y1,x0:x1]=s.o[y0:y1,x0:x1]*(1-m)+rgb(c)*m
    def strip(s,pts,w,c0,c1,w1=None,**k):return s.b(band(pts,w,w1),c0,c1,rim=w/2,**k)
    def li(s,pts,w,c,k=.7,bl=1.2,clip=None):s.line(path(pts),w,c,k,bl,None if clip is None else clip.astype('f4'))
    def flat(s,p,c0,c1,rim=60,lit=.1,ink=0,sh=0):return s.b(p,c0,c1,sh=sh,ink=ink,rim=rim,lit=lit,soft=1.6)
def scatter(r,cx,cy,a,b,n,lo=0.):
    for _ in range(n):
        t=r.uniform(0,6.283);v=np.sqrt(r.uniform(lo*lo,1));yield cx+a*v*np.cos(t),cy+b*v*np.sin(t),r.uniform(0,180)
def bowl(H,e,out,inn,wall=.90,liq=None):
    s=S(H);s.n[:]=0;cx,cy,a,b=e;s.flat(E(cx,cy,a*1.02,b*1.02),out,out,lit=.14);s.flat(E(cx,cy+4,a*wall,b*wall),inn,tuple(min(255,int(v*1.06)) for v in inn),lit=-.22)
    if liq:s.flat(E(cx,cy+b*.045,a*wall*.93,b*wall*.90),liq[0],liq[1],rim=150,lit=.08)
    return s
def shiso(s,x,y,R,q,r,c0=(44,92,40),c1=(104,150,74)):
    t=np.linspace(0,2*np.pi,180,endpoint=False);rad=R*(1-.16*np.cos(t)+.05*np.sign(np.sin(t*15)));p=np.stack([rad*np.cos(t)*1.18,rad*np.sin(t)*.78],1);a=np.radians(q);M=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]);m=s.b(p@M+[x,y],c0,c1,ink=.5,sh=.5)
    f=lambda u,v:(np.array([[u,v]])@M+[x,y])[0];s.li([f(-R,0),f(0,2),f(R*1.05,0)],5,(178,204,134),.75,clip=m)
    for k in(-.55,-.2,.15,.5):
        for g in(-1,1):s.li([f(R*k,0),f(R*(k+.28),g*R*.52)],3,(164,194,124),.6,clip=m)
def mint(s,x,y,R,q,r):s.b(E(x,y,R,R*.5,q,2.2,r),(40,96,44),(104,160,78),ink=.5)
def nut(s,x,y,R,q,r,c0=(206,164,104),c1=(246,224,180)):s.b(E(x,y,R,R*.52,q,2),c0,c1,sh=.5,ink=.35)
def walnut(s,x,y,R,q,r):
    m=s.b(E(x,y,R,R*.74,q,2.6,r),(112,66,36),(198,142,88),sh=.55,ink=.5);a=np.radians(q)
    for k in(-.35,0,.35):s.li([(x+R*k*np.cos(a)-R*.5*np.sin(a),y+R*k*np.sin(a)+R*.5*np.cos(a)),(x+R*(k+.12),y),(x+R*k*np.cos(a)+R*.5*np.sin(a),y+R*k*np.sin(a)-R*.5*np.cos(a))],5,(104,60,34),.55,clip=m)
# ---------------------------------------------------------------- drafts
def ochazuke(H):
    e=(750,620,690,560);s=bowl(H,e,(196,204,200),(222,224,212),.9,((206,208,150),(232,232,184)));r=np.random.default_rng(4)
    for x,y,_ in scatter(r,750,640,540,430,26,.75):s.dot(x,y,r.uniform(5,12),(244,240,190),.6)
    m=s.b(E(750,650,400,310,-4,2.4,r),(222,212,184),(250,245,230),sh=.6,ink=0,rim=90)
    for x,y,q in scatter(r,750,650,385,296,300):s.dot(x,y,15,(206,194,164),.5,1.2,m,q,.5);s.dot(x-3,y-4,13,(255,252,242),.85,1.,m,q,.46)
    for i,(x,y,q) in enumerate([(560,505,-34),(700,452,-24),(842,462,-8),(560,690,-34),(700,640,-22),(845,640,-8)]):
        p=petal(x,y,124,62,np.radians(q+58),1,r,3.4);m=s.b(p,(226,104,62),(250,152,104),sh=.7,ink=(.5,.35,.5,.45,.35,.5)[i],rim=36);a=np.radians(q+58);u=np.array([np.cos(a),np.sin(a)]);v=np.array([-u[1],u[0]]);c=np.array([x,y])
        for k in(-.62,-.3,.02,.34,.64):s.li([c+u*124*k-v*56,c+u*(124*k+26),c+u*124*k+v*56],10,(255,226,200),.95,1.2,m)
        for _ in range(9):
            o=c+u*r.uniform(-96,96)+v*r.uniform(-44,-8);s.dot(o[0],o[1],r.uniform(9,21),(116,52,26),.55,4,m,np.degrees(a),.6)
    s.b(E(1010,500,62,56,10,2.4,r),(120,24,40),(192,54,70),sh=.7,ink=.55);s.li([(985,478),(1008,496),(1016,528)],5,(96,16,32),.6)
    s.b(E(1005,720,56,44,-12,2.6,r),(112,150,66),(172,204,118),sh=.6,ink=.5)
    for q in([(420,760),(520,810),(610,880)],[(470,742),(560,812),(640,846)],[(640,812),(720,868),(820,884)],[(540,880),(660,850),(770,830)]):s.strip(q,17,(20,32,28),(52,70,56),ink=.4,sh=.5)
    s.b(closed([(880,806),(980,772),(1078,800),(1100,852),(1006,884),(900,870)],6),(92,66,48),(168,140,112),ink=.55,sh=.6)
    for k in range(5):s.li([(905+38*k,800),(918+38*k,866)],4,(224,214,196),.55)
    return s,e
def calamari(H):
    e=(750,620,715,565);s=S(H);r=np.random.default_rng(8)
    m=s.b(closed([(250,700),(330,560),(520,520),(760,470),(1010,400),(1190,430),(1230,560),(1130,690),(900,770),(640,850),(400,860)],14),(86,122,36),(132,164,56),sh=0,ink=0,lit=.05)
    for x,y,q in scatter(r,740,640,450,180,230):s.dot(x,y,r.uniform(5,12),[(44,86,30),(70,118,44),(206,214,120),(34,70,30)][r.integers(4)],.75,1,m,q,.6)
    for x,y,q in scatter(r,740,640,430,170,16):s.dot(x,y,8,(196,44,36),.85,1,m,q,.6)
    for k,(x,y,R,q) in enumerate([(360,650,88,-20),(470,742,92,15),(500,596,90,-30),(612,690,94,10),(645,548,88,-15),(590,820,82,25),(750,640,92,-25),(790,506,84,10),(728,766,84,-10),(884,596,86,20),(866,716,80,-30)]):
        o=E(x,y,R,R*.80,q,2.2,r);h=E(x+2,y+2,R*.60,R*.46,q,2.1,r);m=s.b(o,(214,176,132),(252,242,220),sh=.75,ink=.5 if k%2 else .35,rim=20,lit=.16,d=(8,14))
        for _ in range(17):
            a=r.uniform(-3.0,.5);s.dot(x+R*.86*np.cos(a),y+R*.69*np.sin(a),r.uniform(10,22),(92,46,22),.65,4,m,np.degrees(a)+90,.5)
        s.b(h,(70,104,34),(112,146,52),sh=0,ink=.45,rim=16,lit=-.2)
    for k,(x,y) in enumerate([(890,452),(960,486),(1020,440)]):
        for j in range(6):
            t=-2.6+.46*j+r.uniform(-.12,.12);L=r.uniform(100,160);q=[(x,y),(x+L*.55*np.cos(t)+r.uniform(-16,16),y+L*.5*np.sin(t)),(x+L*np.cos(t+.5),y+L*.85*np.sin(t+.5)),(x+L*1.02*np.cos(t+.95),y+L*.8*np.sin(t+.95))];m=s.strip(q,30,(140,70,30),(232,158,84),w1=10,ink=.45,sh=.55)
            for z in path(q,9)[1:-1]:s.dot(z[0]+5,z[1]+4,6,(104,48,24),.6,1,m)
    shiso(s,1130,640,62,30,r);shiso(s,1070,740,50,-30,r)
    for x,y,q in scatter(r,760,640,320,120,26):s.dot(x,y,7,(250,216,70),.95,.8,None,q,.35)
    c=(1120,880);s.b(E(*c,118,98,-8),(200,150,28),(244,200,66),sh=.5,ink=.5);s.b(E(c[0]-3,c[1]-5,104,85,-8),(250,236,186),(255,248,216),sh=0,ink=0,lit=.03)
    for j in range(9):
        a=j*2*np.pi/9+.2;w=.27;f=lambda R_,z:(c[0]-3+R_*np.cos(z),c[1]-5+R_*.81*np.sin(z));s.b(closed([f(14,a),f(58,a-w*.8),f(90,a-w),f(94,a),f(90,a+w),f(58,a+w*.8)],5),(222,158,40),(250,206,92),sh=0,ink=0,rim=16)
    for x,y,q in scatter(r,c[0]-6,c[1]-8,70,54,12):s.dot(x,y,r.uniform(9,19),(104,56,22),.5,5,None,q,.6)
    return s,e
def akadashi(H):
    e=(750,620,640,540);s=bowl(H,e,(44,32,32),(146,34,30),.93,((70,26,18),(120,48,28)));r=np.random.default_rng(5)
    for x,y,q in scatter(r,750,650,500,400,60):s.dot(x,y,r.uniform(20,60),(150,74,42),.16,14,None,q,.5)
    for x,y,_ in scatter(r,750,645,520,420,30,.8):s.dot(x,y,r.uniform(5,12),(214,150,90),.6)
    def shroom(x,y,R,q,L):
        a=np.radians(q);t=(x+L*np.cos(a),y+L*np.sin(a));m=s.strip([(x,y),((x+t[0])/2+12,(y+t[1])/2),t],R*.58,(186,140,92),(244,222,180),w1=R*.46,ink=.5,sh=.6);s.li([(x,y),t],4,(160,112,70),.35,1.4,m)
        m=s.b(petal(x,y,R,R*.72,a+np.pi/2,1,r,2.4),(126,70,28),(216,150,74),sh=.65,ink=.5);s.dot(x-R*.28,y-R*.28,R*.24,(250,214,152),.6,5,m)
    for a in[(560,560,76,60,150),(690,500,86,82,165),(830,520,78,110,160),(600,720,70,20,150),(880,690,82,150,155),(735,790,74,-60,150),(960,560,62,80,120),(505,690,58,80,110)]:shroom(*a)
    for x,y,q in[(640,640,20),(760,660,-30),(930,800,50),(600,840,10),(1010,690,70),(520,810,-20),(820,860,30),(780,600,0),(690,870,60)]:nut(s,x,y,33,q,r)
    for x,y,q in scatter(r,750,680,360,250,38):
        a=np.radians(q);s.strip([(x,y),(x+34*np.cos(a),y+34*np.sin(a))],11,(48,104,34),(118,172,70),ink=.25,sh=.45)
    for x,y,q in scatter(r,750,660,420,320,46):s.dot(x,y,r.uniform(3,5.5),(26,16,14),.9,.7)
    return s,e
def berries(s,r,cx,cy,a,b,n):
    for x,y,q in scatter(r,cx,cy,a,b,n):
        m=s.b(E(x,y,46,42,q,2.3,r),(132,14,40),(212,48,78),sh=.6,ink=.45)
        for u,v,_ in scatter(r,x,y,32,28,7):s.dot(u+4,v+5,13,(112,6,30),.55,1.6,m);s.dot(u,v,12,(244,120,140),.75,1.6,m)
def vanilla(H):
    e=(750,620,640,540);s=bowl(H,e,(236,230,218),(244,240,230),.9,((236,214,166),(252,238,204)));r=np.random.default_rng(6);m=s.P[-1][1]
    for x,y,q in scatter(r,750,645,520,420,420):s.dot(x+3,y+4,17,(222,194,140),.42,1.8,m,q,.5);s.dot(x,y,16,(255,246,220),.7,1.4,m,q,.5)
    for x,y,q in scatter(r,750,645,500,400,70):s.dot(x,y,2.6,(74,46,26),.9,.6,m)
    s.b(closed([(360,620),(440,500),(580,500),(660,590),(650,730),(560,830),(430,800),(360,720)],12),(134,14,42),(190,36,66),sh=.35,ink=.25,lit=.1);berries(s,r,505,650,120,130,11)
    for _ in range(150):
        x,y,q=870+r.normal(0,92),640+r.normal(0,78),r.uniform(0,180);R=r.uniform(9,30);s.b(E(x,y,R,R*.78,q,3,r),(178,112,48),(238,188,108),sh=.5,ink=.35 if R>23 else 0)
    return s,e
def mug(H):
    s=S(H,(205,187,161));r=np.random.default_rng(7);x0,x1,yt,yb=470,960,230,1040
    hd=band([(950,420),(1090,400),(1170,520),(1150,690),(1050,800),(945,800)],62,62,160,9);s.b(hd,(176,170,160),(236,232,222),sh=0,ink=0,rim=26);s.X+=[band([(950,420),(1090,400),(1170,520),(1150,690),(1050,800),(945,800)],62,62,160,9)[:118],band([(950,420),(1090,400),(1170,520),(1150,690),(1050,800),(945,800)],62,62,160,9)[196:300]]
    lf=path([(x0,yt),(x0+8,600),(x0+34,yb-40)],90);rt=path([(x1,yt),(x1-8,600),(x1-34,yb-40)],90);bt=np.stack([np.linspace(x0+34,x1-34,60),yb-40+46*np.sin(np.linspace(0,np.pi,60))],1)
    g=np.concatenate([lf,bt,rt[::-1]]);s.b(g,(206,200,190),(240,236,226),sh=0,ink=0,rim=30,lit=.05)
    i=18;w=np.concatenate([path([(x0+i,380),(x0+i+6,600),(x0+i+34,yb-66)],90),np.stack([np.linspace(x0+i+34,x1-i-34,60),yb-66+38*np.sin(np.linspace(0,np.pi,60))],1),path([(x1-i,380),(x1-i-6,600),(x1-i-34,yb-66)],90)[::-1]])
    m=s.b(w,(70,8,26),(132,22,48),sh=0,ink=0,rim=110,lit=.10);s.li([(x0+52,420),(x0+60,640),(x0+84,900)],26,(206,92,108),.45,7,m);s.li([(x1-60,460),(x1-66,660)],14,(190,70,92),.4,5,m)
    s.b(E(715,yt,x1-x0>0 and 245,46),(190,186,176),(222,218,208),sh=0,ink=0);s.b(E(715,380,227,42),(104,14,36),(160,40,64),sh=0,ink=0,lit=.2)
    # cinnamon, peel and star anise
    a=s.strip([(640,410),(560,210),(500,70)],58,(92,48,24),(170,100,54),ink=.5,sh=.3);s.li([(655,400),(585,220),(522,76)],7,(70,34,18),.7,1.2,a);s.li([(622,404),(545,214),(486,84)],5,(214,146,90),.6,1.4,a)
    m=s.b(band([(760,392),(850,330),(945,262),(985,150),(930,92)],70,54,120,8),(206,98,20),(246,154,52),ink=.55,sh=.4);s.li([(770,380),(862,318),(950,240),(968,152)],6,(255,206,128),.7,1.6,m)
    for j in range(8):
        t=j*np.pi/4+.2;s.b(E(715+44*np.cos(t),372+25*np.sin(t),30,13,np.degrees(np.arctan2(25*np.sin(t),44*np.cos(t)))),(74,38,20),(142,86,46),ink=.4,sh=.4);s.dot(715+46*np.cos(t),372+26*np.sin(t),7,(206,150,84),.9)
    s.X+=[lf[4:58],lf[66:],rt[10:40],rt[52:],bt[4:52],E(715,yt,245,46)[8:128],E(715,yt,245,46)[142:226],E(715,380,227,42)[20:96]]
    sh=(s.n>0).astype('uint8');return s,None,sh
def cookies(H):
    e=(750,620,715,565);s=S(H);r=np.random.default_rng(3)
    P=[(430,420),(720,330),(1010,400),(330,690),(620,620),(910,660),(1190,660),(500,890),(800,930),(1060,890)]
    for i,(x,y) in enumerate(P):
        R=138*r.uniform(.95,1.05);a0=r.uniform(0,360);t=np.linspace(0,2*np.pi,240,endpoint=False);rd=R*(1+.07*np.sin(9*t+a0));m=s.b(np.stack([x+rd*np.cos(t),y+rd*.84*np.sin(t)],1),(176,104,40),(244,200,118),sh=.5,ink=.42 if i%3 else .55,rim=54)
        for j in range(9):
            q=[];b=np.radians(a0)+j*2*np.pi/9
            for k in np.linspace(.98,.16,9):q.append((x+R*k*np.cos(b+(1-k)*1.5),y+R*.84*k*np.sin(b+(1-k)*1.5)))
            s.li(q,15,(190,116,46),.55,3,m);s.li([(u-7,v-8) for u,v in q],9,(255,232,170),.8,2.4,m)
            if i in(1,4,5,8) and j%3==0:s.X.append(path(q)[4:40])
        s.dot(x+3,y+2,15,(150,86,34),.75,4,m)
    return s,e
def oden(H):
    e=(750,620,700,560);s=bowl(H,e,(104,74,54),(206,188,158),.9,((206,166,92),(236,204,136)));r=np.random.default_rng(9)
    for x,y,_ in scatter(r,750,645,560,430,34,.78):s.dot(x,y,r.uniform(6,14),(252,232,178),.65)
    def puck(x,y,a,b,h,side,top,**k):
        p=np.concatenate([E(x,y,a,b)[120:],E(x,y+h,a,b)[:121]]);s.b(p,side[0],side[1],sh=.7,ink=k.get('i',.45),rim=40);return s.b(E(x,y,a,b),top[0],top[1],sh=0,ink=k.get('j',.5),lit=.06)
    m=puck(520,480,172,126,92,((190,160,98),(232,212,160)),((210,190,140),(238,222,178)))
    for k in(.84,.45):s.X.append(E(520,480,172*k,126*k)[150:205])
    for j in range(10):t=j*.63;s.li([(520+50*np.cos(t),480+36*np.sin(t)),(520+140*np.cos(t),480+102*np.sin(t))],5,(216,194,138),.5,2,m)
    for x,y,q in[(835,410,10),(985,500,40)]:
        a=np.radians(q);f=lambda u,v:(x+u*np.cos(a)-v*np.sin(a),y+u*np.sin(a)+v*np.cos(a));m=s.b(closed([f(-130,80),f(0,-98),f(130,80)],4),(152,92,36),(226,164,84),sh=.7,ink=.5,rim=40)
        for u,v,_ in scatter(r,x,y+20,70,50,22):s.dot(u,v,r.uniform(5,13),(176,112,48),.5,2.5,m)
    for x,y,a,b,q in[(640,700,128,82,-14),(790,620,108,76,20),(480,760,104,70,30),(800,800,126,80,8),(930,690,92,66,-30)]:
        m=s.b(E(x,y,a,b,q,3,r),(150,88,42),(222,170,108),sh=.7,ink=.5,rim=34,lit=.24);s.dot(x-a*.3,y-b*.35,a*.3,(255,234,194),.6,7,m,q,.45);s.li([(x-a*.6,y+b*.2),(x,y+b*.35),(x+a*.6,y+b*.1)],8,(244,208,154),.5,3,m)
    for x,y in[(1090,700),(1040,830)]:puck(x,y,82,54,40,((176,112,58),(222,170,104)),((236,220,186),(252,244,222)))
    for x,y,q in[(590,905,-12),(900,930,14),(330,660,70)]:
        a=np.radians(q);f=lambda u,v:(x+u*np.cos(a)-v*np.sin(a),y+u*np.sin(a)+v*np.cos(a));t=np.linspace(np.pi,0,40);arc=[f(112*np.cos(z),58-88*np.sin(z)) for z in t];inn=[f(104*np.cos(z),58-22*np.sin(z)) for z in t[::-1]];s.b(np.array(arc+inn),(222,226,160),(250,248,214),sh=.6,ink=.4,rim=26);s.b(band(arc,17,17,60,1),(96,150,44),(154,196,82),sh=0,ink=.45,rim=8)
    return s,e
def wellington(H):
    e=(750,620,715,565);s=S(H);r=np.random.default_rng(12)
    m=s.b(closed([(210,760),(300,650),(430,640),(520,720),(600,850),(560,950),(420,960),(290,900)],14),(60,22,16),(112,46,28),sh=0,ink=.35,lit=.1);s.li([(300,720),(380,700),(450,730)],16,(190,104,72),.5,6,m)
    def slab(x,y,a,b,h,sc):
        # crust side, then the cut face
        o=E(x,y,a,b,-6,2.7);q=o+np.array([h,-h*.42]);hull=cv2.convexHull(np.float32(np.concatenate([o,q])))[:,0];hull=np.concatenate([path(np.concatenate([hull,hull[:1]]),240,2)]);m=s.b(hull,(146,78,26),(232,162,72),sh=.5,ink=.5,rim=60,lit=.25)
        for k in range(-5,7):
            s.li([(x+k*78-60,y-b*1.3),(x+k*78+h+10,y+10)],13,(104,48,14),.7,2,m);s.li([(x+k*78+h+40,y-b*1.45),(x+k*78-30,y)],13,(104,48,14),.65,2,m)
        s.b(o,(120,62,24),(214,142,64),sh=0,ink=.6,rim=18,lit=.1);z=lambda k:E(x,y,a*k,b*k,-6,2.5,r)
        s.b(z(.90),(206,158,92),(238,204,146),sh=0,ink=0,rim=8,lit=0);s.b(z(.855),(46,30,22),(84,54,38),sh=0,ink=.3,rim=40,lit=.05);d=s.P[-1][1].astype('uint8')
        for u,v,_ in scatter(r,x,y,a*.85,b*.85,120,.72):s.dot(u,v,r.uniform(5,11),(132,92,64),.6,1.4,d)
        s.b(z(.70),(190,98,92),(200,106,100),sh=0,ink=0,rim=8,lit=0);m=s.b(z(.665),(176,70,74),(224,98,108),sh=.25,ink=.4,rim=70,lit=.1)
        for _ in range(16):
            u,v=x+r.uniform(-.5,.5)*a,y+r.uniform(-.45,.45)*b;s.li([(u-26,v-8),(u,v+3),(u+28,v-4)],5,(242,160,160),.5,1.8,m)
    slab(870,455,268,206,104,1);slab(735,705,300,232,74,1)
    for k in range(5):s.li([(1120+20*k,800+10*k),(1150+24*k,760+4*k)],5,(64,110,44),.9);s.b(E(1146+24*k,770+5*k,20,9,-40+20*k),(52,98,40),(112,152,78),ink=.3)
    return s,e
def banana(H):
    e=(750,620,715,565);s=S(H);r=np.random.default_rng(14)
    def sl(x,y,w,h,q,i):
        a=np.radians(q);M=lambda P:np.array([(x+u*np.cos(a)-v*np.sin(a),y+u*np.sin(a)+v*np.cos(a)) for u,v in P]);o=[(-w*.84,h),(-w*.92,0),(-w,-h*.42),(-w*.86,-h*.72),(-w*.45,-h*.98),(-w*.05,-h*1.06),(w*.42,-h*.96),(w*.86,-h*.7),(w,-h*.40),(w*.92,0),(w*.84,h),(0,h*1.02)]
        s.b(closed(M([(u+34,v-16) for u,v in o]),17),(74,38,18),(130,74,36),sh=.5,ink=.45,rim=30);m=s.b(closed(M(o),17),(104,54,24),(214,158,92),sh=0,ink=i,rim=44,pw=.62)
        for u,v,z in scatter(r,0,0,w*.84,h*.88,90):
            p=M([(u,v)])[0];s.dot(p[0],p[1],r.uniform(4,10),[(176,116,58),(240,198,134),(120,68,34)][r.integers(3)],.6,1.6,m,z,.6)
        for u,v in[(-.5,-.3),(.25,-.5),(.55,.1),(-.15,.1),(-.55,.5),(.2,.6),(-.05,-.72)]:
            p=M([(u*w,v*h)])[0];walnut(s,p[0],p[1],r.uniform(34,46),r.uniform(0,180),r)
        for u in np.linspace(-.88,.88,46):
            v=-h*(1.0-.36*abs(u)**2.2)+r.uniform(-4,18);p=M([(u*w,v)])[0];s.dot(p[0],p[1],r.uniform(6,13),[(92,46,20),(236,206,160),(140,78,36)][r.integers(3)],.85,1.2,None,r.uniform(0,90),.7)
    sl(930,520,300,262,12,.45);sl(590,690,318,276,-8,.55)
    for x,y,q in[(1120,905,20),(1010,960,-30)]:walnut(s,x,y,48,q,r)
    for x,y,_ in scatter(r,1060,920,150,60,26):s.b(E(x,y,r.uniform(4,10),6,r.uniform(0,90)),(130,76,36),(214,160,96),ink=0,sh=.3)
    return s,e
def oatmeal(H):
    e=(750,620,715,565);s=S(H);r=np.random.default_rng(15)
    def ck(x,y,R,i,half=0):
        t=np.linspace(0,2*np.pi,240,endpoint=False);j=nd.gaussian_filter1d(r.normal(0,1,240),6,mode='wrap')*.10;p=np.stack([x+R*(1+j)*np.cos(t),y+R*.84*(1+j)*np.sin(t)],1)
        if half:
            a=np.radians(half);d=(p-[x,y])@np.array([np.cos(a),np.sin(a)]);k=d<14;q=p[k];k0=np.flatnonzero(~k);p=np.concatenate([np.roll(p,-k0[-1]-1 if k0[-1]<239 else 0,0)[:k.sum()]]);u=p[-1]+(p[0]-p[-1])*np.linspace(0,1,16)[:,None]+r.normal(0,9,(16,2));p=np.concatenate([p,u[1:-1]])
        m=s.b(p,(122,66,26),(208,140,68),sh=.55,ink=i,rim=70,lit=.2)
        for u,v,q in scatter(r,x,y,R*.9,R*.74,70):s.dot(u+3,v+4,r.uniform(13,21),(134,76,32),.5,2,m,q,.62);s.dot(u,v,r.uniform(12,20),(240,204,140),.8,1.3,m,q,.58)
        inside=lambda u,v:m[int(np.clip(v,0,H-1)),int(np.clip(u,0,W-1))]>0
        for u,v,q in scatter(r,x,y,R*.7,R*.55,5):
            if inside(u,v):walnut(s,u,v,r.uniform(30,42),q,r)
        for u,v,q in scatter(r,x,y,R*.72,R*.58,5):
            if inside(u,v):s.b(E(u,v,r.uniform(20,30),15,q,3.4,r),(206,142,56),(252,214,128),sh=.5,ink=.4)
        for u,v,q in scatter(r,x,y,R*.8,R*.64,16):
            if inside(u,v):s.b(E(u,v,r.uniform(5,9),6,q,4),(226,222,214),(255,255,252),sh=.35,ink=0)
    ck(500,380,214,.5);ck(960,360,212,.45);ck(330,740,200,.45);ck(1180,690,204,.5);ck(760,800,232,.55,262)
    for x,y,_ in scatter(r,760,620,150,60,30):s.b(E(x,y,r.uniform(6,15),9,r.uniform(0,90),2.4,r),(138,80,34),(226,170,96),ink=0,sh=.35)
    return s,e
def wagyu(H):
    e=(750,620,715,565);s=S(H);r=np.random.default_rng(16)
    def cut(x,y,i,tone=1.):
        w,h,d=178,150,64;f=closed([(x-w,y-h*.8),(x-w*.4,y-h),(x+w*.5,y-h*.96),(x+w,y-h*.7),(x+w*.96,y+h*.5),(x+w*.7,y+h*.9),(x-w*.2,y+h),(x-w*.9,y+h*.84),(x-w*1.02,y)],11)
        hull=cv2.convexHull(np.float32(np.concatenate([f,f+[d,-d*.5]])))[:,0];s.b(path(np.concatenate([hull,hull[:1]]),240,2),(66,32,20),(128,74,46),sh=.5,ink=.5,rim=40);m=s.b(f,(104,48,32),(206,84,92),sh=0,ink=i,rim=30,pw=.5)
        for _ in range(46):
            u,v=x+r.uniform(-.84,.84)*w,y+r.uniform(-.78,.78)*h;a=r.uniform(-.7,.5);L=r.uniform(14,44);s.li([(u-L*np.cos(a),v-L*np.sin(a)),(u+r.uniform(-8,8),v+r.uniform(-8,8)),(u+L*np.cos(a),v+L*np.sin(a))],int(r.integers(4,9)),(250,206,196),.75,1.5,cv2.erode(m,np.ones((31,31),'uint8')))
        return m
    cut(330,640,.5)
    for x,y,q in scatter(r,330,620,130,90,70):s.dot(x,y,r.uniform(4,8),(30,20,18),.9,.8,None,q,.8)
    s.li([(250,700),(320,620),(410,540)],7,(84,70,40),.95)
    for k in np.linspace(0,1,9):
        x,y=250+160*k,700-160*k
        for g in(-1,1):s.b(E(x+g*13,y+g*13,15,7,45 if g>0 else 45),(60,96,48),(122,156,92),ink=.3,sh=.4)
    m=cut(750,580,.45);g=s.b(closed([(592,500),(660,452),(760,462),(850,448),(908,500),(890,560),(910,640),(830,700),(760,680),(690,712),(600,660),(612,580)],10),(112,56,22),(178,104,42),sh=.18,ink=.3,rim=26,lit=.12)
    for x,y,q in scatter(r,752,575,140,110,40):s.dot(x,y,r.uniform(12,34),(64,28,14),.6,6,g,q,.5)
    s.li([(650,500),(720,478),(800,486)],12,(255,220,150),.65,5,g)
    cut(1170,640,.5)
    for x,y,q in scatter(r,1170,600,100,66,60):s.b(E(x,y,r.uniform(13,22),r.uniform(9,14),q,4,r),(208,84,104),(252,206,206),sh=.4,ink=0)
    return s,e
# ---------------------------------------------------------------- redrawn so their lines match the rest
def danbing(H):
    e=(750,640,700,560);s=S(H);r=np.random.default_rng(17)
    for i,(x,y) in enumerate([(1152,394),(949,460),(740,532),(552,605),(363,670)]):
        R=102;o=E(x,y,R*.78,R*1.02,-14,2.3,r);h=cv2.convexHull(np.float32(np.concatenate([o,o+[62,-22]])))[:,0];m=s.b(path(np.concatenate([h,h[:1]]),240,2),(168,98,30),(236,176,84),sh=.55,ink=.5,rim=46,lit=.24)
        for u,v,q in scatter(r,x+62,y-20,70,84,11):s.dot(u,v,r.uniform(9,20),(140,72,24),.5,3.5,m,q,.55)
        s.b(o,(196,126,44),(246,202,98),sh=0,ink=.45 if i%2 else .3,rim=16,lit=.08);k=.76;s.b(E(x,y,R*.78*k,R*1.02*k,-14,2.3,r),(232,214,176),(254,250,238),sh=.2,ink=.3,rim=30,lit=.04)
        for dx,dy,q in[(-10,-34,20),(12,6,-30),(-8,40,10)]:s.b(E(x+dx,y+dy,31,24,q,2.3,r),(176,26,22),(232,76,54),sh=.45,ink=.45);s.dot(x+dx-7,y+dy-7,7,(255,190,160),.7,2)
        for dx,dy,q in[(16,-26,-60),(-22,4,50),(18,34,-40),(-4,-58,10)]:
            a=np.radians(q);s.strip([(x+dx-26*np.cos(a),y+dy-26*np.sin(a)),(x+dx+5,y+dy+5),(x+dx+28*np.cos(a),y+dy+28*np.sin(a))],15,(38,92,34),(98,152,62),w1=8,ink=.3,sh=.4)
    c=(1007,907);s.b(E(*c,152,120),(196,190,178),(244,240,230),sh=0,ink=.55,rim=24);s.b(E(c[0],c[1]+3,116,88),(140,12,12),(208,34,24),sh=0,ink=.4,lit=.14);s.li([(950,885),(985,866),(1030,870)],12,(246,128,104),.7,5)
    return s,e
def glass(H,body,ice,top=None):
    s=S(H,(205,187,161));r=np.random.default_rng(18);L=lambda y:500+45*(y-150)/940;Rr=lambda y:1000-45*(y-150)/940
    g=np.concatenate([path([(L(150),150),(L(1090),1090)],60),np.stack([np.linspace(545,955,50),1090+26*np.sin(np.linspace(0,np.pi,50))],1),path([(Rr(1090),1090),(Rr(150),150)],60)]);s.b(np.concatenate([E(750,150,252,36)[120:],g[:0],path([(1000,150),(Rr(1090),1090)],60),np.stack([np.linspace(955,545,50),1090+28*np.sin(np.linspace(0,np.pi,50))],1),path([(545,1090),(500,150)],60)]),(206,200,188),(238,232,220),sh=0,ink=0,rim=30,lit=.05)
    m=body(s,L,Rr,r)
    for x,y,q in ice:
        a=np.radians(q);f=lambda u,v:(x+u*np.cos(a)-v*np.sin(a),y+u*np.sin(a)+v*np.cos(a));z=58;T=[f(-z,-z*.5),f(0,-z*.95),f(z,-z*.5),f(0,-z*.02)];A=[f(-z,-z*.5),f(0,-z*.02),f(0,z*.95),f(-z,z*.45)];B=[f(0,-z*.02),f(z,-z*.5),f(z,z*.45),f(0,z*.95)]
        base=s.o[int(y),int(x)][::-1]*255;mix=lambda k:tuple(int(v) for v in base*(1-k)+np.array([250,248,240])*k)
        for P,k in((T,.78),(A,.56),(B,.42)):s.b(path(np.array(P+P[:1]),60,1),mix(k-.08),mix(k),sh=.25 if P is A else 0,ink=0,rim=14,lit=.08)
        s.X+=[path([f(0,-z*.02),f(z,-z*.5),f(z,z*.45),f(0,z*.95)],50,1),path([f(-z,z*.45),f(0,z*.95)],24,1),path([f(0,-z*.02),f(0,z*.9)],20,1)]
    if top:top(s,r)
    s.li([(540,230),(556,560),(574,900)],16,(255,254,246),.4,5)
    l=path([(500,150),(545,1090)],90);R=path([(1000,150),(955,1090)],90);bt=np.stack([np.linspace(545,955,60),1090+28*np.sin(np.linspace(0,np.pi,60))],1);s.X+=[l[:34],l[46:86],R[6:52],R[60:],bt[5:50],E(750,150,252,36)[6:130],E(750,150,252,36)[146:228]]
    return s,None,(s.n>0).astype('uint8')
def matcha(H):
    def body(s,L,R,r):
        y0,y1=265,1040;t=np.linspace(0,1,80);i=20;p=np.concatenate([np.stack([L(y0+(y1-y0)*t)+i,y0+(y1-y0)*t],1),np.stack([np.linspace(L(y1)+i,R(y1)-i,40),np.full(40,y1)+18*np.sin(np.linspace(0,np.pi,40))],1),np.stack([R(y1+(y0-y1)*t)-i,y1+(y0-y1)*t],1)])
        m=s.b(p,(222,212,190),(250,244,228),sh=0,ink=0,rim=60,lit=.04);yy=s.yy;k=1/(1+np.exp((yy-(650+26*np.sin(s.xx/46)+18*np.sin(s.xx/21+1)))/34))*m;k=cv2.GaussianBlur(k.astype('f4'),(0,0),2)[...,None];d=np.clip((yy-265)/380,0,1)[...,None];c=rgb((70,118,40))*(1-d)+rgb((138,176,84))*d;s.o=s.o*(1-k)+c*k
        for x,y,q in scatter(r,750,690,190,70,26):s.dot(x,y,r.uniform(14,44),(176,200,130),.35,12,m,q,.5)
        s.b(E(750,268,231,31),(92,142,54),(150,190,92),sh=0,ink=0,lit=.1);return m
    return glass(H,body,[(640,360,-8),(850,420,10),(700,560,6),(872,640,-10)])
def coffee(H):
    def body(s,L,R,r):
        y0,y1=265,1050;t=np.linspace(0,1,80);i=20;p=np.concatenate([np.stack([L(y0+(y1-y0)*t)+i,y0+(y1-y0)*t],1),np.stack([np.linspace(L(y1)+i,R(y1)-i,40),np.full(40,y1)+18*np.sin(np.linspace(0,np.pi,40))],1),np.stack([R(y1+(y0-y1)*t)-i,y1+(y0-y1)*t],1)])
        m=s.b(p,(74,32,12),(136,66,26),sh=0,ink=0,rim=90,lit=.0);k=np.clip((s.yy-760)/280,0,1)[...,None]*m[...,None]*.5;s.o=s.o*(1-k)+rgb((196,112,36))*k;s.b(E(750,268,231,31),(110,54,22),(172,96,44),sh=0,ink=0,lit=.1);return m
    def top(s,r):
        for x,y,q in scatter(r,760,276,180,20,15):s.b(E(x,y,r.uniform(13,24),8,q*.25-20,2.3),(222,170,44),(254,226,116),sh=.4,ink=.35)
        for x,y in[(660,520),(830,590),(720,720),(880,760),(640,840)]:s.b(E(x,y,17,8,r.uniform(-40,40)),(222,170,44),(254,226,116),sh=.3,ink=.3)
    return glass(H,body,[(640,375,-6),(862,430,9),(690,600,8),(860,690,-10),(655,800,5)],top)
def applepie(H):
    e=(750,600,506,406);s=bowl(H,e,(238,232,222),(246,242,232),.9,((232,206,152),(250,232,190)));r=np.random.default_rng(19);m=s.P[-1][1]
    for x,y,q in scatter(r,750,618,410,310,300):s.dot(x+3,y+4,15,(216,184,126),.42,1.8,m,q,.5);s.dot(x,y,14,(255,244,212),.7,1.4,m,q,.5)
    s.b(E(750,600,262,196,-4,2.3,r),(158,84,24),(214,136,50),sh=.35,ink=.25,lit=.1)
    for x,y,q in scatter(r,750,590,205,148,34):s.b(E(x,y,r.uniform(24,36),r.uniform(20,28),q,4.2,r),(206,132,44),(250,208,118),sh=.5,ink=.4 if r.uniform()<.55 else 0,lit=.24)
    for x,y,q in scatter(r,780,540,190,120,46):R=r.uniform(7,20);s.b(E(x,y,R,R*.75,q,3,r),(136,78,32),(222,166,92),sh=.45,ink=0)
    return s,e
def soup(H):
    """the whole bird in gold broth; the drawing underneath is unchanged, only the line is opened up"""
    s=S(H);s.o=p2.soup_img(H,W).astype('f4');s.n[:]=1;P=p2.soup_parts();parts=P['wings']+[P['body']]+P['knob']+P['legs']
    for q,k in zip(parts,[.45,.4,.42,.5,.4,.5,.55]):s.add(q,cv2.fillPoly(np.zeros((H,W),'uint8'),[np.int32(q)],1),k)
    s.X+=[p2.lc(p2.spl([(0,-250),(6,-90),(0,60)])),p2.ell_(744,782,742*.916,778*.916,0,20,110),p2.ell_(744,782,742*.897,778*.897,0,170,300)]
    return s,(744,786,724,760)
SC={'salmon-ochazuke':(ochazuke,1240),'koji-calamari':(calamari,1240),'akadashi-bordelaise':(akadashi,1240),'vanilla-rice-pudding':(vanilla,1240),'mulled-zinfandel':(mug,1180),'piped-butter-cookies':(cookies,1240),'beef-tendon-oden':(oden,1240),'beef-wellington':(wellington,1240),'brown-butter-banana-bread':(banana,1240),'apple-oatmeal-cookies':(oatmeal,1240),'wagyu-three-ways':(wagyu,1240),'goat-cheese-danbing':(danbing,1240),'matcha-latte':(matcha,1240),'sicilian-coffee':(coffee,1240),'rice-pudding':(applepie,1240),'golden-soup':(soup,1577)}
def go(k,raw=0):
    fn,H=SC[k];z=fn(H);s,e=z[:2];o=np.clip(s.o,0,1).astype('f4');L=s.ink()
    if raw:
        b=(o*255).astype('uint8').copy();cv2.polylines(b,[np.int32(q) for q in L],False,(20,30,50),4,cv2.LINE_AA);cv2.imwrite(f'out/raw_{k}.png',b);return
    nm='x-'+k;p2.OV[nm]=dict(k=30,sm=1.3,med=9,up=60,dn=70,ms=(5,9),keep=.35,fine=1,ln=0,sat=1.06,br=5,pc=99.5);scenes2.SC2[nm]=lambda f,n:(o,s.n,L)
    kw={}
    if e is None:m=z[2];kw['shape']=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),'uint8')).astype('f4'),(0,0),1.2)
    p2.draw(o,e or (750,600,600,500),s.n,nm,**kw)
if __name__=='__main__':
    raw='raw' in sys.argv
    for k in [a for a in sys.argv[1:] if a!='raw'] or SC:go(k,raw)
