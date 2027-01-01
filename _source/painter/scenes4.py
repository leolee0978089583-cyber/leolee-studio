# Ten plates redrawn richer: rounded light, mottled colour, uneven shapes, warm stoneware, food bigger on the plate.
import sys,numpy as np,cv2
from scipy import ndimage as nd
from scenes import petal,closed,rgb
import p2,scenes2,scenes3 as s3
from scenes3 import E,path,band,scatter,W
class S(s3.S):
    def __init__(s,H,base=(248,243,232),seed=1):
        super().__init__(H,base);r=np.random.default_rng(seed);N=lambda k:cv2.resize(r.standard_normal((int(H/k)+4,int(W/k)+4)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)
        s.N=[N(46),N(15),N(6),N(70)];s.wr=r
    def b(s,p,c0,c1,sh=.5,ink=.4,lit=.20,d=(7,12),bl=8,pw=.8,rim=60,soft=1.1,clip=None,tex=.10,bump=.5,wob=2.,hue=.5):
        p=np.asarray(p,float)
        if wob and len(p)>30:
            j=nd.gaussian_filter1d(s.wr.normal(0,1,(len(p),2)),max(3,len(p)/40),axis=0,mode='wrap');p=p+j/(j.std()+1e-6)*wob
        x0,y0,x1,y1=s.roi(p);sl=(slice(y0,y1),slice(x0,x1));o=s.o[sl]
        if x1-x0<4 or y1-y0<4:return np.zeros((s.H,s.W),'uint8')
        m=cv2.fillPoly(np.zeros((y1-y0,x1-x0),'uint8'),[np.int32((p-[x0,y0])*8)],1,cv2.LINE_8,3)
        if clip is not None:m=m&clip[sl]
        if sh:
            a=cv2.dilate(m,np.ones((5,5),'uint8')).astype('f4');z=0
            for q,bb,k in((1.,bl,.75),(.35,bl*.35,.6)):z=np.maximum(z,cv2.GaussianBlur(cv2.warpAffine(a,np.float32([[1,0,d[0]*q],[0,1,d[1]*q]]),(m.shape[1],m.shape[0])),(0,0),max(bb,1))*k*sh*1.35)
            z=np.clip(z*(s.n[sl]>.5),0,.9)[...,None];o=o*(1-z)+o*np.array([.34,.34,.42],'f4')*z
        dt=cv2.distanceTransform(m,cv2.DIST_L2,5);R=min(max(dt.max(),1),rim);t=np.clip(dt/R,0,1);h=np.sqrt(np.clip(1-(1-t)**2,0,1))*R
        if bump:h=h+(s.N[1][sl]*.9+s.N[2][sl]*.35)*bump*min(R/16,2.2)
        h=cv2.GaussianBlur(h.astype('f4'),(0,0),max(1.1,R/16));gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8
        l=np.clip((gx*.5+gy*.86),-1,1);yy,xx=np.mgrid[y0:y1,x0:x1].astype('f4');ct=(p.min(0)+p.max(0))/2;sz=np.maximum((p.max(0)-p.min(0))/2,1);l=l*1.15-.45*((xx-ct[0])/sz[0]*.5+(yy-ct[1])/sz[1]*.85)
        t=t[...,None]**pw;c=rgb(c0)*(1-t)+rgb(c1)*t;c=c*(1+lit*l[...,None])*(1+tex*(s.N[0][sl]*.55+s.N[1][sl]*.4+s.N[2][sl]*.2))[...,None];c=c+tex*hue*s.N[3][sl][...,None]*np.array([-.16,-.01,.13],'f4')*c
        k=cv2.GaussianBlur(m.astype('f4'),(0,0),soft)[...,None];s.o[sl]=o*(1-k)+np.clip(c,0,1)*k
        f=np.zeros((s.H,s.W),'uint8');f[sl]=m;s.add(p,f,ink);return f
    def flat(s,p,c0,c1,rim=60,lit=.1,ink=0,sh=0,**k):return s.b(p,c0,c1,sh=sh,ink=ink,rim=rim,lit=lit,soft=1.6,tex=k.get('tex',.04),bump=k.get('bump',0),wob=0,clip=k.get('clip'))
    def wash(s,p,c,a,bl,clip=None):
        m=cv2.GaussianBlur(s.fill(p).astype('f4'),(0,0),bl)*a
        if clip is not None:m=m*cv2.GaussianBlur(clip.astype('f4'),(0,0),1)
        m=m[...,None];s.o=s.o*(1-m)+rgb(c)*m
def bowl(H,e,clay,liq,seed=1,wall=.9,low=.05):
    s=S(H,seed=seed);s.n[:]=0;cx,cy,a,b=e;w=lambda k:tuple(int(min(255,v*k)) for v in clay)
    s.flat(E(cx,cy,a*1.02,b*1.02),w(.96),w(1.02),lit=.10,tex=.05);m=s.flat(E(cx,cy+3,a*.945,b*.94),tuple(int(v*k) for v,k in zip(clay,(.86,.79,.70))),tuple(int(v*k) for v,k in zip(clay,(1.0,.96,.90))),lit=-.16,rim=110,tex=.05)
    s.li(E(cx,cy+3,a*.95,b*.945)[120:226],9,w(.62),.55,3);s.li(E(cx,cy+3,a*.955,b*.95)[10:110],8,(255,250,238),.6,2.4)
    q=E(cx,cy+b*low,a*wall*.94,b*wall*.90);m=s.flat(q,liq[0],liq[1],rim=90,lit=.06,tex=.05);s.li(E(cx,cy+b*low,a*wall*.935,b*wall*.895)[126:232],10,tuple(int(v*.72) for v in liq[0]),.45,5,m);s.li(E(cx,cy+b*low,a*wall*.93,b*wall*.89)[14:104],6,(255,250,226),.55,2,m);return s,m
def P2(x,y,q):
    a=np.radians(q);return lambda u,v:(x+u*np.cos(a)-v*np.sin(a),y+u*np.sin(a)+v*np.cos(a))
def grains(s,r,cx,cy,a,b,n,c0,c1,m,k=.85,R=15,lo=0):
    for x,y,q in scatter(r,cx,cy,a,b,n,lo):
        q=q*1.;s.dot(x+4,y+5,R*1.02,c0,.5*k,2.2,m,q,.46);g=r.uniform(.96,1.02);s.dot(x,y,R*r.uniform(.85,1.1),tuple(min(255,int(v*g)) for v in c1),k,1.,m,q,.42);z=np.radians(q);s.dot(x-3,y-3,R*.5,(255,253,244),.5*k,1.4,m,q,.3)
def rock(r,x,y,R,n=7,f=.8):
    t=np.sort(r.uniform(0,2*np.pi,n)+0);t=np.linspace(0,2*np.pi,n,endpoint=False)+r.uniform(-.3,.3,n);return path([(x+R*r.uniform(.72,1.12)*np.cos(z),y+R*f*r.uniform(.72,1.12)*np.sin(z)) for z in list(t)+[t[0]]],44,1.3)
def cube(s,r,x,y,z,q,cols,ink=.4):
    f=P2(x,y,q);T=[f(-z,-z*.45),f(0,-z*.9),f(z,-z*.45),f(0,0)];A=[f(-z,-z*.45),f(0,0),f(0,z*.9),f(-z,z*.45)];B=[f(0,0),f(z,-z*.45),f(z,z*.45),f(0,z*.9)]
    s.b(path([f(-z,-z*.45),f(0,-z*.9),f(z,-z*.45),f(z,z*.45),f(0,z*.9),f(-z,z*.45),f(-z,-z*.45)],70,2),cols[2],cols[2],sh=.7,ink=ink,wob=1)
    for P_,c in((T,cols[0]),(A,cols[1]),(B,cols[2])):s.b(path(P_+P_[:1],48,1.6),tuple(int(v*.94) for v in c),c,sh=0,ink=0,rim=10,lit=.12,wob=.6,soft=1.6)
    s.li([f(-z*.55,-z*.5),f(0,-z*.72),f(z*.3,-z*.6)],max(3,int(z*.14)),(255,240,196),.55,1.6)
# ---------------------------------------------------------------- the ten
def ochazuke(H):
    e=(750,620,695,565);s,m=bowl(H,e,(214,202,178),((172,140,76),(212,186,120)),4);r=np.random.default_rng(4)
    for x,y,_ in scatter(r,750,645,560,430,22,.84):s.dot(x,y,r.uniform(5,11),(226,220,158),.6,1.2,m)
    q=s.b(E(752,660,440,335,-4,2.5,r),(196,184,150),(240,232,210),sh=.45,ink=0,rim=110,tex=.06,wob=6);grains(s,r,752,658,428,324,620,(176,160,126),(246,240,222),q,.8,17)
    # six torched slices, shingled
    for k in range(6):
        x=440+104*k;y=560-26*np.sin(k*.62)+(8 if k%2 else 0);rot=14-3*k;f=P2(x,y,rot);h,w=178,82
        o=closed([f(-w*.72,-h*.92),f(0,-h*1.02),f(w*.74,-h*.9),f(w,-h*.45),f(w*.96,h*.35),f(w*.6,h*.93),f(-w*.1,h*1.02),f(-w*.8,h*.84),f(-w,h*.3),f(-w*.97,-h*.5)],11)
        c=s.b(o,(188,84,48),(232,132,86),sh=.85,ink=[.5,.3,.45,.25,.4,.55][k],rim=30,lit=.24,d=(-9,12),bl=10,tex=.08)
        for j in np.linspace(-.78,.82,8):
            g=j+r.uniform(-.03,.03);s.li([f(-w*1.02,h*g-26),f(-w*.35,h*g+14),f(w*.1,h*g+20),f(w*.55,h*g+6),f(w*1.04,h*g-30)],int(r.integers(6,11)),(248,206,172),.8,1.8,c)
        for _ in range(16):
            u,v=r.uniform(-.8,.8)*w,-h+abs(r.normal(0,.42))*h;z=f(u,v);s.dot(z[0],z[1],r.uniform(11,30),[(112,50,26),(150,78,36),(70,34,22)][r.integers(3)],.42,6,c,rot+r.uniform(-20,20),.55)
        s.li([f(-w*.6,-h*.95),f(0,-h*1.0),f(w*.65,-h*.92)],9,(74,36,22),.6,3,c)
    u=s.b(closed([(1032,742),(1078,716),(1130,730),(1152,778),(1126,824),(1072,830),(1030,798)],9),(108,26,36),(178,62,64),sh=.8,ink=.55,rim=40,lit=.34,tex=.14,bump=1.2);s.dot(1074,752,13,(236,150,140),.7,3,u)
    for g in([(1052,742),(1078,772),(1074,812)],[(1102,734),(1098,774),(1120,808)],[(1046,786),(1082,790),(1130,774)]):s.li(g,5,(82,18,30),.55,2,u)
    for k in range(15):
        x,y=470+r.normal(0,62),872+r.normal(0,26);f=P2(x,y,r.uniform(-46,40));L=r.uniform(62,104);m2=s.strip([f(-L,r.uniform(-14,14)),f(0,r.uniform(-16,16)),f(L,r.uniform(-14,14))],13,(18,26,22),(44,58,46),ink=.35 if k%3==0 else 0,sh=.6);s.li([f(-L*.7,-3),f(L*.5,-3)],3,(112,128,104),.4,1,m2)
    for x,y,q_,R in[(842,850,-16,78),(932,892,12,70),(890,826,40,56)]:
        f=P2(x,y,q_);c=s.b(path([f(-R,-20),f(-R*.3,-30),f(R*.7,-22),f(R,4),f(R*.5,26),f(-R*.6,24),f(-R,-20)],80,2),(64,50,42),(142,122,100),sh=.75,ink=.5,rim=14,lit=.3,tex=.2)
        for j in np.linspace(-.7,.7,6):s.li([f(R*j,-22),f(R*j+8,0),f(R*j,20)],4,(206,194,172),.55,1.3,c)
    for x,y,_ in scatter(r,760,690,360,210,46):s.dot(x+2,y+3,8,(120,96,60),.5,1.2,None,_,.6);s.dot(x,y,7,(238,216,170),.95,.8,None,_,.6)
    for x,y,q_ in scatter(r,700,800,260,90,16):f=P2(x,y,q_);s.b(E(x,y,14,10,q_),(70,118,48),(140,178,92),sh=.5,ink=.25,rim=8);s.dot(x,y,5,(214,226,168),.9,.9,None,q_,.7)
    return s,e
def raspberry(s,r,x,y,R,q):
    s.b(E(x,y,R,R*.86,q,2.2,r),(84,10,28),(140,24,46),sh=.8,ink=.35,rim=R)
    for ring,n in((.74,10),(.40,6),(.05,1)):
        for j in range(n):
            t=j*2*np.pi/n+ring*3;u,v=x+R*ring*np.cos(t),y+R*.84*ring*np.sin(t);g=r.uniform(.9,1.1);s.b(E(u,v,R*.235,R*.22,r.uniform(0,90)),(int(120*g),18,40),(int(206*g),60,80),sh=.45,ink=.3 if r.uniform()<.25 else 0,rim=R*.2,lit=.4,d=(2,4),bl=2,wob=.5,bump=.1);s.dot(u-R*.07,v-R*.08,R*.055,(252,196,200),.8,1.)
def vanilla(H):
    e=(750,620,670,560);s,m=bowl(H,e,(222,210,188),((236,210,168),(250,236,212)),6);r=np.random.default_rng(6)
    grains(s,r,750,648,540,430,760,(216,184,140),(254,244,226),m,.55,17)
    for x,y,q in scatter(r,750,645,520,410,110):s.dot(x,y,r.uniform(2,3.4),(70,46,28),.9,.6,m)
    c=s.b(closed([(330,640),(372,520),(470,452),(590,470),(672,560),(690,690),(640,800),(540,852),(420,826),(346,748)],13),(122,16,36),(168,38,58),sh=.25,ink=.3,rim=60,lit=.12,tex=.10,wob=5)
    s.wash(closed([(300,640),(360,490),(480,420),(610,440),(700,560),(715,700),(650,830),(530,880),(400,850),(316,760)],13),(214,92,104),.30,16,m);s.o=s.o
    c=s.b(closed([(330,640),(372,520),(470,452),(590,470),(672,560),(690,690),(640,800),(540,852),(420,826),(346,748)],13),(122,16,36),(168,38,58),sh=0,ink=.35,rim=60,lit=.12,tex=.10,wob=0);s.li([(390,560),(470,500),(560,505)],12,(240,160,168),.5,5,c)
    for x,y,R,q in[(430,600,62,10),(560,560,66,-20),(500,700,70,15),(610,680,60,40),(420,742,56,-10),(570,790,54,0)]:raspberry(s,r,x,y,R,q)
    L=sorted([(900+r.normal(0,118),650+r.normal(0,96),r.uniform(12,40)) for _ in range(190)],key=lambda z:z[1]+z[2]*.4)
    for x,y,R in L:g=r.uniform(.84,1.08);s.b(rock(r,x,y,R),tuple(int(v*g) for v in(146,88,40)),tuple(int(min(255,v*g)) for v in(222,170,98)),sh=.75,ink=.4 if R>28 and r.uniform()<.5 else 0,rim=R*.7,lit=.3,tex=.16,bump=1.,d=(4,8),bl=5)
    return s,e
def calamari(H):
    e=(750,620,715,565);s=S(H,seed=8);r=np.random.default_rng(8)
    sw=closed([(196,760),(250,600),(420,500),(660,470),(900,392),(1120,352),(1262,420),(1240,560),(1120,700),(930,800),(660,890),(400,900)],16);s.wash(sw,(196,186,92),.55,12);m=s.b(sw,(112,128,46),(122,146,58),sh=0,ink=0,lit=.05,rim=60,tex=.16,wob=9)
    for x,y,q in scatter(r,730,640,520,240,520):s.b(rock(r,x,y,r.uniform(5,13),6),(38,74,28),[(72,116,46),(96,138,58),(54,96,38),(150,164,82)][r.integers(4)],sh=.35,ink=0,rim=5,d=(2,3),bl=2,bump=0,clip=m,wob=0)
    for x,y,q in scatter(r,740,640,480,200,26):s.b(rock(r,x,y,r.uniform(6,10),5),(140,24,20),(206,60,44),sh=.4,ink=0,rim=5,d=(2,3),bl=2,clip=m,wob=0)
    for x,y,q in scatter(r,740,650,540,250,40):s.dot(x,y,r.uniform(6,18),(232,222,140),.5,2.4,m,q,.6)
    R_=[(880,500,104,14),(300,664,104,-16),(1006,596,98,24),(470,560,112,-24),(660,536,108,6),(430,752,112,10),(820,640,116,-14),(620,706,120,18),(980,736,96,-6),(780,812,108,12),(570,856,94,-20)]
    for k,(x,y,R,q) in enumerate(sorted(R_,key=lambda z:z[1])):
        sq=.74;h=34;o=E(x,y,R,R*sq,q,2.25,r);hull=cv2.convexHull(np.float32(np.concatenate([o,o+[4,h]])))[:,0];c=s.b(path(np.concatenate([hull,hull[:1]]),200,2),(168,122,78),(226,200,164),sh=.9,ink=[.5,.35,.45][k%3],rim=26,lit=.28,d=(9,15),bl=10,tex=.12)
        for _ in range(12):t=r.uniform(.1,3.0);s.dot(x+R*.97*np.cos(t),y+h*.7+R*sq*np.sin(t),r.uniform(12,28),[(92,46,22),(64,32,18),(150,90,44)][r.integers(3)],.6,4.5,c,90,.6)
        c=s.b(o,(222,196,158),(250,240,218),sh=0,ink=.4 if k%2 else .2,rim=22,lit=.2,tex=.07)
        for _ in range(15):t=r.uniform(0,6.28);z=r.uniform(.82,1.0);s.dot(x+R*z*np.cos(t),y+R*sq*z*np.sin(t),r.uniform(9,24),[(120,66,30),(172,110,58),(80,40,20)][r.integers(3)],.5,4.2,c,np.degrees(t)+90,.5)
        hl=s.b(E(x+3,y+2,R*.69,R*sq*.66,q+6,2.1,r),(150,110,72),(196,164,124),sh=0,ink=.3,rim=14,lit=-.3,tex=.12);fl=s.fill(E(x+3,y+2+h*.75,R*.66,R*sq*.62,q+6))&hl;s.put(fl*.96,rgb((62,78,32)),3.);s.dot(x,y+R*.28,R*.34,(104,124,50),.5,9,hl,q,.5)
        for a,b_,z in scatter(r,x+2,y+R*.24,R*.46,R*sq*.34,16):s.b(rock(r,a,b_,r.uniform(5,11),6),(44,80,30),[(112,150,64),(74,112,44),(150,160,80)][r.integers(3)],sh=.3,ink=0,rim=4,d=(2,3),bl=2,bump=0,wob=0,clip=fl.astype('uint8'))
    for (x,y),n in(((1000,410),7),((1108,452),7),((1050,366),5)):
        for j in range(n):
            t=-3.0+3.3*j/(n-1)+r.uniform(-.2,.2);L=r.uniform(96,158);q=[(x,y),(x+L*.5*np.cos(t)+r.uniform(-18,18),y+L*.42*np.sin(t)),(x+L*np.cos(t+.4),y+L*.75*np.sin(t+.4)),(x+L*np.cos(t+1.1),y+L*.62*np.sin(t+1.1)),(x+L*.78*np.cos(t+1.5),y+L*.48*np.sin(t+1.5))]
            c=s.b(band(q,46,13),(118,62,26),(214,150,80),sh=.8,ink=.45 if j%2 else .25,rim=16,lit=.34,tex=.2,bump=1.6,wob=3)
            for z in path(q,13)[1:-1]:s.dot(z[0]+r.uniform(-7,7),z[1]+r.uniform(-7,7),r.uniform(4,9),[(244,212,150),(96,48,22)][r.integers(2)],.65,1.4,c)
    c0=(1130,866);h=cv2.convexHull(np.float32(np.concatenate([E(*c0,136,112,-8),E(c0[0]+6,c0[1]+30,124,98,-8)])))[:,0];s.b(path(np.concatenate([h,h[:1]]),220,2),(176,126,26),(232,184,60),sh=.9,ink=.5,rim=34,lit=.25)
    s.b(E(c0[0]-1,c0[1]-3,124,101,-8),(238,220,162),(250,240,206),sh=0,ink=.2,rim=12,lit=.05)
    for j in range(9):
        a=j*2*np.pi/9+.2;w=.30;f=lambda R,z:(c0[0]-1+R*np.cos(z),c0[1]-3+R*.82*np.sin(z));c=s.b(closed([f(16,a),f(62,a-w*.82),f(102,a-w),f(108,a),f(102,a+w),f(62,a+w*.82)],6),(176,112,34),(232,182,74),sh=.15,ink=.2,rim=18,lit=.22,tex=.18,bump=1.)
        for _ in range(5):z=f(r.uniform(34,98),a+r.uniform(-.22,.22));s.dot(z[0],z[1],r.uniform(8,20),(104,54,20),.45,5,c,np.degrees(a),.5)
    return s,e
def mug(H):
    s=S(H,(205,187,161),7);r=np.random.default_rng(7);x0,x1,yt,yb=360,930,150,1130
    hp=[(916,350),(1060,322),(1176,420),(1180,620),(1100,770),(906,800)];hd=band(hp,70,64,160,9);s.b(hd,(150,142,132),(214,208,196),sh=0,ink=0,rim=28,lit=.3,tex=.05);q=path(hp,160,9);s.li(q+[-8,-13],12,(255,253,246),.8,2.4);s.li(q+[8,15],9,(122,112,106),.5,3)
    s.X+=[hd[6:70],hd[92:150],hd[172:250],hd[268:312]]
    lf=path([(x0,yt),(x0+6,640),(x0+34,yb-50)],90);rt=path([(x1,yt),(x1-6,640),(x1-34,yb-50)],90);bt=np.stack([np.linspace(x0+34,x1-34,60),yb-50+58*np.sin(np.linspace(0,np.pi,60))],1)
    s.b(np.concatenate([lf,bt,rt[::-1]]),(176,170,160),(226,220,208),sh=0,ink=0,rim=34,lit=.06,tex=.04,wob=0)
    i=22;yl=330;w=np.concatenate([path([(x0+i,yl),(x0+i+6,640),(x0+i+36,yb-84)],90),np.stack([np.linspace(x0+i+36,x1-i-36,60),yb-84+46*np.sin(np.linspace(0,np.pi,60))],1),path([(x1-i,yl),(x1-i-6,640),(x1-i-36,yb-84)],90)[::-1]])
    m=s.b(w,(142,34,44),(84,14,26),sh=0,ink=0,rim=170,lit=.04,tex=.12,wob=0,pw=.7);k=np.clip((s.yy-830)/240,0,1)[...,None]*m[...,None]*.45;s.o=s.o*(1-k)+rgb((158,40,46))*k
    s.li([(x0+66,400),(x0+72,660),(x0+98,960)],30,(206,104,104),.42,10,m);s.li([(x0+62,420),(x0+66,600)],9,(250,214,206),.6,3,m);s.li([(x1-74,470),(x1-84,820)],20,(182,70,76),.38,8,m)
    s.b(E(645,yt,285,56),(168,162,150),(208,202,190),sh=0,ink=0,rim=30,lit=-.2,tex=.03,wob=0);s.li(E(645,yt,272,49)[8:112],8,(255,253,246),.8,2)
    c=s.b(E(645,yl,263,52),(96,22,32),(132,36,48),sh=0,ink=0,lit=.2,rim=40,wob=0);s.li(E(645,yl,252,45)[126:230],6,(214,120,116),.6,2,c)
    # a strip of orange peel, twisted over the rim
    pk=[(560,352),(650,318),(752,262),(846,178),(884,98),(836,62),(784,92),(802,152)];pl=band(pk,84,58,170,7);c=s.b(pl,(190,84,18),(240,144,46),sh=.55,ink=.55,rim=30,lit=.34,tex=.12,bump=1.3,wob=3);z=path(pk,170,7);s.li(z[10:100]+[22,16],22,(250,222,164),.85,3.5,c);s.li(z[104:166]+[-14,8],16,(250,220,160),.7,3,c)
    for a,b_,_ in scatter(r,740,190,190,170,150):s.dot(a,b_,r.uniform(2,3.6),(176,76,18),.6,.8,c)
    # the whole spices, strained out of the pot, lie beside the cup
    for pts,wd in(([(1000,1090),(1160,1040),(1330,960)],62),([(1046,1150),(1200,1116),(1380,1058)],56)):
        c=s.b(band(pts,wd),(84,42,20),(168,102,56),sh=.6,ink=.5,rim=22,lit=.32,tex=.2,bump=1.2);z=path(pts,60);s.li(z+[2,5],9,(58,28,14),.7,2,c);s.li(z-[0,wd*.28],6,(214,150,94),.6,2,c);s.li(z+[0,wd*.3],4,(64,32,16),.5,1.4,c);s.b(E(*pts[-1],13,wd*.48,-22),(54,26,14),(112,62,34),sh=0,ink=.4,rim=8)
    for cx,cy,R,a0 in((1290,800,92,.1),(1130,930,62,.5)):
        for j in range(8):
            t=j*np.pi/4+a0;f=P2(cx+R*.56*np.cos(t),cy+R*.46*np.sin(t),np.degrees(np.arctan2(.82*np.sin(t),np.cos(t))));c=s.b(closed([f(-R*.46,0),f(-R*.1,-R*.21),f(R*.3,-R*.16),f(R*.56,0),f(R*.3,R*.16),f(-R*.1,R*.21)],8),(62,30,16),(148,88,46),sh=.6,ink=.4,rim=12,lit=.34,tex=.16);s.b(E(*f(R*.04,0),R*.17,R*.085,f and np.degrees(np.arctan2(.82*np.sin(t),np.cos(t)))),(92,42,16),(196,122,62),sh=.2,ink=.2,rim=5,lit=.5)
        s.b(E(cx,cy,R*.15,R*.13),(70,36,20),(140,84,48),sh=.3,ink=.3,rim=8)
    for x,y,q in((1012,1020,30),(1240,905,-40),(1400,880,70)):f=P2(x,y,q);s.strip([f(-26,0),f(14,0)],9,(64,34,20),(128,78,46),ink=.3,sh=.5);s.b(E(*f(20,0),11,10),(70,38,22),(146,92,54),sh=.4,ink=.3,rim=8)
    s.X+=[lf[3:60],lf[68:],rt[8:40],rt[50:],bt[4:54],E(645,yt,285,56)[6:120],E(645,yt,285,56)[136:232]];return s,None,(s.n>0).astype('uint8')
def wellington(H):
    e=(750,620,715,565);s=S(H,seed=12);r=np.random.default_rng(12)
    c=s.b(closed([(160,800),(210,690),(330,640),(480,690),(640,860),(860,960),(900,1030),(700,1060),(420,1040),(240,960)],15),(44,18,12),(92,42,24),sh=.15,ink=.3,lit=.25,rim=40,tex=.1,wob=7);s.li([(214,780),(260,716),(340,686),(420,706)],18,(206,138,98),.55,7,c);s.li([(560,1000),(690,1022),(800,1016)],12,(186,116,78),.5,5,c)
    def slab(x,y,a,b,h,rot,sd):
        o=E(x,y,a,b,rot,2.7,r);q=o+np.array([h,-h*.46]);hl=cv2.convexHull(np.float32(np.concatenate([o,q])))[:,0];m=s.b(path(np.concatenate([hl,hl[:1]]),260,2),(122,62,20),(216,144,62),sh=.9,ink=.5,rim=70,lit=.34,tex=.16,bump=1.,d=(10,18),bl=12)
        for k in range(-7,9):
            s.li([(x+k*66-70,y-b*1.35),(x+k*66+h,y+20)],10,(92,42,12),.6,2.4,m);s.li([(x+k*66-62,y-b*1.35),(x+k*66+h+8,y+20)],6,(248,196,112),.5,2.4,m);s.li([(x+k*66+h+40,y-b*1.5),(x+k*66-40,y)],10,(92,42,12),.5,2.4,m)
        s.b(o,(110,54,18),(206,132,58),sh=0,ink=.55,rim=22,lit=.2,tex=.16)
        for z,cc in((.975,(236,186,110)),(.95,(150,86,32)),(.925,(244,206,140))):s.li(np.concatenate([E(x,y,a*z,b*z,rot,2.7)]*1)[int(r.integers(0,40)):int(r.integers(170,238))],5,cc,.75,1.6)
        s.b(E(x,y,a*.90,b*.885,rot,2.6,r),(206,162,98),(232,200,142),sh=0,ink=0,rim=9,lit=0);d=s.b(E(x,y,a*.865,b*.85,rot,2.6,r),(40,26,18),(82,54,36),sh=.1,ink=.3,rim=36,lit=.1,tex=.25,bump=1.6)
        for u,v,z in scatter(r,x,y,a*.85,b*.84,230,.70):s.b(rock(r,u,v,r.uniform(5,12),6),(44,28,20),[(128,90,60),(96,62,40),(154,114,78),(70,44,30)][r.integers(4)],sh=.35,ink=0,rim=5,d=(2,3),bl=2,clip=d,bump=0,wob=0)
        s.b(E(x,y,a*.70,b*.68,rot,2.5,r),(206,164,110),(212,172,122),sh=.15,ink=0,rim=8,lit=0);m=s.b(E(x,y,a*.675,b*.652,rot,2.45,r),(132,82,62),(190,88,84),sh=.35,ink=.4,rim=62,lit=.14,tex=.13,bump=.7,pw=.55)
        f=P2(x,y,rot+8)
        for _ in range(64):
            u,v=r.uniform(-.56,.56)*a,r.uniform(-.52,.52)*b;L=r.uniform(16,46);s.li([f(u-L,v-5),f(u,v+4),f(u+L,v-4)],int(r.integers(2,6)),[(226,140,128),(150,58,60),(236,168,150)][r.integers(3)],.4,1.8,m)
        s.wash(E(x-a*.14,y-b*.16,a*.30,b*.22,rot),(232,140,130),.30,26,m)
    slab(900,430,282,216,110,-7,1);slab(676,690,322,250,70,-5,2)
    return s,e
def banana(H):
    e=(750,620,715,565);s=S(H,seed=14);r=np.random.default_rng(14)
    def sl(x,y,w,h,q,i,dp):
        M=lambda P:[P2(x,y,q)(u,v) for u,v in P];o=[(-w*.80,h),(-w*.86,h*.72),(-w*.93,-h*.05),(-w*1.0,-h*.42),(-w*.95,-h*.62),(-w*.70,-h*.80),(-w*.42,-h*1.0),(-w*.14,-h*1.10),(w*.04,-h*1.03),(w*.26,-h*1.09),(w*.55,-h*.93),(w*.86,-h*.72),(w*.99,-h*.50),(w*.95,-h*.1),(w*.87,h*.72),(w*.80,h),(0,h*1.03)];O=closed(M(o),10)
        hl=np.concatenate([O,np.array(closed(M([(u+dp,v-dp*.42) for u,v in o]),10))]);hu=cv2.convexHull(np.float32(hl))[:,0];c=s.b(path(np.concatenate([hu,hu[:1]]),260,2),(52,24,12),(120,64,28),sh=.9,ink=.45,rim=50,lit=.35,tex=.2,bump=1.5,d=(10,18),bl=13)
        m=s.b(O,(84,40,18),(196,142,82),sh=0,ink=i,rim=40,lit=.12,pw=.5,tex=.10,bump=1.1)
        for u,v,z in scatter(r,0,-h*.05,w*.86,h*.9,330):p=M([(u,v)])[0];R=r.uniform(3,10);s.dot(p[0]+1,p[1]+2,R,(112,66,34),.55,1.2,m,z,.6);s.dot(p[0]-R*.5,p[1]-R*.5,R*.7,(232,190,130),.5,1.6,m,z,.6)
        for _ in range(50):u,v=r.uniform(-.8,.8)*w,r.uniform(-.8,.85)*h;t=r.uniform(-.7,.7);p=M([(u-15*np.cos(t),v-15*np.sin(t)),(u,v+4),(u+15*np.cos(t),v+15*np.sin(t))]);s.li(p,3,(72,38,20),.6,1.,m)
        for u,v,R in[(-.52,-.34,46),(.26,-.48,54),(.60,.06,44),(-.10,.10,56),(-.60,.42,48),(.24,.56,52),(-.20,-.70,40),(.58,.64,38),(-.26,.70,36)]:
            p=M([(u*w,v*h)])[0];s.b(rock(r,p[0],p[1],R,8,.72),(98,54,26),(150,92,48),sh=.35,ink=.45,rim=8,tex=.15,bump=.6);k=s.b(rock(r,p[0]-1,p[1]-1,R*.78,8,.70),(206,158,98),(236,204,152),sh=0,ink=0,rim=12,tex=.12,bump=.8,lit=.2);s.li([(p[0]-R*.5,p[1]+3),(p[0],p[1]-6),(p[0]+R*.5,p[1]+5)],4,(146,92,50),.6,1.3,k)
        for u in np.linspace(-.86,.90,19):
            v=-h*np.interp(u,[-1,-.7,-.42,-.14,.04,.26,.55,.86,1],[.5,.82,1.0,1.08,1.03,1.08,.94,.74,.5])+r.uniform(-16,18);p=M([(u*w+r.uniform(-14,40),v-r.uniform(0,16))])[0];R=r.uniform(17,38);g=r.uniform(.8,1.1);s.b(rock(r,p[0],p[1],R,7,.74),tuple(int(z*g) for z in(84,44,20)),tuple(int(min(255,z*g)) for z in(188,128,72)),sh=.65,ink=.45 if R>27 else 0,rim=R*.6,lit=.36,tex=.18,bump=1.2,d=(3,7),bl=5)
        for _ in range(120):u=r.uniform(-.92,.95);v=-h*np.interp(u,[-1,-.7,-.14,.26,.55,1],[.5,.82,1.06,1.06,.93,.5]);p=M([(u*w+r.uniform(-8,44),v+r.uniform(-34,16))])[0];s.dot(p[0],p[1],r.uniform(3,6),[(250,232,194),(150,92,48)][r.integers(2)],.85,.9,None,r.uniform(0,90),.8)
    sl(936,500,296,272,11,.45,74);sl(576,668,330,300,-6,.55,62)
    for x,y,R in[(1090,920,50),(1180,870,38),(1000,980,34),(1130,990,28)]:s.b(rock(r,x,y,R,8,.74),(98,54,26),(206,150,92),sh=.8,ink=.5,rim=R*.6,lit=.34,tex=.18,bump=1.4)
    for x,y,_ in scatter(r,1080,930,170,76,60):s.b(rock(r,x,y,r.uniform(3,9),6),(110,62,28),(206,146,84),ink=0,sh=.5,d=(2,4),bl=2,wob=0,bump=0)
    return s,e
def wagyu(H):
    e=(750,620,715,565);s=S(H,seed=16);r=np.random.default_rng(16);I=[]
    for g,(cx,tp) in enumerate(((352,'A'),(750,'B'),(1148,'C'))):
        for k in range(5):
            y=350+128*k+(0 if g==1 else 22);x=cx+(-16,14,-6,18,-10)[k]+(g-1)*8*k*-1;p=petal(x,y,146,92,np.radians((-7,5,-3,6,-5)[k]+(g-1)*-5),.94,r,2.9);n=len(p)
            s.slice(p,(n//2+8,n-8),(np.cos(.35),np.sin(.35)),wc=15,wf=9,pink=(192,88,82),edge=(150,84,62),tone=(.98,1.02,.96,1.03,1.0)[k]);m=s.P[-1][1].astype('uint8');s.P[-1]=(s.P[-1][0],s.P[-1][1],(.5,.3,.42,.25,.55)[k]);I=cv2.erode(m,np.ones((27,27),'uint8'))
            for _ in range(26):   # fine fat
                u,v=x+r.uniform(-.8,.8)*146,y+r.uniform(-.7,.7)*92;a=r.normal(.35,.35);L=r.uniform(8,30);s.li([(u-L*np.cos(a),v-L*np.sin(a)),(u+r.uniform(-5,5),v+r.uniform(-5,5)),(u+L*np.cos(a),v+L*np.sin(a))],int(r.integers(2,6)),(250,212,196),.62,1.3,I)
            if tp=='A':
                for a,b,q in scatter(r,x,y,112,54,34):s.b(rock(r,a,b,r.uniform(3,7),5),(20,14,12),(74,58,48),sh=.5,ink=0,rim=3,d=(2,3),bl=1.5,bump=0,wob=0)
                f=P2(x+r.uniform(-20,20),y+4,r.uniform(-40,30));s.li([f(-58,6),f(0,-4),f(56,4)],5,(92,72,42),.95)
                for j in np.linspace(-.9,.95,8):
                    for z in(-1,1):q=f(56*j,z*11);s.b(E(*q,13,6,(40 if z>0 else -40)+r.uniform(-14,14)),(52,84,42),(126,154,92),sh=.55,ink=.25,rim=5,d=(2,4),bl=2)
            if tp=='B':
                c=s.b(closed([(x-112,y-26),(x-60,y-56),(x+10,y-50),(x+78,y-58),(x+116,y-20),(x+98,y+30),(x+40,y+22),(x+6,y+52),(x-44,y+28),(x-96,y+34)],8)+r.normal(0,2,2),(104,50,18),(182,106,42),sh=.45,ink=.3,rim=22,lit=.34,tex=.2,bump=1.5,wob=5)
                for a,b,q in scatter(r,x,y,104,42,22):s.dot(a,b,r.uniform(8,24),[(54,24,12),(214,140,62),(84,38,16)][r.integers(3)],.5,4,c,q,.55)
                s.li([(x-74,y-32),(x-20,y-38),(x+40,y-40)],6,(252,216,150),.65,2.2,c)
            if tp=='C':
                for a,b,q in sorted([z for z in scatter(r,x,y-2,66,34,44)],key=lambda z:z[1]):R=r.uniform(8,13);s.b(path([P2(a,b,q)(*z) for z in((-R,-R*.6),(R,-R*.6),(R,R*.6),(-R,R*.6),(-R,-R*.6))],28,1),(184,96,112),[(240,204,206),(222,158,170),(248,226,222)][r.integers(3)],sh=.55,ink=.3 if r.uniform()<.2 else 0,rim=5,d=(2,4),bl=2,wob=0,bump=0)
                s.li([(x+84,y-20),(x+92,y-10)],6,(255,255,250),.9,1);
    return s,e
def danbing(H):
    e=(750,640,712,565);s=S(H,seed=17);r=np.random.default_rng(17)
    for i,(x,y) in enumerate([(1112,402),(918,474),(724,546),(530,618),(336,690)]):
        R=138;o=E(x,y,R*.76,R*1.04,-14,2.35,r);h=cv2.convexHull(np.float32(np.concatenate([o,o+[96,-34]])))[:,0];m=s.b(path(np.concatenate([h,h[:1]]),240,2),(140,78,24),(230,172,84),sh=.9,ink=[.5,.35,.45,.3,.55][i],rim=60,lit=.34,tex=.16,bump=1.3,d=(9,16),bl=11)
        for u,v,q in scatter(r,x+80,y-26,92,120,26):s.dot(u,v,r.uniform(8,26),[(124,62,20),(96,46,16),(246,204,124)][r.integers(3)],.5,3.6,m,q,.6)
        s.b(o,(166,98,34),(236,186,92),sh=0,ink=.45 if i%2 else .3,rim=18,lit=.2,tex=.12)
        for z,cc in((.93,(250,224,150)),(.87,(176,112,44)),(.82,(250,222,142))):s.li(E(x,y,R*.76*z,R*1.04*z,-14,2.35)[int(r.integers(0,60)):int(r.integers(160,238))],6,cc,.7,2)
        k=.77;c=s.b(E(x,y,R*.76*k,R*1.04*k,-14,2.35,r),(206,188,154),(250,244,228),sh=.3,ink=.3,rim=34,lit=.16,tex=.07,bump=1.8)
        for dx,dy,q in[(20,-62,-60),(-34,-6,50),(28,30,-40),(-6,-84,10),(10,70,70),(-30,54,20)]:
            f=P2(x+dx,y+dy,q);L=r.uniform(32,46);lf=s.b(closed([f(-L,0),f(-L*.4,-9),f(0,-14),f(L*.3,-8),f(L*.62,-15),f(L,0),f(L*.62,13),f(L*.3,7),f(0,13),f(-L*.4,7)],6),(36,76,30),(104,148,66),sh=.55,ink=.35,rim=9,lit=.3,tex=.12);s.li([f(-L*.9,0),f(L*.8,0)],3,(176,200,128),.7,1,lf)
        for dx,dy,q in[(-14,-46,20),(16,0,-30),(-12,46,10)]:
            t=s.b(E(x+dx,y+dy,40,31,q,2.3,r),(142,20,18),(206,58,42),sh=.7,ink=.45,rim=22,lit=.34,tex=.1);f=P2(x+dx,y+dy,q);s.b(E(*f(2,2),24,17,q),(222,104,60),(236,140,84),sh=0,ink=0,rim=10,lit=-.1,clip=t)
            for a in range(5):z=f(15*np.cos(a*1.26),10*np.sin(a*1.26));s.dot(z[0],z[1],4.5,(250,220,150),.95,.8,None,q,.7)
            s.dot(x+dx-14,y+dy-13,7,(255,206,184),.8,2)
        for u,v,_ in scatter(r,x,y,70,96,12):s.dot(u,v,r.uniform(2.5,4.5),(28,20,18),.9,.7)
    c=(1060,922);s.b(E(c[0]+3,c[1]+14,174,136),(150,140,124),(196,186,168),sh=.9,ink=.5,rim=20,tex=.05);s.b(E(*c,172,132),(214,204,186),(238,230,214),sh=0,ink=.3,rim=18,tex=.04);s.b(E(c[0],c[1]+4,140,104),(186,176,158),(206,196,178),sh=0,ink=0,lit=-.2,rim=20,tex=.03)
    k=s.b(E(c[0],c[1]+10,128,92,0,2,r),(112,16,12),(182,40,26),sh=.2,ink=.35,lit=.3,rim=54,tex=.10,bump=1.6);s.li([(986,900),(1030,874),(1090,876)],15,(244,150,120),.65,6,k);s.li([(1100,964),(1136,944)],9,(236,120,92),.5,4,k)
    return s,e
def coffee(H):
    s=S(H,(205,187,161),18);r=np.random.default_rng(18);yt,yb=110,1150;L=lambda y:452+50*(y-yt)/(yb-yt);Rr=lambda y:1048-50*(y-yt)/(yb-yt)
    lf=path([(L(yt),yt),(L(yb),yb)],90);R_=path([(Rr(yt),yt),(Rr(yb),yb)],90);bt=np.stack([np.linspace(L(yb),Rr(yb),60),yb+36*np.sin(np.linspace(0,np.pi,60))],1)
    s.b(np.concatenate([E(750,yt,298,48)[120:],R_,bt[::-1],lf[::-1]]),(168,160,148),(222,214,200),sh=0,ink=0,rim=34,lit=.06,tex=.04,wob=0)
    y0,y1=250,1080;t=np.linspace(0,1,80);i=24;p=np.concatenate([np.stack([L(y0+(y1-y0)*t)+i,y0+(y1-y0)*t],1),np.stack([np.linspace(L(y1)+i,Rr(y1)-i,40),y1+24*np.sin(np.linspace(0,np.pi,40))],1),np.stack([Rr(y1+(y0-y1)*t)-i,y1+(y0-y1)*t],1)])
    m=s.b(p,(116,58,22),(70,32,14),sh=0,ink=0,rim=150,lit=.0,tex=.10,wob=0,pw=.7);k=np.clip((s.yy-620)/460,0,1)[...,None]**1.3*m[...,None]*.72;s.o=s.o*(1-k)+rgb((190,108,36))*k
    def ice(x,y,z,q,top=0):
        f=P2(x,y,q);o=path([f(-z,-z*.5),f(0,-z*.96),f(z,-z*.5),f(z,z*.5),f(0,z*.98),f(-z,z*.5),f(-z,-z*.5)],150,1.2);cl=None if top else m
        x0_,y0_,x1_,y1_=int(x-z),int(max(y-z,0)),int(x+z),int(min(y+z,H));g=np.array([150,88,40]) if y<700 else np.array([196,122,52]);mx=lambda k,w=(255,246,226):tuple(int(v) for v in np.clip(g*(1-k)+np.array(w)*k,0,255))
        s.b(o,mx(.30),mx(.34),sh=.6,ink=.45,rim=20,lit=.1,tex=.06,bump=0,d=(6,12),bl=9,clip=cl,wob=0)
        for P_,k in(([f(-z*.97,-z*.49),f(0,-z*.93),f(z*.97,-z*.49),f(0,-z*.05)],.62),([f(-z*.97,-z*.44),f(-z*.03,0),f(-z*.03,z*.93),f(-z*.97,z*.46)],.36),([f(z*.03,0),f(z*.97,-z*.44),f(z*.97,z*.46),f(z*.03,z*.93)],.15)):
            c=s.b(path(P_+P_[:1],80,1.),mx(k+.10),mx(k-.06),sh=0,ink=0,rim=z*.5,lit=.10,tex=.10,bump=0,soft=1.6,wob=0,clip=cl)
            for _ in range(3):a_=r.uniform(-.5,.5);s.li([f(a_*z,r.uniform(-.5,.5)*z),f(a_*z+r.uniform(-20,20),r.uniform(-.5,.7)*z)],int(r.integers(3,8)),(255,250,236),.35,3,c)
        for P_ in([f(-z*.95,-z*.48),f(0,-z*.04),f(z*.95,-z*.48)],[f(0,-z*.02),f(0,z*.94)]):s.li(path(P_,50,1),6,(255,252,240),.75,1.6,cl)
        s.li(path([f(-z*.9,-z*.52),f(-z*.05,-z*.9)],20,1),7,(255,254,248),.8,1.8,cl);s.X+=[path([f(0,-z*.02),f(z*.9,-z*.46)],30,1),path([f(0,z*.1),f(0,z*.8)],24,1)]
    for a in[(600,900,104,8),(880,940,100,-12),(742,760,112,4),(930,700,104,14),(570,660,106,-10)]:ice(*a)
    for a in[(770,520,116,10),(580,420,112,-8),(912,440,112,-6)]:ice(*a)
    sf=s.b(E(750,y0,274,42),(104,54,22),(166,98,42),sh=0,ink=0,lit=.2,rim=30,wob=0);s.li(E(750,y0,262,35)[126:232],6,(232,180,112),.65,2,sf)
    for a in[(620,268,84,6),(850,262,88,-10)]:ice(*a,top=.06)
    for x,y,q in scatter(r,750,256,226,26,26):z=r.uniform(14,27);s.b(E(x,y,z,z*.42,q*.35-26,2.2),(214,162,40),(250,222,112),sh=.6,ink=.35,rim=8,lit=.3);s.dot(x-4,y-3,5,(255,250,214),.9,1)
    for x,y,q in scatter(r,750,600,230,330,18):z=r.uniform(12,20);s.b(E(x,y,z,z*.44,q,2.2),(196,140,36),(246,210,98),sh=.4,ink=.25,rim=7,lit=.3)
    s.li([(500,330),(512,640),(534,1000)],26,(255,246,224),.34,9);s.li([(492,300),(500,520)],9,(255,254,246),.75,3);s.li([(1000,360),(986,820)],14,(255,240,210),.3,6);s.li(E(750,yt,284,40)[8:112],9,(255,254,246),.8,2.2);s.li([(540,1118),(750,1152),(960,1118)],14,(255,250,238),.6,5)
    s.X+=[lf[3:34],lf[44:84],R_[6:52],R_[60:],bt[5:52],E(750,yt,298,48)[6:128],E(750,yt,298,48)[144:230]];return s,None,(s.n>0).astype('uint8')
def applepie(H):
    e=(750,620,670,560);s,m=bowl(H,e,(222,210,188),((234,206,160),(250,234,206)),19);r=np.random.default_rng(19)
    grains(s,r,750,648,540,430,760,(214,180,132),(254,242,220),m,.6,17)
    g=closed([(430,600),(500,452),(660,396),(850,404),(1010,480),(1068,610),(1020,760),(880,850),(690,868),(520,800),(440,710)],13);s.wash(g*1.05-[37,32],(214,150,74),.35,16,m);c=s.b(g,(124,60,16),(190,112,40),sh=.25,ink=.3,rim=46,lit=.2,tex=.14,wob=6)
    L=sorted([(x,y) for x,y,_ in scatter(r,752,636,258,186,30,.12)],key=lambda z:z[1])
    for x,y in L:
        w=r.uniform(.88,1.08);col=[tuple(int(min(255,v*w)) for v in q) for q in(((252,226,146),(222,166,74),(176,106,36)),((244,206,112),(208,144,54),(160,92,30)),((250,234,170),(230,186,98),(190,126,48)))[r.integers(3)]];cube(s,r,x,y,r.uniform(50,64),r.uniform(-30,30),col,.45 if r.uniform()<.5 else .15)
    for x,y,q in scatter(r,752,628,250,180,90):s.dot(x,y,r.uniform(2,4.5),(104,52,20),.7,.8,None,q,.7)
    Q=sorted([(940+r.normal(0,74),520+r.normal(0,62),r.uniform(9,30)) for _ in range(70)],key=lambda z:z[1])
    for x,y,R in Q:w=r.uniform(.84,1.1);s.b(rock(r,x,y,R),tuple(int(v*w) for v in(128,74,32)),tuple(int(min(255,v*w)) for v in(222,166,96)),sh=.75,ink=.35 if R>20 and r.uniform()<.4 else 0,rim=R*.7,lit=.32,tex=.16,bump=1.,d=(3,7),bl=4)
    return s,e
SC={'salmon-ochazuke':(ochazuke,1240),'koji-calamari':(calamari,1240),'vanilla-rice-pudding':(vanilla,1240),'mulled-zinfandel':(mug,1240),'beef-wellington':(wellington,1240),'brown-butter-banana-bread':(banana,1240),'wagyu-three-ways':(wagyu,1240),'goat-cheese-danbing':(danbing,1240),'sicilian-coffee':(coffee,1240),'rice-pudding':(applepie,1240)}
CF=dict(k=34,sm=1.4,med=9,up=60,dn=70,ms=(6,11),keep=.3,fine=1,ln=.5,sat=1.0,br=2,pc=99.3)
def go(k,raw=0):
    fn,H=SC[k];z=fn(H);s,e=z[:2];o=np.clip(s.o,0,1).astype('f4');L=s.ink()
    if raw:
        b=(o*255).astype('uint8').copy();cv2.polylines(b,[np.int32(q) for q in L],False,(20,30,50),3,cv2.LINE_AA);cv2.imwrite(f'out/raw_{k}.png',b);return
    nm='y-'+k;p2.OV[nm]=CF;scenes2.SC2[nm]=lambda f,n:(o,s.n,L);kw={}
    if e is None:m=z[2];kw['shape']=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),'uint8')).astype('f4'),(0,0),1.2)
    p2.draw(o,e or (750,600,600,500),s.n,nm,**kw)
if __name__=='__main__':
    raw='raw' in sys.argv
    for k in [a for a in sys.argv[1:] if a!='raw'] or SC:go(k,raw)
