# Rockfish mosaic, coconut curry salmon, clam soup, pickled kumquat and tomato oil.  python3 scenes8.py [name ...] [raw]
import sys,numpy as np,cv2
import scenes4 as s4
from scenes4 import S,bowl,P2,rock
from scenes3 import E,path,band,scatter
from scenes5 import closed
from scenes6 import T,dish,shape,shine
def mosaic(H):
    e=(750,620,715,565);s=S(H,seed=101);r=np.random.default_rng(101)
    # butter sauce, pooled off centre
    o=closed([(190,690),(220,500),(400,370),(660,320),(920,370),(1060,540),(1080,770),(960,950),(720,1040),(460,1010),(270,890)],16);m=s.b(o,(224,186,104),(250,226,160),sh=.35,ink=.35,rim=70,lit=.24,tex=.06,wob=5)
    s.li([(270,560),(390,440),(560,380)],22,(255,250,222),.65,8,m);s.li([(520,1000),(720,1012),(900,950)],14,(255,246,210),.5,5,m)
    for x,y,R in((246,700,20),(300,830,27),(400,940,17),(560,1002,25),(720,1010,16),(880,946,27),(1010,850,19),(1046,700,24),(250,600,13),(980,900,12),(350,890,11),(640,1016,11),(1000,480,22),(900,400,16),(600,360,14),(330,440,18),(604,440,20),(590,560,13),(622,662,26),(560,700,12),(400,676,17),(760,664,15),(930,668,22),(650,760,18),(640,900,21),(668,980,12),(1010,620,15)):
        s.b(E(x,y,R,R*.8),(60,112,24),(122,170,52),sh=.1,ink=0,rim=R,lit=.2,bump=0,wob=0,clip=m);s.dot(x-R*.3,y-R*.3,R*.2,(228,242,176),.9,1)
    # four thick slices, cut face up: seven strips of fish, four of them wrapped in nori
    for k,(x,y,R,q) in enumerate(((430,500,150,8),(770,470,150,-14),(470,838,152,24),(822,812,154,4))):
        f=P2(x,y,q);h=44;o=closed([f(R*(1.03+.03*(j%2))*np.cos(z),R*(.93+.03*(j%2))*np.sin(z)) for j,z in enumerate(np.radians(np.arange(12)*30))],7)
        hl=cv2.convexHull(np.float32(np.concatenate([o,o+[7,h]])))[:,0];side=s.b(path(np.concatenate([hl,hl[:1]]),240,2),(196,150,104),(248,222,182),sh=1.25,ink=.55,rim=20,lit=.26,tex=.10,d=(11,18),bl=12)
        for z0,w in((28,20),(64,26),(104,24),(146,18)):  # strands along the cut edge
            p0=f(R*1.02*np.cos(np.radians(z0-q)),R*.94*np.sin(np.radians(z0-q)));s.li([(p0[0],p0[1]-6),(p0[0]+5,p0[1]+h+8)],4,(178,128,86),.6,1.8,side);s.li([(p0[0]+w,p0[1]-8),(p0[0]+w+5,p0[1]+h)],7,(246,226,196),.55,2.6,side)
        c=s.b(o,(208,164,116),(236,200,152),sh=0,ink=(.5,.35,.3,.5)[k],rim=14,lit=.10,tex=.10,bump=.3)
        ap=R/3.;B=ap/np.cos(np.pi/6);st=2*ap
        P=[(0,0,1)]+[(st*np.cos(np.radians(60*j)),st*.92*np.sin(np.radians(60*j)),j%2) for j in range(6)]
        for u,v,nori in P:
            j1=lambda w:r.uniform(-w,w);u+=j1(3);v+=j1(3);qq=j1(5);g0=r.uniform(.96,1.03);C=lambda c_:tuple(int(min(255,v_*g0)) for v_ in c_)
            def six(z,w=0):a_=np.radians(np.arange(6)*60+30+qq);return closed([f(u+B*z*np.cos(t)*(1+r.uniform(-w,w)),v+B*.95*z*np.sin(t)*(1+r.uniform(-w,w))) for t in a_],5)
            if nori:s.b(six(1.0,.03),(22,28,20),(62,72,46),sh=.15,ink=0,rim=8,lit=.25,tex=.14,clip=c,d=(1,2),bl=2,wob=2);g=s.b(six(.83,.05),(232,196,150),(255,240,212),sh=.1,ink=0,rim=16,lit=.16,tex=.08,bump=.8,clip=c,wob=2)
            else:g=s.b(six(.97,.03),(214,168,118),(255,238,206),sh=.1,ink=0,rim=14,lit=.18,tex=.08,bump=.8,clip=c,d=(1,2),bl=2,wob=2)
            a=r.uniform(-.7,.7)
            for j in(-.5,-.18,.16,.48):  # flakes of the fish
                w=B*.66*np.sqrt(1-j*j);bow=B*.10;s.li([f(u-w*np.cos(a)-j*B*np.sin(a),v-w*np.sin(a)+j*B*np.cos(a)),f(u-(j*B+bow)*np.sin(a),v+(j*B+bow)*np.cos(a)),f(u+w*np.cos(a)-j*B*np.sin(a),v+w*np.sin(a)+j*B*np.cos(a))],4,(226,180,136),.7,1.3,g)
            s.dot(*f(u-B*.22,v-B*.30),B*.22,(255,246,226),.55,5,g)
    for x,y,q in scatter(r,660,690,330,240,18):s.b(rock(r,x,y,r.uniform(4,7),5),(214,210,202),(255,255,252),sh=.4,ink=0,rim=4,d=(2,3),bl=2,bump=0,wob=0)
    # fried gobo in a loose tangle, at the edge of the slices
    cx,cy=1130,500
    for k in range(120):
        t=r.uniform(0,6.28);rr=r.uniform(0,.9);L=r.uniform(60,118);a=t+1.57+r.normal(0,.6);x,y=cx+128*rr*np.cos(t),cy+104*rr*np.sin(t);b=r.normal(0,22);z=P2(x,y-26*(1-rr),np.degrees(a))
        g=r.uniform(.84,1.1);s.b(band([z(-L,-L*.28),z(-L*.4,b*.5),z(L*.3,b),z(L,-L*.28)],r.uniform(8,12),n=50),tuple(int(v*g) for v in(128,72,28)),tuple(int(min(255,v*g)) for v in(230,176,100)),sh=.6,ink=.3 if k%8==0 else 0,rim=5,lit=.35,d=(3,6),bl=4,wob=0,bump=.2)
    # micro greens tucked in
    for x,y,q,L in((1080,420,-114,78),(1162,396,-76,84),(1224,470,-32,74),(1060,520,-162,58),(1180,560,24,62),(1120,470,-98,70)):
        z=P2(x,y,q);s.b(band([z(-L*.4,6),z(L*.3,-4),z(L,0)],6,4,n=30),(120,150,70),(190,210,130),sh=.5,ink=0,rim=3,wob=0,bump=0,d=(3,5),bl=3)
        for g in(-1,1):
            w=P2(*z(L,0),q+g*44);c=s.b(closed([w(0,0),w(L*.28,-L*.24),w(L*.56,-L*.20),w(L*.60,0),w(L*.56,L*.20),w(L*.28,L*.24)],5),(38,92,34),(118,176,78),sh=.7,ink=.35,rim=12,lit=.32,d=(4,7),bl=5,wob=0);s.li([w(L*.05,0),w(L*.5,0)],3,(196,224,156),.7,1.1,c)
    return s,e
def curry(H):
    e=(750,620,715,565);s=S(H,seed=102);r=np.random.default_rng(102)
    o=closed([(170,680),(205,480),(390,320),(700,255),(1020,300),(1240,470),(1300,690),(1190,890),(930,1015),(620,1035),(360,950),(210,820)],16);m=s.b(o,(206,142,30),(246,202,92),sh=.35,ink=.35,rim=80,lit=.24,tex=.06,wob=5)
    s.li([(270,500),(420,370),(620,305)],24,(255,238,176),.65,8,m);s.li([(520,1000),(740,1008),(960,950)],14,(255,236,168),.5,5,m)
    for x0,y0,n,a,b in((350,850,80,110,70),(1160,820,90,90,90),(980,370,54,130,46),(270,600,44,50,90)):  # foam
        for x,y,q in sorted(scatter(r,x0,y0,a,b,n),key=lambda z:z[1]):R=r.uniform(6,18);s.b(E(x,y,R,R*.86),(236,196,104),(255,242,196),sh=.18,ink=0,rim=R,lit=.2,bump=0,wob=0,clip=m,d=(1,2),bl=2);s.dot(x-R*.3,y-R*.35,R*.28,(255,255,244),.85,1,m)
    # the salmon: opaque at the bottom, still bright on top
    f=P2(715,570,-9);L,B,h=292,166,112;top=closed([f(-L,-B*.72),f(-L*.93,-B*.97),f(0,-B*1.02),f(L*.90,-B*.94),f(L*1.0,-B*.66),f(L*1.03,B*.60),f(L*.93,B*.94),f(0,B*1.02),f(-L*.94,B*.97),f(-L*1.0,B*.7)],4)
    hl=cv2.convexHull(np.float32(np.concatenate([top,top+[10,h]])))[:,0];c=s.b(path(np.concatenate([hl,hl[:1]]),260,2),(226,128,88),(250,180,140),sh=1.1,ink=.5,rim=26,lit=.24,tex=.07,d=(12,18),bl=13)
    low=closed([f(-L,B*.5),f(-L*.86,B*.94),f(0,B),f(L*.80,B*.92),f(L,B*.46),f(L*1.1,B*.5),f(L*1.0,B*1.1),f(0,B*1.24),f(-L*.95,B*1.14),f(-L*1.1,B*.7)],6);s.wash(low,(240,108,54),.55,10,c)
    for j in np.linspace(-.92,.94,12):a=f(L*j,B*.99);s.li([(a[0]+2,a[1]+4),(a[0]-12,a[1]+h*.5),(a[0]+6,a[1]+h)],8,(255,236,216),.85,2,c)
    c=s.b(top,(214,82,36),(250,138,82),sh=0,ink=.45,rim=50,lit=.26,tex=.09,bump=.7)
    for j in np.linspace(-.86,.9,11):s.li([f(L*j-46,-B*.96),f(L*j+6,-B*.34),f(L*j+8,B*.3),f(L*j-40,B*.97)],9,(255,214,172),.8,2.4,c);s.li([f(L*j-38,-B*.96),f(L*j+14,-B*.34),f(L*j+16,B*.3),f(L*j-32,B*.97)],5,(196,70,28),.4,2.4,c)
    s.li([f(-L*.78,-B*.62),f(-L*.2,-B*.80),f(L*.42,-B*.72)],18,(255,232,204),.7,6,c);s.li([f(-L*.6,-B*.7),f(-L*.3,-B*.78)],8,(255,255,248),.85,2.4,c);s.li([f(L*.3,B*.5),f(L*.66,B*.36)],10,(255,224,190),.6,4,c)
    def flo(x,y,R,q):  # a floret of cauliflower
        g=P2(x,y,q);s.b(closed([g(-R*.34,0),g(R*.34,0),g(R*.22,R*1.02),g(-R*.20,R*1.06)],6),(200,196,120),(240,232,180),sh=.8,ink=.4,rim=16,lit=.2,d=(5,9),bl=7)
        for u,v,z in((-.62,.02,.42),(.62,.04,.42),(-.34,-.40,.46),(.36,-.38,.46),(0,-.06,.52),(0,-.62,.40),(-.72,-.34,.30),(.74,-.30,.30)):
            a,b=g(u*R,v*R);k=s.b(E(a,b,z*R,z*R*.88,0,2.1,r),(214,186,122),(255,246,212),sh=.5,ink=.3 if z<.43 else .1,rim=z*R*.7,lit=.28,tex=.05,bump=1.2,d=(3,6),bl=5,wob=2)
            for _ in range(9):t=r.uniform(0,6.28);w=r.uniform(0,.75);s.dot(a+z*R*w*np.cos(t),b+z*R*w*np.sin(t),r.uniform(3,7),[(216,188,128),(255,252,232)][r.integers(2)],.65,1.2,k)
    def car(x,y,L,q):  # half a baby carrot, cut side up
        g=P2(x,y,q);w=L*.25;k=s.b(closed([g(-L,-w*.8),g(-L*.5,-w),g(L*.3,-w*.72),g(L*.9,-w*.26),g(L*1.05,0),g(L*.9,w*.26),g(L*.3,w*.72),g(-L*.5,w),g(-L,w*.8)],6),(206,92,14),(246,150,42),sh=.9,ink=.5,rim=12,lit=.26,d=(6,11),bl=8,wob=1)
        s.b(closed([g(-L*.9,-w*.34),g(0,-w*.34),g(L*.8,0),g(0,w*.34),g(-L*.9,w*.34)],6),(246,166,54),(254,202,104),sh=0,ink=0,rim=10,lit=.05,clip=k,wob=0);s.li([g(-L*.7,-w*.62),g(0,-w*.60),g(L*.6,-w*.3)],5,(255,206,130),.7,1.8,k)
        for j in(-5,5):s.b(band([g(-L,j),g(-L*1.14,j*1.8)],8,6,n=16,s=1),(78,120,42),(138,176,74),sh=.4,ink=0,rim=4,wob=0,bump=0)
    def tur(x,y,R,q):  # a quarter of a small turnip
        g=P2(x,y,q);k=s.b(closed([g(-R,R*.16),g(-R*.72,-R*.42),g(0,-R*.72),g(R*.72,-R*.42),g(R,R*.16),g(R*.4,R*.46),g(0,R*.56),g(-R*.4,R*.46)],7),(206,186,140),(252,244,218),sh=.9,ink=.5,rim=18,lit=.26,d=(6,11),bl=8,wob=1);s.li([g(-R*.96,R*.15),g(0,-R*.02),g(R*.96,R*.15)],5,(206,196,170),.75,1.6,k);s.b(closed([g(-R*.8,R*.18),g(0,R*.06),g(R*.8,R*.18),g(0,R*.48)],5),(226,220,198),(252,250,240),sh=0,ink=0,rim=12,lit=0,clip=k,wob=0)
        s.li([g(-R*.5,-R*.44),g(0,-R*.60),g(R*.4,-R*.5)],8,(255,255,252),.7,3,k)
        for d_ in(-24,0,25):s.b(band([g(d_*.35,-R*.62),g(d_*.7,-R*.95),g(d_*1.5,-R*1.35)],17,9,n=24,s=1),(66,116,40),(140,182,84),sh=.55,ink=.25,rim=5,lit=.3,wob=0,bump=0,d=(3,5),bl=3)
    flo(325,700,92,-20);flo(1145,520,98,16);flo(800,935,88,8)
    car(375,440,126,-36);car(1180,745,128,64);car(545,925,122,12)
    tur(1030,905,90,150);tur(985,330,84,20);tur(370,850,80,-150)
    return s,e
def clams(H):
    e=(750,620,715,565);s,m=bowl(H,e,(150,164,160),((196,170,104),(240,226,172)),103,.90);r=np.random.default_rng(103)
    s.wash(E(600,500,330,190),(250,246,222),.55,70,m);s.wash(E(930,820,300,150),(180,164,112),.35,60,m)
    for x0,y0,L in((360,820,150),(1130,440,140),(760,1010,170),(400,420,120)):s.li([(x0-L*.5,y0+10),(x0,y0-8),(x0+L*.5,y0+6)],9,(255,255,240),.6,4,m)
    def shell(x,y,R,q,g=1.,inside=False):
        f=P2(x,y,q);T_=lambda c:tuple(int(min(255,v*g)) for v in c)
        o=closed([f(-R*.30,R*.62),f(-R*.86,R*.26),f(-R*1.02,-R*.18),f(-R*.74,-R*.58),f(0,-R*.78),f(R*.74,-R*.58),f(R*1.02,-R*.18),f(R*.86,R*.26),f(R*.30,R*.62),f(0,R*.72)],7)
        if inside:
            c=s.b(o,T_((176,160,138)),T_((246,238,222)),sh=1,ink=.5,rim=16,lit=-.10,tex=.06,bump=.5,d=(8,13),bl=9,wob=2);s.b(closed([f(-R*.70,R*.16),f(-R*.80,-R*.16),f(-R*.5,-R*.46),f(0,-R*.60),f(R*.5,-R*.46),f(R*.80,-R*.16),f(R*.70,R*.16),f(0,R*.52)],8),T_((214,200,182)),T_((252,248,238)),sh=0,ink=0,rim=34,lit=-.16,clip=c,wob=0);s.wash(E(*f(R*.60,-R*.02),R*.24,R*.30,q),(146,112,150),.45,9,c);return c
        c=s.b(o,T_((120,104,84)),T_((222,206,176)),sh=1,ink=.5,rim=34,lit=.30,tex=.12,bump=.8,d=(8,14),bl=10,wob=2)
        for k in(.86,.70,.54,.38,.22):s.li([f(-R*.98*k,-R*.16*k+R*.66*(1-k)),f(-R*.70*k,-R*.58*k+R*.66*(1-k)),f(0,-R*.77*k+R*.66*(1-k)),f(R*.70*k,-R*.58*k+R*.66*(1-k)),f(R*.98*k,-R*.16*k+R*.66*(1-k))],6,T_((118,96,74)),.6,2,c)
        for a in np.linspace(-62,62,7):t=np.radians(a-90);s.li([f(R*.12*np.cos(t),R*.58+R*.12*np.sin(t)),f(R*.7*np.cos(t),R*.50+R*.9*np.sin(t))],3,T_((150,126,98)),.35,2,c)
        s.li([f(-R*.5,-R*.42),f(-R*.1,-R*.60),f(R*.3,-R*.56)],10,(250,242,222),.6,4,c);return c
    def clam(x,y,R,q,g=1.):
        f=P2(x,y,q);shell(*f(0,-R*.56),R*.94,q,g*.95);c=shell(*f(0,R*.16),R,q+180,g,True)
        a=closed([f(-R*.56,R*.06),f(-R*.44,-R*.20),f(-R*.06,-R*.28),f(R*.40,-R*.20),f(R*.58,R*.08),f(R*.34,R*.34),f(-R*.08,R*.40),f(-R*.42,R*.30)],6);b=s.b(a,(206,140,66),(250,214,146),sh=.7,ink=.45,rim=22,lit=.34,tex=.07,bump=1.,d=(4,8),bl=6)
        s.li([f(-R*.42,R*.18),f(-R*.05,R*.28),f(R*.40,R*.16)],7,(178,108,52),.6,2.2,b);s.li([f(-R*.3,-R*.08),f(0,-R*.14),f(R*.28,-R*.08)],8,(255,244,212),.75,2.4,b);s.b(E(*f(R*.42,R*.04),R*.13,R*.10,q),(150,96,60),(206,150,100),sh=.2,ink=.2,rim=8,clip=b,wob=0)
    for a in((470,520,118,-28,1.),(760,430,116,6,1.04),(1040,540,120,30,.97),(390,760,112,-62,1.03),(1090,790,114,74,1.),(640,690,124,-12,1.05),(890,740,122,22,.98),(560,920,112,-150,1.),(840,960,110,160,1.03)):clam(*a)
    # raw ginger threads, piled in the middle, and scallion on top
    for k in range(95):
        x,y=752+r.normal(0,70),600+r.normal(0,42);z=P2(x,y,r.uniform(0,180));L=r.uniform(34,66);b=r.normal(0,10);s.b(band([z(-L,0),z(0,b),z(L,-b*.5)],r.uniform(8,11),n=34,s=2),(204,164,76),[(252,232,166),(248,222,146),(255,240,190)][r.integers(3)],sh=.55,ink=.2 if k%8==0 else 0,rim=4,lit=.25,d=(2,5),bl=3,wob=0,bump=0)
    for x,y,q in sorted(list(scatter(r,750,660,430,330,34,.45))+list(scatter(r,752,596,80,40,6)),key=lambda z:z[1]):
        R=r.uniform(17,27);s.b(E(x,y,R*1.35,R*.62,q),(40,106,34),(126,184,78),sh=.7,ink=.35 if r.uniform()<.35 else 0,rim=6,lit=.3,d=(3,6),bl=4,wob=0);s.b(E(x,y,R*.86,R*.30,q),(170,202,116),(226,238,184),sh=0,ink=0,rim=5,lit=-.1,wob=0,bump=0)
    return s,e
def wheel(s,r,x,y,R,sq,q,ink=.35):
    '''a thin ring of pickled kumquat: thick orange peel, small pale segments, holes where the seeds were'''
    c=s.b(E(x,y,R,R*sq,q,2.05,r),(206,96,6),(250,160,34),sh=.9,ink=ink,rim=R*.2,lit=.28,tex=.07,d=(5,10),bl=7);s.b(E(x,y,R*.76,R*.76*sq,q),(250,206,120),(254,226,160),sh=0,ink=0,rim=10,lit=.05,bump=0,clip=c,wob=0)
    for j in range(5):
        a0=np.radians(q+j*72+8);a1=a0+np.radians(56);am=(a0+a1)/2;pt=lambda a,z:(x+R*z*np.cos(a),y+R*z*sq*np.sin(a));w=s.b(closed([pt(am,.12),pt(a0,.44),pt(a0,.60),pt(am,.70),pt(a1,.60),pt(a1,.44)],3),(232,140,18),(253,196,76),sh=.06,ink=0,rim=10,lit=.2,tex=.08,bump=.7,wob=0,clip=c)
        if j%2==0:s.b(E(*pt(am,.42),R*.07,R*.05*sq+1,np.degrees(am)),(190,104,16),(224,140,40),sh=0,ink=0,rim=4,bump=0,wob=0,clip=w)
        s.li([pt(am-.15,.56),pt(am+.12,.60)],3,(255,236,170),.7,1.2,w)
    s.li(E(x-1,y-2,R*.9,R*.9*sq,q)[126:206],5,(255,220,140),.75,1.8,c);return c
def kumquat(H):
    s=T(H,104);r=np.random.default_rng(104);m=dish(s,(640,590,540,455),(214,206,190),((232,178,88),(250,222,150)))
    s.wash(E(540,500,280,160),(255,240,196),.55,60,m);s.wash(E(790,760,260,130),(222,160,66),.35,50,m);shine(s,m,[(336,520),(410,440),(530,392)],(255,246,214),20)
    P=sorted([(x,y,q) for x,y,q in((430,560,0),(560,480,30),(700,450,60),(850,520,10),(470,710,80),(610,610,20),(760,620,50),(900,670,70),(560,800,40),(700,770,15),(830,800,60),(640,700,35),(400,640,25),(770,520,5),(690,870,50))],key=lambda z:z[1]+r.uniform(-60,60))
    for k,(x,y,q) in enumerate(P):wheel(s,r,x+r.normal(0,8),y+r.normal(0,8),r.uniform(80,98),r.uniform(.74,.95),q*2.3,.5 if k%3==0 else .15)
    def whole(x,y,L,q):
        f=P2(x,y,q);B=L*.66;o=closed([f(-L,0),f(-L*.80,-B*.66),f(-L*.2,-B),f(L*.45,-B*.92),f(L*.92,-B*.45),f(L,0),f(L*.92,B*.45),f(L*.45,B*.92),f(-L*.2,B),f(-L*.80,B*.66)],9);c=s.b(o,(196,88,4),(252,160,32),sh=1,ink=.5,rim=B,lit=.34,tex=.08,bump=.5,d=(10,15),bl=11)
        for _ in range(60):u,v=r.uniform(-.8,.8)*L,r.uniform(-.7,.7)*B;s.dot(*f(u,v),r.uniform(2,4),[(206,104,12),(255,196,90)][r.integers(2)],.5,1,c)
        s.li([f(-L*.5,-B*.52),f(0,-B*.66),f(L*.35,-B*.58)],13,(255,226,160),.7,4.5,c);s.dot(*f(-L*.94,0),9,(92,110,44),.95,1.4);s.dot(*f(-L*.94,0),4,(150,150,80),.9,1)
    whole(1250,880,128,18);whole(1075,1060,122,-16)
    return s,None,shape(s)
def tomato(H):
    s=T(H,105);r=np.random.default_rng(105);m=dish(s,(640,590,540,455),(222,212,194),((150,18,4),(214,58,14)))
    s.wash(E(530,510,290,170),(240,104,34),.55,62,m);s.wash(E(810,760,270,140),(116,8,2),.45,52,m)
    for _ in range(20):
        x,y,z=next(scatter(r,640,615,390,310,1,.25));R=r.uniform(9,28);s.li(E(x,y,R,R*.72)[120:220],4,(255,178,110),.7,1.3,m);s.li(E(x,y,R,R*.72)[10:100],3,(110,10,2),.5,1.3,m)
    shine(s,m,[(340,520),(420,430),(560,380)],(255,170,110),26);s.li([(880,820),(960,760)],11,(255,150,90),.55,4,m)
    def cherry(x,y,R,q):
        f=P2(x,y,q);c=s.b(E(x,y,R,R*.95,q,2.1,r),(140,10,10),(226,48,26),sh=1,ink=.5,rim=R,lit=.36,tex=.06,bump=.4,d=(10,15),bl=11);s.li([f(-R*.52,-R*.44),f(-R*.2,-R*.66),f(R*.12,-R*.70)],13,(255,196,168),.75,4,c);s.dot(*f(-R*.42,-R*.46),8,(255,244,232),.95,1.6,c)
        for k in range(5):
            w=P2(*f(R*.10,-R*.22),q+k*72-90+r.uniform(-8,8));l=R*.58;s.b(closed([w(0,0),w(l*.35,-l*.15),w(l,-l*.02),w(l*.35,l*.15)],3),(40,84,28),(112,154,58),sh=.6,ink=.25,rim=7,lit=.3,d=(3,5),bl=3,wob=0)
        a=f(R*.10,-R*.22);s.b(band([a,(a[0]+8,a[1]-30),(a[0]+30,a[1]-52)],12,9,n=24),(70,100,38),(132,160,76),sh=.5,ink=.2,rim=5,d=(3,5),bl=3,wob=0,bump=0)
    cherry(1240,860,100,8);cherry(1080,1040,96,-22);cherry(1290,1050,84,30)
    return s,None,shape(s)
SC={'rockfish-mosaic':(mosaic,1240),'coconut-curry-salmon':(curry,1240),'sake-clam-soup':(clams,1240),'pickled-kumquat':(kumquat,1240),'tomato-oil':(tomato,1240)}
if __name__=='__main__':
    s4.SC.update(SC);raw='raw' in sys.argv
    for k in [a for a in sys.argv[1:] if a!='raw'] or SC:s4.go(k,raw)
