# Maitake akadashi and toasted rice pudding with warm apple.  python3 scenes9.py [name ...] [raw]
import sys,numpy as np,cv2
import scenes4 as s4
from scenes4 import S,bowl,P2,rock,grains
from scenes3 import E,path,band,scatter
from scenes5 import closed,walnut
def maitake(H):
    e=(750,620,715,565);s,m=bowl(H,e,(70,54,50),((66,24,16),(122,50,28)),111,.92);r=np.random.default_rng(111)
    s.wash(E(560,420,330,170),(160,74,40),.45,60,m);s.wash(E(980,860,300,150),(48,16,12),.4,55,m)
    for x0,y0,L in((330,800,170),(1190,450,150),(700,1040,210),(390,380,150),(1120,930,140)):s.li([(x0-L*.5,y0+12),(x0,y0-8),(x0+L*.5,y0+8)],8,(214,140,96),.5,4,m)
    # basil oil, in drops on the soup
    for x,y,R in((300,560,30),(262,660,18),(340,690,24),(310,880,30),(420,960,20),(540,1010,30),(400,860,13),(690,1060,18),(860,1040,30),(990,1000,20),(1110,900,32),(1200,800,20),(1230,660,30),(1180,560,15),(1190,420,26),(1080,330,20),(930,250,28),(790,222,16),(640,240,26),(490,290,20),(390,380,28),(300,450,15),(1020,950,11),(1150,730,12),(360,780,11)):
        R*=1.18;o=closed([(x+R*k*np.cos(z),y+R*.66*k*np.sin(z)) for z,k in zip(np.radians(np.arange(7)*360/7),r.uniform(.90,1.10,7))],12);c=s.b(o,(70,118,26),(104,152,40),sh=0,ink=0,rim=7,lit=.06,bump=0,wob=0,clip=m);s.li([(x-R*.55,y-R*.22),(x-R*.1,y-R*.40),(x+R*.35,y-R*.32)],max(3,int(R*.13)),(206,226,128),.65,1.8,c);s.li([(x-R*.5,y+R*.36),(x,y+R*.5),(x+R*.5,y+R*.34)],3,(44,84,18),.5,1.5,c)
    # one big cluster, pressed: fans growing out from the middle, dark and crisp at the edge
    cx,cy=752,606
    def fan(a,d0,L,w,g):
        t=np.radians(a);bx,by=cx,cy;f=P2(bx,by,a);k=r.uniform(.78,1.16,9);u=np.linspace(-1,1,9);C=lambda c:tuple(int(np.clip(v*g,0,255)) for v in c)
        rimp=[f(L*(1-.34*abs(v)**1.7)*q,w*v*(1+.05*np.sin(5*v))) for v,q in zip(u,k)]
        o=closed([f(0,-w*.20)]+[f(L*.45,-w*.66)]+rimp+[f(L*.45,w*.66)]+[f(0,w*.20)],5)
        c=s.b(o,C((112,70,36)),C((222,174,114)),sh=1.05,ink=.5 if r.uniform()<.5 else .15,rim=26,lit=.34,tex=.15,bump=1.1,d=(8,13),bl=9,wob=3)
        for v in np.linspace(-.7,.7,5):s.li([f(L*.10,w*v*.25),f(L*.5,w*v*.66),f(L*.84*(1-.3*abs(v)),w*v*.94)],9,C((250,220,172)) if r.uniform()<.5 else C((104,64,34)),.62,2.2,c)
        for q,z,al in((.92,24,.66),(.99,14,.85)):s.li([f(L*(1-.34*abs(v)**1.7)*kk*q,w*v*.97) for v,kk in zip(u,k)],z,(62,34,18),al,3.2,c)
        s.li([f(L*.62*(1-.3*abs(v)),w*v*.7) for v in np.linspace(-.6,.2,5)],7,C((250,224,178)),.55,3,c)
    # a torn cluster: pale stems underneath, then four uneven clumps that lean their own way
    for a,L in((-98,262),(4,300),(84,262),(176,296)):
        f=P2(cx,cy,a);s.b(band([f(40,0),f(L*.6,r.uniform(-14,14)),f(L,0)],46,26,n=40),(188,150,104),(244,224,184),sh=.9,ink=.3,rim=18,lit=.3,d=(7,11),bl=8)
    K=[]
    for x,y,lean,spread,n,z in((650,540,-146,150,7,1.42),(850,530,-46,150,7,1.46),(858,672,32,150,6,1.40),(664,680,140,150,7,1.42),(752,596,-80,360,9,1.12)):
        for j in range(n):
            u=r.uniform(-.5,.5);a=lean+spread*u;d=r.uniform(-10,80)*z*(1.1 if n<9 else .6);K.append((x+d*np.cos(np.radians(a)),y+d*.8*np.sin(np.radians(a)),a,r.uniform(92,158)*z,r.uniform(44,84)*z,r.uniform(.70,1.16),n==9))
    for x,y,a,L,w,g,top in sorted(K,key=lambda q:(q[6],q[1]+.35*q[3]*np.sin(np.radians(q[2])))):cx,cy=x,y;fan(a,0,L,w,g)
    cx,cy=752,606
    # green onion tops and black pepper
    for x,y,q in sorted(list(scatter(r,750,600,300,230,20))+list(scatter(r,750,640,500,390,16,.75)),key=lambda z:z[1]):
        R=r.uniform(15,23);s.b(E(x,y,R*1.3,R*.62,q),(40,106,34),(130,188,80),sh=.7,ink=.3 if r.uniform()<.35 else 0,rim=6,lit=.3,d=(3,6),bl=4,wob=0);s.b(E(x,y,R*.82,R*.30,q),(64,112,44),(104,150,66),sh=0,ink=0,rim=5,lit=-.1,wob=0,bump=0)
    for x,y,q in scatter(r,750,620,330,260,44):s.b(rock(r,x,y,r.uniform(3,6),5),(30,20,16),(70,52,40),sh=.3,ink=0,rim=3,d=(1,2),bl=1.5,bump=0,wob=0)
    return s,e
def pudding(H):
    e=(750,620,715,565);s,m=bowl(H,e,(196,176,150),((236,216,172),(253,242,214)),112,.9);r=np.random.default_rng(112)
    # a loose, creamy pudding you can see the rice in
    for _ in range(40):
        x,y,z=next(scatter(r,750,645,540,420,1));L=r.uniform(40,90);t=np.radians(r.uniform(-25,25));s.li([(x-L*np.cos(t),y-L*np.sin(t)),(x,y-10),(x+L*np.cos(t),y+L*np.sin(t))],12,(255,251,236),.45,6,m);s.li([(x-L*np.cos(t),y-L*np.sin(t)+18),(x,y+8),(x+L*np.cos(t),y+L*np.sin(t)+18)],9,(214,188,140),.25,6,m)
    grains(s,r,750,645,560,440,620,(214,184,132),(255,248,228),m,.55,23)
    for x,y,q in sorted(scatter(r,750,648,560,440,330,.0),key=lambda z:z[1]):
        L=r.uniform(32,40);c=s.b(E(x,y,L,r.uniform(13,16),q,2.3),(232,206,154),(254,246,224),sh=.34,ink=0,rim=11,lit=.24,d=(4,8),bl=5,wob=1,bump=0,clip=m);f=P2(x,y,q);s.li([f(-L*.6,-4),f(L*.5,-5)],6,(255,252,240),.6,2,c)
    for x0,y0 in((420,380),(760,300),(1080,350),(1180,620),(1060,960),(760,960),(450,860),(330,620)):
        s.wash(E(x0,y0,120,76),(206,160,106),.30,26,m)
        for _ in range(46):x,y=x0+r.normal(0,80),y0+r.normal(0,50);s.dot(x,y,r.uniform(3.4,7),[(150,96,52),(112,68,36),(184,130,78)][r.integers(3)],r.uniform(.6,.9),1,m,r.uniform(0,180),.6)
    # warm apple, off centre, in its glaze
    cx,cy=660,590
    cx+=6;c=s.b(closed([(cx-262,cy+30),(cx-214,cy-112),(cx-60,cy-186),(cx+120,cy-172),(cx+248,cy-72),(cx+272,cy+70),(cx+180,cy+176),(cx+6,cy+214),(cx-160,cy+172)],14),(176,104,36),(224,154,66),sh=.35,ink=.2,rim=40,lit=.24,tex=.12,bump=1.4,wob=7)
    s.li([(cx-200,cy+20),(cx-160,cy-80),(cx-50,cy-146)],14,(255,222,154),.55,5,c)
    for u,v,q in sorted(((-150,-50,-30),(-36,-116,34),(96,-104,-8),(186,-6,30),(-70,8,10),(52,-14,-36),(-160,84,18),(-22,112,-10),(110,96,8),(206,112,-16)),key=lambda z:z[1]):
        g=r.uniform(.94,1.05);C=lambda z:tuple(int(min(255,w*g)) for w in z);z=r.uniform(64,74);x,y=cx+u*.98,cy+v;f=P2(x,y,q)
        s4.cube(s,r,x,y,z,q,(C((255,238,178)),C((240,196,112)),C((212,150,70))),.45)
        s.li([f(-z,-z*.45),f(0,0),f(z,-z*.45)],7,(176,104,40),.65,2.6);s.li([f(0,2),f(0,z*.86)],7,(168,98,38),.5,2.6);s.li([f(-z*.96,z*.42),f(0,z*.86),f(z*.96,z*.42)],12,(150,84,30),.55,4);s.li([f(-z*.5,-z*.46),f(0,-z*.66),f(z*.3,-z*.55)],10,(255,252,226),.85,2.6)
    # toasted walnuts, chopped
    for x,y,R,q in((1010,420,40,20),(1085,500,48,-30),(1000,560,34,60),(1120,620,40,10),(1040,690,46,-50),(1130,770,34,30),(960,800,44,15),(870,900,38,-20),(1030,860,32,70),(960,330,34,-15),(1180,560,26,0),(1075,590,24,40),(740,930,30,10),(1000,760,22,50),(1190,690,24,20)):
        walnut(s,r,x,y,R*1.34,q) if R>37 else s.b(rock(r,x,y,R*.9,7,.8),(126,76,36),(226,176,110),sh=.8,ink=.4,rim=R*.5,lit=.34,tex=.15,bump=1.3,d=(5,8),bl=6,wob=2)
    return s,e
SC={'maitake-akadashi':(maitake,1240),'toasted-rice-pudding':(pudding,1240)}
if __name__=='__main__':
    s4.SC.update(SC);raw='raw' in sys.argv
    for k in [a for a in sys.argv[1:] if a!='raw'] or SC:s4.go(k,raw)
