"""Chest lettering of the night, redrawn as shapes. Proportions, size and height on the shirt are measured on the broadcast picture; no logo file is used.
Every function returns a white-on-black mask (PIL 'L')."""
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
CJK='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc';LAT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def aia(h=600):
    """three red letters: wide flat-topped A with a low arched bar, plain I"""
    A,I,G=.97,.225,.155;W=2*A+I+2*G;S=2;H=h*S;im=Image.new('L',(int(W*H)+2,H),0);d=ImageDraw.Draw(im)
    def a(x0):
        P=lambda x,y:((x0+x)*H,y*H);d.polygon([P(0,1),P(.262,0),P(.708,0),P(.97,1)],fill=255)
        t=np.linspace(0,1,24);il=lambda y:.215+(1-y)*.262;ir=lambda y:.755-(1-y)*.262;arch=lambda x,y0,r:y0-r*(1-((x-.485)/.30)**2)
        top=.185;c=[(il(top)+(ir(top)-il(top))*u,top-.035*np.sin(np.pi*u)) for u in t];y=.625;b=[(il(y)+(ir(y)-il(y))*u,0) for u in t[::-1]];b=[(x,arch(x,y,.055)) for x,_ in b];d.polygon([P(*q) for q in c+b],fill=0)
        y=.775;b=[(il(y)+(ir(y)-il(y))*u,0) for u in t];b=[(x,arch(x,y,.065)) for x,_ in b];d.polygon([P(*q) for q in b+[(.755,1.01),(.215,1.01)]],fill=0)
    a(0);d.rectangle([(A+G)*H,0,(A+G+I)*H,H],fill=255);a(A+2*G+I);return im.resize((im.width//S,h),Image.LANCZOS)
def word(t,f,size,bold,index=0):
    F=ImageFont.truetype(f,size,index=index);b=ImageDraw.Draw(Image.new('L',(8,8))).textbbox((0,0),t,font=F,stroke_width=bold);im=Image.new('L',(b[2]-b[0],b[3]-b[1]),0);ImageDraw.Draw(im).text((-b[0],-b[1]),t,font=F,fill=255,stroke_width=bold);return im
def lovebet(w=880):
    """two heavy characters above the Latin name; the capital reaches up at the left"""
    im=Image.new('L',(w,int(w*.89)),0);H=im.height
    for i,(c,x0,x1) in enumerate((('爱',.0,.505),('博',.505,1.))):
        g=word(c,CJK,int(w*.52),int(w*.011),2).resize((int((x1-x0)*w),int(H*.655)),Image.LANCZOS);im.paste(255,(int(x0*w),0),g)
    L=word('L',LAT,int(w*.30),int(w*.010)).resize((int(w*.135),int(H*.345)),Image.LANCZOS);im.paste(255,(0,H-L.height),L)
    r=word('ovebet',LAT,int(w*.26),int(w*.010)).resize((int(w*.850),int(H*.300)),Image.LANCZOS);im.paste(255,(w-r.width,H-r.height),r);return im
if __name__=='__main__':
    import sys;a,b=aia(),lovebet();im=Image.new('RGB',(a.width+b.width+120,900),(240,240,242));im.paste((104,20,46),(a.width+60,0,im.width,900));im.paste((200,16,46),(30,150),a);im.paste((250,250,250),(a.width+90,40),b);im.save(sys.argv[1])
