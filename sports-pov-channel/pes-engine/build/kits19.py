"""Kits, boards and crowd strips for Tottenham v Burnley, 7 Dec 2019, painted at 1024x512. No maker marks. The club emblems (crest19.py) and the main sponsor on the chest
(sponsor19.py) follow the original shirts and are redrawn as shapes; SPONSOR=own in the environment paints the channel's own words instead."""
import math,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from scipy.ndimage import zoom,gaussian_filter
import tex,sponsor19,crest19
from tex import A,FB,FN,save,bez,stroke
rng=np.random.default_rng(11);K=6;NK='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'
def fine(seed):
    """large folds of tex.py at double size plus finer creases that only read in close-ups"""
    S=zoom(tex.F[seed%3],2,order=1);r=np.random.default_rng(100+seed)
    for x0,w,h,n in((0,352,352,34),(352,352,352,30),(704,160,352,16),(864,160,352,16)):
        T=np.zeros((h,w),'f')
        for _ in range(n):
            x,y=r.uniform(.05,.95)*w,r.uniform(.12,.95)*h;L=r.uniform(24,80);a=r.normal(1.2 if y<h*.55 else 1.5,.45)*(1 if x<w/2 else -1);dx,dy=L*math.cos(a),L*math.sin(a);stroke(T,bez((x,y),(x+dx*.5+r.uniform(-9,9),y+dy*.5),(x+dx,y+dy)),r.uniform(2.,4.),r.uniform(.025,.07))
        S[0:h,x0:x0+w]+=T
    return S
def cloth(seed):
    """folds as the game paints them: few, long, strong creases from the armpits and down the sides, with the sides of the body in shade"""
    r=np.random.default_rng(40+seed);S=np.zeros((512,1024),'f')
    for x0 in(0,352):
        T=np.zeros((352,352),'f')
        for s in(0,1):
            sx=(lambda v:v) if s==0 else (lambda v:352-v);g=1 if s==0 else -1
            for k in range(4):y=78+k*22+r.uniform(-7,7);stroke(T,bez((sx(56+r.uniform(0,10)),y),(sx(100+k*5),y+16+r.uniform(0,16)),(sx(138+r.uniform(-14,18)),y+58+r.uniform(-8,34))),r.uniform(6,10),g*r.uniform(.15,.26))
            for k in range(3):x=66+k*32+r.uniform(-10,10);stroke(T,bez((sx(x),190+r.uniform(-20,30)),(sx(x+r.uniform(-14,14)),262),(sx(x+r.uniform(-16,16)),348)),r.uniform(7,13),g*r.uniform(.13,.23))
            stroke(T,bez((sx(84),34),(sx(104),66),(sx(136),104)),8,g*r.uniform(.07,.12))
        for k in range(4):y=258+k*22+r.uniform(-7,7);x=r.uniform(50,150);stroke(T,bez((x,y),(x+40,y+r.uniform(6,30)*(1 if k%2 else -1)),(x+84+r.uniform(0,30),y+r.uniform(18,44)*(1 if k%2 else -1))),r.uniform(6,10),r.uniform(.09,.16))
        yy,xx=np.mgrid[0:352,0:352]/352.;u=np.abs(xx-.5)*2;T-=.40*np.clip(u-.38,0,1)**1.25*np.clip((yy-.20)/.22,0,1)+.14*np.clip(yy-.5,0,1);S[0:352,x0:x0+352]=T
    for x0 in(704,864):
        T=np.zeros((352,160),'f')
        for k in range(9):y=34+k*34+r.uniform(-9,9);x=r.uniform(4,66);stroke(T,bez((x,y),(x+34,y+r.uniform(6,26)),(x+78,y+r.uniform(-4,34))),r.uniform(5,9),r.uniform(.14,.25))
        for k in range(3):y=184+k*13;x=r.uniform(20,60);stroke(T,bez((x,y),(x+26,y+r.uniform(-6,6)),(x+60,y+r.uniform(-8,8))),4.5,.22)   # elbow
        yy,xx=np.mgrid[0:352,0:160];T=T*np.clip((yy-70)/80,0,1)+(.09*np.cos(xx/160*2*math.pi)-.04)*np.clip((yy-90)/90,0,1);S[0:352,x0:x0+160]=T
    S[352:]=zoom(tex.F[seed%3],2,order=1)[352:]*1.7;return S
FF=[fine(s) for s in range(3)];FC=[cloth(s) for s in range(3)] if os.environ.get('PS2') else 0
def kit(name,shirt,sleeve,cuff,collar,shorts,sock,num=None,numc=(255,255,255),label=None,front=None,frontc=None,under=None,sockband=None,shnum=None,piping=None,seed=0,sidepanel=None,armband=None,badge=(250,200,60),skin=None,amp=1.,short=False,crest=None):
    k=K;im=Image.new('RGB',(512*k,256*k),shirt);d=ImageDraw.Draw(im);R=lambda x0,y0,x1,y1,c:d.rectangle([x0*k,y0*k,x1*k-1,y1*k-1],fill=c)
    R(352,0,512,176,sleeve)
    if under is None:R(352,164,512,176,cuff)
    else:R(352,80,512,88,cuff);R(352,88,512,176,under)
    if short:R(352,73,512,80,cuff)   # the short sleeve ends at row 80
    if armband:R(352,50,432,66,(30,60,150));R(352,54,432,62,armband)
    R(0,176,264,256,shorts);R(264,176,344,256,sock);R(344,176,424,216,collar)
    # collar band of a crew neck in the top of both charts, a little deeper at the front
    d.polygon([((88+x)*k,y*k) for x,y in((-30,0),(30,0),(20,11),(8,16.5),(0,18),(-8,16.5),(-20,11))],fill=collar);d.polygon([((264+x)*k,y*k) for x,y in((-28,0),(28,0),(16,6),(-16,6))],fill=collar)
    if skin:   # open neck: skin inside a narrow collar band, also on the front of the collar ring
        d.polygon([((88+x)*k,y*k) for x,y in((-25,0),(25,0),(16,8),(6,13),(0,14.2),(-6,13),(-16,8))],fill=skin)
        for u0,u1 in((0,.20),(.80,1)):R(344+80*u0,176,344+80*u1,216,skin)
    if piping:
        for x0 in(0,176):
            for s in(-1,1):d.line([((x0+88+s*x)*k,y*k) for x,y in((34,4),(47,24),(55,44))],fill=piping,width=int(1.6*k))
    if sidepanel:
        for x0 in(0,176):
            for s in(-1,1):d.polygon([((x0+88+s*x)*k,y*k) for x,y in((62,46),(90,40),(90,176),(68,176))],fill=sidepanel)
    if sockband:
        for y0,y1,c in sockband:R(264,176+y0,344,176+y1,c)
    def txt(t,cx,cy,h,c,f=FB,sx=1.,im_=None,sp=0,arc=0):
        im_=im_ or im;F_=ImageFont.truetype(f,int(h*k*1.36));b=F_.getbbox(t);L=Image.new('L',(b[2]-b[0]+8,b[3]-b[1]+8),0);ImageDraw.Draw(L).text((4-b[0],4-b[1]),t,font=F_,fill=255);L=L.resize((max(1,int(L.width*sx)),L.height),Image.LANCZOS);im_.paste(Image.new('RGB',L.size,c),(int(cx*k-L.width/2),int(cy*k-L.height/2)),L)
    if num is not None:
        txt(str(num),264,73,56,numc,sx=.80)   # league size: figures 24 cm high, right below the name
        if label:txt(label,264,33,12.5,numc,sx=min(.92,88/(ImageFont.truetype(FB,170).getlength(label)/10)))
        sn=shnum or numc;w=50;sq=Image.new('RGB',(w*k,24*k),shorts);txt(str(num),w/2,12,15,sn,sx=.9,im_=sq);im.paste(sq.transpose(Image.FLIP_LEFT_RIGHT),(int((98-w/2)*k),int((228-12)*k)))
    if crest is not None:   # emblem over the heart: height and place in cm from the centre line and above the ground, measured on the broadcast picture
        hc,xc,yc=(8.0,12.3,1.375) if crest.width<crest.height*.6 else (9.2,12.,1.365);q=crest.resize((round(hc*crest.width/crest.height/60*176*k),round(hc/72*176*k)),Image.LANCZOS);im.paste(q,(int((88+xc/60*176)*k-q.width/2),int((1-(yc-.80)/.72)*176*k-q.height/2)),q)
    elif badge:bx,by=112,36;d.polygon([((bx+x)*k,(by+y)*k) for x,y in((0,0),(11,0),(11,8),(5.5,14.5),(0,8))],fill=badge);d.polygon([((bx+x)*k,(by+y)*k) for x,y in((1.3,1.3),(9.7,1.3),(9.7,7.6),(5.5,12.6),(1.3,7.6))],fill=collar if sum(collar)<500 else (40,60,120))
    if front in('AIA','LOVEBET'):   # width and height in cm, height of the centre above the ground in m, measured on the broadcast picture
        cw,ch,cy=(25.,10.7,1.250) if front=='AIA' else (24.,14.2,1.225);L=(sponsor19.aia() if front=='AIA' else sponsor19.lovebet()).resize((int(cw/60*176*k),int(ch/72*176*k)),Image.LANCZOS);im.paste(Image.new('RGB',L.size,frontc),(int(88*k-L.width/2),int((1-(cy-.80)/.72)*176*k-L.height/2)),L)
    elif front:txt(front,88,72,17 if len(front)<5 else 10.5,frontc or numc,sx=1.12 if len(front)<5 else .95)
    im=im.resize((1024,512),Image.LANCZOS);a=np.asarray(im).astype('f');S=(FC if FC else FF)[seed%3][...,None]*amp;lum=a.mean(2,keepdims=True)/255
    if under is not None:   # hem of the short sleeve casts a small shadow on the undersleeve
        y=np.arange(512)[:,None,None];S=S.copy();S[:,704:]+=(-.22*np.exp(-np.clip(y-176,0,99)/5.)*(y>=176))[:, :,:]*np.ones((1,320,1))
    if os.environ.get('PS2'):a=a*(1-.17*lum)*(1+S*1.7)+np.clip(S,0,1)*30
    else:a=a*(1+S*(1.20-.50*lum))+np.clip(S,0,1)*34*(1-lum*.6)
    a+=rng.normal(0,1.1,a.shape[:2])[...,None];out=Image.fromarray(np.clip(a,0,255).astype('uint8'))
    if os.environ.get('PS2'):out.save(A+f'ps2/kit_{name}.png');return   # stronger painted folds
    out.save(A+f'kit_{name}.png')
W_=(251,251,253);NV=(28,36,78);CL=(142,30,66);SKY=(176,226,240);SOX=[(14,17.5,NV)]
SKN={7:(216,165,133),20:(150,100,72),27:(176,124,94),17:(84,56,42),6:(84,56,42),24:(80,54,42)}
SPURS={7:'SON',20:'DELE',27:'LUCAS',17:'SISSOKO',10:'KANE',15:'DIER',4:'ALDERWEIRELD',5:'VERTONGHEN',6:'D. SANCHEZ',24:'AURIER'}
BURN={2:'LOWTON',11:'McNEIL',5:'TARKOWSKI',12:'BRADY',13:'HENDRICK',23:'PIETERS',6:'MEE',4:'CORK',19:'RODRIGUEZ',9:'WOOD'}
def crowd2(name,main,share,seed,frames=4,n=31):
    """one stand row, 1024 x 128 px a frame, 14.3 m: sit, sit + lean, arms up, clap/phone. Two staggered depths so that no gaps show; painted soft at 3x like a small photograph"""
    r=np.random.default_rng(seed);W,H,q_=1024,128,2;im=Image.new('RGBA',(W*q_,H*frames*q_),(0,0,0,0));d=ImageDraw.Draw(im);S=q_
    DARK=[(22,24,30),(30,34,44),(38,40,46),(44,40,40),(26,30,48),(58,52,48),(20,20,24),(70,72,78),(48,56,70),(84,70,56),(74,36,40),(36,50,78),(120,118,116),(150,144,134),(60,72,58),(110,64,90)];PW=np.array([12,10,8,6,8,6,9,4,5,3,.8,1.2,2,1.5,1.5,.3]);PW=PW/PW.sum()
    HR=[(30,24,22),(50,38,28),(84,62,42),(24,20,20),(140,134,126),(170,160,150),(112,84,54),(20,20,22)]
    def shade(c,k):return tuple(int(min(255,max(0,v*k))) for v in c)+(255,)
    for depth in(0,1):
        for i in range(n):
            cx=(i+.5+(.5 if depth==0 else 0))*W/n+r.uniform(-4,4);c=main[r.integers(len(main))] if r.random()<share else DARK[r.choice(len(DARK),p=PW)];sk=tex.SKT[r.integers(5)] if r.random()<.35 else [(198,158,134),(184,142,118),(206,168,146)][r.integers(3)];hr=HR[r.integers(8)];w=r.uniform(15.5,19);z=r.uniform(-4,5)+(9 if depth==0 else 0);hat=r.random()<.14;scarf=r.random()<.16;kd=.74 if depth==0 else 1.;hd=r.uniform(8.0,9.4)
            for f in range(frames):
                y0=(H*f+H);jump=f>=2;top=y0-(80 if not jump else 96)-z+(r.uniform(-5,4) if jump else 0);x=cx+(r.uniform(-1.5,1.5) if f else 0);X=lambda v:v*S
                up=f==2 or(f==3 and r.random()<.40);b=shade(c,kd*r.uniform(.94,1.05));dk=shade(c,kd*.62);lt=shade(c,kd*1.25)
                # shoulders and body with a soft side light
                d.rounded_rectangle([X(x-w),X(top+20),X(x+w),X(y0+14)],9*S,fill=dk);d.rounded_rectangle([X(x-w+2),X(top+19.5),X(x+w-4),X(y0+14)],9*S,fill=b);d.rounded_rectangle([X(x-w+5),X(top+20.5),X(x-2),X(top+40)],7*S,fill=lt if c[0]<200 else b);d.line([X(x),X(top+26),X(x+1),X(y0)],fill=dk,width=S)
                if up:
                    for s in(-1,1):e=r.uniform(2,13);hx,hy=x+s*(w*.62+e*.4),top-r.uniform(14,26);d.line([X(x+s*w*.8),X(top+28),X(x+s*(w+e*.5)),X(top+2),X(hx),X(hy)],fill=b,width=8*S,joint='curve');d.ellipse([X(hx-4),X(hy-6),X(hx+4),X(hy+4)],fill=shade(sk,kd))
                elif f==3:
                    for s in(-1,1):d.line([X(x+s*w*.9),X(top+30),X(x+s*(w-1)),X(top+48),X(x+s*3),X(top+36)],fill=b,width=7*S,joint='curve')
                    d.ellipse([X(x-6),X(top+30),X(x+6),X(top+41)],fill=shade(sk,kd))
                else:
                    for s in(-1,1):d.line([X(x+s*(w-1)),X(top+30),X(x+s*(w)),X(top+52)],fill=dk,width=3*S)
                d.rectangle([X(x-3.4),X(top+14),X(x+3.4),X(top+22)],fill=shade(sk,kd*.7))
                if scarf:d.rounded_rectangle([X(x-8),X(top+16.5),X(x+8),X(top+23)],3*S,fill=shade(main[0],kd))
                d.ellipse([X(x-hd*.84),X(top-3),X(x+hd*.84),X(top+19)],fill=shade(sk,kd*.98));d.pieslice([X(x-hd*.84),X(top-3),X(x+hd*.84),X(top+19)],-80,80,fill=shade(sk,kd*.84))
                if hat:d.pieslice([X(x-hd),X(top-5),X(x+hd),X(top+17)],180,360,fill=shade((36,40,66) if r.random()<.6 else (90,92,98),kd));
                else:d.pieslice([X(x-hd*.98),X(top-5.5),X(x+hd*.98),X(top+14)],172,368,fill=shade(hr,kd))
                d.line([X(x-5.2),X(top+7),X(x-1.8),X(top+7)],fill=shade(sk,kd*.45),width=S);d.line([X(x+1.8),X(top+7),X(x+5.2),X(top+7)],fill=shade(sk,kd*.45),width=S);m_=.35 if not jump else .28;d.ellipse([X(x-2.6),X(top+12),X(x+2.6),X(top+(13.6 if not jump else 16))],fill=shade((120,50,46),kd*(1 if not jump else .7)))
    im=im.resize((W,H*frames),Image.LANCZOS);a=np.asarray(im).astype('f').copy();al=a[...,3];rgb=gaussian_filter(a[...,:3],(.45,.45,0));rgb*=(1+.07*r.normal(0,1,al.shape))[...,None];yy=np.tile(np.arange(H),frames)[:,None,None]/H;rgb*=1.02-.42*np.clip(yy-.45,0,1);a[...,:3]=rgb;a[...,3]=np.where(al>120,255,0);Image.fromarray(np.clip(a,0,255).astype('uint8')).save(A+f'crowd_{name}.png')
def shorten(t):return t if len(t)<11 else t
if __name__=='__main__':
    import sys
    OWN=os.environ.get('SPONSOR')=='own';F1,F2=('8MB','SAVE DATA') if OWN else ('AIA','LOVEBET');RED=(200,30,52) if OWN else (200,18,48)
    CT,CB=crest19.spurs(400,NV),crest19.burnley(400)
    for n,l in SPURS.items():kit(f'tot_{n}',W_,W_,NV,NV,NV,(240,240,243),num=n,numc=NV,shnum=(240,240,244),label=shorten(l),front=F1,frontc=RED,sockband=SOX,under=(236,237,241) if n==7 else None,crest=CT,seed=n,amp=1.0,skin=SKN.get(n,(206,150,118)))
    for n,l in BURN.items():kit(f'bur_{n}',CL,SKY,CL,SKY,(236,236,238),CL,num=n,numc=(246,246,248),shnum=CL,label=shorten(l),front=F2,frontc=(246,246,248),sockband=[(0,5,SKY)],seed=n,crest=CB,short=n not in(11,13),armband=(240,214,60) if n==6 else None,skin=(222,166,140) if n!=0 else None)
    kit('gkt',(40,186,190),(40,186,190),(24,120,128),(24,120,128),(36,170,176),(40,180,184),num=22,numc=(20,40,60),label='GAZZANIGA',front=F1,frontc=(20,40,60),crest=crest19.spurs(400,(20,40,60)),seed=1)
    kit('gkb19',(62,66,74),(62,66,74),(40,42,48),(40,42,48),(44,46,52),(52,54,60),num=1,numc=(240,240,240),label='POPE',front=F2,frontc=(240,240,240),crest=CB,seed=2)
    kit('ref19',(26,26,30),(26,26,30),(80,84,92),(80,84,92),(24,24,28),(26,26,30),num=None,seed=1,badge=(60,64,72))
    # pitch-side LED boards: the red/white alternation of the night, own words
    def led(name,T,w=512,h=48):
        im=Image.new('RGB',(w*len(T)*2,h*2));d=ImageDraw.Draw(im)
        for i,(t,bg,fg) in enumerate(T):
            d.rectangle([i*w*2,0,(i+1)*w*2,h*2],fill=bg);s=80
            while ImageFont.truetype(FB,s).getlength(t)>w*2*.93:s-=2
            d.text(((i+.5)*w*2,h),t,font=ImageFont.truetype(FB,s),fill=fg,anchor='mm')
        im.resize((w*len(T),h),Image.LANCZOS).save(A+name)
    RD=(206,24,40);WH=(238,238,240);led('boards19.png',[('8MB MEMORIES',WH,(40,40,46)),('8MB MEMORIES',RD,WH)]);led('boards19b.png',[('PRESS START',(226,222,238),(70,60,130)),('8MB MEMORIES',(214,210,232),(40,36,90))])
    boot={'yel':((214,214,60),(40,40,40)),'cyan':((60,170,220),(240,240,240)),'gold':((150,134,104),(230,226,210)),'dk':((40,40,46),(200,200,205))}
    for nm,(base,mark) in boot.items():
        im=Image.new('RGB',(256,256),base);d=ImageDraw.Draw(im)
        for s_ in(.18,.82):d.line([(int(.32*256),int((s_-.05)*256)),(int(.44*256),int((s_+.09)*256))],fill=mark,width=7)
        d.rectangle([0,214,256,256],fill=tuple(int(c*.5) for c in base));d.rectangle([0,246,256,256],fill=(30,30,30))
        for q in range(5):d.line([(int((.36+.06*q)*256),int(.42*256)),(int((.36+.06*q)*256),int(.58*256))],fill=mark,width=4)
        a=np.asarray(im.resize((128,128),Image.LANCZOS)).astype('f');a*=(1+.18*np.sin(np.linspace(0,math.pi,128)))[:,None,None]*.92;save(a,f'boot_{nm}.png',0)
    # yellow winter ball with dark swirls
    H,W=128,256;th=(np.arange(H)+.5)/H*math.pi;p=(np.arange(W)+.5)/W*2*math.pi;X=np.stack([np.sin(th)[:,None]*np.cos(p)[None],np.cos(th)[:,None]*np.ones(W)[None],np.sin(th)[:,None]*np.sin(p)[None]],-1);im=np.ones((H,W,3),'f')*(236,232,40)
    for c in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
        c=np.array(c,float);u=np.array([c[1],c[2],c[0]]);v=np.cross(c,u);z=X@c;a=np.arctan2(X@v,X@u);rr=np.arccos(np.clip(z,-1,1));
        for q,s in((.26,1),(.44,-1)):m=np.clip(1.4-np.abs(rr-q-.05*np.sin(a*1.+s))/.035,0,1)*(np.sin(a*.5+s*.7)**2>.42);im=im*(1-m[...,None])+np.array((44,44,60))*m[...,None]
    save(np.asarray(Image.fromarray(im.astype('uint8')).resize((256,128),Image.LANCZOS)),'ball_yel.png',0)
    # touchline people: 3 stewards in yellow, 5 photographers / staff, waist up, 8 x 64 px
    im=Image.new('RGBA',(8*128,256),(0,0,0,0));d=ImageDraw.Draw(im);r=np.random.default_rng(3)
    for i in range(8):
        cx=i*128+64;c=(206,222,52) if i<3 else [(34,36,44),(48,52,66),(70,60,52),(30,34,60),(92,96,104)][i-3];sk=tex.SKT[r.integers(5)];hr=tex.HRT[r.integers(6)]
        d.rounded_rectangle([cx-44,92,cx+44,270],18,fill=c+(255,));d.ellipse([cx-21,30,cx+21,88],fill=sk+(255,));d.pieslice([cx-23,24,cx+23,78],178,362,fill=hr+(255,))
        if i<3:d.rectangle([cx-44,160,cx+44,176],fill=(226,228,226,255));d.line([cx,96,cx,256],fill=(120,130,40,255),width=3)
        else:
            d.line([cx-40,130,cx-10,120],fill=tuple(int(v*.8) for v in c)+(255,),width=20)
            if i%2:d.rounded_rectangle([cx-26,60,cx+16,92],5,fill=(24,24,28,255));d.ellipse([cx-44,60,cx-12,92],fill=(50,50,56,255))
    im=im.resize((512,128),Image.LANCZOS);a=np.asarray(im).copy();a[...,3]=np.where(a[...,3]>120,255,0);Image.fromarray(a).save(A+'extras.png')
    crowd2('tot',[(226,227,232),(30,36,74),(24,28,54)],.20,21);crowd2('totd',[(34,38,70),(214,216,222),(26,30,56)],.14,22);crowd2('bur',[(110,24,50),(150,206,228),(40,40,50)],.34,23)
    print('ok')
