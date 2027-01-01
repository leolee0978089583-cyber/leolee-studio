# Ribeye, king salmon, octopus terrine, squash pasta and mushroom risotto.  python3 scenes7.py [name ...] [raw]
import sys,numpy as np,cv2
import scenes4 as s4
from scenes4 import S,bowl,P2,rock,grains
from scenes3 import E,path,band,scatter
from scenes import petal
from scenes5 import closed
def parsley(s,r,x,y,R,q):
    f=P2(x,y,q);o=closed([f(-R,0),f(-R*.5,-R*.3),f(-R*.55,-R*.8),f(0,-R*.5),f(R*.35,-R*.95),f(R*.45,-R*.3),f(R,0),f(R*.45,R*.3),f(R*.35,R*.95),f(0,R*.5),f(-R*.55,R*.8),f(-R*.5,R*.3)],3)
    s.b(o,(40,92,32),(112,160,70),sh=.55,ink=.25 if R>17 else 0,rim=R*.4,lit=.3,d=(3,5),bl=3,wob=0,bump=.3)
def ribeye(H):
    e=(750,620,715,565);s=S(H,seed=91);r=np.random.default_rng(91)
    # the sauce lies under and beside the slices
    o=closed([(250,800),(330,720),(520,760),(760,820),(1010,790),(1190,690),(1270,760),(1220,890),(1040,985),(760,1020),(480,990),(310,920)],14)
    m=s.b(o,(44,8,14),(96,20,26),sh=.2,ink=.35,rim=70,lit=.2,tex=.08,wob=5);s.li([(330,850),(440,930),(600,965)],20,(190,84,76),.5,7,m);s.li([(960,950),(1110,890),(1200,800)],14,(198,96,84),.5,5,m)
    for x,y,q in scatter(r,760,930,400,80,44):
        R=r.uniform(8,15);s.b(path([P2(x,y,q)(*z) for z in((-R,-R*.6),(R,-R*.6),(R,R*.6),(-R,R*.6),(-R,-R*.6))],28,1),(122,36,50),[(206,120,128),(186,92,104),(224,150,150)][r.integers(3)],sh=.3,ink=0,rim=5,d=(2,3),bl=2,wob=0,bump=0,clip=m)
    # six thick slices, each leaning on the next
    for k in range(6):
        x=352+156*k;y=690-52*k+(10 if k%2 else 0)+10*abs(k-2.5);rot=78-3*k;f=P2(x,y,0);p=petal(x,y,246,112,np.radians(rot),.98,r,2.7);n=len(p)
        h=cv2.convexHull(np.float32(np.concatenate([p,p+[-34,10]])))[:,0];s.b(path(np.concatenate([h,h[:1]]),240,2),(42,20,14),(96,50,32),sh=.95,ink=.5,rim=26,lit=.3,tex=.16,bump=1.,d=(8,15),bl=11)
        s.slice(p,(n//2-6,n+2),(np.cos(np.radians(rot+12)),np.sin(np.radians(rot+12))),wc=14,wf=10,pink=(198,78,84),edge=(150,84,64),tone=(.97,1.02,.95,1.03,.99,1.02)[k],shade=False);m=s.P[-1][1].astype('uint8');s.P[-1]=(s.P[-1][0],s.P[-1][1],(.5,.3,.45,.25,.4,.55)[k]);I=cv2.erode(m,np.ones((25,25),'uint8'))
        # the seam of fat that makes it a ribeye, curving between the eye and the cap
        g=P2(x,y,rot);sm=[g(-60,-92),g(-34,-30),g(-58,26),g(-36,88)];s.li(sm,17,(246,216,186),.85,2.4,I);s.li([(a+5,b+5) for a,b in sm],5,(190,120,98),.5,2,I);t=s.b(closed([g(150,-74),g(206,-50),g(216,0),g(196,40),g(168,10),g(140,-30)],9),(222,178,128),(250,226,188),sh=0,ink=.15,rim=12,lit=.14,clip=cv2.erode(m,np.ones((9,9),'uint8')))
        for _ in range(34):
            u,v=r.uniform(-.85,.8)*236,r.uniform(-.72,.72)*108;a=r.normal(.1,.5);L=r.uniform(8,32);z=lambda d:g(u+d*np.cos(a),v+d*np.sin(a));s.li([z(-L),z(0),z(L)],int(r.integers(2,7)),(250,212,194),.62,1.3,I)
    for x,y,q in scatter(r,740,560,400,190,70):s.dot(x,y,r.uniform(3,6.5),[(26,18,16),(70,52,42)][r.integers(2)],.9,.8,None,q,.8)
    for x,y,q in scatter(r,740,560,380,180,16):s.b(rock(r,x,y,r.uniform(5,9),5),(214,210,202),(255,255,252),sh=.45,ink=0,rim=4,d=(2,3),bl=2,bump=0,wob=0)
    return s,e
def salmon(H):
    e=(750,620,715,565);s=S(H,seed=92);r=np.random.default_rng(92)
    o=closed([(560,760),(660,700),(820,720),(980,760),(1060,850),(980,950),(790,990),(620,950),(540,860)],15);m=s.b(o,(226,186,124),(252,226,172),sh=.35,ink=.35,rim=50,lit=.24,tex=.05,wob=4);s.li([(620,800),(720,752),(850,770)],18,(255,250,226),.7,6,m)
    for x,y,R in((650,900,22),(716,940,15),(820,945,26),(906,905,17),(972,850,23),(930,800,13),(770,890,14),(860,850,11),(690,840,12)):s.b(E(x,y,R,R*.8),(66,116,26),(122,168,50),sh=.1,ink=0,rim=R,lit=.2,bump=0,wob=0,clip=m);s.dot(x-R*.3,y-R*.3,R*.2,(226,240,170),.9,1)
    # one even block, seared face up
    f=P2(440,560,-14);L,B,h=232,158,74;top=closed([f(-L,-B*.55),f(-L*.86,-B*.96),f(0,-B),f(L*.88,-B*.94),f(L,-B*.5),f(L,B*.5),f(L*.86,B*.95),f(0,B),f(-L*.88,B*.94),f(-L,B*.5)],9)
    hl=cv2.convexHull(np.float32(np.concatenate([top,top+[16,h+26]])))[:,0];c=s.b(path(np.concatenate([hl,hl[:1]]),260,2),(222,92,52),(250,146,104),sh=1,ink=.5,rim=50,lit=.3,tex=.08,d=(12,18),bl=13)
    for j in np.linspace(-.9,.95,11):a=f(L*j,B*.98);b=f(L*j-16,B*.98);s.li([(a[0]+4,a[1]+4),(a[0]-8,a[1]+h*.5),(b[0]+20,b[1]+h+26)],8,(255,222,196),.9,2,c)
    c=s.b(top,(160,70,30),(240,138,84),sh=0,ink=.45,rim=46,lit=.22,tex=.16,bump=1.1)
    for j in np.linspace(-.82,.86,9):s.li([f(L*j-34,-B*.96),f(L*j+14,-B*.3),f(L*j+16,B*.3),f(L*j-30,B*.96)],8,(248,204,150),.55,2.6,c)
    for _ in range(34):u,v=r.uniform(-.92,.92)*L,r.uniform(-.9,.9)*B;z=f(u,v);s.dot(z[0],z[1],r.uniform(12,36),[(112,50,20),(150,78,34),(88,40,18)][r.integers(3)],.38,7,c,r.uniform(0,90),.6)
    for u,v,q in((-112,-16,12),(0,14,-10),(112,-14,20)):
        x,y=f(u,v);R=54;k=s.b(E(x,y,R,R*.88,q),(206,104,10),(246,158,36),sh=.8,ink=.45,rim=9,lit=.24);s.b(E(x,y,R*.84,R*.74,q),(250,216,140),(254,234,184),sh=0,ink=0,rim=8,lit=0,clip=k)
        for j in range(6):a0=np.radians(q+j*60+6);a1=a0+np.radians(48);am=(a0+a1)/2;pt=lambda a,z:(x+R*z*np.cos(a),y+R*.88*z*np.sin(a));s.b(closed([pt(am,.14),pt(a0,.5),pt(a0,.68),pt(am,.76),pt(a1,.68),pt(a1,.5)],3),(234,136,22),(254,190,80),sh=.05,ink=0,rim=10,lit=.16,bump=.5,wob=0,clip=k)
    # the nest of fried gobo with roe in the middle
    cx,cy=1080,470
    for k in range(120):
        t=r.uniform(0,6.28);rr=r.uniform(.50,1.0);d=r.uniform(.7,1.5)*(1 if r.uniform()<.7 else -1);A,Bq=205*rr,160*rr;q=[(cx+A*np.cos(t+d*u)+r.normal(0,9),cy+Bq*np.sin(t+d*u)+r.normal(0,7)) for u in np.linspace(0,1,6)]
        g=r.uniform(.82,1.08);s.b(band(q,r.uniform(9,14)),tuple(int(v*g) for v in(120,66,26)),tuple(int(min(255,v*g)) for v in(226,168,94)),sh=.6,ink=.3 if k%7==0 else 0,rim=6,lit=.35,d=(3,6),bl=4,wob=0,bump=.3)
    for x,y,_ in scatter(r,cx,cy,180,140,60):s.b(E(x,y,7,4.5,r.uniform(0,180)),*[((30,24,22),(70,58,50)),((222,200,154),(252,240,210))][r.integers(2)],sh=.5,ink=0,rim=3,d=(1,3),bl=2,wob=0,bump=0)
    for x,y,_ in sorted(scatter(r,cx,cy+4,88,62,58),key=lambda z:z[1]):R=r.uniform(15,19);s.b(E(x,y,R,R*.96),(196,54,8),(252,138,36),sh=.6,ink=.3 if r.uniform()<.25 else 0,rim=R,lit=.45,d=(3,5),bl=3,wob=0,bump=0);s.dot(x-R*.35,y-R*.38,R*.24,(255,240,206),.95,1)
    # one shard of skin, and petals of pickled shallot
    f=P2(900,330,-38);c=s.b(path([f(-150,-30),f(-60,-52),f(40,-34),f(150,-50),f(162,10),f(90,44),f(-20,30),f(-130,46),f(-150,-30)],120,2.4),(54,48,48),(150,140,130),sh=.95,ink=.55,rim=18,lit=.36,tex=.2,bump=1.4,d=(8,14),bl=9)
    for j in range(9):
        for w in(-22,2,24):a=f(-126+30*j+(w%2)*9,w);s.li([(a[0]-9,a[1]+5),a,(a[0]+9,a[1]+6)],4,(222,214,202),.55,1.3,c)
    for x,y,R,q in((560,1000,62,-30),(1120,730,58,24),(470,880,54,60),(1180,820,50,-50)):
        f=P2(x,y,q);o=closed([f(-R,0),f(-R*.5,-R*.52),f(R*.3,-R*.55),f(R,0),f(R*.3,R*.34),f(-R*.5,R*.30)],8);c=s.b(o,(168,40,84),(244,168,190),sh=.75,ink=.45,rim=16,lit=.3);s.li([f(-R*.8,-R*.02),f(0,-R*.2),f(R*.8,0)],7,(254,226,232),.8,2,c);s.li([f(-R*.7,R*.1),f(0,R*.08),f(R*.7,R*.06)],4,(150,40,84),.5,1.5,c)
    return s,e
def terrine(H):
    e=(750,620,715,565);s=S(H,seed=93);r=np.random.default_rng(93)
    # pepper gel, dragged into a comma
    o=closed([(250,560),(330,430),(500,390),(650,470),(720,620),(700,780),(820,900),(1000,950),(1180,930),(1210,960),(1040,1030),(800,1030),(560,980),(360,880),(260,720)],14);m=s.b(o,(150,24,8),(216,62,24),sh=.3,ink=.4,rim=70,lit=.34,tex=.07,wob=4);s.li([(330,500),(430,432),(560,440)],20,(252,160,120),.6,7,m);s.li([(820,950),(960,990),(1120,976)],12,(250,160,120),.55,4,m)
    # paprika oil, a streak
    k=s.b(closed([(930,300),(1040,330),(1160,420),(1232,540),(1216,560),(1120,470),(1010,390),(920,340)],9),(176,58,4),(232,112,16),sh=.1,ink=.2,rim=18,lit=.3,bump=0);s.li([(980,330),(1090,390),(1180,490)],6,(255,214,140),.8,2,k)
    # the slice: round tentacles held in their own jelly
    cx,cy,A,B,h=570,650,300,252,58;o=E(cx,cy,A,B,-4,2.5,r);hl=cv2.convexHull(np.float32(np.concatenate([o,o+[10,h]])))[:,0];s.b(path(np.concatenate([hl,hl[:1]]),260,2),(106,50,54),(190,128,118),sh=1,ink=.5,rim=40,lit=.28,tex=.12,d=(12,18),bl=13)
    c=s.b(o,(120,58,44),(188,122,84),sh=0,ink=.45,rim=26,lit=.16,tex=.12)
    T=[(-170,-96,70),(-50,-150,64),(74,-128,72),(190,-72,64),(-226,10,52),(-108,10,74),(28,-10,78),(150,40,72),(238,44,42),(-186,118,62),(-60,126,72),(74,140,70),(186,140,50),(-120,-170,34),(150,-166,34),(-14,-74,30),(104,-46,28),(-24,206,40),(92,222,30)]
    for u,v,R in T:
        q=r.uniform(0,180);x,y=cx+u,cy+v*.97;g=s.b(E(x,y,R,R*.92,q,2.2,r),(78,22,46),(134,50,78),sh=.45,ink=.45 if R>60 else .2,rim=12,lit=.2,tex=.12,clip=c,d=(3,5),bl=4);s.b(E(x,y,R*.72,R*.65,q,2.2,r),(226,178,176),(250,232,216),sh=0,ink=.2,rim=R*.42,lit=.12,tex=.06,bump=.2,clip=g);s.li(E(x,y,R*.40,R*.35,q)[20:200],4,(222,176,170),.6,2,g);s.dot(x,y,R*.10,(206,150,150),.7,2,g)
        for _ in range(5):t=r.uniform(0,6.28);z=r.uniform(.1,.6);s.dot(x+R*z*np.cos(t),y+R*z*np.sin(t),r.uniform(5,12),(224,182,170),.45,3,g)
        if R>58:
            t0=r.uniform(0,6.28)
            for j in range(3):t=t0+j*.42;s.b(E(x+R*.93*np.cos(t),y+R*.86*np.sin(t),R*.17,R*.14,np.degrees(t)),(120,44,66),(240,196,192),sh=.25,ink=0,rim=5,clip=c,bump=0,wob=0)
    s.li([(cx-210,cy-150),(cx-80,cy-214),(cx+70,cy-216)],9,(255,246,230),.5,4,c)
    # lemon mascarpone, a quenelle
    f=P2(1030,690,-30);L,B=176,84;o=closed([f(-L,10),f(-L*.9,-B*.4),f(-L*.55,-B*.82),f(0,-B),f(L*.6,-B*.78),f(L*.95,-B*.28),f(L*.96,B*.26),f(L*.6,B*.76),f(0,B*.96),f(-L*.6,B*.74)],10);c=s.b(o,(232,216,184),(255,250,234),sh=.95,ink=.5,rim=60,lit=.22,tex=.04,d=(10,17),bl=12);s.li([f(-L*.8,-B*.06),f(0,-B*.2),f(L*.86,-B*.06)],10,(214,202,180),.55,5,c);s.li([f(-L*.55,-B*.5),f(0,-B*.72),f(L*.5,-B*.5)],14,(255,255,252),.8,5,c)
    for x,y,q in scatter(r,1026,684,120,48,18):s.li([P2(x,y,q)(-8,0),P2(x,y,q)(8,2)],4,(238,196,58),.95,.8,c)
    # puffed rice paper
    for x,y,q,R,w in((1000,500,-62,170,80),(1130,560,-28,160,74),(880,470,-96,140,66)):
        f=P2(x,y,q);j=lambda k:r.uniform(-k,k);o=path([f(-R,j(14)),f(-R*.7,-w+j(16)),f(-R*.2,-w*.72+j(12)),f(R*.25,-w*1.02+j(14)),f(R*.7,-w*.6+j(12)),f(R,j(18)),f(R*.62,w*.72+j(12)),f(R*.15,w*.6+j(12)),f(-R*.3,w*.95+j(12)),f(-R*.74,w*.56+j(10)),f(-R,6)],150,2);c=s.b(o,(206,200,188),(255,254,248),sh=.9,ink=.5,rim=16,lit=.3,tex=.07,bump=2.4,wob=4,d=(8,15),bl=10)
        for _ in range(26):u,v=f(r.uniform(-.85,.85)*R,r.uniform(-.7,.7)*w);z=r.uniform(8,20);s.li(E(u,v,z,z*.7,r.uniform(0,90))[10:120],3,(178,170,158),.55,1.4,c);s.dot(u-2,v-3,z*.5,(255,255,255),.5,2.5,c)
    for x,y,q in scatter(r,720,640,470,330,22):parsley(s,r,x,y,r.uniform(10,20),q)
    return s,e
def pasta(H):
    e=(750,620,715,565);s=S(H,seed=94);r=np.random.default_rng(94);cx,cy=745,650
    m=s.b(E(cx,cy+16,440,312,-4,2.2,r),(206,160,60),(244,212,122),sh=.35,ink=.2,rim=60,lit=.16,tex=.08,wob=6)
    # linguine, wound into a nest
    for k in range(210):
        rr=1.0-.80*(k/210)**.9+r.normal(0,.05);t=r.uniform(0,6.28);d=r.uniform(1.0,2.3);A,B=452*rr,322*rr;z=-46*(1-rr);q=[(cx+A*np.cos(t+d*u)+r.normal(0,10),cy+z+B*np.sin(t+d*u)+r.normal(0,8)) for u in np.linspace(0,1,8)]
        g=r.uniform(.93,1.05);w=r.uniform(17,22);c=s.b(band(q,w,n=70),tuple(int(v*g) for v in(198,146,54)),tuple(int(min(255,v*g)) for v in(250,222,140)),sh=.62,ink=.35 if k%6==0 else 0,rim=9,lit=.3,tex=.05,d=(3,7),bl=5,wob=0,bump=.2);s.li(np.array(path(q,40))[4:30]+[-2,-4],3,(255,246,200),.6,1.2,c)
    def chunk(x,y,z,q):
        s4.cube(s,r,x,y,z,q,[(252,222,92),(236,190,48),(206,152,28)],.45)
        f=P2(x,y-z*.45,q)
        for _ in range(7):a=f(r.uniform(-.55,.55)*z,r.uniform(-.3,.3)*z);s.dot(a[0],a[1],r.uniform(7,19),[(96,46,16),(132,72,24),(62,32,16)][r.integers(3)],.62,4,None,r.uniform(0,90),.55)
    for a in((420,560,56,-12),(560,800,58,14),(980,800,60,-8),(1070,600,56,20),(760,880,54,6),(380,720,50,24),(900,470,50,-16),(600,470,50,10)):chunk(*a)
    # thin coins of squash, fried to chips
    for k,(x,y,R,q) in enumerate(((560,540,104,-14),(760,470,108,8),(930,590,104,-20),(500,720,98,18),(700,640,112,-6),(880,760,106,14),(690,830,96,-12))):
        g=(.97,1.03,1.,1.05,1.02,.98,1.03)[k];T=lambda c:tuple(int(min(255,v*g)) for v in c);c=s.b(E(x,y,R,R*.78,q,2.1,r),T((120,54,10)),T((206,132,34)),sh=1.1,ink=(.55,.4,.5,.4,.55,.45,.4)[k],rim=14,lit=.3,tex=.1,bump=.8,wob=4,d=(9,17),bl=10)
        s.b(E(x-1,y-2,R*.87,R*.66,q,2.1,r),T((232,170,52)),T((254,224,112)),sh=0,ink=0,rim=34,lit=.2,tex=.08,bump=1.2,clip=c,wob=3);s.li(E(x-3,y-4,R*.92,R*.71,q)[122:212],6,(255,244,190),.85,2,c)
        s.li(E(x,y,R*.50,R*.37,q)[8:226],5,(212,146,44),.6,1.8,c)
        for j in range(8):z=np.radians(q+j*45+10);a=(x+R*.33*np.cos(z),y+R*.25*np.sin(z));s.b(E(*a,11,6,np.degrees(z)),(206,140,50),(255,240,178),sh=.3,ink=.15,rim=5,wob=0,bump=0,clip=c)
        for _ in range(4):z=r.uniform(0,6.28);s.dot(x+R*.74*np.cos(z),y+R*.57*np.sin(z),r.uniform(8,18),(168,88,20),.45,4,c)
    for x,y,q in scatter(r,750,650,350,240,20):
        f=P2(x,y,q);s.b(closed([f(-26,0),f(-8,-13),f(18,-10),f(26,0),f(18,10),f(-8,13)],6),(160,96,36),(244,210,150),sh=.8,ink=.4,rim=11,lit=.36,d=(4,7),bl=5,wob=0)
    for x,y,q in((770,610,-30),(560,560,40),(905,790,10),(660,800,-60),(1010,520,-20),(800,660,120)):
        for d,L in((-32,54),(30,50),(0,62)):
            f=P2(x,y,q+d);c=s.b(closed([f(0,0),f(L*.35,-L*.27),f(L*.75,-L*.22),f(L*1.04,0),f(L*.75,L*.22),f(L*.35,L*.27)],5),(30,92,36),(112,172,82),sh=.7,ink=.35,rim=13,lit=.34,bump=.8,d=(4,7),bl=5,wob=0);s.li([f(4,0),f(L*.9,0)],3,(190,222,150),.75,1.1,c)
    for x,y,q in scatter(r,750,650,390,280,60):s.dot(x,y,r.uniform(3,6),(28,20,16),.9,.8,None,q,.8)
    for x,y,q in scatter(r,750,640,360,250,46):f=P2(x,y,q);s.li([f(-13,0),f(0,r.uniform(-4,4)),f(13,0)],4,(255,252,240),.9,1)
    for x,y,q in scatter(r,750,640,330,230,18):f=P2(x,y,q);s.li([f(-9,0),f(9,2)],4,(250,214,50),.95,.9)
    return s,e
def risotto(H):
    e=(750,620,715,565);s,m=bowl(H,e,(222,212,194),((214,180,118),(244,222,170)),95,.90);r=np.random.default_rng(95)
    s.wash(E(600,520,340,210),(252,236,196),.5,60,m);s.wash(E(920,830,320,160),(186,142,84),.35,60,m);grains(s,r,750,648,575,445,900,(182,142,84),(252,238,206),m,.72,19)
    for x,y,q in sorted(scatter(r,750,648,560,430,330),key=lambda z:z[1]):
        R=r.uniform(19,25);g=r.uniform(.96,1.03);s.b(E(x,y,R,R*.50,q,2.3),tuple(int(v*g) for v in(204,166,106)),tuple(int(min(255,v*g)) for v in(254,242,212)),sh=.5,ink=.25 if r.uniform()<.12 else 0,rim=9,lit=.26,tex=.03,d=(2,5),bl=4,wob=0,bump=0,clip=m)
    for x0,y0,L in((420,500,150),(1060,620,150),(560,900,170),(940,420,130)):s.li([(x0-L*.5,y0+12),(x0,y0-10),(x0+L*.5,y0+8)],14,(255,246,220),.45,6,m)
    def mush(x,y,R,q,g=1.):
        f=P2(x,y,q);j=lambda k:r.uniform(-k,k)*R;T=lambda c:tuple(int(min(255,v*g)) for v in c)
        o=closed([f(-R,R*.06),f(-R*.92,-R*.34),f(-R*.5,-R*.70),f(0,-R*.80),f(R*.5,-R*.70),f(R*.92,-R*.34),f(R,R*.06),f(R*.62,R*.18),f(R*.26,R*.12),f(R*.22,R*.72),f(0,R*.82),f(-R*.22,R*.72),f(-R*.26,R*.12),f(-R*.62,R*.18)],4)
        c=s.b(o,T((84,40,18)),T((206,142,82)),sh=1,ink=.5,rim=18,lit=.3,tex=.14,bump=.9,d=(6,12),bl=8)
        s.li([f(-R*.72,R*.02),f(-R*.3,-R*.10),f(0,-R*.06),f(R*.3,-R*.10),f(R*.72,R*.02)],int(R*.16),T((96,50,28)),.75,3,c);s.b(closed([f(-R*.13,0),f(R*.13,0),f(R*.12,R*.62),f(-R*.12,R*.62)],6),T((196,140,86)),T((240,204,150)),sh=0,ink=0,rim=9,clip=c,wob=0)
        s.li([f(-R*.7,-R*.38),f(0,-R*.64),f(R*.7,-R*.38)],7,(250,214,156),.6,3,c)
        for _ in range(6):a=f(r.uniform(-.7,.7)*R,r.uniform(-.6,-.1)*R);s.dot(a[0],a[1],r.uniform(6,15),(72,32,14),.5,4,c)
    for a in((380,640,116,-30,.98),(540,440,120,16,1.06),(1100,560,116,34,1.),(1000,840,120,-22,1.04),(560,880,116,150,1.),(820,390,112,-8,1.03),(640,650,128,-34,1.08),(850,680,130,18,1.)):mush(*a)
    def asp(x,y,L,q):
        f=P2(x,y,q);w=30;c=s.b(closed([f(-L,-w*.8),f(0,-w),f(L*.5,-w*1.1),f(L*.85,-w*.66),f(L*1.06,0),f(L*.85,w*.66),f(L*.5,w*1.1),f(0,w),f(-L,w*.8)],6),(52,104,34),(138,186,86),sh=.95,ink=.5,rim=w,lit=.38,tex=.08,d=(6,12),bl=8,wob=1);s.b(E(*f(-L,0),7,w*.78,q),(156,186,110),(214,226,168),sh=0,ink=.2,rim=6,wob=0)
        for u,z in((.28,-1),(.44,1),(.56,-1),(.68,1),(.78,-1),(.9,1)):s.b(closed([f(L*u-14,z*w*.1),f(L*u+2,z*w*.8),f(L*u+26,z*w*.3),f(L*u+14,-z*w*.1)],4),(66,92,62),(150,172,112),sh=.35,ink=.25,rim=6,d=(2,3),bl=2,wob=0,bump=0,clip=c)
        s.b(closed([f(-L*.5,w*.3),f(-L*.42,-w*.5),f(-L*.24,w*.2)],3),(70,110,54),(132,164,88),sh=.2,ink=.2,rim=5,wob=0,bump=0,clip=c)
    for a in((450,760,140,-24),(700,500,146,-58),(960,720,140,-38),(740,810,140,10),(960,500,132,20)):asp(*a)
    for x,y,q in scatter(r,740,640,330,230,120):
        f=P2(x,y,q);L=r.uniform(9,24);s.b(band([f(-L,0),f(0,r.uniform(-6,6)),f(L,0)],r.uniform(5,9),n=24,s=1),(206,112,10),[(252,180,40),(255,200,76),(244,158,24)][r.integers(3)],sh=.5,ink=0,rim=4,d=(2,3),bl=2,wob=0,bump=0)
    for x,y,R in((360,500,18),(390,536,10),(1130,740,20),(1100,790,11),(820,980,18),(640,980,12),(880,360,14),(430,860,15)):s.b(E(x,y,R,R*.8),(176,140,16),(224,196,62),sh=.1,ink=0,rim=R,lit=.2,bump=0,wob=0,clip=m);s.dot(x-R*.3,y-R*.3,R*.22,(255,252,210),.95,1)
    return s,e
SC={'reverse-sear-ribeye':(ribeye,1240),'king-salmon-confit':(salmon,1240),'octopus-terrine':(terrine,1240),'squash-pasta':(pasta,1240),'mushroom-risotto':(risotto,1240)}
if __name__=='__main__':
    s4.SC.update(SC);raw='raw' in sys.argv
    for k in [a for a in sys.argv[1:] if a!='raw'] or SC:s4.go(k,raw)
