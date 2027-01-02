# The tartare and the squash salad.
import sys,re,numpy as np,cv2
from PIL import Image
import scenes4 as s4, scenes11 as s11
from scenes3 import E,scatter,path
from scenes4 import P2
ST=sys.argv[1]
src=open('scenes11.py').read().split("if __name__=='__main__':")[0]
def sub(a,b,n=None):
    global src
    c=src.count(a);assert c and (n is None or c==n),(c,a[:70]);src=src.replace(a,b)
# quieter for all four: calmer reds, rounder corners, weaker fibres and highlights, no hard black pepper, real-looking pine nuts
sub("RED=[(184,70,72),(196,82,82),(170,58,64),(208,100,96),(156,50,56),(216,118,110),(178,64,62),(146,46,54)]","RED=[(172,80,76),(182,92,86),(160,70,68),(192,106,98),(150,62,62),(198,118,108),(168,76,70),(142,60,60)]")
sub("2,k(c,.66) if r.random()<.6 else (236,160,150),.62,.6,m)","2,k(c,.72) if r.random()<.6 else (222,158,146),.42,1.,m)")
sub("(255,214,204),.8,.7,m)","(246,206,194),.5,1.2,m)")
sub("(250,222,208),.85,.7,m)","(240,210,194),.6,1.1,m)")
sub("k(c,.42),k(c,.56),sh=.62","k(c,.55),k(c,.68),sh=.45")
sub("36,.7),k(c,.84)","36,1.5),k(c,.88)")
sub("(30,20,18),.92,.6","(62,44,38),.7,1.2");sub("(34,26,20),.9,.6","(70,54,38),.65,1.2")
sub("290,80):s.dot","290,46):s.dot")
sub("(206,156,88),(248,218,160),sh=.6","(192,142,82),(232,196,138),sh=.45")
# a little of D: an uneven edge, no bare rim, olive greens, a deeper yolk, curls of zucchini
sub("s.b(E(cx,cy+34,a*1.0,b*1.0,0,2.2,r)","s.b(E(cx,cy+20,a*.86,b*.90,0,2.2,r)")
sub("if d<1.0+r.uniform(-.05,.07):","th=np.arctan2(Y-cy,X-cx)\n            if d<1.0+.06*np.sin(3*th+.6)+.05*np.sin(7*th+2)+r.uniform(-.05,.05):")
sub("u=r.random();z=r.uniform(15,20)","u=r.random()*(.8 if ((X-cx)/a)**2+((Y-cy)/b)**2>.86 else 1);z=r.uniform(16,22)")
sub("(84,112,36),(176,190,92)","(92,104,40),(172,176,96)");sub("(58,88,26),.9","(74,88,34),.8");sub("(58,70,24),(122,132,58)","(70,72,30),(126,126,64)")
sub("(214,98,8),(255,172,30)","(208,86,8),(252,152,26)")
sub("    x,y,A,B=yk;","""    for _ in range(9):   # a few broken pencil lines where the meat folds
        t0=r.uniform(0,6.28);R0=r.uniform(.5,.86);x0,y0=cx+a*R0*np.cos(t0),cy+10+b*R0*np.sin(t0)
        if ((x0-yk[0])/220)**2+((y0-yk[1])/175)**2<1:continue
        q0=r.uniform(-.6,.6);L0=r.uniform(26,50);s.li([(x0-L0*np.cos(q0),y0-L0*np.sin(q0)),(x0-L0*.3,y0+r.uniform(-9,9)),(x0+L0*.3,y0+r.uniform(-9,9)),(x0+L0*np.cos(q0),y0+L0*np.sin(q0))],5,(74,30,30),.62,1.3)
    x,y,A,B=yk;""")
sub("E(750,640,400,318,0,2.2,r),(150,120,30),(196,164,58)","E(750,640,372,296,0,2.2,r),(150,118,34),(190,154,58)")
sub("    for x,y,R,q in((662,404,58,-34)","""    def curl(P0,w,g=1):   # a shaving of zucchini: pale, with the skin as a thin green edge
        P1=path(P0,70,3);m=s.b(band(P1,w,w*.6),(206,206,118),(248,246,196),sh=.7,ink=.3,rim=w*.5,lit=.22,d=(6,10),bl=6);d0=np.gradient(P1,axis=0);d0/=np.hypot(*d0.T)[:,None]+1e-6;nr=np.stack([-d0[:,1],d0[:,0]],1);h0=np.linspace(w,w*.6,len(P1))[:,None]/2
        s.li(P1+nr*h0*.84,6,(58,122,44),.9,1.,m);s.li(P1-nr*h0*.5,3,(214,204,120),.6,1.,m);s.li(P1+nr*h0*.1,2,(226,220,146),.6,1.,m)
    curl([(300,700),(318,640),(372,612),(428,640),(430,700),(388,726),(360,696)],34);curl([(1080,452),(1150,470),(1188,530),(1160,590),(1106,584),(1098,540)],32);curl([(640,930),(700,972),(778,972),(812,930),(786,892),(744,902)],32)
    for x,y,R,q in((662,404,58,-34)""")
sub("range(34):\n        p=f(r.uniform(-.9,.8)*L","range(44):\n        p=f(r.uniform(-.9,.8)*L")
ns={'__name__':'x'};exec(compile(src,'s','exec'),ns)
CF=dict(A=dict(k=26,sm=2.2,ms=(10,20),keep=.4,fine=0,ln=0,sat=.98),B=dict(k=30,sm=1.7,ms=(8,15),keep=.35,fine=0,ln=.35,sat=1.),C=dict(k=32,sm=1.7,ms=(8,15),keep=.35,fine=0,ln=.3,sat=1.04))
def over(k,name):
    from PIL import Image
    s=ns['SC'][name][0](1240);s=s[0];g=(np.clip(s.o,0,1)[...,::-1]*255).astype('f4');n=cv2.GaussianBlur((s.n>.5).astype('f4'),(0,0),1.6)
    i=Image.open(f'out/y-{name}.webp').convert('RGBA');W,h=i.size;a=np.asarray(i).astype('f4').copy();o=cv2.resize(g,(W,h),interpolation=cv2.INTER_AREA);m=cv2.resize(n,(W,h),interpolation=cv2.INTER_AREA)
    yy,xx=np.mgrid[:h,:W].astype('f4')
    if k=='C':   # clear in front and around the middle, fading out to soft
        f=np.exp(-(((xx-.48*W)/(.27*W))**2+((yy-.60*h)/(.25*h))**2));w=(m*(.14+.44*f))[...,None]
    else:w=(m*dict(A=.10,B=.28)[k])[...,None]
    o=cv2.GaussianBlur(o,(0,0),.8);a[...,:3]=a[...,:3]*(1-w)+o*w;return Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA')
if ST in CF:
    import os;os.makedirs('out',exist_ok=True)
    s4.CF.clear();s4.CF.update({**dict(med=9,up=60,dn=70,br=2,pc=99.3),**CF[ST]});s4.SC.update(ns['SC'])
    for n in('tartare','squash-salad'):s4.go(n,0);over(ST,n).save(f'out/{ST}_{n}.webp',quality=84,method=6)
