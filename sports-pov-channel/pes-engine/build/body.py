"""Original low-poly footballer (PS2-era budget): lofted kit, limbs, boots, hands. Bind pose: arms 45 deg down, legs straight.
Units metres, y up, z forward, x = player's left. Output: assets/body.json (positions, uv, 2-bone weights, triangles per material)."""
import json,math,os,numpy as np
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','body.json')
c45=math.cos(math.radians(45))
B=['pelvis','spine','chest','neck','head','clavL','uarmL','farmL','handL','clavR','uarmR','farmR','handR','thighL','shinL','footL','thighR','shinR','footR']
AD=np.array([c45,-c45,0.]);SH=np.array([.182,1.435,-.012]);EL=SH+.285*AD;WR=EL+.255*AD+np.array([0,0,.012])
J={'pelvis':(0,.965,0),'spine':(0,1.07,0),'chest':(0,1.22,-.008),'neck':(0,1.487,-.022),'head':(0,1.575,.0),
 'clavL':(.028,1.43,-.01),'uarmL':tuple(SH),'farmL':tuple(EL),'handL':tuple(WR),'thighL':(.092,.925,0),'shinL':(.100,.505,.008),'footL':(.104,.085,-.018)}
for k in list(J):
    if k.endswith('L'):x,y,z=J[k];J[k[:-1]+'R']=(-x,y,z)
PAR={'pelvis':None,'spine':'pelvis','chest':'spine','neck':'chest','head':'neck'}
for s in'LR':PAR.update({'clav'+s:'chest','uarm'+s:'clav'+s,'farm'+s:'uarm'+s,'hand'+s:'farm'+s,'thigh'+s:'pelvis','shin'+s:'thigh'+s,'foot'+s:'shin'+s})
class M:
    def __init__(s):s.p=[];s.uv=[];s.w=[];s.t={}
    def v(s,p,uv,w):s.p.append([float(x) for x in p]);s.uv.append([float(x) for x in uv]);s.w.append(w);return len(s.p)-1
    def tri(s,g,*q):s.t.setdefault(g,[]).append(list(q))
    def quad(s,g,a,b,c,d):s.tri(g,a,b,c);s.tri(g,a,c,d)
m=M()
def W(**k):
    """two strongest bones, normalised"""
    it=sorted(k.items(),key=lambda x:-x[1])[:2];t=sum(v for _,v in it) or 1
    if len(it)==1:it.append((it[0][0],0.))
    return [B.index(it[0][0]),B.index(it[1][0]),it[0][1]/t]
def lerpkeys(y,ks):
    ys=[k[0] for k in ks];return [float(np.interp(y,ys,[k[i] for k in ks])) for i in range(1,len(ks[0]))]
def ring(a,b,n,e=2.35,ph=0.):
    r=[]
    for i in range(n):
        th=ph+2*math.pi*i/n;cs,sn=math.cos(th),math.sin(th);r.append((a*math.copysign(abs(cs)**(2/e),cs),b*math.copysign(abs(sn)**(2/e),sn)))
    return r
# ---------- texture atlas 512x256 (pixels -> uv). front/back torso, sleeves, shorts, socks
AT=dict(front=(0,0,176,176),back=(176,0,352,176),sleeveL=(352,0,432,176),sleeveR=(432,0,512,176),shF=(0,176,132,256),shB=(132,176,264,256),sock=(264,176,344,256),collar=(344,176,424,200),cuff=(344,200,424,216),solid=(424,176,512,256))
def at(n,u,v):x0,y0,x1,y1=AT[n];e=.75;return((x0+e+(x1-x0-2*e)*min(1,max(0,u)))/512,(y0+e+(y1-y0-2*e)*min(1,max(0,v)))/256)
# ---------- torso: half widths a (x), depth b (z), z offset
TOR=[(.90,.168,.118,.000),(.985,.168,.117,.002),(1.07,.166,.114,.004),(1.16,.176,.119,.004),(1.25,.192,.126,.002),(1.33,.203,.127,-.004),(1.395,.205,.117,-.010),(1.447,.190,.099,-.016),(1.489,.128,.083,-.021),(1.516,.069,.066,-.020)]
NT=18
def torso():
    rows=[];TW=.30;ymin,ymax=.90,1.52
    for r,(y,a,b,z0) in enumerate(TOR):
        R=ring(a,b,NT,2.5 if r<7 else 2.1,ph=math.pi/2);P=[np.array([x,y,z+z0]) for x,z in R]   # i=0 is chest centre (+z)
        arc=[0];
        for i in range(NT):arc.append(arc[-1]+np.linalg.norm(P[(i+1)%NT]-P[i]))
        q=arc[NT//2]/1.;row=[]
        half=NT//2;qt=NT//4 if NT%4==0 else NT/4
        fr=[];bk=[]
        for i in range(NT):
            p=P[i];drop=0
            if r in(6,7,8,9) and p[2]-z0>0:drop=-.012*(p[2]-z0)/b*(1 if r>7 else .5)   # neckline lower at the front
            p=p+np.array([0,drop,0]);x,yy=p[0],p[1];ax=abs(x)
            if yy<1.0:w=W(pelvis=1-max(0,(yy-.93)/.09)*.5,spine=max(0,(yy-.93)/.09)*.5)
            elif yy<1.17:k=(yy-1.0)/.17;w=W(spine=1-.5*k if k>.0 else 1,pelvis=.5*(1-k)**2) if k<.45 else W(spine=1-(k-.45)*.8,chest=(k-.45)*.9)
            else:
                k=min(1,(yy-1.17)/.10);w=W(chest=.5+.5*k,spine=.5-.5*k) if k<1 else W(chest=1.)
                if yy>1.30 and ax>.10:
                    g=min(1,(ax-.10)/.10)*min(1,(yy-1.30)/.08);w=W(chest=1-.55*g,**{('uarmL' if x>0 else 'uarmR'):.55*g})
                if yy>1.49:w=W(chest=.75,neck=.25)
            row.append((p,w,arc[i],arc[NT]))
        rows.append(row)
    vy=lambda y:1-(y-ymin)/(ymax-ymin)
    # two charts: front i=-NT/4..NT/4 , back the rest; texture scale constant in metres (0.60 m across a chart)
    for ch,cen,sg in(('front',0,1),('back',NT//2,1)):
        span=range(-(NT//4)-1,NT//4+2);ids=[]
        for row in rows:
            L=row[0][3];ln=[]
            for k in span:
                i=(cen+k)%NT;p,w,_,_=row[i];d=0;st=1 if k>0 else -1
                for q in range(0,k,st):d+=st*np.linalg.norm(row[(cen+q+st)%NT][0]-row[(cen+q)%NT][0])
                ln.append(m.v(p,at(ch,.5-d/.60*(1 if ch=='front' else 1)*1.0 if ch=='front' else .5-d/.60,vy(p[1])),w))
            ids.append(ln)
        # keep only half circle: columns whose midpoint belongs to the chart
        for r in range(len(ids)-1):
            for c in range(len(ids[0])-1):
                k0=list(span)[c];mid=k0+.5
                if abs(mid)<=NT/4:m.quad('kit',ids[r][c],ids[r+1][c],ids[r+1][c+1],ids[r][c+1])
    # collar: small raised ring
    top=rows[-1];lo=rows[-2]
    for up,ro in((.0,0),):
        a=[];b=[];c=[]
        for i in range(NT+1):
            p,w,_,_=top[i%NT];q=p-np.array([0,0,-.020]);n=np.array([p[0],0,p[2]+.020]);n/=np.linalg.norm(n)+1e-9;u=i/NT
            a.append(m.v(p+n*.010+np.array([0,-.012,0]),at('collar',u,1),W(chest=.8,neck=.2)));b.append(m.v(p+n*.001+np.array([0,.012,0]),at('collar',u,.35),W(chest=.65,neck=.35)));c.append(m.v(p-n*.010+np.array([0,-.012,0]),at('collar',u,0),W(chest=.7,neck=.3)))
        for i in range(NT):m.quad('kit',a[i],a[i+1],b[i+1],b[i]);m.quad('kit',b[i],b[i+1],c[i+1],c[i])
torso()
def frame(d,ref=np.array([0,0,1.])):
    d=d/np.linalg.norm(d);x=np.cross(ref,d);x/=np.linalg.norm(x);y=np.cross(d,x);return x,y
def tube(g,chart,path,n,side,wf,uvf=None,cap=False,rev=False):
    """path: [(centre, rx, rz, v)] ; ring axes: ref = z (front). side +1 left, -1 right (mirrored)"""
    ids=[];C=[np.array(p[0]) for p in path]
    for k,(c,rx,rz,v) in enumerate(path):
        c=np.array(c);d=C[min(k+1,len(C)-1)]-C[max(k-1,0)];x,y=frame(d);ln=[]
        for i in range(n+1):
            th=2*math.pi*i/n;p=c+x*rx*math.cos(th)+y*rz*math.sin(th);
            if side<0:p=p*np.array([-1,1,1])
            u=i/n;ln.append(m.v(p,uvf(u,v) if uvf else at(chart,u,v),wf(k,v,p)))
        ids.append(ln)
    for k in range(len(ids)-1):
        for i in range(n):
            q=(ids[k][i],ids[k][i+1],ids[k+1][i+1],ids[k+1][i])
            if side<0:q=q[::-1]
            m.quad(g,*q)
    if cap:
        last=ids[-1];cen=m.v(np.mean([m.p[i] for i in last[:-1]],0),m.uv[last[0]],m.w[last[0]])
        for i in range(n):
            q=(last[i],last[i+1],cen);m.tri(g,*(q if side>0 else q[::-1]))
    return ids
S=lambda t:SH+AD*t
for sd,s in((1,'L'),(-1,'R')):
    ua,fa,ha,cl='uarm'+s,'farm'+s,'hand'+s,'clav'+s
    def wa(k,v,p,ua=ua,fa=fa,ha=ha):
        q=np.array([abs(p[0]),p[1],p[2]]);t=float((q-SH)@AD)
        if t<.02:g=min(1,max(0,(t+.075)/.095));return W(chest=1-.8*g,**{ua:.2+.7*g})
        if t<.215:return W(**{ua:1.})
        if t<.355:g=(t-.215)/.14;return W(**{ua:1-g,fa:g})
        if t<.50:return W(**{fa:1.})
        g=min(1,(t-.50)/.06);return W(**{fa:1-g,ha:g})
    A0=np.array([.095,1.418,-.012])
    # long sleeve
    P=[(A0-[0,.020,0],.050,.074,.0),(S(-.045)-[.006,.018,0],.059,.077,.07),(S(.015)-[.008,.010,0],.068,.075,.17),(S(.10),.067,.070,.29),(S(.20),.060,.062,.43),(S(.27),.056,.058,.53),(S(.33),.055,.056,.61),(S(.42),.050,.050,.74),(S(.50),.043,.043,.86),(S(.538)+np.array([0,0,.012]),.040,.040,.93),(S(.553)+np.array([0,0,.012]),.036,.037,1.)]
    tube('long','sleeve'+s,P,10,sd,wa)
    # short sleeve + inner lip
    P=[(A0-[0,.020,0],.050,.074,.0),(S(-.045)-[.006,.018,0],.059,.077,.07),(S(.015)-[.008,.010,0],.068,.075,.17),(S(.10),.070,.073,.29),(S(.175),.073,.074,.40),(S(.205),.074,.074,.45),(S(.19),.052,.053,.40)]
    tube('short','sleeve'+s,P,10,sd,wa)
    sk=lambda u,v:(u,v)
    P=[(S(.12),.047,.049,.02),(S(.21),.043,.045,.16),(S(.275),.039,.041,.28),(S(.33),.042,.042,.38),(S(.40),.039,.040,.52),(S(.50),.029,.031,.76),(S(.545)+np.array([0,0,.012]),.025,.030,.90)]
    tube('arm',None,P,8,sd,wa,uvf=lambda u,v:(.5+.23*(2*abs(u-.5)),v*.5))
    # hand: palm box + fingers + thumb
    hw=lambda k,v,p,ha=ha:W(**{ha:1.})
    H0=WR;hd=AD
    def bx(g,c0,c1,w0,h0,w1,h1,uv,cap=True):
        tube(g,None,[(c0,w0,h0,0),((np.array(c0)+np.array(c1))/2,(w0+w1)/2*1.02,(h0+h1)/2,.5),(c1,w1,h1,1)],5,sd,hw,uvf=uv,cap=cap)
    huv=lambda u,v:(.05+.25*abs(2*u-1),.55+.18*v)
    # palm faces the thigh: thin axis = x' (outwards), wide axis = z
    tube('hand',None,[(H0-.012*hd,.017,.026,0),(H0+.03*hd,.017,.038,.35),(H0+.075*hd+np.array([0,0,.002]),.014,.040,.8),(H0+.090*hd,.010,.036,1)],8,sd,hw,uvf=huv,cap=True)
    inn=np.array([-c45,-c45,0]);     # towards the palm
    for nm,cu in(('open',.25),('fist',1.)):
        for fi,(z,ln) in enumerate(((.027,.070),(.009,.080),(-.009,.075),(-.026,.060))):
            a=H0+.084*hd+np.array([0,0,z]);an=[.25*cu+.12,.9*cu+.25,1.9*cu+.35] if nm=='open' else [1.35,2.75,3.6]
            pts=[a];d0=hd
            for q,l in zip(an,(.45,.32,.23)):dd=hd*math.cos(q)+inn*math.sin(q);pts.append(pts[-1]+dd*ln*l)
            tube('hand_'+nm,None,[(pts[0],.0100,.0108,0),(pts[1],.0100,.0108,.4),(pts[2],.0092,.0102,.75),(pts[3],.0070,.0082,1)],4,sd,hw,uvf=lambda u,v,fi=fi:(.32+.045*fi+.04*abs(2*u-1),.55+.18*v),cap=True)
        a=H0+.028*hd+np.array([0,0,.034]);d1=(hd*.75+np.array([0,0,.55])+inn*(.25 if nm=='open' else .7));d1/=np.linalg.norm(d1);b=a+d1*.040;d2=(hd*.95+np.array([0,0,.05 if nm=='open' else -.55])+inn*(.3 if nm=='open' else .55));d2/=np.linalg.norm(d2)
        tube('hand_'+nm,None,[(a-.012*d1,.012,.013,0),(b,.0098,.0105,.6),(b+d2*.032,.0065,.0075,1)],5,sd,hw,uvf=lambda u,v:(.32+.05*abs(2*u-1),.55+.18*v),cap=True)
    # legs
    th,sh,ft='thigh'+s,'shin'+s,'foot'+s;TH=np.array(J['thighL']);KN=np.array(J['shinL']);AN=np.array(J['footL'])
    def wl(k,v,p,th=th,sh=sh,ft=ft):
        y=p[1]
        if y>.92:g=min(1,(y-.92)/.05);return W(pelvis=.35+.5*g,**{th:.65-.5*g})
        if y>.80:g=(y-.80)/.12;return W(**{th:1-.35*g},pelvis=.35*g)
        if y>.565:return W(**{th:1.})
        if y>.445:g=(.565-y)/.12;return W(**{th:1-g,sh:g})
        if y>.125:return W(**{sh:1.})
        g=min(1,(.125-y)/.05);return W(**{sh:1-g,ft:g})
    L=lambda y:np.array([np.interp(y,[.085,.505,.925],[.104,.100,.092]),y,np.interp(y,[.085,.25,.36,.505,.925],[-.018,-.014,-.012,.004,.0])])
    # shorts leg
    P=[(np.array([.078,.955,0]),.090,.112,.02),(np.array([.090,.86,.002]),.104,.124,.24),(np.array([.100,.76,.004]),.103,.116,.50),(np.array([.107,.66,.006]),.100,.110,.76),(np.array([.110,.585,.008]),.102,.110,.96),(np.array([.110,.575,.008]),.100,.108,1.),(np.array([.108,.60,.006]),.078,.082,.92)]
    def shuv(u,v,sd=sd):   # u=0 outside, .25 front, .5 inside, .75 back (mirrored for the right leg)
        f=u<=.5;x=.5+(.46*(1-2*u) if f else .46*(2*u-1));x=x if sd>0 else 1-x
        return at('shF',1-x,v) if f else at('shB',x,v)
    tube('kit',None,P,12,sd,wl,uvf=shuv)
    # thigh+knee skin, sock
    P=[(L(.70),.074,.082,.0),(L(.60),.064,.070,.22),(L(.545),.056,.061,.36),(L(.505),.052,.057,.48),(L(.462),.050,.054,.60),(L(.42),.050,.055,.7)]
    tube('leg',None,P,9,sd,wl,uvf=lambda u,v:(.55+.40*(1-abs(2*((u+.25)%1)-1)),v*.5))
    P=[(L(.468),.0545,.0590,.0),(L(.448),.0560,.0610,.05),(L(.40),.0555,.0635,.18),(L(.345),.0555,.0645,.32),(L(.27),.0480,.0550,.52),(L(.19),.0400,.0450,.72),(L(.125),.0375,.0435,.88),(L(.085),.0385,.0480,1.)]
    tube('kit','sock',P,10,sd,wl)
    # boot: rings along the foot (z)
    bw=lambda k,v,p,ft=ft:W(**{ft:1.});ids=[]
    BT=[(-.072,.026,.100,.018),(-.050,.036,.112,.006),(-.010,.040,.112,.004),(.030,.041,.092,.004),(.075,.045,.070,.004),(.118,.047,.056,.005),(.155,.040,.044,.007),(.180,.022,.030,.012)]
    x0=.106
    for k,(z,hw_,top,bot) in enumerate(BT):
        ln=[];cx=x0+(.006 if z>.05 else 0)
        pr=[(-1,.30),(-.88,.68),(-.45,1.),(.45,1.),(.88,.68),(1,.30),(.86,.0),(-.86,.0)]
        for i,(a,h) in enumerate(pr+[pr[0]]):
            p=np.array([cx+a*hw_,bot+(top-bot)*h,z]);p=p if sd>0 else p*np.array([-1,1,1]);uu=(i/8)
            ln.append(m.v(p,(k/(len(BT)-1),uu),bw(0,0,p)))
        ids.append(ln)
    for k in range(len(ids)-1):
        for i in range(8):
            q=(ids[k][i],ids[k+1][i],ids[k+1][i+1],ids[k][i+1]);m.quad('boot',*(q if sd<0 else q[::-1]))
    for e,fl in((0,1),(-1,0)):
        ln=ids[e];c=m.v(np.mean([m.p[i] for i in ln[:-1]],0),m.uv[ln[0]],m.w[ln[0]])
        for i in range(8):
            q=(ln[i],ln[i+1],c) if (fl^(sd<0)) else (ln[i+1],ln[i],c);m.tri('boot',*q)
# pelvis part of the shorts
PE=[(1.015,.171,.120,.0),(.99,.180,.128,.05),(.93,.188,.134,.20),(.87,.186,.134,.36),(.815,.150,.112,.50),(.790,.06,.07,.55)]
ids=[]
for k,(y,a,b,v) in enumerate(PE):
    R=ring(a,b,16,2.4,ph=0);ln=[]
    for ch,rg,in(('shF',range(0,9)),('shB',range(8,17))):
        for i in rg:
            x,z=R[i%16];p=np.array([x,y,z]);w=W(spine=.4,pelvis=.6) if y>1.0 else W(pelvis=1.) if y>.90 else W(pelvis=1-.35*min(1,abs(x)/.15),**{('thighL' if x>=0 else 'thighR'):.35*min(1,abs(x)/.15)});u=.5+x/.42
            ln.append(m.v(p,at(ch,1-u if ch=='shB' else u,v),w))
    ids.append(ln)
for k in range(len(ids)-1):
    for i in range(17):
        if i==8:continue
        m.quad('kit',ids[k][i+1],ids[k][i],ids[k+1][i],ids[k+1][i+1])
P=np.array(m.p)
# consistent outward winding: per connected piece, compare the area normals with the direction away from the piece's centre
par=list(range(len(P)))
def fd(i):
    while par[i]!=i:par[i]=par[par[i]];i=par[i]
    return i
for T in m.t.values():
    for t in T:
        for q in t[1:]:par[fd(q)]=fd(t[0])
S_={}
for g,T in m.t.items():
    for t in T:a,b,c=P[t];S_.setdefault(fd(t[0]),[]).append((np.cross(b-a,c-a),(a+b+c)/3))
FL={k:sum(float(n@(c-np.mean([x[1] for x in v],0))) for n,c in v)<0 for k,v in S_.items()}
for g,T in m.t.items():m.t[g]=[t[::-1] if FL[fd(t[0])] else t for t in T]
print('pieces',len(S_),'flipped',sum(FL.values()))
json.dump(dict(bones=B,parent=[(-1 if PAR[b] is None else B.index(PAR[b])) for b in B],joint=[J[b] for b in B],pos=np.round(P,4).ravel().tolist(),uv=np.round(np.array(m.uv),5).ravel().tolist(),skin=[x for w in m.w for x in(w[0],w[1],round(w[2],3))],tri={g:[i for t in T for i in t] for g,T in m.t.items()}),open(OUT,'w'))
print('verts',len(P),{g:len(T) for g,T in m.t.items()})
