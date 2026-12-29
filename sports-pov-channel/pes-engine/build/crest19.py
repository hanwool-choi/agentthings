"""Club emblems of the 2019-20 season, redrawn as shapes: Tottenham's navy cockerel on a ball (no words, as on the shirt) and Burnley's sky-blue shield with the yellow rim (used 2010-2023).
No logo file is used or stored. spurs() and burnley() return RGBA pictures cropped to the emblem; running the file writes assets/crest_tot.png and crest_bur.png for the on-screen panels."""
import re,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
BOLD='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def path(s,n=30):
    """absolute M L C Z path -> list of points"""
    t=re.findall(r'[MLCZ]|-?[\d.]+',s);P=[];i=0;c='M'
    while i<len(t):
        if t[i] in 'MLCZ':c=t[i];i+=1;continue
        k=6 if c=='C' else 2;v=[float(x) for x in t[i:i+k]];i+=k
        if c!='C':P.append(tuple(v));continue
        a=np.array(P[-1]);b,e,f=np.array(v).reshape(3,2)
        for u in np.linspace(0,1,n+1)[1:]:P.append(tuple(a*(1-u)**3+3*b*u*(1-u)**2+3*e*u*u*(1-u)+f*u**3))
    return P
class Pen:
    def __init__(s,w,h,k):s.k=k;s.im=Image.new('RGBA',(int(w*k),int(h*k)),(0,0,0,0));s.d=ImageDraw.Draw(s.im)
    def pts(s,p,o=(0,0)):return[((x+o[0])*s.k,(y+o[1])*s.k) for x,y in(path(p) if isinstance(p,str) else p)]
    def fill(s,p,c,o=(0,0),line=None,w=0):
        q=s.pts(p,o);s.d.polygon(q,fill=c)
        if line:s.stroke(q+q[:2],line,w,raw=1)
    def stroke(s,p,c,w,o=(0,0),raw=0):
        q=p if raw else s.pts(p,o);W=max(1,round(w*s.k));s.d.line(q,fill=c,width=W,joint='curve');r=W/2
        for x,y in(q[0],q[-1]):s.d.ellipse([x-r,y-r,x+r,y+r],fill=c)
    def oval(s,x,y,a,b,c,rot=0,o=(0,0)):
        t=np.linspace(0,2*math.pi,48,endpoint=False);C,S=math.cos(rot),math.sin(rot);s.fill([(x+a*math.cos(u)*C-b*math.sin(u)*S,y+a*math.cos(u)*S+b*math.sin(u)*C) for u in t],c,o)
def spurs(h=1000,ink=(19,34,87),gap=None):
    """cockerel on the ball; gap=None leaves the light parts see-through, a colour fills them"""
    G=(255,255,255,255);k=2*h/1576;p=Pen(642,1576,k);o=(-221,0);N=tuple(ink)+(255,)
    p.oval(472,1326,250,250,N,o=o)
    p.fill('M262 32 C285 10 320 0 365 0 C450 0 480 55 480 145 C480 230 467 270 467 335 C467 400 495 450 545 500 C570 525 592 529 608 529 C640 529 630 470 660 410 C695 345 760 320 813 304 C823 322 830 340 835 361 C815 372 792 385 792 393 C792 400 820 396 843 391 C853 440 859 490 858 546 C680 546 579 720 579 830 C579 855 584 872 593 882 C575 906 560 930 547 957 C580 970 640 953 656 935 C660 931 664 936 661 940 C640 972 615 985 580 991 C545 997 521 1000 521 1040 C521 1070 532 1083 555 1091 L560 1150 L348 1150 L348 1116 C348 1060 375 1080 420 1063 C445 1053 460 1040 470 1030 C500 997 523 925 523 860 C523 650 237 660 237 435 C237 285 365 250 365 145 C365 85 325 38 262 32 Z',N,o)
    p.fill('M356 22 C440 18 459 60 459 145 C459 200 455 240 451 265 C447 300 446 315 446 340 C405 333 360 310 360 265 C360 225 387 210 386 145 C386 130 385 118 382 107 C395 106 405 95 405 78 C405 58 392 40 385 40 C378 46 358 45 356 22 Z',G,o)
    base=p.im.getchannel('A')
    for s in('M339 1112 C305 1148 287 1190 278 1234','M306 1247 C375 1190 460 1160 545 1160 C612 1160 676 1180 702 1222','M226 1249 L250 1267','M224 1378 C228 1352 238 1331 251 1312','M273 1328 C290 1450 360 1540 462 1573','M303 1300 C400 1348 470 1372 530 1390 C600 1410 650 1420 712 1420'):p.stroke(s,G,15.5,o)
    p.oval(278,1280,34.5,51,G,.16,o);p.oval(277,1280,22,39,N,.16,o)
    s='M530 1386 C543 1353 570 1335 602 1344 L655 1356 C685 1363 693 1392 685 1420 C672 1455 650 1478 615 1473 C595 1471 575 1467 560 1462 C530 1452 518 1420 530 1386';p.stroke(s,G,15.5,o)
    for s in('M587 1379 C587 1395 583 1410 576 1425','M618 1383 C617 1400 612 1420 606 1435','M646 1391 C645 1408 641 1425 634 1438'):p.stroke(s,G,15,o)
    p.im.putalpha(ImageChops.multiply(p.im.getchannel('A'),base));a=np.asarray(p.im).astype('f');lt=np.clip((a[...,0]-ink[0])/(255-ink[0]),0,1)*(a[...,3]>0);al=a[...,3]*(1-lt) if gap is None else a[...,3]
    rgb=np.ones(a.shape[:2]+(3,))*np.array(ink);
    if gap is not None:rgb=rgb*(1-lt[...,None])+np.array(gap)*lt[...,None]
    im=Image.fromarray(np.dstack([rgb,al]).clip(0,255).astype('uint8'),'RGBA');return shrink(im,h)
def shrink(im,h):
    """scale with weights so that see-through pixels do not darken the rim"""
    a=np.asarray(im).astype('f');a[...,:3]*=a[...,3:]/255;w=round(im.width*h/im.height);c=[np.asarray(Image.fromarray(a[...,i]).resize((w,h),Image.LANCZOS)) for i in range(4)];al=np.clip(c[3],0,255);rgb=np.dstack(c[:3])/np.maximum(al,1)[...,None]*255
    return Image.fromarray(np.dstack([rgb,al]).clip(0,255).astype('uint8'),'RGBA')
def burnley(h=1000):
    Y=(245,238,22,255);S=(151,217,246,255);K=(20,20,30,255);C=(99,15,51,255);G=(249,179,25,255);B=(78,168,224,255);k=2*h/1482;p=Pen(1281,1482,k);o=(300,40)
    p.fill('M0 0 L1281 0 L1281 790 C1281 1170 960 1400 648 1482 C320 1400 0 1170 0 770 Z',Y);p.fill('M55 55 L1226 55 L1226 795 C1226 1120 930 1345 648 1428 C350 1345 55 1120 55 772 Z',S)
    # stork with the cotton branch, one claw on the knot
    p.fill('M342 200 L398 214 L403 240 L388 252 L376 280 L361 280 L372 242 L362 247 L336 238 L312 218 L318 210 L350 222 Z',C,o)
    p.fill('M326 72 C336 60 360 58 368 75 C374 95 358 110 360 138 C380 142 410 160 432 192 L446 202 L444 210 L428 208 L420 212 C400 222 370 222 352 206 C330 195 316 175 316 150 C318 130 335 125 333 105 C331 90 324 85 326 72 Z',Y,o,K,4);p.stroke('M346 150 C346 180 370 195 396 193',K,5,o);p.oval(344,71,4,3,K,0,o)
    p.fill('M300 86 L318 68 L327 71 L325 88 L308 90 Z',C,o);p.fill('M305 80 L306 52 L330 32 L332 50 L320 69 Z',Y,o,K,3);p.fill('M310 92 L298 90 L288 124 L302 112 L306 118 L314 102 Z',Y,o,K,3);p.stroke('M322 68 L356 47',Y,6,o);p.oval(291,230,32,24,K,0,o);p.oval(291,230,28,20,Y,0,o)
    # wreath
    p.fill('M188 295 L232 297 L238 278 L262 292 L282 274 L318 288 L322 264 L338 282 L356 264 L356 284 L380 262 L386 280 L412 270 L424 286 L440 294 L455 280 L468 296 L505 295 C540 297 540 345 505 347 L188 347 C153 345 153 297 188 295 Z',C,o)
    for s in('M188 325 C188 300 220 298 247 320 L250 345 L214 345 L210 328 L196 338 Z','M262 300 C290 292 318 306 326 326 L346 345 L316 345 L300 326 Z','M366 304 C400 294 430 304 442 326 L460 345 L432 345 L404 328 L410 342 L396 340 Z'):p.fill(s,B,o)
    p.oval(498,313,6,9,B,-.5,o)
    # ribbon behind the inner shield, then its two curled ends
    for m in(0,1):
        f=(lambda q:[(1296-x,y) for x,y in path(q)]) if m else path
        p.fill(f('M160 852 C142 785 178 760 205 767 C240 777 250 802 238 838 L236 900 L180 880 Z'),K,line=G,w=10);p.fill(f('M184 866 C196 846 214 838 240 836 L240 884 Z'),K,line=G,w=8)
        p.fill(f('M157 850 C168 884 214 886 280 892 C304 896 318 914 316 930 L306 990 L172 962 C156 920 152 890 157 850 Z'),K,line=G,w=10)
    p.fill('M172 957 C330 968 420 1070 520 1130 C605 1190 692 1190 780 1130 C880 1070 960 968 1118 962 C1132 1000 1120 1050 1106 1086 C1010 1092 910 1180 820 1236 C700 1302 590 1302 480 1236 C390 1180 290 1090 185 1076 C160 1040 158 1000 172 957 Z',K,line=G,w=10)
    c=path('M236 1036 C400 1062 500 1228 648 1228 C796 1228 896 1068 1058 1036',160);c=np.array(c);s_=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];T='BURNLEY FOOTBALL CLUB';F=ImageFont.truetype(BOLD,int(71*k));w=np.array([F.getlength(t) for t in T])/k;w*=.97;x=(s_[-1]-w.sum())/2
    for t,q in zip(T,w):
        u=x+q/2;x+=q;i=np.clip(np.searchsorted(s_,u),1,len(c)-1);a=math.atan2(*(c[i]-c[i-1])[::-1]);P=c[i];L=Image.new('L',(int(150*k),)*2,0);ImageDraw.Draw(L).text((75*k,75*k),t,font=F,fill=255,anchor='mm');L=L.rotate(-math.degrees(a),Image.BICUBIC);p.im.paste(S,(int((P[0]-75)*k),int((P[1]-75)*k)),L)
    # inner shield
    q=Pen(1281,1482,k);SH='M57 368 L636 368 L636 770 C634 925 500 1035 347 1071 C195 1035 57 925 57 770 Z';p.fill('M38 347 L659 347 L656 770 C654 945 520 1060 347 1092 C172 1050 38 940 38 770 Z',G,o);q.fill(SH,Y,o)
    st='M40 822 L78 822 L78 783 L107 783 L107 745 L150 745 L150 705 L191 705 L191 667 L233 667 L233 627 L281 627 L281 587 L326 587 L349 553 L373 587 L417 587 L417 630 L459 630 L459 664 L497 664 L497 703 L534 703 L534 746 L573 746 L573 785 L616 785 L616 829 L660 829 L660 883 L581 883 L581 836 L529 836 L529 793 L489 793 L489 753 L447 753 L447 713 L408 713 L408 671 L370 671 L370 631 L323 631 L323 671 L281 671 L281 712 L239 712 L239 753 L197 753 L197 795 L153 795 L153 837 L113 837 L113 878 L40 878 Z'
    q.fill(st,C,o);q.fill('M57 368 L636 368 L636 538 L57 538 Z',K,o)
    for x,y in((130,619),(574,616)):q.fill([(x,y-54),(x+31,y),(x,y+54),(x-31,y)],K,o)
    for x in(472,824):
        b=(x,486);q.fill('M-74 -26 C-60 -34 -34 -30 -20 -27 C-16 -44 -8 -52 0 -52 C8 -52 16 -44 20 -27 C36 -32 62 -36 78 -28 C74 -14 60 -4 48 0 C66 4 74 12 76 22 C60 30 34 26 18 20 L0 16 L-18 20 C-36 28 -62 26 -76 18 C-72 8 -62 2 -44 0 C-60 -6 -72 -14 -74 -26 Z',Y,b);q.oval(0,46,18,24,Y,0,b)
        for y in(30,46):q.stroke([(-14,y),(0,y+4),(14,y)],K,5,b)
        for s in(-1,1):q.stroke([(s*16,-34),(s*28,-54)],Y,6,b);q.stroke([(s*17,28),(s*32,58)],Y,6,b)
    q.fill('M317 440 C330 436 352 444 356 456 L372 432 C380 430 383 436 382 446 C384 470 378 486 366 494 L370 514 L328 514 L330 494 C318 482 316 464 317 440 Z',Y,o)
    for x,y0 in((324,406),(337,393),(349,388),(361,398)):q.stroke([(x,y0+4),(x,446)],Y,9.5,o)
    q.stroke([(343,480),(345,462),(364,456)],K,5,o)
    # lion rampant
    for s in('M338 752 L356 744 L385 745 L398 741 L402 752 L398 764 L407 775 L404 792 L394 802 L392 826 L380 822 L372 836 L362 826 L350 834 L342 822 L330 828 L326 816 L316 818 L320 808 L335 802 L345 795 L365 792 L372 778 L366 768 L355 778 L356 764 L340 766 Z','M280 750 L294 746 L304 756 L306 768 L298 780 L300 800 L304 818 L300 830 L316 840 L306 850 L286 838 L288 815 L282 795 L272 786 L266 770 L278 768 Z','M318 850 L334 858 L350 852 L364 862 L376 856 L384 880 L392 905 L400 925 L416 940 L420 950 L402 960 L398 980 L410 990 L411 1015 L400 1020 L396 1040 L385 1052 L362 1050 L355 1060 L348 1050 L336 1046 L340 1036 L355 1034 L360 1026 L378 1028 L384 1010 L376 985 L356 970 L348 948 L350 920 L330 892 L308 885 L296 880 L280 886 L272 902 L262 896 L266 886 L244 884 L238 874 L252 870 L270 876 L300 868 Z','M302 926 L318 920 L340 922 L346 935 L338 958 L322 958 L316 980 L300 995 L288 1012 L275 1008 L258 1000 L264 990 L280 992 L296 985 L300 965 L298 940 Z','M448 794 L460 815 L455 835 L445 850 L442 872 L434 852 L438 830 Z','M402 862 L410 885 L424 905 L408 906 L392 896 L404 892 L398 880 Z'):q.fill(s,K,o)
    q.stroke('M408 945 C432 935 432 915 420 890 C405 860 405 806 446 796',K,8,o)
    M=Pen(1281,1482,k);M.fill(SH,(255,)*4,o);p.im.paste(q.im,(0,0),M.im.getchannel('A'));return shrink(p.im,h)
def ring(im,r,c=(255,255,255)):
    """light rim, so that the emblem stays readable on dark panels and on grass"""
    m=max(2,int(math.ceil(r))+2);A=Image.new('L',(im.width+2*m,im.height+2*m),0);A.paste(im.getchannel('A'),(m,m));a=np.asarray(A)>110;from scipy.ndimage import distance_transform_edt as D;al=np.clip(r+.5-D(~a),0,1);bg=np.dstack([np.full(a.shape+(3,),c),al*255]).astype('uint8');o=Image.fromarray(bg,'RGBA');t=Image.new('RGBA',o.size,(0,0,0,0));t.paste(im,(m,m));o.alpha_composite(t);return o
if __name__=='__main__':
    import os;A=os.path.dirname(os.path.abspath(__file__))+'/../assets/';ring(spurs(440,gap=(255,255,255)),11).save(A+'crest_tot.png');ring(burnley(440),4,(18,18,24)).save(A+'crest_bur.png')
