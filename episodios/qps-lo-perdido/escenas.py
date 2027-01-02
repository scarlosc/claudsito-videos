import sys; A_=sys.argv[1:]; sys.argv=['x']; sys.path[:0]=['/home/claude/claudsito-videos/episodios/prueba-3d-memo']
from memo2 import *
import pickle
_,I,FIN=pickle.load(open('/home/claude/work/perd/voz.pkl','rb')); S=math.sin
COL=['#ff5f95','#ffcf3a','#4a90e2','#53c27a','#ffffff','#a56cf0','#ff8a3a','#e0243f']
def calc(loc,rot,i,s=1,p=None):
    g=grupo(p,loc,rot,s); c=COL[i%8]; d=COL[(i*3+2)%8]; m=clay('k'+c,c,.8); m2=clay('k'+d,d,.8)
    tubo(g,[(0,0,.2),(0,0,.04),(0,-.06,-.06),(0,-.2,-.09)],.07,m,radios=(1,.95,1,.9)); tubo(g,[(0,0,.16),(0,0,.24)],.078,m2,suave=False); bola(g,(0,-.21,-.09),.066,m2,seg=16); bola(g,(0,.0,-.03),.068,m2,seg=14); tubo(g,[(0,0,.08),(0,0,.105)],.075,m2,suave=False)
def pluma(loc,rot,i,s=1):
    g=grupo(None,loc,rot,s); c=('#2f6fe0','#e0243f','#1c1c22')[i%3]; tubo(g,[(0,0,-.16),(0,0,.14)],.022,clay('pl','#fff6e0',.3),suave=False); tubo(g,[(0,0,.1),(0,0,.22)],.028,clay('kp'+c,c,.3),suave=False); obj('pu',torno([(.001,-.22),(.02,-.16)],12),g,clay('kp'+c,c,.3))
def control(loc,rot=(0,0,0),s=1,p=None):
    g=grupo(p,loc,rot,s); bloque(g,(0,0,0),(.2,.06,.52),clay('ctl','#2c2f3a',.35),.03)
    bola(g,(0,-.035,.19),.03,mat('rj','#ff2f46',.3,emi=.6),(1,.5,1),seg=14)
    for a in range(3):
        for b in range(4): bola(g,((a-1)*.055,-.035,.09-b*.075),.02,clay('bt'+COL[(a+b)%4],COL[(a+b)%4],.4),(1,.5,1),seg=10)
def tijera(loc,rot=(0,0,0),s=1,ab=.25,p=None):
    g=grupo(p,loc,rot,s); az=mat('acero2','#dfe6ee',.15,metal=1); na=clay('mgo','#ff8a1f',.3)
    for q in(-1,1):
        h=grupo(g,(0,q*.008,0),(0,q*ab,0)); plano(h,[(-.035,0,0),(.035,0,0),(.03,0,.3),(q*-.01,0,.46)],az,.012); tubo(h,[(q*-.0,0,0),(q*.05,0,-.14)],.02,na,suave=False); tubo(h,[(q*.07+.075*S(k*pi/6),0,-.24+.11*math.cos(k*pi/6)) for k in range(12)],.026,na,True)
    bola(g,(0,-.015,.02),.025,clay('tor','#777777'),seg=12)
def liga(loc,rot,i,s=1): g=grupo(None,loc,rot,s); tubo(g,[(.1*math.cos(k*pi/5),.1*S(k*pi/5),0) for k in range(10)],.015,clay('lg'+COL[i%4],COL[i%4]),True)
def parag(loc,rot,s=1):
    g=grupo(None,loc,rot,s); obj('pg',torno([(.001,.3),(.2,.25),(.38,.06),(.36,.05)],48,lambda a,u:1+.06*u*math.cos(a*8)),g,clay('pgm','#ff4f86')); tubo(g,[(0,0,.36),(0,0,-.35),(.05,0,-.42),(.1,0,-.36)],.015,clay('plo','#8a4a22'))
def cosa(i,loc,rot,s=1):
    k=i%9
    if k in(0,1,2,3,4): calc(loc,rot,i,s*1.15)
    elif k==5: pluma(loc,rot,i,s*1.3)
    elif k==6: control(loc,rot,s*.8)
    elif k==7: liga(loc,rot,i,s*1.3)
    else: (parag if i%2 else tijera)(loc,rot,s*.9)
def casa(ab=0,tiembla=0,noche=False,x0=0):
    bloque(None,(0,0,-.1),(16,16,.2),clay('piso','#c9713a'),0); w=clay('par','#2fa79b',.8); hw=.78; H=2.3
    for q in(-1,1): bloque(None,(x0+q*(4+hw),3.6,4),(8,.2,8.2),w,0)
    bloque(None,(x0,3.6,H+3),(hw*2,.2,6),w,0); bloque(None,(x0,3.5,.08),(0,0,0) if 0 else (.01,.01,.01),w,0)
    bloque(None,(x0,6.5,3),(9,.1,8),mat('afuera','#ffc95c' if not noche else '#1d2f63',.9,emi=1.1 if not noche else .6),0)
    mc=clay('marco','#fff0cf')
    for q in(-1,1): bloque(None,(x0+q*(hw+.06),3.46,H/2),(.16,.16,H+.1),mc,.03)
    bloque(None,(x0,3.46,H+.06),(hw*2+.28,.16,.16),mc,.03)
    g=grupo(None,(x0-hw+tiembla,3.5,0),(0,tiembla*.6,-ab)); pm=clay('puerta','#d8344b'); bloque(g,(hw,0,H/2),(hw*2,.1,H),pm,.02)
    for z in(.62,1.62): bloque(g,(hw,-.06,z),(1.05,.05,.72),clay('tabl','#ef5a6c'),.04)
    bola(g,(hw*1.8,-.1,1.1),.07,mat('oro','#ffc43c',.25,metal=1))
    for x,z,c in((-2.1,1.9,'#ffcf3a'),(2.15,2.05,'#ff8fb5'),(2.0,1.15,'#fff0cf')):
        bloque(None,(x0+x,3.45,z),(.62,.08,.72),clay('mr','#8a4a22'),.03); bloque(None,(x0+x,3.4,z),(.48,.04,.58),clay('cu'+c,c),.01)
def luces3(f=1):
    ambiente('#ffe6c8',.42*f); luz('AREA',(-2.3,-2.6,3.4),'#fff0d8',190*f,1.6,(0,0,.6)); luz('AREA',(2.6,.6,2.6),'#8fd0ff',95*f,.9,(0,0,.7)); luz('AREA',(0,1.5,3.8),'#ffe0b0',110*f,2.5,(0,3.4,1))
def volando(t,n,vel=.9,ini=0,hueco=.45,seed=5):
    r=random.Random(seed)
    for i in range(n):
        f=(t*vel*r.uniform(.8,1.25)+r.random()+ini)%1; a=r.uniform(0,2*pi); R_=r.uniform(hueco,1.5)
        x=R_*math.cos(a)*(.25+f*1.15); z=1.15+R_*S(a)*(.2+f*.85)+.25*S(f*pi); y=3.9-6.6*f
        if z<.05: z=.05
        cosa(i,(x,y,z),(t*r.uniform(-9,9)+i,t*r.uniform(-7,7),i*1.3),.62+.35*f)
def monte(h,n,R=1.5,y0=.3,seed=2,solo=None,fr=True,s=1):
    "monton de cosas: cascara de una loma de altura h"
    r=random.Random(seed)
    if h<.03: return
    bola(None,(0,y0,-.05),1,clay('k#a56cf0','#a56cf0',.8),(R*.86,R*.86,h*.82))
    for i in range(n):
        u=r.random()**.5; a=r.uniform(0,2*pi); x=R*u*math.cos(a); y=y0+R*u*S(a); z=h*math.sqrt(max(0,1-u*u))*.96+.03
        if y>y0+R*.55: continue
        (calc if solo=='c' else lambda l,ro,i,s_: cosa(i,l,ro,s_))((x,y,z),(r.uniform(-1.6,1.6),r.uniform(-1.6,1.6),r.uniform(0,6)),i,s*1.05)
def tio(loc,rot=0,s=1,look=(0,0),mo='smile',ce='alza',bolsa=True,hl=(-.52,-.35,.42),hr=(.52,-.35,.42),t=0,esc=True):
    "el tio: olla de barro con bigote, llega escarchado y con su bolsa de hielo"
    g=grupo(None,loc,(0,0,rot),s); ba=clay('barro','#b8562c'); fr=mat('escar','#eaf7ff',.5,(30,.4),emi=.12); bi=clay('big','#2a1712',.6)
    for q in(-1,1): bola(g,(q*.15,-.06,.05),.1,clay('zt','#3a2415',.35),(1,1.5,.65))
    obj('olla',torno([(.001,.1),(.2,.1),(.36,.28),(.40,.5),(.36,.72),(.27,.84),(.26,.9),(.33,.97),(.3,.985),(.001,.97)],64),g,ba)
    obj('fran',torno([(.397,.44),(.405,.5),(.395,.56)],64),g,clay('frj','#f6d9a0'))
    fy=lambda x,z:-math.sqrt(max(.01,(.405-.55*max(0,z-.56)**1.3*1.6-.25*max(0,.4-z))**2-x*x))-.006
    for q in(-1,1): lente(g,(q*.125,-.315,.70),.092,look,1,P('blanco'),parp=ba)
    bola(g,(0,-.40,.585),.05,clay('nariz','#d9683a'),(1,.9,1))
    for q in(-1,1): tubo(g,[(0,-.425,.53),(q*.1,-.42,.545),(q*.2,-.36,.50),(q*.25,-.33,.56)],.038,bi,radios=(1.1,1.2,.9,.3))
    bz=.455
    if mo=='open': bola(g,(0,-.395,bz),.075,P('boca'),(1.1,.45,.75)); bola(g,(0,-.42,bz-.025),.04,P('lengua'),(1.1,.5,.5))
    else: tubo(g,[(-.07,-.402,bz+.02),(0,-.41,bz),(.07,-.402,bz+.02)],.011,P('boca'))
    for q in(-1,1): tubo(g,[(q*.06,-.34,.825),(q*.13,-.335,.85),(q*.2,-.30,.83)],.018,bi)
    obj('sg',torno([(.001,.97),(.3,.985),(.52,1.0),(.56,1.04),(.5,1.03),(.24,1.03),(.2,1.3),(.1,1.36),(.001,1.35)],56),g,clay('paja2','#f2d27a',.8)); obj('ct',torno([(.243,1.04),(.245,1.1),(.235,1.1)],48),g,clay('cin','#d8344b'))
    if esc:
        r=random.Random(3)
        for i in range(16): a=i*2*pi/16; L=r.uniform(.05,.17); obj('est',torno([(.022,0),(.001,-L)],10),g,fr,(.53*S(a),-.53*math.cos(a),1.02))
        for q in(-1,1): obj('est',torno([(.02,0),(.001,-.1)],10),g,fr,(q*.2,-.385,.48)); bola(g,(q*.26,-.2,.9),.09,fr,(1,.7,.5),seg=16)
        bola(g,(0,-.02,1.36),.17,fr,(1.1,1.1,.3)); bola(g,(.1,-.37,.535),.03,fr,(1.5,.6,.6),seg=12)
    for q,h in((-1,hl),(1,hr)): brazo(g,(q*.36,-.05,.58),h,r=.04,rm=.062,mb=ba,mm=ba,codo=.06)
    return g
def hielo(loc,rot=(0,0,0),s=1):
    g=grupo(None,loc,rot,s); obj('bh',torno([(.001,0),(.25,.01),(.3,.12),(.29,.4),(.2,.52),(.05,.57),(.13,.68),(.001,.66)],40,lambda a,u:1+.04*S(a*7+u*9)),g,mat('bolsa','#bfe8ff',.12,coat=1,emi=.15)); r=random.Random(1)
    for i in range(16): a=r.uniform(-1.3,1.3); z=r.uniform(.08,.42); bloque(g,(.28*S(a),-.28*math.cos(a),z),(.13,.13,.13),mat('cubo','#eefaff',.08,coat=1,emi=.2),.03,(r.random(),r.random(),a))
    bloque(g,(0,-.385,.26),(.50,.03,.21),clay('etq','#2f6fe0'),.01); texto(g,'HIELO',(0,-.408,.26),.165,clay('ltr','#ffffff'),ruta='/home/claude/claudsito-videos/motor/fuentes/lilita-one-latin-400-normal.ttf'); bola(g,(0,0,.57),.06,clay('nudo','#e0243f'),seg=14)
def vaho(t,n=12,x0=0,y0=3.0):
    "copitos que entran con el frio y escarcha en el piso"
    m=mat('copo','#ffffff',.6,emi=.5); r=random.Random(7); e=mat('escp','#dff3ff',.25,coat=1)
    for i in range(n*5): f=(t*.55+r.random())%1; bola(None,(x0+r.uniform(-.8,.8)*(1+1.2*f)+.12*S(t*4+i),y0+.3-1.5*f,r.uniform(.1,2.1)*(1-.45*f)+.1),.016+.014*r.random(),m,seg=8)
    for i in range(7): bola(None,(x0+r.uniform(-.75,.75),y0-.2-r.random()*1.3,.003),r.uniform(.15,.4),e,(1.3,.8,.012),(0,0,i),30)
def cam(d,a,h,mira,le=40,f=2.4,foco=None,giro=0): camara((mira[0]+d*S(a),mira[1]-d*math.cos(a),h),mira,le,foco or mira,f,giro)
T=lambda k:I[k]-.03
def esc(t):
    limpia()
    if t<T('b1'):
        casa(1.9+.1*S(t*20)); luces3(); u=t/3
        volando(t,46,1.0,.55); ag=abs(S(t*7)); tamal((.05*S(t*9),-.35,.08*abs(S(t*12))),.25*S(t*6),1.0,(.7*S(t*8),.5*S(t*6)),1,'O' if int(t*5)%2 else 'open','alza',(-.5,-.25,.75+.15*S(t*19)),(.5,-.25,.75-.15*S(t*17)),ojo=1.22,lad=.14*S(t*5))
        calc((.12,-.55,1.0+.05*S(t*12)),(0,1.3,.4),1,1.1) if t>1.5 else None
        cam(3.0+1.3*ss(t/.7)-.35*u,-.28+.5*ss(u),1.35,(0,-.1,.95),40,2.6,(0,-.4,.7),.05*S(t*3))
    elif t<T('c1'):
        v=t-T('b1'); casa(1.9); luces3(); g=ss(v/1.3); monte(.1+.95*g,150,1.5,.35,solo='c'); volando(t,10,1.2,seed=8)
        if v<1.45: tamal((0,-.55-.3*g,.0),0,.9,(0,.9),1,'o','pena',(-.5,-.2,.6),(.5,-.2,.6)); 
        else:
            p=v-1.45; z=.55+.30*ss(p/.18)+.12*math.exp(-p*4)*S(p*16); tamal((0,.05,z),.3*S(p*5),.9,(0,0) if p<.95 else (.95 if int((p-.95)/.27)%2 else -.95,.35),1,'O' if p<.6 else 'flat','alza' if p<.9 else 'recta',(-.55,-.2,.75),(.55,-.2,.75),ojo=1.2)
            for q,k in((-1,0),(1,6)): calc((q*.5,-.15,z+.72),(0,q*.25,-1.2),k,1.25)
            calc((.02,-.02,z+.93),(.2,1.5,.5),3,1.2)
        zz=ss((v-2.42)/.14); cam(4.1-.7*ss(v/1.3)-.5*ss((v-1.45)/.2)-.95*zz-.1*max(0,v-2.5),.22-.4*v/3.4+.16*zz,1.5,(0,.1,.72+.32*ss((v-1.3)/.3)+.30*zz),40,2.6,(0,-.3,.9))
    elif t<T('d1'):
        v=t-T('c1'); casa(1.9); luces3(); cx=0; r=random.Random(4)
        for i in range(30):
            a=-pi*.95+1.9*pi*i/29; q=min(1,max(0,(v-.02*i)/.18)); x=.62*S(a)*1.1; y=-.25+.55*math.cos(a)*-1; pluma((x,y,.2+2.6*(1-q)),(r.uniform(-.2,.2),r.uniform(-.25,.25),0),i,1.15)
        f=max(0,min(1,(v-.35)/.3)); tv=v>1.25
        tamal((0,-.1,0),0,1,(.55,-.1) if v<1.35 else (0,0),1,'O' if v<.7 else 'flat','alza' if v<1.3 else 'recta',(-.42,-.25,.35),(.36,-.42,.80),ojo=1.1)
        control((.40,-.52,.98+2*(1-f)),(.12,.15+6*(1-f),.1),1.15); monte(.34,60,1.9,1.7,seed=6)
        cam(3.5-.75*ss(v/2),-.25+.35*v/2.2,1.15,(.08,-.1,.66),42,2.2,(.1,-.45,.75))
    elif t<T('e1'):
        v=t-T('d1'); casa(1.9); luces3(); monte(.55,90,1.9,1.5,seed=9); b=S(v*7)
        conchita((0,-.5,.03*abs(b)),.12*b,1.45,(0,0),.08,'smile',None,(-.16,-.62,.30),(.17,-.62,.34),lad=.06*b); tijera((.50,-1.30,.52+.03*abs(b)),(0,.28+.12*b,0),1.15,.22+.1*abs(S(v*11)))
        for i in range(9):
            r=random.Random(i); q=(v*.7+i/9)%1; corazon(r.uniform(-.85,.85),-.7+r.uniform(-.4,.2),.5+1.3*q,.6+.9*S(q*pi))
        tamal((-.78,.35,0),.45,.85,(.8,-.3),1,'flat','pena',(-.45,-.2,.4),(.45,-.2,.4))
        cam(3.3-.5*ss(v/1.6),.3-.42*v/1.9,1.2,(0,-.5,.66),42,2.2,(0,-1.1,.6))
    elif t<T('f1'):
        v=t-T('e1'); k=1.52; toc=0
        for j,a in enumerate((k,k+.22,k+.44)):
            if 0<=v-a<.2: toc=math.exp(-(v-a)*16)
        pa=ss((v-k)/.15); casa(0,.05*toc*S(v*90)); luces3(1-.25*pa); monte(.75+.5*ss(v/.9),170,2.1,1.0,seed=12)
        h=.72+.5*ss(v/.9); sa=.12*toc
        tamal((-.62,-.3,h*.62+sa),pa*2.5,.78,(0,.3),1,'flat' if v<k else 'O','pena',(-.5,-.2,.55),(.5,-.2,.55)); conchita((.1,-.75,h*.42+sa),pa*2.7,.95,(0,0),1,'flat',None); bolillo((.78,-.35,h*.60+sa),pa*2.4,.8,(0,0),1)
        cam(4.9-.3*v-.7*pa,.12-.12*pa,1.9,(0,.4,1.0+.25*pa),40,3.0,(0,-.3,.8) if v<k else (0,3.0,1.2),.02*toc*S(v*70))
    elif t<T('g1'):
        v=t-T('f1'); ab=2.0*ss(v/.22); casa(ab,noche=True); luces3(.95); vaho(t,20); luz('AREA',(0,5.2,2.2),'#bfe4ff',160,1.4,(0,2,.6))
        w=ss((v-.15)/.5); y=5.3-2.75*w; hp=.06*abs(S(v*13))*(w<1); tio((0,y,hp),0,1.15,(0,0) if v<1.3 else (.7*S(v*3),0),'smile','alza',hl=(-.25,-.62,.16),hr=(.25,-.62,.16),t=t); hielo((0,y-.78,-.02+hp),(0,0,0),.72)
        monte(.3,50,1.0,1.0,seed=3,s=.9) if 0 else None
        z=ss((v-1.25)/.25); cam(4.0-1.15*z-.12*v,.16-.1*v/3,1.35-.1*z,(0,y-.3,.86+.08*z),40,2.6,(0,y-.5,.8))
    elif t<T('h1'):
        v=t-T('g1'); casa(2.0,noche=True); luces3(.95); vaho(t,18); u=ss(v/.2); y=2.5
        tio((0,y,.16*abs(S(v*9))),0,1.15,(0,0),'open','alza',hl=(-.3,-.3,1.28),hr=(.3,-.3,1.28)); hielo((0,y-.35,1.42+.16*abs(S(v*9))+.2*u),(0,.15*S(v*14),0),.95)
        cam(3.15-.25*v,-.1+.15*v,.95,(0,y-.3,1.22),38,2.6,(0,y-.5,1.0),.03*S(v*12))
    else:
        v=t-T('h1'); casa(2.0,noche=True); luces3(1); vaho(t,12); monte(.45,90,1.9,1.5,seed=9)
        tio((0,.75,.42+.03*abs(S(t*8))),.1*S(t*4),1.05,(.6*S(t*3),-.4),'smile','alza',hl=(-.3,-.45,.42),hr=(.5,-.2,.98+.1*S(t*14))); hielo((-.05,-.35,.0),(0,0,.1),.95)
        tamal((-.86,-.2,0),.5,.92,(.7,.2),1,'flat','recta',(-.45,-.2,.4),(.42,-.25,.5)); conchita((.88,-.15,0),-.5,1.05,(-.6,.3),1,'O' if 0 else 'flat',None); bolillo((.42,-1.0,0),-.9,.72,(-.6,0),.7,'smile')
        z=ss((v-1.45)/.4); volando(t,int(26*z),1.0,.0,seed=5) if z>.1 else None
        cam(4.7-.45*v,.12-.12*v,1.35,(0,-.1,.88),40,3.0,(0,-.3,.8))
W,H_,SP=(432,768,8); D='r'
if A_ and A_[0]=='chico': W,H_,SP=216,384,6; A_=A_[1:]; D='c'
os.makedirs(D,exist_ok=True)
for n in [int(x) for x in A_]:
    o=os.path.abspath(D+'/%03d.png'%n)
    if os.path.exists(o) and D=='r': continue
    esc(n/12); render(o,W,H_,SP)
