# Dashi, and the red wine and soy pan sauce.  python3 scenes10.py [name ...] [raw]
import sys,numpy as np,cv2
import scenes4 as s4
from scenes4 import P2,rock
from scenes3 import E,path,band,scatter
from scenes5 import closed
from scenes6 import T,dish,shape,shine
def dashi(H):
    s=T(H,101);r=np.random.default_rng(101);m=dish(s,(610,560,530,445),(206,196,176),((196,146,62),(236,200,124)))
    s.wash(E(520,500,290,170),(248,222,156),.55,64,m);s.wash(E(760,730,280,140),(176,122,46),.38,55,m)
    shine(s,m,[(330,470),(420,388),(560,348)],(255,240,196),26);s.li([(850,780),(930,722)],11,(255,236,186),.5,4,m)
    # two strips of dried kombu: dark, leathery, with the white bloom left on
    for pts,w in(([(1120,1010),(1240,960),(1360,985),(1470,930)],92),([(1060,1120),(1200,1090),(1330,1110),(1440,1060)],78)):
        q=path(pts,70,3);c=s.b(band(q,w,w*.86,n=70),(34,40,28),(84,92,60),sh=.95,ink=.5,rim=34,lit=.26,tex=.16,bump=.9,d=(8,13),bl=9,wob=5)
        for u in(-.28,.02,.3):s.li([tuple(np.array(p)+[6,u*w]) for p in q[6:-6:8]],6,(128,134,98),.5,2,c)
        for p in q[8:-8:7]:s.dot(p[0]+r.normal(0,10),p[1]+r.normal(0,w*.2),r.uniform(12,24),(214,212,186),.42,6,c)
    # a loose pile of katsuobushi: thin curls, pale pink and tan
    for k,(x,y,_) in enumerate(sorted([(1315+r.normal(0,62),430+r.normal(0,92),0) for _ in range(58)],key=lambda z:z[1])):
        q=r.uniform(-70,70);f=P2(x,y,q);L=r.uniform(50,88);w=r.uniform(20,36);g=r.uniform(-.5,.5)
        o=closed([f(-L,g*w),f(-L*.4,-w),f(L*.35,-w*.8+g*14),f(L,-w*.2),f(L*.55,w*.6),f(-L*.2,w*.75+g*16),f(-L*.75,w*.6)],6)
        c=s.b(o,[(176,112,84),(158,98,76),(196,138,106)][k%3],[(238,204,172),(228,182,154),(246,220,192)][k%3],sh=.6,ink=.4 if k%3==0 else 0,rim=13,lit=.3,tex=.1,bump=.4,d=(5,8),bl=6,wob=1)
        s.li([f(-L*.75,0),f(0,-w*.25),f(L*.8,-w*.1)],4,(252,234,214) if k%2 else (150,88,70),.55,1.4,c)
    return s,None,shape(s)
def pan(H):
    s=T(H,102);r=np.random.default_rng(102);m=dish(s,(640,590,560,470),(226,218,202),((36,12,10),(98,36,28)))
    s.wash(E(540,520,300,170),(140,62,44),.55,60,m);s.wash(E(820,760,260,130),(24,6,6),.5,50,m)
    for x,y,q in sorted(scatter(r,640,615,430,330,74),key=lambda z:z[1]):
        R=r.uniform(11,20);s.b(rock(r,x,y,R,6),(92,30,40),[(168,84,88),(140,58,66),(188,112,104)][r.integers(3)],sh=.35,ink=.3 if R>17 else 0,rim=R*.7,lit=.3,tex=.1,bump=.3,d=(3,4),bl=3,wob=0,clip=m)
    shine(s,m,[(330,530),(412,440),(556,392)],(240,176,150),26);s.li([(880,830),(970,764)],12,(206,126,104),.55,4,m)
    f=P2(1240,1000,-14);o=closed([f(-185,10),f(-150,-62),f(-40,-98),f(90,-84),f(160,-30),f(212,-12),f(212,14),f(160,34),f(90,84),f(-40,98),f(-150,66)],9)
    g=s.b(o,(130,52,46),(206,128,104),sh=1,ink=.5,rim=26,lit=.2,tex=.1,bump=.4,d=(9,14),bl=10,wob=1)
    for k,(z,c0,c1) in enumerate(((.86,(196,120,150),(250,226,226)),(.66,(178,84,124),(246,214,220)),(.47,(190,100,138),(252,232,232)),(.28,(170,74,116),(240,200,210)))):
        s.b(closed([f(-170*z+6*k,4),f(-140*z+6*k,-56*z),f(-30*z,-86*z),f(86*z,-72*z),f(158*z,-8),f(158*z,8),f(86*z,72*z),f(-30*z,86*z),f(-140*z+6*k,58*z)],9),c0,c1,sh=.1,ink=.15 if k%2 else 0,rim=16,lit=.12,tex=.05,bump=.2,wob=0,clip=g,d=(2,3),bl=3)
    return s,None,shape(s)
SC={'dashi':(dashi,1240),'soy-pan-sauce':(pan,1240)}
if __name__=='__main__':
    s4.SC.update(SC);raw='raw' in sys.argv
    for k in [a for a in sys.argv[1:] if a!='raw'] or SC:s4.go(k,raw)
