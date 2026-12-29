"""All other textures, painted in code. Sizes follow PS2 habits (64-512 px, 256 colours). No club crests, sponsors or maker marks."""
import os,json,math,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets/');rng=np.random.default_rng(7)
FB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf';FN='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'
def save(a,n,q=256):
    im=a if isinstance(a,Image.Image) else Image.fromarray(np.clip(a,0,255).astype('uint8'))
    if im.mode=='RGB' and q:im=im.quantize(q,method=Image.MEDIANCUT,dither=Image.FLOYDSTEINBERG).convert('RGB')
    im.save(A+n);return im
from scipy.ndimage import gaussian_filter
def blur(a,s):return gaussian_filter(a.astype("f"),s,mode="wrap")
def noise(h,w,cy,cx,seed=0,tile=True):
    r=np.random.default_rng(seed);g=r.random((cy,cx));g=np.pad(g,((0,1),(0,1)),'wrap') if tile else np.pad(g,((0,1),(0,1)),'edge')
    y=np.linspace(0,cy,h,endpoint=False);x=np.linspace(0,cx,w,endpoint=False);yi,xi=y.astype(int),x.astype(int);fy,fx=(y-yi)[:,None],(x-xi)[None];fy=fy*fy*(3-2*fy);fx=fx*fx*(3-2*fx)
    return g[yi][:,xi]*(1-fy)*(1-fx)+g[yi+1][:,xi]*fy*(1-fx)+g[yi][:,xi+1]*(1-fy)*fx+g[yi+1][:,xi+1]*fy*fx
# ---------- painted folds: light side + dark side of curved strokes
def stroke(S,pts,w,k):
    h_,w_=S.shape;y,x=np.mgrid[0:h_,0:w_].astype('f');P=np.array(pts,float);best=np.full(S.shape,1e9);sg=np.zeros(S.shape);tt=np.zeros(S.shape);n=len(P)-1
    for i in range(n):
        a,b=P[i],P[i+1];d=b-a;L=d@d+1e-9;t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/L,0,1);px,py=x-a[0]-t*d[0],y-a[1]-t*d[1];q=np.hypot(px,py);c=(d[0]*py-d[1]*px)>0;m=q<best;best=np.where(m,q,best);sg=np.where(m,np.where(c,1,-1),sg);tt=np.where(m,(i+t)/n,tt)
    e=np.sin(np.clip(tt,0,1)*math.pi)**.6;S+=k*e*np.exp(-(best/w)**2)*np.where(sg>0,1.,-.8)*np.clip(best/w*1.6,0,1)
def bez(a,b,c,n=7):t=np.linspace(0,1,n)[:,None];a,b,c=map(np.array,(a,b,c));return (1-t)**2*a+2*t*(1-t)*b+t*t*c
def folds(seed):
    r=np.random.default_rng(seed);S=np.zeros((256,512),'f')
    for x0 in(0,176):   # torso charts 176x176, armpits near y 40
        T=np.zeros((176,176),'f')
        for s in(0,1):
            sx=(lambda v:v) if s==0 else (lambda v:176-v)
            for k in range(5):
                y=44+k*13+r.uniform(-4,4);stroke(T,bez((sx(16+r.uniform(0,6)),y),(sx(44+k*3),y+14+r.uniform(0,10)),(sx(66+r.uniform(-8,14)),y+40+r.uniform(-6,18))),r.uniform(3,5.5),r.uniform(.07,.14))
            for k in range(4):x=r.uniform(24,74);stroke(T,bez((sx(x),88+r.uniform(-10,20)),(sx(x+r.uniform(-7,7)),130),(sx(x+r.uniform(-10,10)),172)),r.uniform(3,6),r.uniform(.05,.11))
        for k in range(5):y=132+k*8+r.uniform(-3,3);x=r.uniform(30,80);stroke(T,bez((x,y),(x+26,y+r.uniform(-6,9)),(x+56+r.uniform(0,20),y+r.uniform(-4,4))),r.uniform(2,4),r.uniform(.06,.12))
        yy,xx=np.mgrid[0:176,0:176]/176.;sh=1-.30*np.clip(abs(xx-.5)*2-.45,0,1)**1.3-.16*np.clip(yy-.55,0,1);sh+=.10*np.exp(-((yy-.16)/.12)**2);sh+=.05*np.exp(-(((xx-.33)/.12)**2+((yy-.30)/.10)**2))+.05*np.exp(-(((xx-.67)/.12)**2+((yy-.30)/.10)**2))-.06*np.exp(-((xx-.5)/.05)**2)*(yy<.45)*(x0==0)
        S[0:176,x0:x0+176]=T+sh-1
    for x0 in(352,432):
        T=np.zeros((176,80),'f')
        for k in range(12):y=20+k*13+r.uniform(-5,5);x=r.uniform(4,40);stroke(T,bez((x,y),(x+16,y+r.uniform(-8,10)),(x+34,y+r.uniform(-6,10))),r.uniform(2.4,4.6),r.uniform(.07,.15))
        yy,xx=np.mgrid[0:176,0:80];sh=1+.10*np.cos((xx/80-.0)*2*math.pi)-.10*np.exp(-((yy-92)/14.)**2)*np.cos((xx/80-.25)*2*math.pi)
        S[0:176,x0:x0+80]=T+sh-1
    for x0 in(0,132):
        T=np.zeros((80,132),'f')
        for s in(0,1):
            sx=(lambda v:v) if s==0 else (lambda v:132-v)
            for k in range(4):x=12+k*13+r.uniform(-3,3);stroke(T,bez((sx(x+16),12+r.uniform(0,10)),(sx(x+4),40),(sx(x+r.uniform(-4,6)),78)),r.uniform(3,5),r.uniform(.07,.14))
        yy,xx=np.mgrid[0:80,0:132];T-=.20*np.exp(-((xx-66)/6.)**2)*(yy>26);T-=.10*np.clip(yy/80-.6,0,1)
        S[176:256,x0:x0+132]=T
    yy,xx=np.mgrid[0:80,0:80];S[176:256,264:344]=.05*np.cos((xx/80-.25)*2*math.pi)+.05*np.sin(yy*2.1)*np.exp(-((yy-66)/10.)**2)+.03*np.sin(xx*1.57)-.05
    return S
F=[folds(s) for s in(1,2,3)]
def kit(name,shirt,trim,shorts,sock,num=None,numc=(255,255,255),label=None,sockband=None,sleeve=None,style='plain',seed=0,front=None):
    """painted kit atlas; number on the back + small one on the shorts"""
    k=4;im=im0=Image.new('RGB',(512*k,256*k),shirt);d=ImageDraw.Draw(im);R=lambda x0,y0,x1,y1,c:d.rectangle([x0*k,y0*k,x1*k-1,y1*k-1],fill=c)
    R(352,0,512,176,sleeve or shirt);R(0,176,264,256,shorts);R(264,176,344,256,sock);R(344,176,424,216,trim);R(352,163,512,176,trim)
    if style=='red04':   # white panels on the shoulders, thin piping
        for x0 in(0,176):
            d.polygon([((x0+x)*k,y*k) for x,y in((60,0),(76,16),(100,16),(116,0))],fill=trim) if x0 else None
            for s in(-1,1):d.line([((x0+88+s*x)*k,y*k) for x,y in((33,10),(44,26),(54,46),(58,80))],fill=trim,width=5*k//4)
        for x0 in(0,176):   # white panels running from the collar along the top of the shoulder
            for s in(-1,1):d.polygon([((x0+88+s*x)*k,y*k) for x,y in((16,0),(46,0),(41,13),(33,11),(20,6))],fill=trim)
    if style=='blue':
        for x0 in(0,176):
            for s in(-1,1):d.line([((x0+88+s*x)*k,y*k) for x,y in((62,30),(66,100),(64,176))],fill=trim,width=3*k)
    if style=='hoop':
        for y in range(8,176,22):R(0,y,352,y+11,trim)
    R(0,250,264,256,trim) if style!='gk' else None
    if sockband:R(264,178,344,192,sockband)
    def txt(t,cx,cy,h,c,f=FB,sx=1.,im=None):
        im=im or im0
        F_=ImageFont.truetype(f,int(h*k*1.36));b=F_.getbbox(t);L=Image.new('L',(b[2]-b[0]+8,b[3]-b[1]+8),0);ImageDraw.Draw(L).text((4-b[0],4-b[1]),t,font=F_,fill=255);L=L.resize((max(1,int(L.width*sx)),L.height));im.paste(Image.new('RGB',L.size,c),(int(cx*k-L.width/2),int(cy*k-L.height/2)),L)
    if num is not None:
        txt(str(num),264,92,52,numc,sx=.86);shn=(numc if sum(abs(a-b) for a,b in zip(numc,shorts))>150 else trim if sum(abs(a-b) for a,b in zip(trim,shorts))>150 else (20,20,20));sq=Image.new('RGB',(44*k,26*k),shorts);txt(str(num),22,13,17,shn,sx=.9,im=sq);im.paste(sq.transpose(Image.FLIP_LEFT_RIGHT),((98-22)*k,(226-13)*k))
        if label:txt(label,264,48,11.5,numc,sx=.92)
    # own small neutral badge (plain shield), so the chest is not empty
    d.polygon([((112+x)*k,(38+y)*k) for x,y in((0,0),(14,0),(14,9),(7,17),(0,9))],fill=trim);d.polygon([((112+x)*k,(38+y)*k) for x,y in((2,2),(12,2),(12,8.4),(7,14.4),(2,8.4))],fill=tuple(int(c*.55) for c in shirt) if sum(shirt)>200 else (200,60,50))
    if front:txt(front,88,74,15,trim,sx=1.0)
    im=im.resize((512,256),Image.LANCZOS);a=np.asarray(im).astype('f');S=F[seed%3][...,None];lum=a.mean(2,keepdims=True)/255
    a=a*(1+S*(1.25-.45*lum))+np.clip(S,0,1)*30*(1-lum*.6);a+=rng.normal(0,1.6,a.shape[:2])[...,None];save(a,f'kit_{name}.png')
def grass():
    n=256;b=np.zeros((n,n),'f')
    for i in range(5200):
        x,y=rng.integers(0,n,2);L=rng.integers(3,11);v=rng.uniform(-1,1);s=rng.uniform(-.5,.5)
        for t in range(L):b[(y+t//3)%n,int(x+t)%n]+=v*(1-t/L);b[(y+t//3+int(s*2))%n,int(x+t)%n]+=v*.4*(1-t/L)
    b=np.tile(b,(3,3));b=blur(b,.8)[n:2*n,n:2*n];b/=b.std();l=noise(n,n,8,8,3)-.5+.6*(noise(n,n,20,20,4)-.5);g=128+17*b+26*l
    Image.fromarray(np.clip(g,0,255).astype('uint8')).save(A+'grass.png')
    m=noise(n,n,64,64,5)*.6+noise(n,n,128,128,6)*.4;Image.fromarray((m*255).astype('uint8')).save(A+'mow.png')
    w=noise(n,n,10,10,9)*.6+noise(n,n,40,40,10)*.4;Image.fromarray((w*255).astype('uint8')).save(A+'worn.png')
SKT=[(214,168,136),(196,146,112),(228,186,156),(120,80,56),(170,120,90)];HRT=[(40,30,26),(70,48,32),(120,90,56),(24,20,20),(150,144,138),(90,40,24)]
def crowd(name,main,share,frames=4,seed=0,dark=(34,36,44)):
    """one stand row: 24 people, 512x64, stacked: rows = poses (sit, stand, arms up, clap)"""
    r=np.random.default_rng(seed);W,H=1024,128;im=Image.new('RGBA',(W,H*frames),(0,0,0,0));d=ImageDraw.Draw(im);n=26
    for i in range(n):
        cx=(i+.5)*W/n+r.uniform(-5,5);c=main[r.integers(len(main))] if r.random()<share else [(46,48,58),(30,32,40),(90,92,100),(150,148,146),(60,70,96),(96,74,52),(120,44,42),(54,72,58)][r.integers(8)];sk=SKT[r.integers(5)];hr=HRT[r.integers(6)];w=r.uniform(15,19);z=r.uniform(0,8);empty=r.random()<.05
        if empty:continue
        for f in range(frames):
            y0=H*f+H;top=y0-(84 if f==0 else 104)-z+ (r.uniform(-4,4) if f>1 else 0)
            up=f==2 or(f==3 and r.random()<.35)
            d.rounded_rectangle([cx-w,top+22,cx+w,y0+10],6,fill=c+(255,));d.rectangle([cx-w+2,top+60,cx+w-2,y0+10],fill=tuple(int(q*.72) for q in c)+(255,))
            if up:
                for s in(-1,1):e=r.uniform(4,15);d.line([cx+s*w*.8,top+30,cx+s*(w+e*.6),top-2,cx+s*(w*.7+e*.3),top-22+r.uniform(0,8)],fill=c+(255,),width=9);d.ellipse([cx+s*(w*.7+e*.3)-5,top-28,cx+s*(w*.7+e*.3)+5,top-17],fill=sk+(255,))
            else:
                for s in(-1,1):d.line([cx+s*w,top+30,cx+s*(w+2),top+56,cx+s*5,top+(52 if f==3 else 66)],fill=tuple(int(q*.86) for q in c)+(255,),width=8)
                d.ellipse([cx-7,top+(46 if f==3 else 60),cx+7,top+(58 if f==3 else 72)],fill=sk+(255,))
            d.ellipse([cx-9.5,top-1,cx+9.5,top+23],fill=sk+(255,));d.pieslice([cx-10.5,top-4,cx+10.5,top+20],175,365,fill=hr+(255,));d.line([cx-4,top+11,cx-2,top+11],fill=(40,28,24,255),width=2);d.line([cx+2,top+11,cx+4,top+11],fill=(40,28,24,255),width=2)
            if r.random()<.18:d.line([cx-w*.8,top+25,cx+w*.8,top+25],fill=main[0]+(255,),width=6)
    im=im.resize((512,64*frames),Image.BOX);a=np.asarray(im).astype('f').copy();a[...,:3]*=(1+.10*rng.normal(0,1,a.shape[:2]))[...,None];a[...,3]=np.where(a[...,3]>110,255,0);Image.fromarray(np.clip(a,0,255).astype('uint8')).save(A+f'crowd_{name}.png')
def boards(brand):
    T=[('MEMORY CARD FC',(248,248,246),(196,28,38)),('8MB OF GOALS',(20,40,120),(250,220,60)),('CONTINUE?',(18,18,22),(120,220,120)),('PRESS START',(232,60,36),(255,255,255)),('NO COMMENTARY NEEDED',(240,240,236),(20,60,150)),('SAVE DATA',(18,96,60),(250,250,250))] if not brand else brand
    im=Image.new('RGB',(2048*2,64*2));d=ImageDraw.Draw(im);w=4096//len(T)
    for i,(t,bg,fg) in enumerate(T):
        d.rectangle([i*w,0,(i+1)*w,128],fill=bg);s=92
        while ImageFont.truetype(FB,s).getlength(t)>w*.88:s-=2
        f=ImageFont.truetype(FB,s);d.text(((i+.5)*w,66),t,font=f,fill=fg,anchor='mm')
    save(im.resize((2048,64),Image.LANCZOS),'boards.png')
def misc():
    # hair strands (alpha used only for jagged hems), grey: tinted per head
    h=np.zeros((64,128),'f')
    for x in range(128):h[:,x]=rng.uniform(.45,1.05)
    h=np.tile(h,(1,3));h=blur(h,.7)[:,128:256];h=h*(.78+.35*noise(64,128,5,24,11));y=np.linspace(0,1,64)[:,None];h=h*(.72+.55*np.exp(-((y-.30)/.16)**2));a=np.full((64,128),255.);jag=np.array([rng.uniform(.84,1.0) for _ in range(32)])
    for x in range(128):
        u=x/4;i=int(u);tri=1-abs((u-i)*2-1)*.55;lim=int(64*(jag[i%32]-(1-tri)*.30));a[lim:,x]=0
    Image.fromarray(np.dstack([np.clip(h*255,0,255)]*3+[a]).astype('uint8')).save(A+'hair.png')
    # wavy strands for shaggy and curly hair
    yy,xx=np.mgrid[0:64,0:128];wv=noise(64,128,4,8,31);wx=(xx+5*np.sin(yy*.33+wv*7)+7*(wv-.5))%128;row=np.array([rng.uniform(.3,1.15) for _ in range(128)]);row=gaussian_filter(row,.8,mode='wrap');h2=row[wx.astype(int)]*(.62+.75*noise(64,128,10,18,33));y=np.linspace(0,1,64)[:,None];h2=h2*(.70+.40*np.exp(-((y-.28)/.2)**2));a2=np.full((64,128),255.);j2=gaussian_filter(np.array([rng.uniform(.6,1.1) for _ in range(128)]),1.3,mode='wrap')
    for x in range(128):a2[int(64*min(1,j2[x])):,x]=0
    Image.fromarray(np.dstack([np.clip(h2*255,0,255)]*3+[a2]).astype('uint8')).save(A+'hairw.png')
    # ball: 32-panel look, 128x64 equirect
    H,W=128,256;ph=(1+5**.5)/2;V=np.array([(0,s1,s2*ph) for s1 in(-1,1) for s2 in(-1,1)]+[(s1,s2*ph,0) for s1 in(-1,1) for s2 in(-1,1)]+[(s2*ph,0,s1) for s1 in(-1,1) for s2 in(-1,1)],float);V/=np.linalg.norm(V,axis=1)[:,None]
    th=(np.arange(H)+.5)/H*math.pi;p=(np.arange(W)+.5)/W*2*math.pi;X=np.stack([np.sin(th)[:,None]*np.cos(p)[None],np.cos(th)[:,None]*np.ones(W)[None],np.sin(th)[:,None]*np.sin(p)[None]],-1);D=np.sort(X@V.T,-1);pent=D[...,-1]>.935;edge=np.minimum(abs(D[...,-1]-.935)*14,abs(D[...,-1]-D[...,-2])*9+(D[...,-1]>.93));im=np.where(pent[...,None],(40,44,60),(240,240,238)).astype('f');im*=np.clip(.55+edge,0,1)[...,None];save(np.asarray(Image.fromarray(im.astype('uint8')).resize((128,64),Image.LANCZOS)),'ball.png')
    # net 32x32 cell pattern
    n=np.zeros((32,32,4),'f');n[...,:3]=236;n[[0,1,16,17],:,3]=210;n[:,[0,1,16,17],3]=210;Image.fromarray(n.astype('uint8')).save(A+'net.png')
    n=np.zeros((128,128,4),'f');n[...,:3]=240   # fine net for lenses close behind the goal
    for o in(0,64):
        for k,q in((0,255),(1,255),(2,150),(-1,150)):n[(o+k)%128,:,3]=np.maximum(n[(o+k)%128,:,3],q);n[:,(o+k)%128,3]=np.maximum(n[:,(o+k)%128,3],q)
    Image.fromarray(n.astype('uint8')).save(A+'net_thin.png')
    # skin for arms/legs/hands (grey, tinted per head): 64x64
    s=np.full((64,64),205.,'f')+26*(noise(64,64,6,6,12)-.5);yy,xx=np.mgrid[0:64,0:64]/64.
    s+=16*np.cos((xx-.75)*4*math.pi)*(xx>.5)*(yy<.5);s-=34*np.exp(-(((xx-.72)/.07)**2+((yy-.345)/.03)**2))*0+18*np.exp(-(((yy-.36)/.025)**2))*(xx>.5);s-=20*np.exp(-(((yy-.40)/.02)**2))*(xx>.5)
    for f in range(4):s[int(.55*64):int(.73*64),int((.32+.045*f)*64)]-=26
    s=np.clip(s,0,255);Image.fromarray(np.dstack([s*1.,s*.985,s*.97]).astype('uint8')).save(A+'skin.png')
    for nm,base,mark in(('black',(38,38,42),(225,225,225)),('white',(228,228,230),(60,60,70)),('red',(180,34,30),(240,240,240)),('blue',(44,58,150),(235,235,240)),('silver',(170,176,186),(40,40,60))):
        im=Image.new('RGB',(256,256),base);d=ImageDraw.Draw(im)
        for s_ in(.18,.82):
            for k in range(2):d.line([(int((.32+.07*k)*256),int((s_-.06)*256)),(int((.40+.07*k)*256),int((s_+.10)*256))],fill=mark,width=6)
        d.rectangle([0,214,256,256],fill=tuple(int(c*.5) for c in base));d.rectangle([0,246,256,256],fill=(30,30,30));
        for k in range(5):d.line([(int((.36+.06*k)*256),int(.40*256)),(int((.36+.06*k)*256),int(.60*256))],fill=mark,width=5)
        a=np.asarray(im.resize((64,64),Image.LANCZOS)).astype('f');a*=(1+.18*np.sin(np.linspace(0,math.pi,64)))[:,None,None]*.92;save(a,f'boot_{nm}.png',64)
    # seats, concrete, roof
    s=np.zeros((64,64,3),'f');s[:]=(70,72,78);s[::16]=(40,42,46);s+=8*rng.normal(0,1,(64,64,1));save(s,'concrete.png')
if __name__=='__main__':
    grass();boards(None);misc()
    crowd('mix',[(140,34,40),(50,70,140)],.22,seed=1);crowd('blue',[(42,68,146),(30,48,112),(196,198,204)],.36,seed=2);crowd('red',[(184,26,36),(150,20,30),(236,236,236)],.66,seed=3)
    json.dump({},open(A+'tex.ok','w'));print('ok')
