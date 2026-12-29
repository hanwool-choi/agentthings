"""people in the stand for the crowd cut-away: plain clothes, the Korean flag (drawn to its legal proportions), balcony ribbon with the home club's emblem and motto"""
import math,numpy as np;from PIL import Image,ImageDraw,ImageFont
from kits19 import kit,A,FB;import crest19
C=dict(navy=(34,42,66),black=(28,29,33),purple=(84,56,140),knit=(170,142,108),grey=(92,96,104),blue=(44,58,104),olive=(70,74,58),wine=(98,36,48))
def flag(W=1152,H=768,S=2):
    w,h=W*S,H*S;r=h/4;cx,cy=w/2,h/2;y,x=np.mgrid[0:h,0:w].astype('f');X=x-cx+.5;Y=y-cy+.5;a=math.atan2(2,3);u=X*math.cos(a)+Y*math.sin(a);v=X*math.sin(a)-Y*math.cos(a);im=np.ones((h,w,3),'f')*246;c=np.hypot(X,Y)<r
    red=v>0;red=np.where(np.hypot(u+r/2,v)<r/2,True,red);red=np.where(np.hypot(u-r/2,v)<r/2,False,red);im[c&red]=(205,46,58);im[c&~red]=(0,71,160);k=h/24.
    for sx,sy,bars in((-1,-1,'111'),(1,-1,'010'),(-1,1,'101'),(1,1,'000')):   # geon, gam, ri, gon
        d=np.array([sx*math.cos(a),sy*math.sin(a)]);t=np.array([-d[1],d[0]]);p=X*d[0]+Y*d[1]-11*k;q=X*t[0]+Y*t[1]
        for i,b in enumerate(bars):   # from the inside of the flag... outermost bar first
            m=(np.abs(p-(1-i)*1.5*k*(1 if sy<0 else -1))<.5*k)&(np.abs(q)<3*k)
            if b=='0':m&=np.abs(q)>.25*k
            im[m]=(16,16,18)
    Image.fromarray(im.astype('uint8')).resize((W,H),Image.LANCZOS).save(A+'flag_kr.png')
def ribbon():
    im=Image.new('RGB',(2048,256),(24,26,74));d=ImageDraw.Draw(im);d.rectangle([0,0,2048,16],fill=(150,158,178));f=ImageFont.truetype(FB,104)
    # as in the stadium that night: the white cockerel, then the club's motto
    c=crest19.spurs(176,(236,238,248));im.paste(c,(300-c.width//2,48),c);d.text((1180,140),'TO DARE IS TO DO',font=f,fill=(236,238,248),anchor='mm');im.resize((1024,128),Image.LANCZOS).save(A+'ribbon.png')
if __name__=='__main__':
    flag();ribbon()
    for i,(n,c) in enumerate(C.items()):kit('fan_'+n,c,c,c,tuple(int(v*.7) for v in c),(30,32,40),(30,32,40),seed=i,badge=None,amp=1.5)
    # scarf in club colours without any badge: a white and navy stripe down the chest
    print('fans ok')
