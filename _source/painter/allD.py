import sys
from sk import *
from scipy import ndimage as nd
U2=PHOTOS;OUT=OUTDIR
def rough(m,r,L=95,w=9):
    H,W=m.shape;_,A=lay(m.astype('f4'),np.full((H,W),np.radians(-46),'f4'),np.zeros((H,W,3),'f4'),5200,L,w,r,(1,1),.1);return cv2.GaussianBlur(((A>.4)|(cv2.erode(m.astype('uint8'),np.ones((41,41)))>0)).astype('f4'),(0,0),1.5)
def draw(f,e,n,name,seed=4,shape=None,paper=(205,187,161),hi=1.,chalk=1.):
    r=np.random.default_rng(seed);H,W=f.shape[:2];pc=np.array(paper[::-1],'f4')/255;C=np.ones((H,W,3),'f4')*pc;T=tone(f,.06,.74,1.22).astype('f4');an,co=orient(f);M=soft(n)
    yy,xx=np.mgrid[:H,:W].astype('f4');g=cv2.cvtColor(f.astype('f4'),cv2.COLOR_BGR2GRAY)
    if shape is None: dd=np.sqrt(((xx-e[0])/e[2])**2+((yy-e[1])/e[3])**2);ins=np.clip((1.012-dd)/.01,0,1);lit=np.clip(.5-((xx-e[0])/e[2]*.5+(yy-e[1])/e[3]*.5),0,1)*np.clip((dd-.35)*2.2,0,1);out=np.clip((1.03-dd)/.012,0,1)
    else: ins=shape;lit=np.full((H,W),.6,'f4');out=cv2.GaussianBlur(cv2.dilate(shape,np.ones((5,5))),(0,0),1.2);M=M*shape
    M=M*ins
    pl=np.clip((cv2.GaussianBlur(g,(0,0),6)-.9)/.1,0,1)*(1-M)*(ins>.5)*(.25+.75*lit);t=tooth(H,W,r,1.25)
    for w,L,N,k in[(6,110,5200,.6),(5,70,5200,.6)]:
        C1,A=lay(pl,np.full((H,W),np.radians(-46),'f4'),np.ones((H,W,3),'f4')*np.array([.95,.98,1.],'f4'),N,L,w,r,(.4,.9),.08);D=(dep(A,t,1.15)*k*chalk*(1-M)*ins)[...,None];C=C*(1-D)+C1*D
    sh=np.clip((.93-g)*5,0,1)*(1-np.clip(n*1.6,0,1))*ins;_,A=lay(sh,np.full((H,W),np.radians(-46),'f4'),C,7000,50,4,r,(.5,.9));C=rub(C,dep(A,t,1.2)*.4*np.clip(sh*2,0,1),(110,88,76))
    for i in range(9):
        t=tooth(H,W,r,1.25);df=np.abs(T-cv2.GaussianBlur(C,(0,0),3)).max(2);a=np.where((co>.35)&(i>1),an,np.radians([-50,-38,-50,-65,10,-50,-30,-50,-60][i]))
        C1,A=lay(np.clip(df-.05,0,1)**.7*M,a,T,20000,[70,56,46,40,34,28,24,20,16][i],[5,5,4,4,4,3,3,3,2][i],r,(.55,1));D=(dep(A,t,1.3)*.92*M)[...,None];C=C*(1-D)+C1*D
    t=tooth(H,W,r);C=rubc(C,dep(lines(f,n,r)*np.clip(.1+n,0,1)*ins,t*.7,1.3)*.75,lcol(f,.4));h=np.clip((g-cv2.GaussianBlur(g,(0,0),9)-.10)*8,0,1)*n*hi*ins;D=dep(h,t*.6,1.4)[...,None]*.9;C=C*(1-D)+D*np.array([.95,.98,1.],'f4')
    if shape is None: C=rub(C,dep(rim(H,W,e,r,3,3,4),t*.7,1.4)*.75,(92,68,56))
    o=np.dstack([np.clip(C,0,1)[...,::-1],out]);Image.fromarray((o*255).astype('uint8'),'RGBA').resize((1300,round(H*1300/W)),Image.LANCZOS).save(OUT+name+'.webp',quality=80,method=6);print(name,H,W,flush=True)
def inset(n,r,p=70):
    m=np.zeros(n.shape,bool);m[p//2:-p//2,p:-p]=1;return rough(m,r)
def raw(f): return np.array(ImageOps.exif_transpose(Image.open(U%f)).convert('RGB'))[...,::-1].copy()
def scene(f,box,mask,gain=1.,seed=4,W=1500,food=None,fix=None,gam=1.):
    im=raw(f);x0,y0,x1,y1=box;m=mask(im)
    if fix: im=fix(im)
    px=max(0,-x0,x1-im.shape[1]);py=max(0,-y0,y1-im.shape[0])
    im=cv2.copyMakeBorder(im,py,py,px,px,cv2.BORDER_REFLECT);m=np.pad(m,((py,py),(px,px)));im=im[y0+py:y1+py,x0+px:x1+px];m=m[y0+py:y1+py,x0+px:x1+px]
    s=W/im.shape[1];sz=(W,round(im.shape[0]*s));im=cv2.resize(im,sz,interpolation=cv2.INTER_AREA);m=cv2.resize(m.astype('uint8'),sz)>0
    F=np.clip(im.astype('f4')/255*gain,0,1)**gam;return F,m
def blob(cx,cy,a,b,p=2.6): return lambda im:(np.abs((np.mgrid[:im.shape[0],:im.shape[1]][1]-cx)/a)**p+np.abs((np.mgrid[:im.shape[0],:im.shape[1]][0]-cy)/b)**p)<1
def go(k):
    r=np.random.default_rng(9)
    P={'ny-strip':D['strip'],'bonito-crudo':D['crudo'],'seafood-pasta':D['pasta'],'beurre-blanc':('4ded87df',(765,1415,810,620),70),'tartare':('cd8f3f36',(712,1050,1010,790),340),'octopus':('8237fa5a',(752,1120,738,838),60),'donburi':('4333e91b',(790,1105,900,740),210)}
    if k in P:
        f,e,n=load(*P[k])
        draw(f,e,n,k);return
    if k=='squash-salad':
        F,m=scene('b765d839',(0,30,1512,1950),blob(756,990,690,905),1.12);h=cv2.cvtColor(F,cv2.COLOR_BGR2HSV);n=np.clip((h[...,1]-.16)/.1,0,1);n=nd.binary_fill_holes(cv2.GaussianBlur(n,(0,0),4)>.4).astype('f4');draw(np.where(n[...,None]>.5,F,np.clip(F*1.25,0,1)),None,cv2.GaussianBlur(n,(0,0),2),k,shape=rough(m,r))
    if k=='fried-chicken':
        F,m=scene('38a04ec7',(0,420,1320,1900),blob(660,1160,600,690),1.12);draw(F,None,np.ones(m.shape,'f4'),k,shape=rough(m,r),hi=.6)
    if k=='miso-black-cod':
        F,m=scene('ca6535c8',(-60,360,1380,1700),lambda im:np.ones(im.shape[:2],bool),1.);F=np.clip(F/np.array([.80,.78,.77],'f4'),0,1);h=cv2.cvtColor(F,cv2.COLOR_BGR2HSV);n=(cv2.GaussianBlur(np.maximum(np.clip((h[...,1]-.13)/.1,0,1),np.clip((.45-h[...,2])/.1,0,1)),(0,0),4)>.45)
        p=np.zeros(n.shape,'uint8');q=1500/1440;cv2.fillPoly(p,[np.int32([((x+60)*q,(y-360)*q) for x,y in[(-60,1100),(60,860),(180,760),(340,700),(480,760),(620,900),(800,640),(1140,505),(1190,570),(1290,820),(1380,980),(1380,1500),(1090,1590),(780,1500),(400,1450),(180,1410),(-60,1370)]])],1)
        p[:, :63]=0;p[:,round(1378*q):]=0;n=nd.binary_fill_holes(n);lb,c=nd.label(n);n=lb==np.argmax(np.bincount(lb.ravel())[1:])+1;yy=np.mgrid[:n.shape[0],:n.shape[1]][0];n=nd.binary_closing(n|((p>0)&(yy>(1130-360)*q)),iterations=6);n=nd.binary_fill_holes(n);cut=inset(n,r,120)
        d=nd.binary_dilation(n,iterations=26);s=np.maximum(rough(n,r,50,6),0);F=np.where(n[...,None],F,1.);draw(F,None,cv2.GaussianBlur(n.astype('f4'),(0,0),2),k,shape=np.maximum(s*cv2.GaussianBlur(d.astype('f4'),(0,0),3),cv2.GaussianBlur(n.astype('f4'),(0,0),1.5))*cut)
    if k=='golden-soup':
        F,m=scene('c8245f0d',(0,420,1512,2010),blob(756,1215,690,745,2.8),1.05);draw(F,None,np.ones(m.shape,'f4'),k,shape=rough(m,r),hi=.7)
    if k=='pizzetta':
        im=raw('4f960177')
        p=[(350,1290),(400,1130),(520,1020),(640,975),(800,940),(920,900),(1150,885),(1330,930),(1512,1020),(1512,2016),(960,2016),(760,1960),(560,1830),(450,1770),(400,1590),(352,1430)]
        p2=[(0,560),(60,370),(260,280),(520,250),(700,260),(850,350),(990,480),(1050,600),(1000,760),(900,880),(700,930),(470,990),(200,975),(0,890)]
        def mk(im):
            z=np.zeros(im.shape[:2],'uint8');cv2.fillPoly(z,[np.int32(p)],1);cv2.fillPoly(z,[np.int32(p2)],1);return z>0
        F,m=scene('4f960177',(-40,200,1552,2030),mk,1.12);v=cv2.GaussianBlur(m.astype('f4'),(0,0),2);draw(F,None,v,k,shape=np.where(cv2.erode(m.astype('uint8'),np.ones((9,9)))>0,1,rough(m,r,34,5)).astype('f4')*inset(m,r,84),hi=.7)
    if k=='creme-brulee':
        im=cv2.copyMakeBorder(raw('aca02b8b'),0,0,0,90,cv2.BORDER_CONSTANT,value=(226,224,221));H,W=im.shape[:2];top=np.zeros((H,W),'uint8');cv2.ellipse(top,((802,1068),(1476,866),-14.5),1,-1)
        wall=top.copy()
        for j in range(0,215,5): wall|=np.roll(cv2.resize(top,(W,H)),j,0) if j<120 else np.roll(cv2.erode(top,np.ones((1,2*(j-115)//2+1),np.uint8)),j,0)
        wl=(wall>0)&(top==0)
        yy,xx=np.mgrid[:H,:W];lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(int);skin=(lab[...,1]>137)
        fill=(222-34*((xx-350)/1100.)**2)[...,None]*np.array([1.,.985,.975]);grid=((((xx+ (yy//1)*0)%58)<3)|(((yy-(-.25*(xx-795)))%46)<3))[...,None]*30.
        im2=np.where((wl)[...,None],np.clip(fill-grid-((yy-1500)/9.)[...,None].clip(0,30),0,255),im).astype('uint8')
        ring=(top>0)&(cv2.erode(top,np.ones((75,75)))==0)&(im.max(2)<170)&(cv2.cvtColor(im,cv2.COLOR_BGR2HSV)[...,1]<120);im2[ring|((top>0)&(np.arange(W)[None,:]>1505))]=(226,224,221)
        m=(wall>0);F,mm=scene('aca02b8b',(10,570,1590,1800),lambda _:m,1.,fix=lambda _:im2);h=cv2.cvtColor(F,cv2.COLOR_BGR2HSV);s=cv2.GaussianBlur(mm.astype('f4'),(0,0),1.5);inner=(cv2.GaussianBlur((h[...,1]>.2).astype('f4'),(0,0),5)>.5);F=np.where(inner[...,None],F,np.clip(F*1.1,0,1));draw(F,None,np.maximum(inner.astype('f4'),.55)*s,k,shape=s)
    if k in('goat-cheese-danbing','sicilian-coffee','matcha-latte','rice-pudding'):
        q={'goat-cheese-danbing':'goat-danbing'}.get(k,k);im=cv2.imread(U2+q+'.jpg').astype('f4')/255;H,W=im.shape[:2]
        h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);n=np.clip((h[...,1]-.12)/.1,0,1);n=cv2.GaussianBlur(n,(0,0),2)
        if k=='goat-cheese-danbing': n=nd.binary_fill_holes(n>.4).astype('f4');z=np.zeros((H,W),'uint8');cv2.ellipse(z,(1010,900),(156,124),0,0,360,1,-1);n=np.maximum(n,z);im=np.where(n[...,None]>.5,im,1.);draw(im,(750,640,700,560),n,k);return
        z=np.zeros((H,W),'uint8')
        if k=='rice-pudding': cv2.ellipse(z,(750,600),(506,406),0,0,360,1,-1);n=np.maximum(n,.6*z)
        else: cv2.fillPoly(z,[np.int32([(500,150),(1000,150),(955,1090),(545,1090)])],1);cv2.ellipse(z,(750,150),(252,36),0,0,360,1,-1);cv2.ellipse(z,(750,1090),(207,28),0,0,360,1,-1);n=np.maximum(n,(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)<.5)*1.)
        s=cv2.GaussianBlur(cv2.dilate(z,np.ones((5,5))).astype('f4'),(0,0),1.2);draw(np.where(s[...,None]>.5,im,1.),None,n.astype('f4'),k,shape=s,chalk=.7)
K='ny-strip bonito-crudo seafood-pasta beurre-blanc tartare octopus donburi squash-salad fried-chicken miso-black-cod golden-soup pizzetta creme-brulee goat-cheese-danbing sicilian-coffee matcha-latte rice-pudding'.split()
if __name__=='__main__':
    for k in (sys.argv[1:] or K): go(k)
