# Texture test: steak tartare and gold bar squash salad, drawn so you can see the cut meat, the skin and the seeds.  python3 scenes11.py [name ...] [raw]
import sys,numpy as np,cv2
import scenes4 as s4
from scenes4 import S,bowl,P2,rock
from scenes3 import E,path,band,scatter
from scenes5 import closed
def quad(f,z,r,k=.22):
    j=lambda:r.uniform(-k,k)*z
    q=[f(-z+j(),-z*.8+j()),f(z+j(),-z*.8+j()),f(z+j(),z*.8+j()),f(-z+j(),z*.8+j())];return q
def dice(s,r,x,y,z,q,c,clip=None,ink=0):
    """one 3 mm cube of raw beef: a lit top, a darker side, grain running one way, a fleck of fat now and then"""
    f=P2(x,y,q);Q=np.array(quad(f,z,r));h=np.array([z*.18,z*.62]);side=cv2.convexHull(np.float32(np.concatenate([Q,Q+h])))[:,0]
    k=lambda v,m:tuple(int(np.clip(a*m,0,255)) for a in v)
    s.b(path(np.concatenate([side,side[:1]]),40,.7),k(c,.42),k(c,.56),sh=.62,ink=ink,rim=8,lit=.05,d=(3,6),bl=4,wob=0,bump=0,clip=clip)
    m=s.b(path(np.concatenate([Q,Q[:1]]),36,.7),k(c,.84),k(c,1.1),sh=0,ink=0,rim=6,lit=.24,wob=0,bump=0,clip=clip)
    for v in(-.42,-.05,.35):   # muscle fibre
        a,b=f(-z*.8,z*v+r.uniform(-2,2)),f(z*.8,z*v+r.uniform(-2,2));s.li([a,((a[0]+b[0])/2+r.uniform(-2,2),(a[1]+b[1])/2+r.uniform(-2,2)),b],2,k(c,.66) if r.random()<.6 else (236,160,150),.62,.6,m)
    if r.random()<.22:a,b=f(-z*.7,r.uniform(-.5,.5)*z),f(z*.7,r.uniform(-.5,.5)*z);s.li([a,b],int(r.integers(3,5)),(250,222,208),.85,.7,m)
    if r.random()<.5:a=f(-z*.45,-z*.5);s.li([(a[0]-z*.2,a[1]),(a[0]+z*.35,a[1]-1)],3,(255,214,204),.8,.7,m)
RED=[(184,70,72),(196,82,82),(170,58,64),(208,100,96),(156,50,56),(216,118,110),(178,64,62),(146,46,54)]
def tartare(H):
    e=(750,620,715,565);s=S(H,seed=111);r=np.random.default_rng(111);cx,cy,a,b=750,596,452,352
    s.b(E(cx,cy+34,a*1.0,b*1.0,0,2.2,r),(70,18,24),(116,30,36),sh=.9,ink=.4,rim=60,lit=.1,d=(14,22),bl=16)
    P=[]   # rows from back to front, so each cube sits on the one behind it
    for y in np.arange(cy-b*.97,cy+b*1.2,27):
        for x in np.arange(cx-a,cx+a,34):
            X,Y=x+r.uniform(-9,9)+(17 if int(y/27)%2 else 0),y+r.uniform(-7,7);d=((X-cx)/a)**2+((Y-cy-(34 if Y>cy else 0))/(b*(1.02 if Y>cy else 1)))**2
            if d<1.0+r.uniform(-.05,.07):P.append((Y,X))
    yk=(768,500,186,142)
    for Y,X in sorted(P):
        if ((X-yk[0])/(yk[2]*.86))**2+((Y-yk[1])/(yk[3]*.82))**2<1:continue
        u=r.random();z=r.uniform(15,20);q=r.uniform(-38,38)
        if u<.80:dice(s,r,X,Y,z,q,RED[r.integers(8)])
        elif u<.91:   # cornichon: pale flesh with a green skin
            g=P2(X,Y,q);m=s.b(path(quad(g,z*.8,r)+[g(-z*.8,-z*.64)],32,1),(84,112,36),(176,190,92),sh=.6,ink=0,rim=8,d=(3,5),bl=3,wob=0,bump=0);s.li([g(-z*.7,-z*.5),g(z*.7,-z*.5)],5,(58,88,26),.9,.7,m);s.dot(*g(0,z*.15),3,(226,226,160),.9,.6,m)
        else:         # caper, chopped
            m=s.b(rock(r,X,Y,z*.72,6),(58,70,24),(122,132,58),sh=.6,ink=0,rim=8,d=(3,5),bl=3,wob=0,bump=0);s.li([(X-6,Y-4),(X+1,Y+1),(X+7,Y-3)],2,(44,52,18),.8,.6,m);s.dot(X-4,Y-5,3,(200,206,130),.9,.6,m)
    x,y,A,B=yk;s.b(E(x+2,y+8,A+6,B+8,4),(96,26,24),(120,40,30),sh=.6,ink=0,rim=20,lit=0,d=(6,12),bl=12)
    m=s.b(E(x,y,A,B,4,2.05),(214,98,8),(255,172,30),sh=0,ink=.95,rim=78,lit=.26);s.li([(x-118,y-34),(x-84,y-82),(x-14,y-108)],15,(255,240,190),.92,1.6,m);s.dot(x-122,y+2,8,(255,236,180),.9,1.2,m);s.li([(x+60,y+112),(x+118,y+76),(x+150,y+26)],9,(255,204,90),.55,3,m)
    for x0,y0,q in scatter(r,cx,cy+20,390,300,46):   # lemon zest
        if ((x0-x)/A)**2+((y0-y)/B)**2<1.1:continue
        f=P2(x0,y0,q);L=r.uniform(9,17);s.li([f(-L,0),f(0,r.uniform(-7,7)),f(L,0)],4,(250,214,66),.96,.6);s.li([f(-L*.7,-1),f(0,-2)],2,(255,246,170),.8,.5)
    for x0,y0,q in scatter(r,cx,cy,410,320,70):
        if ((x0-x)/A)**2+((y0-y)/B)**2>1.05:s.dot(x0,y0,r.uniform(2.5,4.5),(30,20,18),.92,.6,None,q,.8)
    return s,e
GOLD=((206,128,12),(250,200,48));FL=((240,214,112),(255,246,192));GRN=((24,62,26),(58,112,44));FG=((196,212,124),(242,248,206))
def moon(s,r,x,y,R,q,g=0):
    """a half round, cut face up: skin, a pale ring under it, wet flesh with fibres, and the seeds"""
    f=P2(x,y,q);t=np.linspace(np.pi,2*np.pi,40);arc=[f(R*np.cos(a),R*.98*np.sin(a)+R*.36) for a in t];sk,fl=(GRN,FG) if g else (GOLD,FL);dn=np.array([5,R*.34])
    o=np.array(arc+[arc[0]]);hull=cv2.convexHull(np.float32(np.concatenate([o,o+dn])))[:,0]
    w=s.b(path(np.concatenate([hull,hull[:1]]),150,1.6),sk[0],sk[1],sh=.85,ink=.55,rim=22,lit=.2,d=(8,14),bl=9)
    for _ in range(9):   # fine lines and pale freckles on the skin
        v=r.uniform(-.9,.9);p=f(R*v,R*.36);s.li([(p[0],p[1]+2),(p[0]+3,p[1]+R*.34)],2,(120,160,86) if g else (176,102,8),.6,.7,w)
    m=s.b(path(o,120,1.2),fl[0],fl[1],sh=0,ink=.35,rim=26,lit=.10)
    s.li(arc[1:-1],9,sk[1] if not g else (44,98,36),.95,.9,m);s.li([f(R*.86*np.cos(a),R*.84*np.sin(a)+R*.36) for a in t[2:-2]],3,(214,228,146) if g else (255,226,120),.8,.8,m)
    for _ in range(46):   # the grain of the flesh: short dabs, not lines
        a=r.uniform(np.pi*1.03,np.pi*1.97);k=r.uniform(.62,.88);p0=f(R*k*np.cos(a),R*k*np.sin(a)+R*.36);s.dot(p0[0],p0[1],r.uniform(2,4.5),((206,216,140),(252,255,232))[r.integers(2)] if g else ((234,204,104),(255,252,218))[r.integers(2)],.7,.8,m,q+np.degrees(a),.45)
    for a in(np.pi*1.2,np.pi*1.5,np.pi*1.8):   # three soft chambers, seeds lying in each
        c0=f(R*.36*np.cos(a),R*.34*np.sin(a)+R*.32);h=s.b(E(c0[0],c0[1],R*.235,R*.15,q+np.degrees(a)),(206,210,122) if g else (232,188,82),(232,234,168) if g else (250,222,132),sh=0,ink=0,rim=10,lit=-.1,clip=m)
        for d in(-.5,0,.5):
            p0=f(R*.40*np.cos(a+d*.42),R*.38*np.sin(a+d*.42)+R*.32);s.b(E(p0[0],p0[1],R*.085,R*.042,q+np.degrees(a)+d*18),(196,158,92),(255,250,224),sh=.55,ink=0,rim=5,d=(2,3),bl=2,wob=0,bump=0,clip=m)
    for _ in range(4 if r.random()<.75 else 1):   # char from the torch, on the edges
        a=r.uniform(np.pi*1.05,np.pi*1.95);p=f(R*.9*np.cos(a),R*.9*np.sin(a)+R*.36);s.dot(p[0],p[1],r.uniform(8,17),(70,36,14),.78,2.4,m,q+np.degrees(a)+90,.5)
def barrel(s,r,x,y,L,B,q,g=0):
    """a chunk lying on its side, skin up: long creases, freckles, a cut end and blisters"""
    f=P2(x,y,q);sk,fl=(GRN,FG) if g else (GOLD,FL);body=closed([f(-L,-B*.9),f(0,-B),f(L*.9,-B*.9),f(L*1.02,0),f(L*.9,B*.9),f(0,B),f(-L,B*.9),f(-L*1.05,0)],7);m=s.b(body,sk[0],sk[1],sh=.95,ink=.6,rim=B*.9,lit=.34,d=(9,15),bl=10)
    for v in np.linspace(-.78,.78,8):   # the ridges and wrinkles run the long way
        s.li([f(-L*.95,B*v),f(-L*.3,B*(v+r.uniform(-.06,.06))),f(L*.3,B*(v+r.uniform(-.06,.06))),f(L*.88,B*v)],int(r.integers(2,5)),[(104,156,76),(20,48,22)][r.integers(2)] if g else [(255,226,110),(184,108,10)][r.integers(2)],.72,.8,m)
    for _ in range(34):
        p=f(r.uniform(-.9,.8)*L,r.uniform(-.85,.85)*B);s.dot(p[0],p[1],r.uniform(1.6,3.4),(170,206,120) if g else (255,240,170),.85,.6,m)
    for _ in range(5):   # puckered skin: short cross wrinkles near the char
        u=r.uniform(-.7,.5)*L;v=r.uniform(-.6,.4)*B;s.li([f(u,v-B*.2),f(u+4,v),f(u-2,v+B*.2)],2,(18,42,18) if g else (168,92,8),.7,.7,m)
    for _ in range(3):p=f(r.uniform(-.7,.6)*L,r.uniform(-.7,.1)*B);s.dot(p[0],p[1],r.uniform(13,25),(54,28,12),.74,3,m,q,.55);s.dot(p[0]-4,p[1]-4,r.uniform(3,5),(232,190,120),.6,1,m,q,.5)
    s.li([f(-L*.6,-B*.56),f(L*.3,-B*.60)],6,(226,244,196) if g else (255,250,206),.8,1.3,m)
    c=s.b(E(*f(L*.93,0),B*.36,B*.9,q),fl[0],fl[1],sh=0,ink=.45,rim=16,lit=.05)
    for a in np.linspace(0,6.28,11)[:-1]:p=f(L*.93,0);s.li([P2(*p,q)(B*.12*np.cos(a),B*.32*np.sin(a)),P2(*p,q)(B*.29*np.cos(a),B*.74*np.sin(a))],2,(190,200,120) if g else (222,180,80),.75,.6,c)
    for a in (0.6,2.2,3.9,5.3):p=P2(*f(L*.93,0),q)(B*.10*np.cos(a),B*.26*np.sin(a));s.dot(p[0],p[1],4.5,(255,252,228),1,.5,c,q+90,.5);s.dot(p[0]+1,p[1]+3,3,(196,150,70),.5,.8,c)
def leaf(s,r,x,y,R,q):
    f=P2(x,y,q);t=np.linspace(0,2*np.pi,160,endpoint=False);z=1+.05*np.sign(np.sin(t*13));p=np.array([f(R*np.cos(a)*k,R*.52*np.sin(a)*k*(1-.25*np.cos(a))) for a,k in zip(t,z)]);m=s.b(p,(28,84,38),(92,158,74),sh=.7,ink=.55,rim=R*.5,lit=.3,d=(5,9),bl=5)
    s.li([f(-R,0),f(0,2),f(R*.95,0)],4,(186,220,142),.9,.8,m)
    for k in(-.62,-.3,.02,.34,.62):
        for g in(-1,1):s.li([f(R*k,0),f(R*(k+.2),g*R*.22),f(R*(k+.3),g*R*.44)],2,(170,210,126),.8,.7,m);s.li([f(R*k+5,g*4),f(R*(k+.2)+6,g*R*.24)],4,(30,82,34),.45,1.6,m)
def pine(s,r,x,y,R,q):m=s.b(E(x,y,R,R*.50,q,2),(206,156,88),(248,218,160),sh=.6,ink=0,rim=11,lit=.3,d=(3,5),bl=3);f=P2(x,y,q);s.li([f(-R*.6,-2),f(R*.5,-3)],2,(255,254,238),.9,.6,m);s.li([f(-R*.7,R*.2),f(R*.6,R*.22)],2,(186,138,80),.6,.7,m)
def squash(H):
    e=(750,620,715,565);s=S(H,seed=112);r=np.random.default_rng(112)
    s.b(E(750,640,400,318,0,2.2,r),(150,120,30),(196,164,58),sh=.5,ink=0,rim=60,lit=.05)
    P=[('b',560,378,112,72,-22,0),('m',776,334,112,6,0),('b',965,392,108,70,24,1),('m',1112,560,104,58,0),('m',372,566,108,-44,1),('b',430,742,110,70,32,0),('m',608,520,116,-14,0),('b',800,500,114,74,12,0),('b',1050,742,112,72,-34,0),('m',946,606,110,16,1),('b',640,690,114,72,-14,1),('m',820,742,116,-8,0),('m',560,880,108,14,0),('b',904,900,110,70,8,1),('b',730,880,104,66,-26,0)]
    for p in P:
        if p[0]=='b':barrel(s,r,*p[1:])
        else:moon(s,r,*p[1:])
    for x,y,R,q in((662,404,58,-34),(1010,500,62,38),(478,470,54,72),(716,606,60,-10),(512,646,56,28),(946,724,60,-30),(812,838,54,14),(470,860,50,-42),(880,336,48,20)):leaf(s,r,x,y,R,q)
    for x,y,q in scatter(r,745,630,360,290,17):pine(s,r,x,y,r.uniform(25,31),q)
    for x,y,q in scatter(r,745,620,340,270,6):   # shaved Parmigiano
        f=P2(x,y,q);m=s.b(path([f(-46,-14),f(-8,-24),f(42,-13),f(50,8),f(8,18),f(-42,14),f(-46,-14)],40,1.5),(236,214,150),(255,246,206),sh=.55,ink=0,rim=8,d=(3,5),bl=3,wob=0,bump=0);s.li([f(-34,-4),f(0,-9),f(36,-2)],3,(214,184,112),.6,.6,m)
    for x,y,q in scatter(r,745,620,350,270,44):f=P2(x,y,q);L=r.uniform(8,15);s.li([f(-L,0),f(0,r.uniform(-6,6)),f(L,0)],4,(255,206,30),.96,.6)
    for x,y,q in scatter(r,745,620,370,290,80):s.dot(x,y,r.uniform(2.5,5),(34,26,20),.9,.6,None,q,.8)
    return s,e
SC={'tartare':(tartare,1240),'squash-salad':(squash,1240)}
def detail(name,fn,H,k=None):
    """the painter softens small marks, so lay the sharp drawing back over the food only, and keep the pastel plate"""
    from PIL import Image
    k=k or {'squash-salad':1.}.get(name,.62);s,e=fn(H)[:2];g=(np.clip(s.o,0,1)[...,::-1]*255).astype('uint8');n=cv2.GaussianBlur((s.n>.5).astype('f4'),(0,0),1.6);p='out/y-%s.webp'%name;i=Image.open(p).convert('RGBA');W,h=i.size
    a=np.asarray(i).astype('f4');o=cv2.resize(g,(W,h),interpolation=cv2.INTER_AREA).astype('f4');m=cv2.resize(n,(W,h),interpolation=cv2.INTER_AREA)[...,None]
    hi=o-cv2.GaussianBlur(o,(0,0),9);a[...,:3]=np.clip(a[...,:3]*(1-m*k*.55)+o*m*k*.55+hi*m*k*.75,0,255);Image.fromarray(a.astype('uint8'),'RGBA').save('out/%s.webp'%name,quality=84,method=6)
if __name__=='__main__':
    s4.SC.update(SC);raw='raw' in sys.argv
    for k in [a for a in sys.argv[1:] if a!='raw'] or SC:
        s4.go(k,raw)
        if not raw:detail(k,*SC[k])
