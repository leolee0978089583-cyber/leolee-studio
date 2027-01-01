# The rice pudding drawn after Leo's photo, the wagyu with two cuts, and the six garnishes.  python3 scenes5.py [name ...] [raw]
import sys,numpy as np,cv2
import scenes4 as s4
from scenes4 import S,bowl,P2,rock,grains
from scenes3 import E,path,band,scatter
from scenes import petal,rgb
from scipy import ndimage as nd
def closed(pts,k=10):
    '''a smooth closed shape through a few points, with no corners'''
    g=np.array(pts,float);g=np.concatenate([g,g[:1]]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(g,axis=0).T))];z=np.linspace(0,d[-1],240,endpoint=False);q=np.stack([np.interp(z,d,g[:,i]) for i in(0,1)],1);return nd.gaussian_filter1d(q,k,axis=0,mode='wrap')
H0=1240
def chip(s,r,x,y,L,B,q,sd,dk=0):
    """a dried apple slice: thin, leathery, curled at the edges"""
    f=P2(x,y,q);g=np.random.default_rng(sd);j=lambda k:g.uniform(-k,k)
    o=closed([f(-L+j(8),-B*.30+j(10)),f(-L*.60+j(10),-B*.96+j(10)),f(j(12),-B*.86+j(12)),f(L*.62+j(10),-B*1.0+j(8)),f(L+j(8),-B*.20+j(10)),f(L*.80+j(10),B*.50+j(10)),f(L*.72+j(8),B*1.0+j(8)),f(-L*.05+j(10),B*.82+j(10)),f(-L*.70+j(8),B*1.0+j(8)),f(-L*.84+j(8),B*.34+j(8))],8)
    w=dk;c0=tuple(int(v*w) for v in(150,74,24));c1=tuple(int(v*w) for v in(222,160,92))
    m=s.b(o,c0,c1,sh=1.15,ink=.55,rim=24,lit=.24,tex=.14,bump=.9,wob=6,d=(7,13),bl=9,pw=.65)
    s.wash(closed([f(-L*.55,-B*.5),f(L*.1,-B*.62),f(L*.6,-B*.3),f(L*.3,B*.35),f(-L*.35,B*.45)],10),(238,196,140),.55,16,m)
    for _ in range(7):
        u,v=g.uniform(-.75,.1)*L,g.uniform(-.7,.7)*B;ln=g.uniform(.5,1.0)*L;c=g.uniform(-26,26);k=[f(u,v),f(u+ln*.5,v+c),f(u+ln,v+j(20))]
        s.li([(a+3,b+6) for a,b in k],int(g.integers(7,13)),(126,62,20),.62,4,m);s.li(k,int(g.integers(5,9)),(255,228,176),.8,2.4,m)
    up=[f(-L*.93,-B*.10),f(-L*.80,-B*.62),f(-L*.5,-B*.88),f(0,-B*.80),f(L*.55,-B*.92),f(L*.86,-B*.55)];s.li(up,13,(255,234,190),.85,2.2,m)
    s.li([f(L*.94,-B*.1),f(L*.80,B*.45),f(L*.66,B*.9),f(0,B*.78),f(-L*.66,B*.92),f(-L*.84,B*.4)],15,(112,50,14),.62,3.4,m)
    s.li([f(L*.9,B*.0),f(L*.7,B*.5),f(L*.6,B*.86)],12,(140,68,22),.45,4,m);s.li([f(-L*.6,B*.84),f(0,B*.68),f(L*.5,B*.84)],12,(140,68,22),.45,4,m)
    for _ in range(12):a,b=f(g.uniform(-.8,.8)*L,g.uniform(-.7,.7)*B);s.dot(a,b,g.uniform(2,4),(126,70,30),.5,1.1,m)
def walnut(s,r,x,y,R,q):
    f=P2(x,y,q);j=lambda k:r.uniform(-k,k)*R
    o=closed([f(-R+j(.08),-.08*R),f(-.78*R,-.60*R+j(.1)),f(-.34*R,-.44*R),f(.06*R,-.74*R+j(.1)),f(.44*R,-.48*R),f(.84*R,-.52*R+j(.1)),f(R+j(.06),.06*R),f(.70*R,.58*R+j(.1)),f(.30*R,.38*R),f(-.10*R,.72*R+j(.1)),f(-.46*R,.44*R),f(-.82*R,.48*R+j(.1))],5)
    m=s.b(o,(146,88,42),(228,186,130),sh=.95,ink=.5,rim=R*.42,lit=.40,tex=.08,bump=1.0,wob=2,d=(6,12),bl=8)
    for u,v,z in((-.62,-.22,.30),(-.10,-.34,.32),(.50,-.20,.34),(.56,.26,.28),(-.02,.30,.32),(-.56,.20,.26)):s.b(E(*f(u*R,v*R),z*R*1.05,z*R*.78,q+r.uniform(-30,30),2.1,r),(186,128,70),(246,212,160),sh=.5,ink=0,rim=R*.22,lit=.40,tex=.06,bump=.3,d=(2,5),bl=4,wob=0,clip=m)
    s.li([f(-.86*R,.0),f(-.2*R,j(.05)),f(.3*R,j(.05)),f(.88*R,.04*R)],8,(104,56,24),.7,2.2,m)
    for _ in range(3):a,b=f(r.uniform(-.8,.8)*R,r.uniform(-.5,.5)*R);s.dot(a,b,r.uniform(6,13),(116,62,26),.55,3,m,r.uniform(0,180),.5)
def pudding(H):
    cx,cy,a,b=750,610,660,540;s=S(H,seed=51);s.n[:]=0;r=np.random.default_rng(51)
    s.flat(E(cx,cy,a*1.02,b*1.02),(226,218,204),(246,241,230),lit=.12,tex=.04);s.li(E(cx,cy,a*.985,b*.985)[120:232],10,(255,253,246),.8,2.6)
    s.flat(E(cx,cy+4,a*.945,b*.935),(184,174,160),(236,228,214),lit=-.20,rim=110,tex=.04)
    q=E(cx+6,cy+30,a*.845,b*.825,0,2.05,r);m=s.b(q,(238,222,182),(255,247,226),sh=.30,ink=.12,rim=70,lit=.10,tex=.045,bump=.9,wob=4)
    grains(s,r,cx+6,cy+34,a*.80,b*.77,210,(226,214,182),(255,252,242),m,.38,15)
    for _ in range(46):
        x,y,ang=next(scatter(r,cx,cy+30,a*.74,b*.72,1));L=r.uniform(14,46);z=r.uniform(-.5,.5);s.li([(x-L*np.cos(z),y-L*np.sin(z)),(x+r.uniform(-8,8),y+r.uniform(-7,7)),(x+L*np.cos(z),y+L*np.sin(z))],int(r.integers(4,10)),(255,255,252),.75,1.8,m);s.li([(x-L*np.cos(z)+4,y-L*np.sin(z)+9),(x+L*np.cos(z)+4,y+L*np.sin(z)+9)],5,(216,202,168),.4,2.4,m)
    for px,py,n,w in((420,420,120,70),(560,330,110,80),(1000,330,170,95),(1120,520,170,90),(1110,760,120,80),(980,900,130,85),(700,960,110,95),(460,860,120,80),(370,650,110,70),(860,420,90,70)):
        s.wash(E(px,py,w*.95,w*.62),(188,122,62),.34,24,m)
        for _ in range(int(n*1.5)):x,y=px+r.normal(0,w*.72),py+r.normal(0,w*.55);s.dot(x,y,r.uniform(2.6,6.6),[(150,84,34),(120,62,24),(178,112,56)][r.integers(3)],r.uniform(.5,.9),.9,m)
    for x,y,R,z in((470,330,76,-48),(690,258,62,10),(430,500,58,-25),(1060,350,62,60),(1170,560,66,78),(1120,742,72,28),(1060,880,64,-10),(360,735,56,62),(560,940,60,-65),(790,965,62,35)):walnut(s,r,x,y,R*1.14,z)
    for k,(x,y,L,B,z,d_) in enumerate(((810,470,146,84,10,1.12),(590,690,112,70,-34,.90),(905,735,124,74,-42,.82),(735,765,138,80,64,1.08),(880,645,122,80,36,.94),(655,560,146,90,-16,1.0),(830,590,152,90,54,1.14))):chip(s,r,x,y,L,B,z,60+k,d_)
    for _ in range(46):x,y=760+r.normal(0,110),630+r.normal(0,90);s.dot(x,y,r.uniform(1.6,4),(112,58,24),.6,.9)
    return s,(cx,cy,a,b)
def wagyu2(H):
    e=(750,620,715,565);s=S(H,seed=16);r=np.random.default_rng(16)
    for g,(cx,tp) in enumerate(((500,'A'),(1000,'C'))):
        for k in range(5):
            y=340+134*k+(0 if g else 20);x=cx+(-16,14,-6,18,-10)[k]+(g*2-1)*8*k*-1;p=petal(x,y,166,98,np.radians((-7,5,-3,6,-5)[k]+(g*2-1)*-5),.94,r,2.9);n=len(p)
            s.slice(p,(n//2+8,n-8),(np.cos(.35),np.sin(.35)),wc=15,wf=9,pink=(192,88,82),edge=(150,84,62),tone=(.98,1.02,.96,1.03,1.0)[k]);m=s.P[-1][1].astype('uint8');s.P[-1]=(s.P[-1][0],s.P[-1][1],(.5,.3,.42,.25,.55)[k]);I=cv2.erode(m,np.ones((27,27),'uint8'))
            for _ in range(28):
                u,v=x+r.uniform(-.8,.8)*166,y+r.uniform(-.7,.7)*98;a=r.normal(.35,.35);L=r.uniform(8,30);s.li([(u-L*np.cos(a),v-L*np.sin(a)),(u+r.uniform(-5,5),v+r.uniform(-5,5)),(u+L*np.cos(a),v+L*np.sin(a))],int(r.integers(2,6)),(250,212,196),.62,1.3,I)
            if tp=='A':
                for a,b,q in scatter(r,x,y,126,58,36):s.b(rock(r,a,b,r.uniform(3,7),5),(20,14,12),(74,58,48),sh=.5,ink=0,rim=3,d=(2,3),bl=1.5,bump=0,wob=0)
                f=P2(x+r.uniform(-20,20),y+4,r.uniform(-40,30));s.li([f(-58,6),f(0,-4),f(56,4)],5,(92,72,42),.95)
                for j in np.linspace(-.9,.95,8):
                    for z in(-1,1):q=f(56*j,z*11);s.b(E(*q,13,6,(40 if z>0 else -40)+r.uniform(-14,14)),(52,84,42),(126,154,92),sh=.55,ink=.25,rim=5,d=(2,4),bl=2)
            else:
                for a,b,q in sorted([z for z in scatter(r,x,y-2,74,36,50)],key=lambda z:z[1]):R=r.uniform(8,13);s.b(path([P2(a,b,q)(*z) for z in((-R,-R*.6),(R,-R*.6),(R,R*.6),(-R,R*.6),(-R,-R*.6))],28,1),(184,96,112),[(240,204,206),(222,158,170),(248,226,222)][r.integers(3)],sh=.55,ink=.3 if r.uniform()<.2 else 0,rim=5,d=(2,4),bl=2,wob=0,bump=0)
                s.li([(x+84,y-20),(x+92,y-10)],6,(255,255,250),.9,1)
    return s,e
def leaf(s,r,x,y,L,q,w=.46):
    f=P2(x,y,q);o=closed([f(-L,0),f(-L*.55,-L*w*.8),f(0,-L*w),f(L*.55,-L*w*.62),f(L*1.05,0),f(L*.55,L*w*.62),f(0,L*w),f(-L*.55,L*w*.8)],8);m=s.b(o,(34,84,26),(112,164,66),sh=.8,ink=.45,rim=L*.35,lit=.36,tex=.10,bump=1.6,d=(6,12),bl=8)
    s.li([f(-L*.96,0),f(0,3),f(L*.95,0)],5,(188,214,132),.75,1.4,m)
    for k in(-.55,-.2,.15,.5):
        for g in(-1,1):s.li([f(L*k,0),f(L*(k+.26),g*L*w*.62)],3,(168,200,116),.6,1.2,m)
def basil(H):
    e=(750,620,600,500);s,m=bowl(H,e,(222,212,194),((70,112,10),(112,160,22)),61);r=np.random.default_rng(61)
    q=E(750,645,505,400);s.wash(E(640,560,330,210),(176,206,54),.55,70,m);s.wash(E(900,820,330,170),(40,82,8),.45,60,m)
    for _ in range(22):
        x,y,z=next(scatter(r,750,645,430,330,1,.2));R=r.uniform(9,30);s.li(E(x,y,R,R*.72)[120:220],4,(232,244,160),.7,1.3,m);s.li(E(x,y,R,R*.72)[10:100],3,(48,88,10),.5,1.3,m)
    s.li([(420,520),(520,440),(660,400)],26,(226,240,150),.55,9,m);s.li([(470,500),(560,436)],9,(255,255,232),.85,2.6,m)
    for x,y,L,z in((800,700,150,-28),(660,730,132,22),(740,610,140,80)):leaf(s,r,x,y,L,z)
    return s,e
def garlic(H):
    e=(750,620,640,530);s,m=bowl(H,e,(206,196,178),((188,178,160),(226,218,202)),62);r=np.random.default_rng(62)
    P=[]
    for rr,n in((1.,19),(.74,15),(.46,10),(.16,4)):
        for k in range(n):z=6.283*(k+.5*(n%2))/n+r.normal(0,.07);P.append((750+430*rr*np.cos(z)+r.normal(0,14),645+325*rr*np.sin(z)+r.normal(0,12),r.uniform(0,360)))
    for k,(x,y,q) in enumerate(P):
        R=r.uniform(74,104);f=P2(x,y,q);sq=r.uniform(.56,.74);o=closed([f(-R*1.05,0),f(-R*.55,-R*sq*.62),f(R*.05,-R*sq),f(R*.66,-R*sq*.80),f(R*.95,0),f(R*.66,R*sq*.80),f(R*.05,R*sq),f(-R*.55,R*sq*.62)],8);w=(.90,1.04,.97,1.08)[k%4];T=lambda c:tuple(int(min(255,v*w)) for v in c)
        g=s.b(o,T((172,98,22)),T((244,214,144)),sh=1.0,ink=.5 if k%2==0 else .2,rim=20,lit=.14,tex=.06,bump=.25,d=(4,9),bl=6,wob=.9)
        s.b(closed([f(-R*.62,0),f(0,-R*sq*.52),f(R*.56,0),f(0,R*sq*.52)],12),T((240,206,132)),T((253,236,186)),sh=0,ink=0,rim=14,lit=.05,tex=.05,bump=0,clip=g,wob=0)
        s.li([f(-R*.66,R*.02),f(0,-R*.03),f(R*.5,R*.02)],4,(212,156,76),.55,1.6,g);s.li(o[30:96],5,(255,248,214),.6,1.6,g)
    for x,y,q in scatter(r,750,640,420,320,40):s.b(rock(r,x,y,r.uniform(3,6),5),(190,190,196),(252,252,250),sh=.5,ink=0,rim=3,d=(2,3),bl=1.5,bump=0,wob=0)
    return s,e
def rasp(s,r,x,y,R):
    s.b(E(x,y,R,R*.94,0,2.1,r),(92,8,26),(176,26,56),sh=.9,ink=.3,rim=R*.5,lit=.3,d=(8,14),bl=9)
    for rr,n in((.80,13),(.52,9),(.22,5)):
        for k in range(n):t=6.283*k/n+rr*3;a,b=x+R*rr*np.cos(t),y+R*rr*.94*np.sin(t);z=R*.215;s.b(E(a,b,z,z*.94,r.uniform(0,90)),(120,10,34),(216,54,84),sh=.55,ink=.15,rim=z*.8,lit=.45,tex=.06,bump=0,d=(2,4),bl=2,wob=0);s.dot(a-z*.3,b-z*.34,z*.24,(255,206,214),.8,1)
    s.dot(x,y,R*.15,(70,6,20),.75,3)
def gel(H):
    e=(750,620,690,550);s=S(H,seed=63);r=np.random.default_rng(63)
    f=P2(700,600,-24);L,B=330,150;o=closed([f(-L,16),f(-L*.92,-B*.34),f(-L*.66,-B*.72),f(-L*.2,-B),f(L*.35,-B*.94),f(L*.74,-B*.62),f(L*.94,-B*.22),f(L*.94,B*.24),f(L*.70,B*.62),f(L*.25,B*.92),f(-L*.3,B*.94),f(-L*.74,B*.68)],12)
    m=s.b(o,(98,4,28),(190,20,54),sh=.95,ink=.45,rim=110,lit=.34,tex=.06,bump=.8,wob=3,d=(12,20),bl=14)
    s.li([f(-L*.8,-6),f(0,-B*.16),f(L*.86,-8)],12,(118,8,32),.5,6,m);s.li([f(-L*.62,-B*.5),f(-L*.05,-B*.74),f(L*.5,-B*.56)],20,(244,120,142),.7,7,m);s.li([f(-L*.5,-B*.56),f(-L*.1,-B*.72)],8,(255,232,234),.9,2.4,m);s.li([f(L*.5,-B*.5),f(L*.66,-B*.38)],8,(255,226,230),.85,2.2,m)
    for x,y,R in((1040,760,92),(910,880,86),(1120,590,80)):rasp(s,r,x,y,R)
    for x,y,R in((470,850,26),(548,906,17),(430,930,12)):g=s.b(E(x,y,R*1.2,R),(104,6,30),(196,28,60),sh=.7,ink=0,rim=R,lit=.4,bump=0,d=(3,6),bl=3,wob=0);s.dot(x-R*.4,y-R*.35,R*.24,(255,228,232),.9,1)
    return s,e
def shallot(H):
    e=(750,620,620,515);s,m=bowl(H,e,(212,204,190),((222,150,160),(246,206,208)),64);r=np.random.default_rng(64)
    P=sorted([(x,y,q) for x,y,q in list(scatter(r,750,640,420,310,40))+list(scatter(r,750,640,230,170,18))],key=lambda z:z[1]*.6+r.uniform(0,160))
    for k,(x,y,q) in enumerate(P):
        R=r.uniform(64,128);sq=r.uniform(.5,.92);w=r.uniform(15,22);o=np.concatenate([E(x,y,R,R*sq,q,2.1,r)]);i=E(x+2,y+2,R-w,(R-w)*sq,q,2.1);M=np.zeros((s.H,s.W),'uint8');cv2.fillPoly(M,[np.int32(o)],1);cv2.fillPoly(M,[np.int32(i)],0)
        c=[((176,44,84),(246,170,188)),((196,66,104),(252,206,214)),((160,34,74),(236,146,170))][r.integers(3)];a0=int(r.integers(0,240));arc=np.roll(E(x,y,R-w/2,(R-w/2)*sq,q,2.1),-a0,0)[:int(r.integers(190,239))]
        g=s.b(band(arc,w,n=150,s=2),c[0],c[1],sh=.8,ink=.4 if k%3==0 else .1,rim=w*.5,lit=.34,tex=.08,bump=.6,d=(4,8),bl=5,wob=0);s.li(arc[10:90],4,(255,238,240),.7,1.4,g);s.li(arc[100:180],3,(150,26,66),.45,1.4,g)
    s.li([(470,500),(560,430)],8,(255,250,248),.7,2.4,m);return s,e
def dip(H):
    e=(750,620,590,490);s,m=bowl(H,e,(196,186,166),((110,62,18),(190,128,48)),65);r=np.random.default_rng(65)
    s.wash(E(640,560,330,200),(226,172,84),.45,60,m)
    for _ in range(46):x,y,z=next(scatter(r,750,645,440,340,1,.3));R=r.uniform(8,34);s.b(E(x,y,R,R*.8,z),(206,150,56),(232,186,92),sh=.12,ink=0,rim=R,lit=.2,tex=.03,bump=0,clip=m,wob=0);s.li(E(x,y,R*.9,R*.72)[120:200],3,(255,240,190),.8,1.2,m)
    for x,y,q in sorted(scatter(r,752,655,350,250,190),key=lambda z:z[1]):R=r.uniform(9,18);s.b(path([P2(x,y,q)(*z) for z in((-R,-R*.55),(R,-R*.6),(R*.9,R*.6),(-R,R*.5),(-R,-R*.55))],30,1),(196,150,64),[(250,228,160),(240,208,130),(254,240,190)][r.integers(3)],sh=.65,ink=.2 if r.uniform()<.25 else 0,rim=7,d=(3,5),bl=3,wob=0,bump=.4)
    for x,y,q in sorted(scatter(r,750,645,370,262,84),key=lambda z:z[1]):
        R=r.uniform(17,29);k=r.uniform()<.6;s.b(E(x,y,R,R*.72,q),(40,104,30),(122,176,72),sh=.75,ink=.35 if k else .1,rim=6,lit=.3,d=(3,6),bl=4,wob=0);s.b(E(x,y,R*.55,R*.38,q),(150,186,96),(224,236,176),sh=0,ink=0,rim=6,lit=-.1,wob=0,bump=0);s.dot(x-R*.5,y-R*.4,R*.14,(244,252,214),.8,1)
    return s,e
def lemon(H):
    e=(750,620,640,530);s,m=bowl(H,e,(214,206,190),((232,214,140),(250,240,196)),66);r=np.random.default_rng(66)
    for k,(x,y,R,q) in enumerate(((560,500,150,10),(900,470,146,-18),(1020,690,138,24),(470,720,140,-30),(720,800,150,8),(900,840,132,40),(740,610,158,-12))):
        sq=r.uniform(.84,.94);s.b(E(x,y,R,R*sq,q,2.05,r),(206,150,14),(250,206,44),sh=.85,ink=.45 if k%2 else .25,rim=12,lit=.2,tex=.08,d=(7,13),bl=9);s.b(E(x,y,R*.93,R*.93*sq,q),(246,232,176),(254,246,212),sh=0,ink=0,rim=14,lit=.05,tex=.03,bump=0)
        for j in range(9):
            a0=np.radians(q+j*40+4);a1=a0+np.radians(32);am=(a0+a1)/2;pt=lambda a,z:(x+R*z*np.cos(a),y+R*z*sq*np.sin(a));w=s.b(closed([pt(am,.12),pt(a0,.52),pt(a0,.76),pt(am,.84),pt(a1,.76),pt(a1,.52)],3),(226,176,30),(252,224,104),sh=.06,ink=0,rim=14,lit=.18,tex=.08,bump=.9,wob=0)
            for z in(.35,.5,.64):s.li([pt(am-.12,z),pt(am-.06,z+.12)],4,(255,246,182),.65,1.3,w)
            s.li([pt(a0+.05,.5),pt(am,.8)],3,(212,156,20),.35,1.4,w)
        s.dot(x,y,R*.07,(250,238,196),.95,1.2)
    return s,e
def zin(H):
    """the mug from scenes4, with apple slices and an orange half slice at the top"""
    z=s4.mug(H);s=z[0];r=np.random.default_rng(71)
    def apple(x,y,R,q):
        f=P2(x,y,q);o=closed([f(-R,-R*.10),f(-R*.62,R*.42),f(0,R*.62),f(R*.62,R*.42),f(R,-R*.10),f(R*.55,-R*.16),f(0,-R*.06),f(-R*.55,-R*.16)],7)
        m=s.b(o,(214,190,110),(252,242,204),sh=.75,ink=.35,rim=22,lit=.18,tex=.05,bump=.3,d=(6,12),bl=8,wob=1);s.li([f(-R*.97,-R*.02),f(-R*.62,R*.40),f(0,R*.60),f(R*.62,R*.40),f(R*.97,-R*.02)],13,(112,150,44),.95,1.6,m);s.li([f(-R*.5,R*.1),f(0,R*.24),f(R*.5,R*.1)],5,(226,206,140),.7,2,m)
        for u in(-.14,.14):s.b(E(*f(R*u,R*.06),R*.05,R*.10,q),(70,38,18),(120,70,36),sh=.3,ink=0,rim=4,bump=0,wob=0)
    def orange(x,y,R,q):
        f=P2(x,y,q);arc=lambda k:[f(R*k*np.cos(a),R*k*np.sin(a)) for a in np.linspace(0,np.pi,20)];m=s.b(np.array(path(arc(1.)+arc(1.)[:1],160,1.5)),(206,104,10),(246,156,38),sh=.8,ink=.4,rim=12,lit=.2,d=(6,12),bl=8,wob=0);s.b(np.array(path(arc(.90)+arc(.90)[:1],160,1.5)),(250,222,170),(254,238,204),sh=0,ink=0,rim=10,lit=0,bump=0,wob=0,clip=m)
        for k in range(5):a0=np.pi*k/5+.05;a1=np.pi*(k+1)/5-.05;am=(a0+a1)/2;c=lambda a,v:f(R*v*np.cos(a),R*v*np.sin(a));s.b(closed([c(am,.14),c(a0,.5),c(a0,.76),c(am,.83),c(a1,.76),c(a1,.5)],5),(226,120,16),(252,180,66),sh=.05,ink=0,rim=14,lit=.16,tex=.08,bump=.7,wob=0,clip=m)
    for fn,x,y,R,q in((orange,800,640,104,128),(orange,770,450,112,154),(apple,640,560,118,-38),(apple,560,520,120,-56),(apple,478,500,118,-74)):fn(x,y,R,q)
    s.wash(E(645,690,250,110),(112,24,36),.45,40,(z[2]*0+1))
    return z
SC={'mulled-zinfandel':(zin,1240),'rice-pudding':(pudding,1240),'wagyu-two-ways':(wagyu2,1240),'basil-oil':(basil,1240),'garlic-chips':(garlic,1240),'raspberry-gel':(gel,1240),'pickled-shallot':(shallot,1240),'ginger-scallion-dip':(dip,1240),'pickled-lemon':(lemon,1240)}
if __name__=='__main__':
    s4.SC.update(SC);raw='raw' in sys.argv
    for k in [a for a in sys.argv[1:] if a!='raw'] or SC:s4.go(k,raw)
