# Sauces and stocks: veal stock with demi-glace, peppercorn sauce, red wine sauce.  python3 scenes6.py [name ...] [raw]
import sys,numpy as np,cv2
import scenes4 as s4
from scenes4 import S,P2,rock
from scenes3 import E,path,band,scatter
from scenes5 import closed
def dish(s,e,clay,liq,wall=.9,low=.05):
    '''a stoneware bowl of sauce, drawn onto a scene that may already hold another one'''
    cx,cy,a,b=e;w=lambda k:tuple(int(min(255,v*k)) for v in clay)
    s.b(E(cx,cy,a*1.02,b*1.02),w(.90),w(1.02),sh=0,ink=.4,rim=40,lit=.14,tex=.05,bump=0,wob=0)
    s.flat(E(cx,cy+3,a*.945,b*.94),tuple(int(v*k) for v,k in zip(clay,(.86,.79,.70))),tuple(int(v*k) for v,k in zip(clay,(1.0,.96,.90))),lit=-.16,rim=110,tex=.05)
    s.li(E(cx,cy+3,a*.95,b*.945)[120:226],8,w(.62),.55,3);s.li(E(cx,cy+3,a*.955,b*.95)[10:110],8,(255,250,238),.6,2.4)
    m=s.flat(E(cx,cy+b*low,a*wall*.94,b*wall*.90),liq[0],liq[1],rim=90,lit=.06,tex=.05)
    s.li(E(cx,cy+b*low,a*wall*.935,b*wall*.895)[126:232],9,tuple(int(v*.72) for v in liq[0]),.45,5,m);s.li(E(cx,cy+b*low,a*wall*.93,b*wall*.89)[14:104],5,(255,250,226),.5,2,m);return m
def shape(s):
    '''everything that was painted, for a scene with more than one thing in it'''
    return s.cover.astype('uint8')
class T(S):
    def __init__(s,H,seed):super().__init__(H,(205,187,161),seed);s.n[:]=0;s.cover=np.zeros((s.H,s.W),'uint8')
    def b(s,*a,**k):m=super().b(*a,**k);s.cover|=m;return m
def sprig(s,r,pts,n,L,w,c0,c1,stem=(96,104,58)):
    q=path(pts,60,3);s.b(band(pts,9,5),tuple(int(v*.7) for v in stem),stem,sh=.5,ink=.2,rim=5,d=(4,7),bl=4,wob=0,bump=0)
    for k in range(n):
        i=int(4+52*k/(n-1));t=np.degrees(np.arctan2(*(q[min(i+2,59)]-q[i-2])[::-1]));z=1 if k%2 else -1;a=t+z*r.uniform(34,58);l=L*r.uniform(.8,1.15)*(1-.35*k/n);f=P2(q[i][0],q[i][1],a)
        m=s.b(closed([f(0,0),f(l*.35,-w*l),f(l*.75,-w*l*.8),f(l,0),f(l*.75,w*l*.8),f(l*.35,w*l)],4),c0,c1,sh=.55,ink=.35 if k%3==0 else 0,rim=l*w,lit=.3,tex=.08,bump=.3,d=(3,6),bl=4,wob=0);s.li([f(l*.1,0),f(l*.85,0)],3,(206,218,164),.5,1.2,m)
def shine(s,m,pts,c,w=22):s.li(pts,w,c,.5,8,m);s.li([tuple(p) for p in np.array(pts,float)[:2]*[1,1]+[8,-6]],max(6,w//3),(255,250,238),.8,2.6,m)
def bay(s,r,x,y,L,q):
    '''a dried bay leaf: long, pointed, olive and matte, with a pale rib down the middle'''
    f=P2(x,y,q);o=closed([f(-L,0),f(-L*.6,-L*.19),f(-L*.1,-L*.26),f(L*.45,-L*.20),f(L*.9,-L*.05),f(L*1.06,4),f(L*.85,L*.08),f(L*.4,L*.22),f(-L*.1,L*.25),f(-L*.6,L*.17)],5)
    m=s.b(o,(92,100,54),(150,156,98),sh=.8,ink=.5,rim=22,lit=.18,tex=.12,bump=.3,d=(7,11),bl=8,wob=2);s.li([f(-L*1.16,4),f(-L*.9,0),f(0,-4),f(L*.98,3)],7,(206,202,146),.85,1.5)
    for k in np.linspace(-.72,.66,8):
        for g in(-1,1):s.li([f(L*k,0),f(L*(k+.12),g*L*.10),f(L*(k+.26),g*L*.19)],3,(196,194,138),.6,1.2,m)
def tarragon(s,r,pts,n):
    '''long flat leaves that bend, in loose pairs. Short stiff needles read as rosemary'''
    q=path(pts,60,3);s.b(band(pts,8,4),(70,92,40),(112,136,70),sh=.5,ink=.15,rim=4,d=(4,7),bl=4,wob=0,bump=0)
    for k in range(n):
        i=int(2+56*k/(n-1));t=np.degrees(np.arctan2(*(q[min(i+2,59)]-q[max(i-2,0)])[::-1]));z=1 if k%2 else -1;l=r.uniform(150,205)*(1-.30*k/n);f=P2(q[i][0],q[i][1],t+z*r.uniform(26,64));c=z*r.uniform(.02,.16);w=r.uniform(.060,.085)
        g=lambda u,v:f(l*u,l*(v+c*u*u))
        m=s.b(closed([g(0,0),g(.3,-w),g(.62,-w*.95),g(.9,-w*.4),g(1,0),g(.9,w*.4),g(.62,w*.95),g(.3,w)],4),(46,96,34),[(128,176,84),(106,158,70),(146,188,96)][k%3],sh=.6,ink=.4 if k%3==0 else 0,rim=l*w,lit=.28,tex=.08,bump=.3,d=(4,7),bl=5,wob=0);s.li([g(.08,0),g(.5,0),g(.92,0)],3,(206,224,160),.6,1.2,m)
def stock(H):
    s=T(H,81);r=np.random.default_rng(81)
    m=dish(s,(600,560,520,440),(222,212,194),((150,84,20),(206,138,44)))
    s.wash(E(500,500,270,170),(238,184,84),.5,60,m);s.wash(E(740,730,270,140),(128,66,14),.4,55,m)
    for _ in range(18):
        x,y,z=next(scatter(r,600,585,380,300,1,.3));R=r.uniform(8,24);s.li(E(x,y,R,R*.72)[120:220],4,(255,226,150),.7,1.3,m);s.li(E(x,y,R,R*.72)[10:100],3,(120,62,14),.45,1.3,m)
    shine(s,m,[(330,470),(420,390),(560,350)],(255,226,160),26)
    s.wash(E(1080,905,330,240),(150,130,104),.0,20)
    m=dish(s,(1150,850,300,250),(206,194,172),((38,16,8),(92,44,20)),.88)
    s.wash(E(1090,820,140,80),(148,80,38),.5,34,m);shine(s,m,[(1000,800),(1060,750),(1150,728)],(236,178,120),20);s.li([(1260,930),(1310,890)],9,(214,150,96),.6,3,m)
    bay(s,r,390,1095,185,-9)
    sprig(s,r,[(1390,420),(1300,300),(1200,210),(1110,120)],17,46,.26,(52,82,44),(132,158,100),(122,104,66))
    return s,None,shape(s)
def pepper(H):
    s=T(H,82);r=np.random.default_rng(82);m=dish(s,(750,610,620,520),(214,204,186),((164,122,78),(222,188,140)))
    s.wash(E(640,540,330,200),(242,216,174),.5,70,m);s.wash(E(900,800,320,160),(150,106,64),.38,60,m)
    for x0,y0,L in((470,560,150),(700,430,170),(860,690,190),(560,790,160),(980,520,120)):s.li([(x0-L*.5,y0+14),(x0,y0-12),(x0+L*.5,y0+8)],12,(250,230,196),.45,5,m);s.li([(x0-L*.5,y0+30),(x0,y0+6),(x0+L*.5,y0+26)],9,(158,114,70),.35,5,m)
    shine(s,m,[(400,520),(490,430),(640,380)],(255,240,212),24)
    for x,y,q in sorted(scatter(r,750,650,450,330,120),key=lambda z:z[1]):
        R=r.uniform(6,19);s.b(rock(r,x,y,R,6),(26,18,14),[(70,54,42),(96,76,56),(52,40,34),(150,126,94)][r.integers(4)],sh=.6,ink=.25 if R>15 else 0,rim=R*.7,lit=.32,tex=.12,bump=.3,d=(3,5),bl=3,wob=0,clip=m)
    G=[(980,520),(560,560),(700,680),(880,780),(620,840),(1060,690),(440,690),(820,540),(760,880),(1000,860),(500,800),(690,470)]
    for x,y in G:
        R=r.uniform(27,34);g=s.b(E(x,y,R,R*.93,r.uniform(0,90),2.1,r),(66,86,34),(146,164,82),sh=.85,ink=.4 if r.uniform()<.4 else .1,rim=R,lit=.38,tex=.12,bump=.6,d=(6,9),bl=6,wob=1)
        for _ in range(3):t=r.uniform(0,6.28);s.li([(x+R*.55*np.cos(t),y+R*.5*np.sin(t)),(x+R*.1,y),(x-R*.5*np.cos(t+.7),y-R*.5*np.sin(t+.7))],3,(78,96,40),.55,1.3,g)
        s.dot(x-R*.36,y-R*.38,R*.2,(232,240,190),.85,2)
    C_=[(1010,770),(1052,742),(1040,808),(968,752),(1084,790)]+[(x,y) for x,y,_ in scatter(r,740,640,360,250,20)]
    for x,y in sorted(C_,key=lambda z:z[1]):
        R=r.uniform(19,26);q=r.uniform(-30,30);s.b(E(x,y,R,R*.66,q),(28,96,22),(104,176,58),sh=.7,ink=.35 if r.uniform()<.3 else 0,rim=6,lit=.28,d=(4,6),bl=4,wob=0,clip=m);s.b(E(x,y,R*.58,R*.36,q),(196,206,140),(222,214,164),sh=0,ink=0,rim=5,lit=-.15,wob=0,bump=0)
    return s,(750,610,620,520)
def redwine(H):
    s=T(H,83);r=np.random.default_rng(83);m=dish(s,(640,600,540,455),(220,210,192),((48,6,16),(112,20,32)))
    s.wash(E(540,540,280,160),(156,40,48),.55,60,m);s.wash(E(800,760,260,130),(38,4,12),.5,50,m)
    for x0,y0,L in((470,720,150),(700,560,170),(830,690,150),(620,830,170)):s.li([(x0-L*.5,y0+12),(x0,y0-10),(x0+L*.5,y0+8)],9,(176,66,70),.4,5,m)
    shine(s,m,[(350,530),(430,450),(570,400)],(246,178,170),26);s.li([(880,830),(960,770)],12,(214,120,116),.55,4,m)
    f=P2(1210,1000,-14);o=closed([f(-185,10),f(-150,-62),f(-40,-98),f(90,-84),f(160,-30),f(212,-12),f(212,14),f(160,34),f(90,84),f(-40,98),f(-150,66)],9)
    g=s.b(o,(130,52,46),(206,128,104),sh=1,ink=.5,rim=26,lit=.2,tex=.1,bump=.4,d=(9,14),bl=10,wob=1)
    for k,(z,c0,c1) in enumerate(((.86,(196,120,150),(250,226,226)),(.66,(178,84,124),(246,214,220)),(.47,(190,100,138),(252,232,232)),(.28,(170,74,116),(240,200,210)))):
        s.b(closed([f(-170*z+6*k,4),f(-140*z+6*k,-56*z),f(-30*z,-86*z),f(86*z,-72*z),f(158*z,-8),f(158*z,8),f(86*z,72*z),f(-30*z,86*z),f(-140*z+6*k,58*z)],9),c0,c1,sh=.1,ink=.15 if k%2 else 0,rim=16,lit=.12,tex=.05,bump=.2,wob=0,clip=g,d=(2,3),bl=3)
    for k in range(6):a=r.uniform(-30,30);s.li([f(-182,a*.3+8),f(-215,a)],4,(150,110,76),.8,1.4)
    tarragon(s,r,[(1340,690),(1330,520),(1300,360),(1250,220)],11)
    return s,None,shape(s)
SC={'veal-stock':(stock,1240),'peppercorn-sauce':(pepper,1240),'red-wine-sauce':(redwine,1240)}
if __name__=='__main__':
    s4.SC.update(SC);raw='raw' in sys.argv
    for k in [a for a in sys.argv[1:] if a!='raw'] or SC:s4.go(k,raw)
