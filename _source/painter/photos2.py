# Golden soup and matcha, traced from photos. The photo gives the food; the pot rim and the glass are finished by hand where the frame cuts them.
import sys,numpy as np,cv2
from scipy import ndimage as nd
import p2
from scenes3 import E,path,band
W=1500
rgb=lambda c:np.array(c[::-1],'f4')/255
def fillp(H,p,bl=0):
    m=cv2.fillPoly(np.zeros((H,W),'uint8'),[np.int32(np.array(p)*8)],1,cv2.LINE_8,3).astype('f4');return cv2.GaussianBlur(m,(0,0),bl) if bl else m
def put(o,m,c):m=m[...,None];return o*(1-m)+np.clip(c,0,1)*m
def tog(pts,x0,y0,s,k=.2728):return np.array([((x/k-x0)*s,(y/k-y0)*s) for x,y in pts])
CH=[(156,700),(165,668),(184,645),(188,618),(208,600),(212,578),(240,565),(262,545),(272,515),(300,488),(340,468),(390,448),(440,425),(478,405),(488,388),(482,375),(508,347),(535,342),(562,352),(590,362),(610,370),(618,388),(613,410),(636,430),(668,434),(688,468),(690,508),(706,533),(730,553),(738,580),(722,606),(700,628),(660,650),(600,655),(555,652),(530,637),(522,690),(530,738),(505,778),(460,805),(420,826),(350,842),(300,849),(258,842),(236,826),(228,850),(212,880),(190,872),(189,850),(204,822),(210,775),(200,748),(176,790),(154,786),(165,760),(184,736),(158,740)]
def soup():
    im=cv2.imread('soup.png').astype('f4')/255;L,R=600,420;cx,cy,a,b=1403+L,2365,1935,1410
    im=cv2.copyMakeBorder(im,0,0,L,R,cv2.BORDER_REFLECT);x0,x1,y0,y1=int(cx-a-40),int(cx+a+40),int(cy-b-40),int(cy+b+40);im=im[y0:y1,max(x0,0):x1];x0=max(x0,0);s=W/im.shape[1];f=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);H=f.shape[0]
    e=((cx-x0)*s,(cy-y0)*s,a*s,b*s);yy,xx=np.mgrid[:H,:W].astype('f4');D=lambda cx,cy,a,b:np.sqrt(((xx-cx)/a)**2+((yy-cy)/b)**2)
    d=D(*e);body=tog(CH,x0-L,y0,s);body=nd.gaussian_filter1d(np.repeat(body,8,axis=0),4,axis=0,mode='wrap');m=fillp(H,body,1.2)
    f=np.clip(f*1.12,0,1)**.86                                     # the photo is dim
    lq=(e[0],e[1]+e[3]*.135,e[2]*.915,e[3]*.80);dl=D(*lq);br=rgb((216,176,100))
    # broth: smooth colour from the photo, a little warmer, with soft ripples of its own light
    base=cv2.GaussianBlur(np.where(m[...,None]>.5,br,f),(0,0),26);lum=cv2.cvtColor(base,cv2.COLOR_BGR2GRAY)[...,None];broth=np.clip(br*(.62+.52*lum/lum[dl<.9].mean()),0,1)
    det=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);det=cv2.GaussianBlur(det,(0,0),3)-cv2.GaussianBlur(det,(0,0),22);broth=np.clip(broth+np.clip(det,-.05,.10)[...,None]*.9*(m[...,None]<.5),0,1)
    wall=rgb((70,58,58))*(1.25-.5*np.clip((yy-e[1])/e[3]*.5+.5,0,1))[...,None];o=np.ones((H,W,3),'f4')*wall
    o=put(o,np.clip((1-dl)/.008,0,1),broth);ring=np.exp(-((dl-.985)/.018)**2)*(d<.93);o=put(o,ring*.45,rgb((250,224,160)))
    sh=cv2.warpAffine(cv2.GaussianBlur(m,(0,0),16),np.float32([[1,0,16],[0,1,24]]),(W,H))*(1-m)*(dl<1);o=o*(1-.62*sh[...,None])+rgb((104,66,34))*.62*sh[...,None]
    c=cv2.bilateralFilter(f.astype('f4'),9,.10,7);h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);h[...,1]=np.clip(h[...,1]*1.16,0,1);c=cv2.cvtColor(h,cv2.COLOR_HSV2BGR);dt=cv2.distanceTransform((m>.5).astype('uint8'),cv2.DIST_L2,5);z=np.clip(dt/34,0,1)[...,None]**.7;lo=np.clip(((xx-body[:,0].mean())*.35+(yy-body[:,1].mean())*.9)/260,-.6,1)[...,None]
    gy=np.clip((.34-cv2.cvtColor(c.astype('f4'),cv2.COLOR_BGR2HSV)[...,1])/.3,0,1)[...,None];c=c*(1-.78*gy)+rgb((238,190,128))*cv2.cvtColor(c.astype('f4'),cv2.COLOR_BGR2GRAY)[...,None]*1.32*.78*gy
    c=np.clip(c*np.array([.84,.96,1.02],'f4')*(.66+.34*z)*(1-.12*lo),0,1);o=put(o,m,c)
    # sliced scallion, floating and a little on the bird
    r=np.random.default_rng(23);far=cv2.distanceTransform((m<.5).astype('uint8'),cv2.DIST_L2,5);P=[]
    for _ in range(4000):
        if len(P)>=46:break
        gx,gy=[(880,820),(430,620),(1010,560),(720,300)][r.integers(4)];x,y=gx+r.normal(0,105),gy+r.normal(0,62)
        if not(0<x<W and 0<y<H) or dl[int(y),int(x)]>.90 or far[int(y),int(x)]<26 and r.uniform()>.05 or any((x-u)**2+(y-v)**2<34**2 for u,v in P):continue
        P.append((x,y))
    for x,y in P:
        R_=r.uniform(15,24);q=r.uniform(0,180);k=r.uniform(.66,.86);o=o*(1-.45*fillp(H,E(x+5,y+8,R_,R_*k,q),4)[...,None])+rgb((110,74,34))*.45*fillp(H,E(x+5,y+8,R_,R_*k,q),4)[...,None]
        o=put(o,fillp(H,E(x,y,R_,R_*k,q),.8),rgb((58,112,40)) if r.uniform()<.6 else rgb((96,148,58)));o=put(o,fillp(H,E(x-1,y-1,R_*.72,R_*k*.72,q),.8),rgb((176,206,112)));o=put(o,fillp(H,E(x,y,R_*.36,R_*k*.36,q),.8),rgb((218,182,102)))
    # enamel rim
    lt=(1.18-.42*np.clip((xx-e[0])/e[2]*.5+(yy-e[1])/e[3]*.5+.5,0,1))[...,None];o=put(o,np.clip((d-.945)/.006,0,1)*np.clip((1.02-d)/.006,0,1),rgb((164,34,42))*lt);o=put(o,np.exp(-((d-.945)/.007)**2)*.9,rgb((60,44,44)));o=put(o,np.exp(-((d-.985)/.006)**2)*.55*np.clip(.9-((xx-e[0])/e[2]+(yy-e[1])/e[3])*.5,0,1),rgb((238,128,124)))
    B=np.roll(body,-120,axis=0);n=len(B);ln=[B[int(n*u):int(n*v)] for u,v in((.02,.13),(.17,.25),(.30,.36),(.44,.56),(.62,.74),(.80,.90))]
    ln+=[tog(q,x0-L,y0,s) for q in([(506,610),(510,575),(530,552),(556,548)],[(300,540),(360,508),(430,470),(470,440)],[(262,690),(300,735),(330,735),(400,700)])]
    ln=[path(q,80,2) if len(q)<9 else q for q in ln]+[E(*e)[8:60],E(*e)[96:150],E(*e)[176:214],E(lq[0],lq[1],lq[2]*.985,lq[3]*.985)[150:178],E(lq[0],lq[1],lq[2]*.985,lq[3]*.985)[20:64]]
    return o.astype('f4'),np.ones((H,W),'f4'),ln,np.clip((1.02-d)/.006,0,1).astype('f4'),e
def matcha():
    im=cv2.imread('matcha.png').astype('f4')/255;k=.2728;L=0;R=900;im=cv2.copyMakeBorder(im,0,0,L,R,cv2.BORDER_REPLICATE);x0,y0,x1,y1=760,1420,3700,3560;im=im[y0:y1,x0:x1];s=W/im.shape[1];f=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);H=f.shape[0];yy,xx=np.mgrid[:H,:W].astype('f4')
    T=lambda pts:np.array([((x/k-x0)*s,(y/k-y0)*s) for x,y in pts])
    top=T([(315,497),(350,480),(420,448),(500,425),(600,416),(700,424),(765,446),(790,478),(788,500)]);side=T([(788,500),(784,600),(778,740),(770,850),(762,885)]);bot=T([(762,885),(720,915),(640,936),(560,941),(480,930),(420,905),(396,872)]);lft=T([(396,872),(388,780),(383,660),(381,575),(368,545),(340,520),(315,497)])
    g=np.concatenate([path(top,120,2),path(side,60,2),path(bot,90,3),path(lft,90,1.5)]);G=fillp(H,g,1)
    hdl=T([(786,552),(830,548),(900,556),(945,600),(950,690),(935,770),(880,806),(776,800)]);hb=band(hdl,54,50,160,7);HM=fillp(H,hb,1)
    o=np.ones((H,W,3),'f4')*rgb((222,218,206))
    # handle: clear glass, drawn
    o=put(o,HM,rgb((206,206,198)));q=path(hdl,160,7)
    for off,c_,w in((-13,(250,249,244),9),(15,(150,152,146),8)):
        t=np.zeros((H,W),np.float32);cv2.polylines(t,[np.int32((q+[0,off])*8)],False,1,w,cv2.LINE_AA,3);o=put(o,cv2.GaussianBlur(t,(0,0),1.6)*HM*.85,rgb(c_))
    o=put(o,G,rgb((214,212,200))*(1.06-.14*np.clip((yy-0)/300,0,1))[...,None])
    # body below the foam line: printed marks wiped out with a big median, colour kept
    b8=(np.clip(f*1.06,0,1)*255).astype('uint8');med=b8
    for _ in range(3):med=cv2.medianBlur(med,61)
    med=cv2.GaussianBlur(med.astype('f4')/255,(0,0),5);foam=T([(372,520),(392,486),(450,462),(540,446),(640,444),(730,456),(780,476),(789,500)]);surf=np.concatenate([path(foam,80,2),path(T([(789,500),(788,520),(740,534),(650,545),(560,546),(470,540),(410,530),(372,520)]),80,2)])
    low=np.concatenate([path(T([(372,520),(410,530),(470,540),(560,546),(650,545),(740,534),(788,518)]),80,2),path(side,60,2)[6:],path(bot,90,3),path(lft,90,1.5)[:62]]);LM=fillp(H,low,2)*G
    yl=(yy/s+y0)*k;yf=585+12*np.sin((xx-400)/210.)          # foam line, grid units
    foamc=rgb((146,162,72));mid=rgb((112,130,74));pale=rgb((214,222,196));milk=rgb((246,245,238))
    z=np.clip((yl-yf)/26,0,1)[...,None];z2=np.clip((yl-650)/70,0,1)[...,None]**.8;z3=np.clip((yl-770)/90,0,1)[...,None];c=foamc*(1-z)+mid*z;c=c*(1-z2)+pale*z2;c=c*(1-z3)+milk*z3
    lm=cv2.cvtColor(med,cv2.COLOR_BGR2GRAY)[...,None];c=c*.45+np.clip(med*1.02,0,1)*.55
    det=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);det=cv2.GaussianBlur(det,(0,0),2.5)-cv2.GaussianBlur(det,(0,0),14);c=np.clip(c+np.clip(det,-.05,.05)[...,None]*(yl<588)[...,None],0,1);o=put(o,LM,c)
    # green swirl sinking into the milk
    for p_,c0,a_ in((T([(600,720),(625,735),(640,770),(632,800),(590,835),(548,868),(545,845),(560,810),(590,785),(612,760)]),(150,168,92),.75),(T([(420,660),(440,690),(430,720),(460,745),(452,700),(470,668)]),(168,182,122),.45),(T([(520,668),(560,700),(600,712),(640,690),(690,700),(700,664)]),(140,156,92),.5)):o=put(o,fillp(H,np.concatenate([path(p_,90,4)]),9)*LM*a_,rgb(c0))
    SF=fillp(H,surf,1.5)*G;sf=cv2.bilateralFilter(f.astype('f4'),9,.12,7);hh=cv2.cvtColor(sf,cv2.COLOR_BGR2HSV);hh[...,1]=np.clip(hh[...,1]*.98,0,1);hh[...,2]=np.clip(hh[...,2]*.93,0,1);o=put(o,SF,cv2.cvtColor(hh,cv2.COLOR_HSV2BGR))
    # glass edges: light inside line, soft shade at both sides
    for q_,c_,w,a_ in((path(lft,90,1.5)+[13,0],(255,255,250),9,.6),(path(side,60,2)-[14,0],(255,255,250),11,.7),(path(bot,90,3)-[0,12],(196,196,186),8,.6)):
        t=np.zeros((H,W),np.float32);cv2.polylines(t,[np.int32(q_*8)],False,1,w,cv2.LINE_AA,3);o=put(o,cv2.GaussianBlur(t,(0,0),2.4)*G*a_,rgb(c_))
    fr=path(T([(315,497),(372,512),(450,522),(560,527),(660,523),(740,510),(788,488)]),120,3)
    for q_,c_,w,a_ in((fr,(252,252,246),8,.8),(fr+[0,7],(132,136,112),4,.5),(path(top,120,2)+[0,9],(250,250,244),8,.7)):
        t=np.zeros((H,W),np.float32);cv2.polylines(t,[np.int32(q_*8)],False,1,w,cv2.LINE_AA,3);o=put(o,cv2.GaussianBlur(t,(0,0),1.3)*G*a_,rgb(c_))
    sh=np.clip(G+HM,0,1);ln=[path(top,120,2)[4:70],path(top,120,2)[80:118],path(side,60,2)[8:46],path(bot,90,3)[6:74],path(lft,90,1.5)[6:58],path(lft,90,1.5)[6:58]+[2,1],path(lft,90,1.5)[62:],path(side,60,2)[8:46]+[1,2],path(bot,90,3)[6:74]+[1,2],fr[16:60],fr[72:104],band(hdl,54,50,160,7)[8:70],band(hdl,54,50,160,7)[90:150],band(hdl,54,50,160,7)[176:236],band(hdl,54,50,160,7)[250:306]]
    return o.astype('f4'),(cv2.dilate(sh,np.ones((3,3)))>.5).astype('f4'),ln,sh.astype('f4'),None
GO={'golden-soup-b':soup,'matcha-b':matcha}
base=dict(k=30,sm=1.5,med=21,up=16,dn=30,ms=(9,20),keep=.4,fine=1,ln=.55,sat=1.08,br=6,pc=97)
p2.OV.update({'golden-soup-b':{**base,'br':-4,'sat':1.0,'ln':.7},'matcha-b':{**base,'br':-2,'ln':.35,'sat':.98}})
if __name__=='__main__':
    for k in sys.argv[1:]:
        if k=='raw':continue
        f,n,ln,sh,e=GO[k]()
        if 'raw' in sys.argv:cv2.imwrite(f'/tmp/raw-{k}.png',(np.clip(f*sh[...,None]+(1-sh[...,None]),0,1)*255).astype('uint8'));print(f.shape);continue
        p2.SCN[k]=ln;p2.draw(f,e,n,k,shape=sh)
