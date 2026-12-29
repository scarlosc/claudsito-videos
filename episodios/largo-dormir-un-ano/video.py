"python3 episodios/largo-dormir-un-ano/video.py salida.mp4 | hoja out.png .5 | hoja out.png t1 t2 | audio x | parte i salida"
import sys,os,pickle; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
from largo import *
from guion import G
V={}
for k in(0,1):
    if os.path.exists(f'/tmp/voz_dor_{k}.pkl'): V.update(pickle.load(open(f'/tmp/voz_dor_{k}.pkl','rb')))
EXTRA=dict(a13=2.9,b5b=1.6,d12=1.6,d14=4.4,g9=.6,g10=1.8,g12=1.4,c16=.8,f9=.8,h11=1.0,b15=.6,e9=.5)
I={}; F={}; t_=.12
for i,q,x,p in G: I[i]=t_; F[i]=t_+(len(V[i])/44100 if i in V else len(x)/17.5); t_=F[i]+p*.95+EXTRA.get(i,0)
FIN=math.ceil(t_*30)/30; SUB=trozos(G,I,F); D=lambda i:F[i]-I[i]
AZ=random.Random(41); CU=[(AZ.uniform(0,6.28),AZ.uniform(.45,1),AZ.choice(['#ffd23c','#ff4f7a','#5fd0ff','#ffffff','#7be05a'])) for _ in range(130)]
def ident(c): c.identity_matrix()
def flash(c,a,col='#ffffff'):
    if a>0: c.save(); ident(c); c.set_source_rgba(*rgb(col,min(1,a))); c.paint(); c.restore()
def gris(c,a): c.save(); c.set_operator(C.OPERATOR_HSL_SATURATION); c.set_source_rgba(.5,.5,.5,a); c.paint(); c.restore()
def tit(c,z,x,y,s,col='#ffd23c',k=1,rot=0,sw=None):
    if k<=0: return
    c.save(); ident(c); c.translate(x,y); c.rotate(rot); c.scale(max(.01,k),max(.01,k)); text(c,z,0,s*.35,s,col,'#12060f',sw or s*.26); c.restore()
def hud(c,z,u=9,col='#ffd23c'):
    k=back(rg(u,.1,.35)); c.save(); ident(c); c.select_font_face('Lilita One'); c.set_font_size(50); w=c.text_extents(z)[2]+70; c.translate(1880-w/2,84); c.scale(max(.01,k),max(.01,k)); rr(c,-w/2,-44,w,88,44); c.set_source_rgba(.07,.03,.10,.78); c.fill_preserve(); c.set_line_width(6); c.set_source_rgba(*rgb(col)); c.stroke(); text(c,z,0,18,50,col); c.restore()
import largo as _L
_c0=_L.FL['cuarto']
def _c1(q):      # el cuarto sin fecha en el cartel
    _c0(q); caja(q,210,120,230,300,8,'#ffc93c',11); guitarra(q,318,330,.30,-1.0); text(q,'ROCK',325,212,78,INK)
_L.FL['cuarto']=_c1
def _c2(q):      # el mismo cuarto, un año despues: otro color
    _c1(q); q.save(); q.set_operator(C.OPERATOR_HSL_COLOR); q.rectangle(LX,LY,1500+420+ -LX-420,LH); q.set_source_rgba(*rgb('#ff8a5a',.85)); q.paint(); q.restore()
_L.FL['cuarto2']=_c2
# ---------- reparto
def tu(e=20,**k):
    g=cl((e-32)/22); P=dict(TU,pelo=mezcla('#2a1a22','#c4bfce',g)); 
    if e>=28: P['barba']=mezcla('#2a1a22','#c4bfce',g)
    if e>=44: P['lentes']=True
    P.update(k); return P
HN=dict(piel='#e3aa80',pelo='#3d2416',estilo='mechon',ropa='#e0243f',ropa2='#9c1430',pant='#3a3f55',zap='#ffffff',capucha=True); HG=dict(HN,bigote=True); CHEF=dict(HG,ropa='#ffffff',ropa2='#d9dbe8',capucha=False)
MAMA=dict(piel='#dba07a',pelo='#4a2a1c',estilo='chongo',ropa='#35b56a',ropa2='#1f7a45',pant='#4a3a6e',zap='#ffc93c',aretes='#ffc93c'); MAMAV=dict(MAMA,pelo='#d9d5e2',lentes=True)
LUCIA=dict(PRIMA,pelo='#7a2f1c',ropa='#ffc93c',ropa2='#c98a10',aretes='#19b5a5'); VECINA=dict(TIA,pelo='#d9d5e2',ropa='#a77bff',ropa2='#6a3fd0',lentes=True)
OTRO=lambda e=45: dict(tu(e),estilo='partido',ropa='#3f6fd0',ropa2='#274a94',capucha=False)
hab=lambda t,u,p:.35+.65*abs(math.sin(t*13)); PARP=lambda t,u,p:'happy' if t%2.9<.11 else 'open'
def val(v,t,u,p): return v(t,u,p) if callable(v) else v
def E(fondo,gente,z=(1.03,1.12),f=(960,540),bl=1.5,tin=None,lz=None,antes=None,desp=None,vi=.5,rot=0):
    f0,f1=f if isinstance(f[0],tuple) else (f,f)
    def plano(c,t,u,p):
        e=ss(p); c.save(); cam(c,mix(z[0],z[1],e),mix(f0[0],f1[0],e),mix(f0[1],f1[1],e),rot=val(rot,t,u,p)); flz(c,fondo,bl)
        if tin: tinte(c,*tin)
        if lz: luz(c,*lz,'suma')
        if antes: antes(c,t,u,p)
        for g in gente:
            x,y,k,P,kw=g; persona(c,val(x,t,u,p),val(y,t,u,p),val(k,t,u,p),val(P,t,u,p),**{a:val(b,t,u,p) for a,b in kw.items()})
        if desp: desp(c,t,u,p)
        vin(c,a=vi); c.restore()
    return plano
def S(*partes):
    "varios planos dentro de una linea: S((0,p1),(.5,p2))  fraccion de la escena"
    def plano(c,t,u,p):
        k=max(i for i,(a,_) in enumerate(partes) if a<=p+1e-6); a=partes[k][0]; b=partes[k+1][0] if k+1<len(partes) else 1; d=u/max(p,1e-6) if p>0 else 1; partes[k][1](c,t,u-a*d,(p-a)/(b-a))
    return plano
def Y(plano,extra):
    def q(c,t,u,p): plano(c,t,u,p); c.save(); ident(c); extra(c,t,u,p); c.restore()
    return q
HUD=lambda z,col='#ffd23c': (lambda c,t,u,p: hud(c,z,u,col))
# ---------- utileria propia
def nota(c,x,y,k,rot,ls,pr=1,col='#fff3a8',sz=58,ink='#2b2f6b',w=None,tiem=0,t=0):
    "nota adhesiva; pr = cuanto se ha escrito 0..1"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); c.select_font_face('Fredoka SemiBold'); c.set_font_size(sz); W_=w or max(c.text_extents(z)[2] for z in ls)+90; H_=len(ls)*sz*1.28+80
    rr(c,-W_/2+12,-H_/2+16,W_,H_,8); c.set_source_rgba(0,0,0,.28); c.fill(); rr(c,-W_/2,-H_/2,W_,H_,8); fs(c,col,9); c.rectangle(-70,-H_/2-24,140,46); c.set_source_rgba(1,1,1,.55); c.fill()
    n=sum(len(z) for z in ls); q=int(pr*n+.5)
    for i,z in enumerate(ls):
        z1=z[:max(0,q)]; q-=len(z)
        if z1: text(c,z1,-W_/2+45,-H_/2+40+sz*(.92+1.28*i)+(tiem*math.sin(i*3+t) if tiem else 0),sz,ink,font='Fredoka SemiBold',al=0)
    c.restore(); return H_*k
def polaroid(c,x,y,k,rot,f,pie='',al=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); caja(c,-190,-220,380,440,8,'#fffdf6',11,.0,.08); c.save(); c.rectangle(-164,-194,328,300); c.clip(); f(c); c.restore(); c.rectangle(-164,-194,328,300); fs(c,None,8); 
    if pie: text(c,pie,0,170,44,INK,font='Fredoka SemiBold')
    c.restore()
def en_foto(col,P,kw={},k=.62,x=0,y=265):
    def f(c): c.set_source_rgba(*rgb(col)); c.paint(); luz(c,0,-60,240,'#ffffff',.35); persona(c,x,y,k,P,**kw)
    return f
def coche(c,x,y,k=1,col='#e0243f',P=None,t=0,kw={},camioneta=False):
    c.save(); c.translate(x,y+3*math.sin(t*23)); c.scale(k,k); el(c,0,6,430,26); c.set_source_rgba(0,0,0,.35); c.fill()
    if P: 
        c.save(); c.rectangle(-200,-620,420,400); c.clip(); persona(c,-10,40,.80,P,piernas=False,**{**dict(hl=(100,40),hr=(90,40)),**kw}); c.restore()
    b=lambda:(c.move_to(-400,-60),c.line_to(-404,-190),c.curve_to(-400,-226,-380,-232,-340,-234),c.line_to(250,-234),c.curve_to(330,-230,400,-206,412,-150),c.line_to(412,-60),c.close_path()); b(); fs(c,col,0); vol(c,b,0,-150,400,.35,.35); b(); fs(c,None,14)
    c.set_line_width(20); c.set_source_rgba(*rgb(INK)); c.move_to(-210,-234); c.line_to(-180,-440); c.line_to(130,-440); c.line_to(220,-234); c.stroke(); c.move_to(-210,-234); c.line_to(-180,-440); c.line_to(130,-440); c.line_to(220,-234); c.set_line_width(8); c.set_source_rgba(*rgb(col)); c.stroke()
    if camioneta: caja(c,-440,-290,220,70,10,col,13)
    line(c,[(20,-226),(20,-70)],8); caja(c,-60,-180,56,16,8,'#dfe3ee',7); el(c,392,-160,18,26); fs(c,'#ffe9a0',8); caja(c,300,-84,130,30,12,'#dfe3ee',9)
    for q in(-250,260): el(c,q,-46,74,74); fs(c,'#26242f',12); el(c,q,-46,34,34); fs(c,'#dfe3ee',9); [line(c,[(q,-46),(q+30*math.cos(t*13+a),-46+30*math.sin(t*13+a))],7) for a in(0,2.1,4.2)]
    c.restore()
def guitarra(c,x,y,k=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); caja(c,60,-20,330,40,8,'#7a4526',10); caja(c,380,-34,80,68,10,'#4a2814',10); b=lambda:(c.move_to(70,-70),c.curve_to(20,-110,-20,-60,-60,-100),c.curve_to(-160,-160,-230,-80,-230,0),c.curve_to(-230,80,-160,160,-60,100),c.curve_to(-20,60,20,110,70,70),c.curve_to(100,30,100,-30,70,-70),c.close_path()); b(); fs(c,'#e59a45',0); vol(c,b,-90,0,170,.35,.4); b(); fs(c,None,12); el(c,-40,0,44,44); fs(c,'#3a1c12',9); caja(c,-170,-34,24,68,6,'#5a2f22',8)
    for q in(-11,-4,4,11): line(c,[(-158,q),(400,q)],2.5,'#fff3d0')
    c.restore()
def silla(c,x,y,k=1,col='#b4552f'): c.save(); c.translate(x,y); c.scale(k,k); [line(c,[(q*78,-150),(q*86,0)],30) for q in(-1,1)]; [line(c,[(q*78,-150),(q*86,0)],15,col) for q in(-1,1)]; caja(c,-104,-390,208,170,24,col,13); caja(c,-116,-180,232,46,14,col,13); c.restore()
def aguacate(c,x,y,k=1,cara=False):
    c.save(); c.translate(x,y); c.scale(k,k); b=lambda:(c.move_to(0,-150),c.curve_to(70,-150,70,-60,110,10),c.curve_to(140,110,60,150,0,150),c.curve_to(-60,150,-140,110,-110,10),c.curve_to(-70,-60,-70,-150,0,-150),c.close_path()); b(); fs(c,'#2f5a2a',13); c.save(); c.scale(.82,.84); b(); fs(c,'#d9e88a',0); c.restore(); el(c,0,52,52,52); fs(c,'#8a5426',10); c.restore()
def uva(c,x,y,r): p=lambda: el(c,x,y,r*.92,r*1.16); p(); fs(c,'#a6d957',0); vol(c,p,x,y,r*1.1,.75,.42,'#2c6a14'); p(); fs(c,None,max(5,r*.15))
def zzz(c,x,y,t,k=1):
    for i in range(3): q=(t*.45+i/3)%1; c.save(); c.translate(x+90*q+20*math.sin(q*6),y-190*q); c.rotate(.2*math.sin(t*2+i)); s=(.5+q)*k*min(1,q*6,(1-q)*4); c.scale(max(.01,s),max(.01,s)); text(c,'Z',0,0,110,'#ffffff',INK,20); c.restore()
def refri(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); caja(c,-300,-900,600,900,34,'#bfe6e8',15); line(c,[(-300,-560),(300,-560)],12); caja(c,220,-520,30,190,14,'#e8f4f6',10); caja(c,220,-720,30,110,14,'#e8f4f6',10); c.restore()
def calendario(c,x,y,k,dia,mes,anio,res=0,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); caja(c,-190,-220,380,460,20,'#fffdf6',14,.0,.08); c.save(); rr(c,-190,-220,380,460,20); c.clip(); c.rectangle(-200,-230,400,120); fs(c,'#e0243f',0); c.restore(); rr(c,-190,-220,380,460,20); fs(c,None,14); text(c,mes,0,-136,84,'#ffffff'); text(c,str(dia),0,72,190,INK); text(c,str(anio),0,196,90+34*res,mezcla('#8a7f8c','#e0243f',res)); c.restore()
def corona_uvas(c): pass
def espejo(c,t,P,kw={},notas=None,k=1.12,y=1010,x=960,bg='#bfe3ea',yo=None):
    "espejo del baño con el reflejo; notas(c) se pega encima"
    caja(c,470,-70,980,850,40,'#c98a2b',18); rr(c,510,-30,900,770,24); c.save(); c.clip(); lin(c,510,-30,1410,740,((0,'#e6f6f8',1),(1,bg,1))); c.paint(); persona(c,x,y,k,P,**kw); c.save(); c.translate(0,0); c.move_to(560,740); c.line_to(860,-30); c.line_to(960,-30); c.line_to(660,740); c.close_path(); c.set_source_rgba(1,1,1,.14); c.fill(); c.move_to(1010,740); c.line_to(1310,-30); c.line_to(1345,-30); c.line_to(1045,740); c.close_path(); c.fill(); c.restore(); c.restore(); rr(c,510,-30,900,770,24); fs(c,None,12)
    if notas: notas(c)
    if yo: persona(c,960,1560,1.75,yo[0],espalda=True,**yo[1])
def cama_c(c,t,P,kw={},col='#3f7be0',xs=250,ys=1040,k=1.25,sent=False):
    cama(c,xs,ys,k)
    if sent: persona(c,xs+300*k/1.2,ys-185*k,k*.98,P,sentado=True,piernas=False,**kw)
    else:
        c.save(); c.translate(xs+205*k,ys-250*k); c.rotate(-1.25); persona(c,0,330*k,k*.92,P,piernas=False,manos=False,**kw); c.restore()
    cobija(c,xs,ys,k,col)
def bajando(t,P): return dict(hl=(-90+50*math.sin(t*14),60),hr=(90+50*math.sin(t*14),60),step=math.sin(t*14),rot=.10,viento=-26,mo='open',eye='wide')
def boca(c,t): pass
def multitud(c,t,n,y,k,est,x0=260,dx=280,seed=3):
    PA=[('#e3aa80','#120c14','gorra','#5fb0ff','#2f6fe0'),('#d99c70','#7a2f1c','largo','#ff8bd0','#e0488f'),('#c98a5e','#2a1a22','copete','#ffc93c','#c98a10'),('#efc09a','#c9762a','chongo','#a77bff','#6a3fd0'),('#b87a50','#17131c','partido','#7be05a','#3f9a35'),('#e8b088','#4a2a5a','mechon','#ff7a4d','#c04a20')]
    for i in range(n): a=PA[(i+seed)%6]; persona(c,x0+i*dx,y+8*math.sin(t*6+i),k,dict(piel=a[0],pelo=a[1],estilo=a[2],ropa=a[3],ropa2=a[4],gorra=a[4],pant='#3a3f55',zap='#ffffff'),**est(i,t))
def fuegos(c,t,L,v=.62):
    for k,(cx,cy,R) in enumerate(L):
        q=(t*v+k*.37)%1; r=R*ss(q*1.8); col=('#ffd23c','#ff4f7a','#5fd0ff','#7be05a')[k%4]; luz(c,cx,cy,R*1.3,col,.3*(1-q),'suma'); [line(c,[(cx+r*.7*math.cos(a),cy+r*.7*math.sin(a)+60*q*q),(cx+r*math.cos(a),cy+r*math.sin(a)+76*q*q)],9*(1-q)+.5,col) for a in [i*math.pi/10 for i in range(20)]]
def notas_mus(c,t,x,y,n=6):
    for i in range(n): q=(t*.42+i/n)%1; c.save(); c.translate(x+130*math.sin(i*2.1+q*4),y-420*q); c.rotate(.3*math.sin(t*3+i)); s=min(1,q*5,(1-q)*3); c.scale(max(.01,s),max(.01,s)); col=('#ffd23c','#ff8bd0','#5fd0ff')[i%3]; line(c,[(18,0),(18,-80)],20); line(c,[(18,0),(18,-80)],9,col); el(c,0,0,24,18); fs(c,col,8); line(c,[(18,-80),(50,-60)],18); line(c,[(18,-80),(50,-60)],8,col); c.restore()
# ================= planos
PL=[]
def P_(i,f,modo='',off=-.07): PL.append((max(0,I[i]+off),f,modo))
T20=tu(20)
# --- A
def a1(c,t,u,p):
    cam(c,1.22+.05*p,900,560,rot=.02*math.sin(t)); flz(c,'cuarto',4); luz(c,1400,250,900,'#ffb070',.35,'suma'); cama(c,120,1060,1.4); persona(c,560,800,1.35,T20,sentado=True,piernas=False,eye='wide',ojos=1.1,look=(.9,-.35),mo='flat' if u<.7 else 'o',cejas='pena',hl=(-30,110),hr=(40,110),rot=-.05); cobija(c,120,1060,1.4)
    persona(c,1390+8*math.sin(t*2),1330,1.75,HG,eye='open',look=(-.8,.1),mo='smile',hl=(-60,150),hr=(60,150),rot=-.06); vin(c,a=.55)
def a2(c,t,u,p):
    z=back(rg(u,.35,.6)); cam(c,1.35+1.15*z+.08*p,1390,mix(520,480,z),rot=.05*z); flz(c,'cuarto',10); luz(c,1390,420,700,'#ffd070',.5,'suma'); [ (c.save(),c.translate(1390,430),c.rotate(i*math.pi/8+t*.3),c.move_to(0,0),c.line_to(-60,1500),c.line_to(60,1500),c.close_path(),c.set_source_rgba(1,.85,.3,.22*z),c.fill(),c.restore()) for i in range(16)]; persona(c,1390,1290,1.55,HG,eye='happy' if u>.9 else 'open',look=(0,0),mo='smile',cejas='alza' if u>.55 else None,hl=(-60,150),hr=(60,150)); vin(c,a=.6)
P_('a1',a1,off=-.2); P_('a2',a2,off=-.02)
def cargador(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); c.move_to(0,0); c.curve_to(60,90,-80,120,10,200); c.set_line_width(20); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(9); c.set_source_rgba(1,1,1,1); c.stroke(); caja(c,-34,-64,68,70,14,'#ffffff',10); line(c,[(-14,-64),(-14,-88)],12); line(c,[(14,-64),(14,-88)],12); c.restore()
P_('a3',E('cuarto',[(680,1010,1.12,T20,dict(eye='tired',look=(.7,.2),mo='flat',hl=(-40,150),hr=(190,-6))),(1210,1000,.80,HN,dict(eye='brillo',mo='smile',hl=(-190,-40),hr=(40,140),rot=lambda t,u,p:.03*math.sin(t*5)))],tin=('#ffd9a0',.55),desp=lambda c,t,u,p:(cargador(c,960,800,1.0),flash(c,.7*(1-rg(u,0,.25))),tit(c,'ANOCHE',250,110,90,'#ffffff')),z=(1.05,1.14),f=(950,600)),'')
P_('a4',E('cuarto',[(620,1040,1.05,T20,dict(eye='wide',look=(.7,-.8),mo='o',hl=(-40,150),hr=(40,150))),(1230,1090,1.40,HG,dict(eye='open',look=(-.7,.5),mo='smile',hl=(-60,140),hr=(70,-120),cr=(120,-20),rot=lambda t,u,p:.02*math.sin(t*3)))],desp=lambda c,t,u,p:cargador(c,1230+168*1.4,1090-505*1.4+4,1.05),z=(1.02,1.10),f=(960,600)))
def a5(c,t,u,p):
    cam(c,1.0+.06*p,960,540); flz(c,'cuarto2' if u>.45 else 'cuarto',1); flash(c,.8*(1-rg(u,.45,.7))*(u>.45)); cam(c,1,960,540) if False else None; persona(c,900,1050,1.15,T20,eye='wide',look=(math.sin(u*8),-.4),mo='o',hl=(-40,150),hr=(40,150)); vin(c,a=.5)
P_('a5',a5)
def pant_act(t,u,p):
    def f(c):
        lin(c,0,-376,0,376,((0,'#1b2a6b',1),(1,'#5a3fd0',1))); c.paint(); text(c,'Actualizaciones',0,-270,44,'#ffffff',font='Fredoka SemiBold'); n=int(43*ss(rg(u,.1,1.0))); el(c,0,-110,118,118); fs(c,'#e0243f',10); text(c,str(n),0,-62,140,'#ffffff')
        c.rectangle(-200,36,400,400); c.clip()
        for i in range(12): y=60+i*92-u*70; rr(c,-154,y,308,76,20); c.set_source_rgba(1,1,1,.2); c.fill(); rr(c,-138,y+14,48,48,12); c.set_source_rgba(*rgb(('#ff7a4d','#7be05a','#ffc93c','#5fd0ff')[i%4])); c.fill(); rr(c,-70,y+44,200,10,5); c.set_source_rgba(1,1,1,.35); c.fill(); rr(c,-70,y+44,200*((t*.4+i*.21)%1),10,5); c.set_source_rgba(1,1,1,1); c.fill()
    return f
def mano_cel(c,t,u,p,f,k=1.12,y=590,P=TU,bg='cuarto',tn=None):
    cam(c,1.0+.10*p,960,540); flz(c,bg,14); 
    if tn: tinte(c,*tn)
    luz(c,960,540,760,'#c08aff',.35,'suma'); celular(c,960,y+8*math.sin(t*2),k,.03*math.sin(t*1.7),f); [ (el(c,960+q*232,y+170,64,58),fs(c,P['piel'],14),[(el(c,960+q*214,y+60+i*58,36,27),fs(c,P['piel'],12)) for i in range(1,4)]) for q in(-1,1)]; vin(c,a=.7)
P_('a6',lambda c,t,u,p: mano_cel(c,t,u,p,pant_act(t,u,p),tn=('#ff8bd0',.4)))
CORTE=dict(T20,estilo='partido',pelo='#c9762a')
P_('a7',E('bano',[],bl=2,antes=lambda c,t,u,p: espejo(c,t,dict(CORTE),dict(eye='wide',ojos=1.12,mo='o' if p<.55 else 'dientes',cejas='pena',look=(.3*math.sin(u*5),0),hl=(-40,150),hr=(60,-150) if p>.5 else (40,150),cr=(120,-30) if p>.5 else None),k=1.45,y=1290),z=(1.0,1.22),f=((960,520),(960,430))),'w')
P_('a8',S((0,E('sala',[(lambda t,u,p:300+p*900,1040,1.15,CORTE,dict(hl=lambda t,u,p:(-60+60*math.sin(t*14),60),hr=lambda t,u,p:(60+60*math.sin(t*14),60),step=lambda t,u,p:math.sin(t*14),rot=.12,viento=-26,mo='open',eye='wide',look=(.8,0)))],z=(1.05,1.05))),(.58,E('cocina',[(1360,1060,1.12,MAMA,dict(eye=PARP,look=(-.8,0),mo='smile',hl=(-60,120),hr=(60,120))),(lambda t,u,p:mix(300,700,ss(p*2)),1070,1.15,CORTE,dict(eye='wide',look=(.9,0),mo='open',mop=hab,hl=(-120,-40),hr=(120,-60),cejas='pena'))]))),'w')
P_('a9',E('cocina',[(1420,1080,1.12,MAMA,dict(eye=PARP,look=(-.6,0),mo='open',mop=hab,hl=(-170,-60),hr=(60,130))),(480,1080,1.12,CORTE,dict(eye='wide',look=(.8,-.2),mo='flat',hl=(-40,150),hr=(40,150)))],antes=lambda c,t,u,p:calendario(c,950,440,1.25,29,'DIC','¿?'),z=(1.02,1.12),f=(960,560)))
def a9b(c,t,u,p): r=back(rg(u,.5,.75)); cam(c,1.15+.5*ss(rg(u,0,.8)),960,500,rot=.02*tem(t,1)*(u>.5)*(u<1)); flz(c,'cocina',12); luz(c,960,480,700,'#ff8a5a',.5*r,'suma'); calendario(c,960,470,1.75,29,'DIC','2026' if u<.5 else '2027',cl(r)); vin(c,a=.65); flash(c,.5*(1-rg(u,.5,.75))*(u>.5),'#ffd23c')
P_('a9b',a9b)
P_('a10',S((0,E('sala',[],antes=lambda c,t,u,p:(sofa(c,960,900+0,1.1),persona(c,700+60*math.sin(t*3),1290,1.2,CORTE,rot=.5,eye='open',look=(.6,.6),mo='flat',hl=(-60,60),hr=(150,60))),z=(1.05,1.12))),(.45,E('cocina',[(960,1250,1.7,CORTE,dict(eye='one' if False else 'open',ojos=1.0,look=lambda t,u,p:(math.sin(t*5),0),mo='flat',cejas='enojo',hl=(-40,150),hr=(-20,-130),cr=(110,-20)))],desp=lambda c,t,u,p:(el(c,960+98*1.7-34,1250-385*1.7-221,120,120),c.set_source_rgba(.8,.95,1,.35),c.fill_preserve(),c.set_line_width(30),c.set_source_rgba(*rgb(INK)),c.stroke_preserve(),c.set_line_width(14),c.set_source_rgba(*rgb('#ffc93c')),c.stroke())))),'w')
def dorm(P,cob='#3f7be0',tn=('#4a3f9a',.55),zz=True,z=(1.05,1.16)):
    def f(c,t,u,p): cam(c,mix(z[0],z[1],ss(p)),800,620); flz(c,'cuarto',3); tinte(c,*tn); cama_c(c,t,P,dict(eye='sleep',mo='o' if math.sin(t*2)>0 else 'flat',mop=.5),cob); (zzz(c,760,560,t) if zz else None); vin(c,a=.7)
    return f
P_('a11',S((0,E('cuarto',[(960,1080,1.25,CORTE,dict(eye='tired',mo='flat',hl=(-60,150),hr=(60,150),rot=lambda t,u,p:.05*math.sin(t*2)))],tin=('#4a3f9a',.5),desp=lambda c,t,u,p:tit(c,'22:58',1640,150,110,'#ffffff'))),(.5,dorm(CORTE))),'')
def ojos_abre(P,yr=None,bg='cuarto',tn=None):
    def f(c,t,u,p):
        a=ss(rg(u,.12,.42)); cam(c,1.5-.1*p,960,540); flz(c,bg,9); (tinte(c,*tn) if tn else None); persona(c,960,1560,1.9,P,eye='wide' if a>.3 else 'sleep',ojos=.9+.2*a,mo='flat',look=(.4*math.sin(u*6),0),hl=(-40,150),hr=(40,150)); vin(c,a=.6); c.save(); ident(c); c.set_source_rgba(*rgb('#07050f')); h=560*(1-a); c.rectangle(0,0,1920,h); c.fill(); c.rectangle(0,1080-h,1920,h); c.fill(); c.restore()
        if yr: hud(c,yr,u-.3)
    return f
D2=dict(T20,estilo='copete',pelo='#e0488f')
P_('a12',ojos_abre(D2,None,tn=('#7be05a',.4)))
def a13(c,t,u,p):
    d=D('a13')+.5
    if u<d+.4:
        cam(c,1.0+.03*math.sin(t*2),960,560); flz(c,'calle',2); tinte(c,'#ffe0c0',.35); x=mix(-300,2300,rg(u,0,d+.7)); [line(c,[(x-520-k*90,640+k*60),(x-700-k*140,640+k*60)],12,'#ffffff') for k in range(4)]; coche(c,x,1010,1.15,'#ff7a2f',HG,t,dict(eye='happy',mo='open')); persona(c,300,1080,.95,D2,eye='wide',look=(min(1,(x-300)/500),0),mo='open',mop=1.2,hl=(-60,-120),hr=(60,-120),cl_=(-110,-20),cr=(110,-20)); 
        if .5<u<1.4: bubble(c,['¡Pip pip!'],min(1500,x+120),300,rg(u,.5,.7),(min(1400,x),520),70)
        vin(c,a=.45); hud(c,'HAN PASADO 2 AÑOS',u-.4)
    else:
        v=u-d-.4; cam(c,1.0+.05*v,960,540); flz(c,'noche',3); luz(c,960,520,900,'#7a5aff',.5,'suma'); reloj(c,960,540,440,v*9,v*3,v*.8,'#fffaf0','#5a3fd0'); vin(c,a=.8); c.save(); ident(c); c.set_source_rgba(.03,.01,.08,.45); c.paint(); c.restore(); tit(c,'¿QUÉ PASARÍA SI CADA VEZ',960,360,112,'#ffffff',back(rg(v,.05,.3))); tit(c,'QUE TE DUERMES',960,500,150,'#ffffff',back(rg(v,.2,.45))); tit(c,'PASARA UN AÑO?',960,680,210,'#ffd23c',back(rg(v,.4,.65)))
P_('a13',a13)
# --- B
D3=tu(23,estilo='partido')
def b1(c,t,u,p):
    cam(c,1.0+.05*p,960,540); degr(c,((0,'#1f5d4a',1),(1,'#123a30',1))); caja(c,60,40,1800,860,20,'#245c48',22,.04,.12); text(c,'DESPIERTO',560,200,110,'#fff6d8'); d=D('b1'); k=rg(u,d*.62,d*.72); reloj(c,560,470,190,math.floor(t*2)*math.pi/30,.4,2,'#eafff4','#ffffff'); text(c,'1 minuto = 1 minuto',560,790,88,'#ffd23c') if k>0 else None; line(c,[(980,120),(980,820)],8,'#fff6d8'); persona(c,1440,1250,1.35,D3,eye=PARP(t,u,p),look=(-.8,-.2),mo='open',mop=hab(t,u,p),hl=(-170,-90+10*math.sin(t*3)),hr=(40,150)); vin(c,a=.45)
def b2(c,t,u,p):
    k=rg(u,.5,1.0); cam(c,1.05,960,540); degr(c,((0,'#1f5d4a',1),(1,'#123a30',1))); caja(c,60,40,1800,860,20,'#245c48',22,.04,.12); text(c,'DORMIDO',480,200,110,'#fff6d8'); reloj(c,480,470,190,u*40,u*14,u*4,'#eafff4','#ffffff'); r=random.Random(4)
    for i in range(46): q=(u*1.1+i/46)%1; a=r.uniform(-1.1,1.1); L=q*1500; hojita(c,480+L*math.cos(a*.6),470+L*math.sin(a)*.75,.35+.9*q,r.uniform(-1,1)+u*3,int((i*7+u*20)%12),1+i%28,al=min(1,q*8)*k,volteo=math.cos(u*6+i))
    tit(c,'8 HORAS = 1 AÑO',1130,850,130,'#ffd23c',back(rg(u,.9,1.2))); vin(c,a=.45)
P_('b1',b1,'w'); P_('b2',b2)
P_('b3',E('sala',[(700,860,.98,MAMA,dict(sentado=True,eye=PARP,mo='smile',hl=(-20,140),hr=(20,140))),(1240,860,1.0,dict(HG),dict(sentado=True,eye='open',look=(.2,.6),mo='flat',hl=(20,60),hr=(-20,60))),(970,1200,1.2,D3,dict(eye='wide',look=lambda t,u,p:(math.sin(t*2.5),0),mo='flat',cejas='pena',hl=(-120,-60),hr=(120,-60)))],antes=lambda c,t,u,p:sofa(c,960,930,1.15),z=(1.03,1.12)),'w')
def b4(c,t,u,p):
    d=D('b4'); cam(c,1.0+.05*p,960,540); flz(c,'cuarto',9); tinte(c,'#ffd9a0',.3); O=dict(D3,estilo='partido')
    for i,(a,x,y,r,f,pie) in enumerate(((.42,430,480,-.08,en_foto('#8fb8ff',dict(O,ropa='#3f6fd0',capucha=False),dict(eye='open',mo='smile',hl=(-60,60),hr=(60,60))),'Trabajando'),(.62,960,520,.04,en_foto('#ffc98a',O,dict(eye='happy',mo='open',hl=(-20,-60),hr=(60,60))),'Comiendo'),(.76,1490,470,-.03,en_foto('#b9f0c8',O,dict(eye='open',look=(0,.8),mo='smile',hl=(40,20),hr=(-40,20))),'Contestando'))):
        k=back(rg(u,d*a,d*a+.25)); 
        if k>0: polaroid(c,x,y,1.45*max(.02,k),r+.4*(1-k),f,pie)
    if u<d*.42: persona(c,960,1150,1.35,D3,eye='wide',mo='flat',look=(0,-.3),cejas='pena',hl=(-40,150),hr=(40,150))
    vin(c,a=.5)
P_('b4',b4)
def baile(t,P,x,y,k,c,ph=0): b=t*7+ph; persona(c,x+30*math.sin(b),y-24*abs(math.sin(b)),k,P,eye='happy',mo='open',mop=1,hl=(-110+50*math.sin(b),-110+70*math.cos(b)),hr=(110+50*math.sin(b),-110-70*math.cos(b)),rot=.12*math.sin(b),step=math.sin(b))
def boda(c,t): 
    flz(c,'sala',3); tinte(c,'#c79bff',.45); [luz(c,960+700*math.sin(t*1.3+i*2),200+200*math.cos(t*1.7+i),380,('#ff4f9a','#5fd0ff','#ffd23c','#7be05a')[i%4],.4,'suma') for i in range(5)]; el(c,960,60,80,80); fs(c,'#dfe6f5',12); [line(c,[(960-80,60+q),(960+80,60+q)],4,'#8f9ab8') for q in range(-60,61,24)]
def b5(c,t,u,p): cam(c,1.0+.08*p,960,560); boda(c,t); baile(t,dict(MAMA,ropa='#ff8bd0',ropa2='#c04a90'),420,1050,1.0,c,1); baile(t,dict(HG,ropa='#2b2b3a',ropa2='#17131c',capucha=False),1500,1050,1.05,c,2); baile(t,dict(D3,estilo='partido',ropa='#2b2b3a',ropa2='#17131c',capucha=False),960,1080,1.25,c); vin(c,a=.45); (flash(c,1-rg(u%1.7,0,.2)) if u>1 else None)
def b5b(c,t,u,p):
    cam(c,1.15+.06*p,960,540); flz(c,'cuarto',10); tinte(c,'#8a7fd0',.35); persona(c,1330,1240,1.45,D3,eye='tired',look=(-.7,.1),mo='flat',cejas='pena',hl=(-190,-60),hr=(40,150),cl_=(-120,40)); polaroid(c,760,560,1.55,-.07,lambda q:(q.set_source_rgba(*rgb('#c04a90')),q.paint(),q.save(),q.scale(.42,.42),baile(t*0+.9,dict(D3,estilo='partido',ropa='#2b2b3a',ropa2='#17131c',capucha=False),0,420,1.35,q),q.restore()),'¡Qué ritmo!'); vin(c,a=.6)
P_('b5',b5,'w'); P_('b5b',b5b)
def b6(c,t,u,p):
    d=D('b6'); k=rg(u,d*.62,d*.72); cam(c,1.02+.08*p,960,540); flz(c,'vacio',0); polvo(c,t,50,'#9fd0ff',.6); luz(c,1330,520,700,'#5fb0ff',.5*k+.1,'suma'); persona(c,560,1080,1.25,D3,eye='open',look=(.9,0),mo='flat',cejas='pena',hl=(-40,150),hr=(40,150)); persona(c,1330,1080,1.25,dict(OTRO(23)),eye='open',look=(0,0),mo='smile',hl=(-40,150),hr=(40,150)); 
    if k>0: [ (el(c,1330+q*54*1.25,1080-(352+185-6)*1.25,30,34),c.set_source_rgba(.6,.9,1,.55*k),c.fill()) for q in(-1,1)]
    line(c,[(945,60),(945,1100)],10,'#5a4a9a'); s=back(rg(u,d*.62,d*.72)); c.save(); c.translate(1330,190); caja(c,-330,-70,660,140,40,'#1b1a33',12); text(c,'PILOTO AUTOMÁTICO',-68,20,52,'#ffffff'); rr(c,215,-34,96,68,34); fs(c,mezcla('#5a5a70','#2fd06a',k),9); el(c,mix(248,278,cl(s)),0,26,26); fs(c,'#ffffff',7); c.restore(); vin(c,a=.6)
P_('b6',b6)
CHAM=dict(D3,ropa='#ffc93c',ropa2='#c98a10')
P_('b7',S((0,E('cuarto',[(960,1100,1.35,CHAM,dict(eye='happy',mo='open',hl=(-120,40),hr=(120,40),rot=lambda t,u,p:.06*math.sin(t*4)))],desp=lambda c,t,u,p:hud(c,'HAN PASADO 4 AÑOS',u))),(.55,E('calle',[(960,1070,1.2,CHAM,dict(eye='wide',mo='flat',cejas='pena',look=lambda t,u,p:(math.sin(t*3),0),hl=(-40,150),hr=(40,150)))],antes=lambda c,t,u,p:multitud(c,t,6,1000,.88,lambda i,t:dict(eye='happy',mo='open',mop=.5+.5*abs(math.sin(t*9+i)),hl=(-20,60),hr=((960-(260+i*280))*.12,20)) if i not in(2,3) else dict(eye='happy',mo='open',hl=(-20,60),hr=(20,60)),200,300),tin=('#c0b0ff',.2)))),'w')
P_('b8',E('calle',[(960,1070,1.25,CHAM,dict(eye='open',mo='flat',cejas='alza',look=lambda t,u,p:(math.sin(t*3),0),hl=(-40,150),hr=(40,150)))],antes=lambda c,t,u,p:multitud(c,t,6,1000,.88,lambda i,t:dict(eye='brillo',mo='o',hl=(-30,-110),hr=(30,-110),cl_=(-110,-10),cr=(110,-10)),200,300,1),tin=('#ffe0a0',.35),desp=lambda c,t,u,p:([ (c.save(),c.translate(960+330*math.cos(a+t),620+260*math.sin(a+t)),c.rotate(t*2),[c.line_to((34 if i%2==0 else 14)*math.cos(i*math.pi/5),(34 if i%2==0 else 14)*math.sin(i*math.pi/5)) for i in range(10)],c.close_path(),fs(c,'#ffd23c',8),c.restore()) for a in [k*math.pi/4 for k in range(8)]],hud(c,'HAN PASADO 5 AÑOS',u))))
def b9(c,t,u,p):
    cam(c,1.0+.10*p,960,540); flz(c,'vacio'); c.rectangle(LX,820,LW,900); fs(c,'#3a2a5a',14); c.move_to(860,-120); c.line_to(1060,-120); c.line_to(1330,840); c.line_to(590,840); c.close_path(); c.set_source_rgba(1,.94,.75,.22); c.fill(); caja(c,720,720,480,200,10,'#e8e4f2',14); caja(c,690,690,540,44,8,'#ffffff',13)
    c.save(); c.translate(960,700); c.scale(1.35,1.35); persona(c,0,185,1.0,dict(CHAM,piel='#cfc9da',pelo='#cfc9da'),piernas=False,eye='sleep',mo='flat',manos=True,hl=(-40,130),hr=(40,130)); c.restore(); caja(c,800,790,320,76,8,'#ffc93c',10); text(c,'CHAMARRA, 2026',960,840,33,INK)
    for x in(420,1500): line(c,[(x,1000),(x,720)],30); line(c,[(x,1000),(x,720)],15,'#e0a92e'); el(c,x,706,26,26); fs(c,'#ffc93c',9)
    c.move_to(420,740); c.curve_to(700,900,1220,900,1500,740); c.set_line_width(34); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(18); c.set_source_rgba(*rgb('#c0243f')); c.stroke(); persona(c,1700,1130,1.1,dict(D3,ropa='#dfe6f5',ropa2='#aab4cc',capucha=False),eye='wide',look=(-.9,-.1),mo='flat',cejas='pena',hl=(60,40),hr=(-60,40),rot=.02*tem(t,1)); vin(c,a=.6); hud(c,'HAN PASADO 6 AÑOS',u)
P_('b9',b9)
P_('b10',E('sala',[(960,1090,1.2,D3,dict(eye='wide',mo='smile',look=(0,0),cejas='pena',hl=(-100,-60),hr=(100,-60)))],antes=lambda c,t,u,p:multitud(c,t,6,960,.85,lambda i,t:dict(eye='happy',mo='open' if i%2 else 'smile',hl=(60+20*math.sin(t*18+i),-10),hr=(-60-20*math.sin(t*18+i),-10)),200,300,2),desp=lambda c,t,u,p:bubble(c,['«¡Un clásico!»'],1480,170,rg(u,1.2,1.4),(1390,360),64,'#fff3b0'),tin=('#ffd9a0',.35)),'w')
def b11(c,t,u,p):
    d=D('b11'); s=u>d*.62; cam(c,1.02+.08*p,960,560); flz(c,'calle',3); tinte(c,'#ffe0b0',.35); caja(c,860,640,860,60,10,'#b4552f',14); caja(c,900,700,780,420,6,'#c96a3c',14); [ (caja(c,820+i*94,170,94,120,0,('#e0243f','#ffffff')[i%2],10)) for i in range(10)]; [line(c,[(x,290),(x,640)],22,'#8a5a2b') for x in(860,1720)]; [aguacate(c,980+i*150,560,.62) for i in range(5)]
    n=int(10**mix(1.7,5.95,ss(rg(u,.5,d*.6)))); caja(c,1060,330,460,150,18,'#fffdf6',13); text(c,f'${n:,}',1290,438,104,'#e0243f'); 
    if s: silla(c,480,1080,1.25,'#3f7be0'); persona(c,480,870,1.15,D3,sentado=True,eye='wide',ojos=1.15,mo='o',cejas='pena',hl=(-10,-130),hr=(10,-130),cl_=(-130,-30),cr=(130,-30),rot=.02*tem(t,1))
    else: persona(c,520,1080,1.2,D3,eye='open',look=(.9,-.2),mo='open',mop=hab(t,u,p),hl=(-40,150),hr=(180,-20))
    vin(c,a=.45)
P_('b11',b11,'w')
def b12(c,t,u,p):
    d=D('b12'); q=u>d*.62; cam(c,1.02+.08*p,960,540); flz(c,'noche',4); fuegos(c,t,((420,220,240),(1500,200,260),(980,120,220)),.9); caja(c,LX,860,LW,700,0,'#8f3b3f',14); n=int(min(5,1+u/(d*.13)))
    persona(c,960,1230,1.5,D3 if not q else dict(D3,piel='#a9cf8a'),piernas=False,eye='open' if not q else 'apretados',look=(0,.7),mo='o' if not q else 'onda',mop=1+.4*math.sin(t*16),hl=(-150,120),hr=(150,120),cejas='pena' if q else None); caja(c,LX,960,LW,700,0,'#8f3b3f',14); el(c,960,1010,420,64); fs(c,'#ffffff',12); [uva(c,680+(i%12)*52-(i//12)*0+26*((i//12)%2),990-(i//12)*56,30) for i in range(12*min(4,n))]; tit(c,f'NOCHE {n}',250,110,96,'#ffd23c'); vin(c,a=.5)
P_('b12',b12,'w')
def b13(c,t,u,p):
    d=D('b13'); cam(c,1.0+.05*p,960,540); flz(c,'cuarto',12); tinte(c,'#6a5aa8',.5); c.rectangle(LX,LY,LW,LH); c.set_source_rgba(*rgb('#2f2a63',.55)); c.fill()
    for a,z,y,s in((.30,'1 noche  =  1 año',230,120),(.55,'1 semana  =  7 años',450,130),(.80,'1 mes  =  30 años',690,150)):
        k=rg(u,d*a,d*a+.4)
        if k>0: c.save(); c.rectangle(120,y-170,mix(0,1300,k),220); c.clip(); text(c,z,170,y,s,'#fff6d8' if a<.8 else '#ffd23c',al=0); c.restore()
    persona(c,1610,1130,1.25,D3,espalda=True,hl=(-40,150),hr=(-70+30*math.sin(t*9),-150),cr=(90,-60)); vin(c,a=.6)
P_('b13',b13)
def b14(c,t,u,p):
    d=D('b14'); cam(c,1.0+.05*p,960,540); flz(c,'vacio'); L=((470,20,.0),(960,35,.18),(1450,50,.34))
    for i,(x,e,a) in enumerate(L):
        k=back(rg(u,d*a,d*a+.3)); 
        if k>0: luz(c,x,560,420,('#5fd0ff','#a77bff','#ff8a5a')[i],.45,'suma'); persona(c,x,1010,1.18*max(.02,k),tu(e),eye=('open','open','tired')[i],mo=('smile','flat','flat')[i],hl=(-40,150),hr=(40,150)); text(c,f'{e} años',x,235,104,'#ffffff','#12060f',26)
    k=rg(u,d*.66,d*.75)
    if k>0: tit(c,'30 DÍAS DE RECUERDOS',960,840,120,'#ffd23c',back(k))
    vin(c,a=.6)
P_('b14',b14)
def b15(c,t,u,p):
    d=D('b15'); q=u>d*.62; cam(c,1.25+.35*ss(p),960,470); flz(c,'cuarto',10); tinte(c,'#ff9a5a',.35); luz(c,960,400,800,'#ffb040',.4,'suma'); persona(c,960,1220,1.5,tu(25),eye='wide',ojos=1.1,mo='flat' if not q else 'dientes',cejas='enojo',hl=(-40,150),hr=(40,150),rot=.01*tem(t,1)*q); vin(c,a=.65); tit(c,'NO DORMIR. NUNCA MÁS.',960,820,150,'#ffd23c',back(rg(u,d*.6,d*.7)),-.03)
P_('b15',b15)
# --- C
T25=tu(25); ROJOS=lambda c,x,y,k: None
def tele(c,x,y,k,t): c.save(); c.translate(x,y); c.scale(k,k); caja(c,-280,-330,560,340,20,'#1b1826',14); rr(c,-252,-304,504,284,10); c.set_source_rgba(*rgb(('#5fb0ff','#ff8a5a','#7be05a','#a77bff')[int(t*3)%4])); c.fill(); caja(c,-60,10,120,40,6,'#1b1826',10); luz(c,0,-150,500,('#5fb0ff','#ff8a5a','#7be05a','#a77bff')[int(t*3)%4],.4,'suma'); c.restore()
def pan(c,x,y,k=1,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); b=lambda:(c.move_to(-170,20),c.curve_to(-160,-90,160,-90,170,20),c.curve_to(150,70,-150,70,-170,20),c.close_path()); b(); fs(c,'#e6a552',0); vol(c,b,0,-20,170,.4,.4); b(); fs(c,None,13); c.move_to(-90,-30); c.curve_to(-40,-60,40,-60,90,-30); c.set_line_width(13); c.set_source_rgba(*rgb('#b26a28')); c.stroke(); c.restore()
P_('c1',S((0,E('cuarto',[(960,1080,1.25,T25,dict(eye='happy',mo='open',hl=lambda t,u,p:(-120+50*math.sin(t*12),20),hr=lambda t,u,p:(-60+90*math.sin(t*12),40),rot=lambda t,u,p:.08*math.sin(t*12)))],tin=('#4a5ad0',.35),desp=lambda c,t,u,p:tit(c,'NOCHE 1',250,110,96))),(.36,E('sala',[(960,900,1.1,T25,dict(sentado=True,eye='brillo',mo='smile',hl=(-20,130),hr=(20,130)))],antes=lambda c,t,u,p:sofa(c,960,960,1.1),tin=('#3a3f9a',.5),desp=lambda c,t,u,p:tele(c,960,1330,1.1,t),z=(1.0,1.05))),(.66,E('cocina',[(900,1120,1.3,T25,dict(eye='happy',mo='open',hl=(-150,-60),hr=(150,-60)))],desp=lambda c,t,u,p:[pan(c,1060+i*30-60,520-i*0-60*abs(math.sin(t*5+i)),.55,.1*i) for i in(0,)]))),'w')
def c2(c,t,u,p):
    d=D('c2'); a=ss(rg(u,0,d*.5)); cam(c,1.02+.1*p,1100,520); flz(c,'cuarto',1.5); tinte(c,mezcla('#4a4aa0','#ffe0b0',a),.55*(1-a)+.1); luz(c,1455,300,1200,'#ffb040',.7*a,'suma'); j=max(0,math.sin(t*9))*70*(u>d*.5); persona(c,900,1080-j,1.25,T25,eye='wide' if u<d*.5 else 'happy',look=(.8,-.3),mo='o' if u<d*.5 else 'open',mop=1.2,hl=(-40,150) if u<d*.5 else (-110,-170),hr=(40,150) if u<d*.5 else (110,-170)); vin(c,a=.45); (tit(c,'¡SIGUE SIENDO HOY!',960,170,140,'#ffd23c',back(rg(u,d*.62,d*.72)),-.03))
P_('c2',c2)
P_('c3',E('cocina',[(960,1260,1.6,T25,dict(eye='happy',mo='open',mop=.8,hl=(90,20),hr=(-90,20),cl_=(-40,90),cr=(40,90),rot=lambda t,u,p:.05*math.sin(t*5)))],desp=lambda c,t,u,p:(pan(c,960,800,1.35,.05*math.sin(t*5)),[gota(c,960+q*110,(480+((t*160+i*70)%210)),1.1) for q in(-1,1) for i in(0,1)]),bl=5,z=(1.05,1.14),f=(960,560)))
def perchero(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); line(c,[(0,0),(0,-620)],40); line(c,[(0,0),(0,-620)],22,'#8a5a2b'); [ (line(c,[(0,-20),(q*110,20)],34),line(c,[(0,-20),(q*110,20)],17,'#8a5a2b'),line(c,[(0,-540),(q*110,-610)],30),line(c,[(0,-540),(q*110,-610)],14,'#8a5a2b')) for q in(-1,1)]; caja(c,-120,-520,240,330,40,'#5a3fd0',13); el(c,0,-650,130,28); fs(c,'#e3bd6a',11); caja(c,-70,-740,140,90,30,'#e3bd6a',11); c.restore()
P_('c4',S((0,E('cuarto',[],antes=lambda c,t,u,p:(caja(c,300,700,300,240,20,'#c96a3c',13),pan(c,1300,1000,.8,.4),[taza(c,700+i*130,1000,.6,('#e0488f','#18b3a6','#ffc93c')[i%3]) for i in range(5)],persona(c,1000,1080,1.2,T25,eye='tired',mo='flat',hl=(-60,150),hr=(60,150),rot=.06*math.sin(t*1.6))),desp=lambda c,t,u,p:tit(c,'NOCHE 2',250,110,96),tin=('#5a5ad0',.4))),(.45,E('cuarto',[(620,1080,1.2,T25,dict(eye='tired',look=(.7,0),mo='smile',hl=(-60,150),hr=lambda t,u,p:(150,-120+30*math.sin(t*8)),rot=lambda t,u,p:.05*math.sin(t*2)))],antes=lambda c,t,u,p:perchero(c,1290,1070,1.05),desp=lambda c,t,u,p:(tit(c,'NOCHE 3',250,110,96),bubble(c,['Buenas noches, tío'],860,190,rg(u,.5,.7),(720,330),64)),tin=('#4a4ab0',.5)))),'w')
RG=dict(piel='#efc09a',pelo='#6b4a2a',estilo='partido',ropa='#8fae9a',ropa2='#6a8a78',pant='#4a4a5a',zap='#3a2a2a')
def sepia(c,a=.7): gris(c,a); tinte(c,'#e8c89a',.55)
def c5(c,t,u,p):
    d=D('c5'); n=int(mix(1,11,rg(u,d*.45,d*.9))); cam(c,1.02+.08*p,960,560); flz(c,'cuarto',4); cama(c,860,1050,1.05); persona(c,680,1080,1.2,RG,eye='open' if n<4 else 'tired',mo='smile' if n<6 else 'flat',look=(.3,0),hl=(-40,150),hr=(40,150)); caja(c,1120,170,560,390,12,'#fff6d8',14); text(c,'FERIA DE CIENCIAS',1400,250,52,INK); text(c,f'DÍA {n}',1400,440,170,'#c0243f'); sepia(c); vin(c,a=.65); tit(c,'1964',270,130,150,'#ffffff')
P_('c5',c5,'w')
def c6(c,t,u,p): cam(c,1.15+.1*p,960,480); flz(c,'cuarto',8); persona(c,960,1220,1.5,dict(RG,piel='#cfd0a0'),eye='tired',mo='onda',cejas='pena',hl=(60,40),hr=(-20,-130),cl_=(-60,90),cr=(110,-20),rot=.06*math.sin(t*2.4)); [text(c,z,960+(420+30*math.sin(t+i))*q,250+i*120+20*math.sin(t*2+i),110,'#ffffff','#12060f',24) for i,(z,q) in enumerate((('¿Mi nombre?',-1),('¿Lunes?',1),('¿Qué?',-1)))]; sepia(c); vin(c,a=.65)
P_('c6',c6)
def c7(c,t,u,p):
    d=D('c7'); 
    if u<d*.70:
        cam(c,1.0+.05*p,960,540); degr(c,((0,'#8a1220',1),(1,'#4a0812',1))); c.save(); c.translate(960,440); [ (c.rotate(math.pi/8),c.move_to(0,0),c.line_to(-70,1500),c.line_to(70,1500),c.close_path(),c.set_source_rgba(1,.4,.3,.12),c.fill()) for _ in range(16)]; c.restore(); k=back(rg(u,.05,.3)); c.save(); c.translate(960,390); c.scale(k,k); c.move_to(0,-330); c.line_to(370,280); c.line_to(-370,280); c.close_path(); fs(c,'#ffc93c',36); text(c,'!',0,220,430,INK); c.restore(); vin(c,a=.5); tit(c,'NO LO INTENTES',960,800,170,'#ffffff',back(rg(u,.3,.5)))
    else:
        v=u-d*.70; dorm(tu(20,estilo='mechon'),tn=('#5a4ab0',.5),z=(1.0,1.06))(c,t,v,v/2.2); tit(c,'TÚ DUÉRMETE',1420,230,110,'#ffffff',back(rg(v,.25,.5)))
P_('c7',c7,'w')
def c8(c,t,u,p):
    d=D('c8'); a=u/d; B=dict(T25,pelo='#2a1a22'); 
    if a<.40: cam(c,1.05+.05*p,960,540); flz(c,'cocina',5); persona(c,960,1240,1.5,B,eye='wide',ojos=1.15,mo='dientes',hl=(-150,10),hr=(150,10),rot=.02*tem(t,1)); [taza(c,360+(i%7)*200,1010-(i//7)*120,.75,('#e0488f','#18b3a6','#ffc93c','#5fb0ff')[i%4],1,t+i) for i in range(14)]; z='CAFÉ'
    elif a<.58: cam(c,1.1,960,540); flz(c,'bano',4); persona(c,960,1180,1.45,B,eye='apretados',mo='dientes',hl=(80,20),hr=(-80,20),rot=.03*tem(t,1)); lluvia(c,t,150,.9,.02,1900); z='AGUA FRÍA'
    elif a<.76: cam(c,1.1,960,540); boda(c,t); baile(t*1.3,B,960,1120,1.35,c); z='MÚSICA'
    else: cam(c,1.2+.15*p,960,470); flz(c,'cuarto',8); tinte(c,'#7a6ad0',.4); persona(c,960,1230,1.55,B,eye='tired',mo='onda',hl=(-40,150),hr=(40,150),rot=.08*math.sin(t*1.7)); z='5 DÍAS'
    vin(c,a=.5); tit(c,z,960,170,150,'#ffd23c')
P_('c8',c8,'w')
def noche_h(c,t,u,p,yo,her,desp=None,z=(1.04,1.12),f=(960,600)):
    cam(c,mix(*z,ss(p)),*f); flz(c,'cuarto',2.5); tinte(c,'#3f3a8a',.62); luz(c,960,560,760,'#ffb860',.6,'suma'); cama(c,160,1090,1.15); silla(c,1330,1090,1.15); persona(c,620,860,1.12,T25,sentado=True,**yo); (persona(c,1330,880,1.15,HG,sentado=True,**her) if her is not None else None); caja(c,930,820,110,260,10,'#8a5a3a',12); caja(c,900,640,170,130,20,'#ffe08a',12); line(c,[(985,770),(985,820)],16); (desp(c,t,u,p) if desp else None); vin(c,a=.65)
P_('c9',lambda c,t,u,p: noche_h(c,t,u,p,dict(eye=PARP(t,u,p),look=(.8,0),mo='open' if (t%3)<1.5 else 'smile',mop=hab(t,u,p),hl=(-20,140),hr=(60,20)),dict(eye='open',look=(-.8,0),mo='smile' if (t%3)<1.5 else 'open',mop=hab(t,u,p),hl=(-60,30),hr=(20,140))))
def gorro(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); caja(c,-120,-50,240,70,12,'#ffffff',12); [ (el(c,q*78,-110,82,76),fs(c,'#ffffff',12)) for q in(-1,1)]; el(c,0,-140,96,86); fs(c,'#ffffff',12); el(c,0,-96,130,54); fs(c,'#ffffff',0); c.restore()
def c10d(c,t,u,p):
    k=rg(u,D('c10')*.55,D('c10')*.55+.3)
    if k>0: s=back(k); c.save(); c.translate(960,250); c.scale(max(.01,s),max(.01,s)); el(c,0,0,230,170); fs(c,'#ffffff',14); [ (el(c,190+i*56,150+i*56,34-i*12,28-i*9),fs(c,'#ffffff',11)) for i in(0,1)]; gorro(c,0,60,1.0); c.restore()
P_('c10',lambda c,t,u,p: noche_h(c,t,u,p,dict(eye='open',look=(.9,0),mo='smile',hl=(-20,140),hr=(20,140)),dict(eye='open',look=(-.3,.6),mo='open',mop=hab(t,u,p),cejas='pena',hl=(20,60),hr=(-20,60)),c10d,(1.12,1.22),(1010,560)))
P_('c11',lambda c,t,u,p: noche_h(c,t,u,p,dict(eye='open',look=(.4,.6),mo='sad',cejas='pena',hl=(-20,140),hr=(20,140)),dict(eye='open',look=(-.9,.1),mo='flat',hl=(20,100),hr=(-20,100)),None,(1.35,1.5),(720,470)))
P_('c12',lambda c,t,u,p: noche_h(c,t,u,p,dict(eye='happy',mo='open',mop=hab(t,u,p),hl=(-20,140),hr=(40,120),rot=.05*math.sin(t*9)),dict(eye='happy',mo='open',mop=hab(t+.1,u,p),hl=(40,90),hr=(-40,90),rot=-.05*math.sin(t*9)),lambda c,t,u,p:tit(c,'4:00 A.M.',250,110,96,'#ffffff')))
def c13(c,t,u,p):
    q=math.sin(math.pi*cl(rg(u,.05,.42)))**.5 if u<.24 else (1 if u<.9 else 1); noche_h(c,t,0,.9,dict(eye='happy',mo='smile',hl=(-20,140),hr=(20,140)),dict(eye='happy',mo='smile',hl=(20,90),hr=(-20,90))); c.save(); ident(c); c.set_source_rgba(*rgb('#05030b')); h=560*min(1,rg(u,.35,.6)); c.rectangle(0,0,1920,h); c.fill(); c.rectangle(0,1080-h,1920,h); c.fill(); c.restore()
P_('c13',c13)
def c14(c,t,u,p): cam(c,1,960,540); c.set_source_rgba(*rgb('#05030b')); c.paint(); reloj(c,960,470,300,(math.floor(u/.7)+back(rg(u%.7,0,.12)))*math.pi/30,.1,4.2,'#1b1533','#3a2a6a'); vin(c,a=.8)
P_('c14',c14)
P_('c15',S((0,E('cuarto',[(620,860,1.12,tu(26,estilo='partido'),dict(sentado=True,eye='wide',look=(.9,0),mo='o',cejas='pena',hl=(-20,140),hr=(150,-30)))],antes=lambda c,t,u,p:(cama(c,160,1090,1.15),silla(c,1330,1090,1.15)),tin=('#9ab0ff',.35),z=(1.04,1.14),f=((960,600),(1180,640)),desp=lambda c,t,u,p:hud(c,'HA PASADO OTRO AÑO',u)))))
P_('c16',E('cocina',[],antes=lambda c,t,u,p:(refri(c,960,1120,1.25),polaroid(c,900,470,1.05,-.05,lambda q:(en_foto('#8fd0ff',CHEF,dict(eye='happy',mo='open',hl=(-60,40),hr=(90,-90)),k=.55,y=290)(q),gorro(q,0,-55,.62)),'¡Lo logré!'),caja(c,1090,330,130,90,8,'#ffc93c',10),el(c,1155,300,16,16),fs(c,'#e0243f',7)),desp=lambda c,t,u,p:persona(c,1560,1180,1.2,tu(26,estilo='partido'),eye='open',look=(-.9,-.1),mo='smile' if p>.6 else 'flat',cejas='pena',hl=(-40,150),hr=(40,150)),z=(1.05,1.30),f=((1100,560),(960,480)),bl=5),'w')
# --- D
def d1(c,t,u,p):
    d=D('d1'); off=(u%1.5)>1.05 and u>1; cam(c,1.02+.07*p,960,540); flz(c,'vacio'); luz(c,960,480,800,'#ff7ab0',0 if off else .5,'suma'); s=1+.02*math.sin(t*5)
    c.save(); c.translate(960,470); c.scale(1.5*s,1.5*s); col='#ff9ab8' if not off else '#4a4560'; b=lambda:(c.move_to(-210,40),c.curve_to(-270,-40,-210,-130,-140,-130),c.curve_to(-110,-200,-10,-210,20,-170),c.curve_to(90,-210,180,-160,180,-100),c.curve_to(260,-70,250,40,190,60),c.curve_to(170,130,80,130,50,90),c.curve_to(-20,140,-110,130,-130,80),c.curve_to(-180,90,-210,70,-210,40),c.close_path()); b(); fs(c,col,0); vol(c,b,0,-40,230,.4,.35); b(); fs(c,None,13)
    for L in(((-140,-60),(-90,-100),(-40,-60)),((-20,-120),(20,-70),(80,-110)),((60,-20),(110,-60),(170,-20)),((-110,30),(-50,0),(0,50))): line(c,L,11,mezcla(col,'#7a1a3a',.5))
    eyes(c,0,0,62,'sleep' if off else 'open',(0,0),1.1); mouth(c,0,62,'o' if off else 'smile',.6); c.restore(); (zzz(c,1240,330,t*2) if off else None); tit(c,'MICROSUEÑO',960,150,130,'#ffffff',back(rg(u,d*.12,d*.2))); vin(c,a=.6)
P_('d1',d1,'w')
P_('d2',E('cuarto',[(960,1220,1.5,tu(27),dict(eye='tired',mo='sad',cejas='pena',hl=(-120,-40),hr=(120,-40),rot=lambda t,u,p:.03*math.sin(t*2)))],bl=8,tin=('#6a6ad0',.45)))
YO28=tu(27)
P_('d3',E('bano',[],bl=2,antes=lambda c,t,u,p:espejo(c,t,YO28,dict(eye='open',look=(0,.3),mo='flat' if p<.6 else 'smile',cejas='alza' if p>.6 else None,hl=(-40,150),hr=lambda *a:(0,0)) if False else dict(eye='open',look=(0,.3),mo='flat' if p<.6 else 'smile',cejas='alza' if p>.6 else None,hl=(-40,150),hr=(60,-60),cr=(120,40)),k=1.35,y=1230),z=(1.0,1.12),f=(960,500)),'w')
N1=['Para quien viva aquí','cuando yo no estoy:']; N1b=['1. Háblale a mamá.','2. Haz ejercicio.','3. Por favor,','    deja de bailar.']
def d4(c,t,u,p): cam(c,1.05+.12*p,960,470); flz(c,'bano',3); espejo(c,t,YO28,dict(eye='open',look=(-.6,-.2),mo='smile',hl=(-40,150),hr=(40,150)),k=1.35,y=1230,x=1130); nota(c,770,300,1.0*back(rg(u,.15,.4))+.01,-.05,N1,rg(u,.6,D('d4')),sz=54); persona(c,1240,1600,1.75,YO28,espalda=True,hl=(-150,-200),cl_=(-120,-60),hr=(40,150)); vin(c,a=.5)
P_('d4',d4)
def nota_g(ls,dur,col='#fff3a8',rot=-.03,sz=92,ink='#2b2f6b',tiem=0,bg='bano',a0=.05,tn=None):
    def f(c,t,u,p): cam(c,1.0+.06*p,960,500); flz(c,bg,12); (tinte(c,*tn) if tn else None); luz(c,960,450,800,'#fff6d8',.35,'suma'); nota(c,960,430,1.0,rot+.01*math.sin(t),ls,rg(u,dur*a0,dur*.97),col,sz,ink,tiem=tiem,t=t); vin(c,a=.5)
    return f
P_('d5',nota_g(N1b,D('d5')))
P_('d6',S((0,dorm(YO28)),(.17,ojos_abre(tu(28,estilo='copete'))),(.38,E('bano',[],bl=2,antes=lambda c,t,u,p:espejo(c,t,tu(28,estilo='copete'),dict(eye='wide',look=(-.5,-.3),mo='o',cejas='alza',hl=(-40,150),hr=(40,150)),lambda c:(nota(c,730,130,.62,-.05,N1b,1,sz=50),nota(c,740,470,.72*back(rg(p,.3,.42))+.01,.04,['1. Le hablo diario.','2. Mírate los brazos.','3. No.'],1,'#bfe6ff',50,'#7a1f3a')),k=1.35,y=1230,x=1130),desp=lambda c,t,u,p:hud(c,'HA PASADO OTRO AÑO',u),z=(1.0,1.22),f=((960,500),(860,430))))))
P_('d7',nota_g(['1. Le hablo diario.','2. Mírate los brazos.','3. No.'],D('d7'),'#bfe6ff',.03,100,'#7a1f3a'))
def d8(c,t,u,p):
    d=D('d8'); k=back(rg(u,d*.62,d*.8)); cam(c,1.15+.1*k,960,500); flz(c,'bano',6); luz(c,960,450,800,'#ffd070',.5*k,'suma'); P=tu(28,estilo='copete'); persona(c,960,1190,1.45,P,eye='wide' if k>.1 else 'open',look=(-.9,.1) if u<d*.4 else (.9,.1) if u<d*.62 else (0,0),mo='flat' if k<.1 else 'smile',cejas='alza',hl=(-150,-110),cl_=(-170,20),hr=(150,-110),cr=(170,20))
    for q in(-1,1): m=lambda: el(c,960+q*(98+128)*1.45,1190-385*1.45+6*1.45,62*(.6+.8*k),52*(.6+.8*k)); m(); fs(c,P['ropa'],0); vol(c,m,960+q*226*1.45,1190-385*1.45,60,.4,.3); m(); fs(c,None,12)
    vin(c,a=.5); tit(c,'¡ÓRALE!',960,170,170,'#ffd23c',k,-.05)
P_('d8',d8)
def d9(c,t,u,p):
    r=random.Random(7); n=int(3+26*ss(rg(u,.3,D('d9')))); cam(c,1.0+.05*p,960,480); flz(c,'bano',3); espejo(c,t,tu(28+int(p*7)),dict(eye=PARP(t,u,p),mo='smile',hl=(-40,150),hr=(40,150)),k=1.35,y=1230)
    for i in range(n): x,y=r.uniform(420,1500),r.uniform(-60,760); ro=r.uniform(-.2,.2); (nota(c,x,y,.42,ro,['~~~~~~~~','~~~~~~','~~~~~~~'],1,('#fff3a8','#bfe6ff')[i%2],54,('#2b2f6b','#7a1f3a')[i%2]) if abs(x-960)>230 or y<120 else None)
    vin(c,a=.5); hud(c,f'HAN PASADO {int(mix(8,15,p))} AÑOS',u+1)
P_('d9',d9,'w')
def cochinito(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); [caja(c,q*80-26,-60,52,66,10,'#ff9ab8',11) for q in(-1,1)]; b=lambda: el(c,0,-150,190,130); b(); fs(c,'#ff9ab8',0); vol(c,b,0,-150,190,.4,.35); b(); fs(c,None,13); el(c,170,-140,46,40); fs(c,'#ff7f9c',11); [ (el(c,160+q*16,-140,6,9),fs(c,INK,0)) for q in(-1,1)]; el(c,90,-190,12,14); fs(c,INK,0); caja(c,-50,-284,100,16,6,'#5a2036',6); c.restore()
def d10(c,t,u,p):
    d=D('d10')
    if u<d*.42: cam(c,1.05+.05*p,960,560); flz(c,'sala',6); cochinito(c,960,980,1.9); [ (el(c,960,300+((t*620+i*160)%420),44,44),fs(c,'#ffc93c',11),text(c,'$',960,322+((t*620+i*160)%420),56,'#b87a10')) for i in range(2)]; tit(c,'AHORRA  ✓'.replace('✓',''),420,170,130,'#7be05a')
    else: v=u-d*.42; q=v>d*.30; cam(c,1.0+.05*p,960,560); flz(c,'calle',3); tinte(c,'#ffe0c0',.35); (coche(c,1150,1040,1.35,'#3f7be0',None,0,{},True) if q else (c.save(),c.set_dash([40,30],t*60),rr(c,650,520,1000,480,60),c.set_line_width(14),c.set_source_rgba(1,1,1,.8),c.stroke(),c.set_dash([]),c.restore())); (cine.capa and None); persona(c,330,1080,1.15,tu(30),eye='wide' if q else 'open',look=(.9,0),mo='o' if q else 'flat',cejas='pena' if q else 'enojo',hl=(-40,150),hr=(150,-60)); tit(c,'CAMIONETA  NO' if not q else 'CAMIONETA  SÍ',1150,170,130,'#ff5a6a' if not q else '#7be05a',back(rg(v,.05,.25) if not q else rg(v,d*.30,d*.30+.25)))
    vin(c,a=.45)
P_('d10',d10,'w')
P_('d11',E('bano',[],bl=2,antes=lambda c,t,u,p:espejo(c,t,tu(31),dict(eye='open',look=(-.5,0),mo='flat',cejas='enojo',hl=(-40,150),hr=(40,150)),lambda c:(nota(c,740,220,.8,-.04,['¿POR QUÉ?'],1,sz=84),),k=1.35,y=1230,x=1130)))
P_('d11b',nota_g(['Súbete.','Ya entenderás.'],D('d11b'),'#bfe6ff',.03,130,'#7a1f3a'))
def d12(c,t,u,p):
    q=u>D('d12')*.45; cam(c,1.0+.05*math.sin(t),960,560+4*math.sin(t*20)); c.save(); c.translate(-((t*1100)%8)*0,0); flz(c,'calle',5); c.restore(); tinte(c,'#ff9a5a',.5); luz(c,1500,200,1100,'#ffb040',.6,'suma'); [line(c,[((i*337-t*2600)%2700-300,300+(i*97)%640),((i*337-t*2600)%2700-60,300+(i*97)%640)],9,'#ffe9c0') for i in range(14)]; coche(c,960,1040,1.55,'#3f7be0',tu(31),t,dict(eye='open' if not q else 'happy',look=(.9,0),mo='flat' if not q else 'open',viento=-60,rot=-.04),True); vin(c,a=.4)
P_('d12',d12,'w')
P_('d13',S((0,E('bano',[],bl=2,antes=lambda c,t,u,p:espejo(c,t,tu(32),dict(eye='open',look=(-.5,0),mo='smile',hl=(-40,150),hr=(40,150)),lambda c:(nota(c,740,220,.8,-.04,['Aprende','guitarra'],1,sz=84),),k=1.35,y=1230,x=1130))),(.42,E('cuarto',[(1300,1090,1.2,tu(33,estilo='copete'),dict(eye='brillo',look=(-.7,.2),mo='open',hl=(-150,-40),hr=(120,-40)))],antes=lambda c,t,u,p:(cama(c,160,1060,1.1),cobija(c,160,1060,1.1),guitarra(c,640,740,1.3,-.12),luz(c,640,740,460,'#ffd070',.45,'suma')),tin=('#ffe0b0',.3)))),'w')
def tocando(c,t,u,p,P,k=1.35,x=960,y=1120):
    b=math.sin(t*7.8); persona(c,x,y,k,P,sentado=True,eye='wide' if u<2 else 'happy',look=(-.4,.8),mo='o' if u<2 else 'smile',manos=False,rot=.03*math.sin(t*3.9)); guitarra(c,x-40*k,y-110*k,1.12*k,-.20); a=(x+98*k,y-200*k); h=(x+(262+18*math.sin(t*5))*k,y-(182+4*math.sin(t*5))*k); tubo(c,[a,((a[0]+h[0])/2+30,a[1]+70*k),h],46*k,P['ropa']); el(c,*h,29*k,28*k); fs(c,P['piel'],10); a=(x-98*k,y-200*k); h=(x+(-70)*k,y+(-104+20*b)*k); tubo(c,[a,(a[0]-70*k,a[1]+90*k),h],46*k,P['ropa']); el(c,*h,29*k,28*k); fs(c,P['piel'],10)
def d14(c,t,u,p): cam(c,1.0+.16*ss(p),960,620); flz(c,'cuarto',3); tinte(c,'#6a4ab0',.45); luz(c,960,560,900,'#ffb860',.6,'suma'); cama(c,300,1220,1.35); tocando(c,t,u,p,tu(33,estilo='copete')); notas_mus(c,t,1330,620); notas_mus(c,t+.8,560,640); vin(c,a=.6)
P_('d14',d14)
def d15(c,t,u,p):
    d=D('d15'); k=ss(rg(u,d*.35,d*.75)); cam(c,1.0+.08*p,960,540)
    for q,(cf,P) in enumerate((('#3a2a7a',tu(33,estilo='copete')),('#7a4a2a',OTRO(33)))):
        c.save(); c.rectangle(LX if q==0 else 990,LY,930-LX if q==0 else 2000,LH); c.clip(); degr(c,((0,cf,1),(1,mezcla(cf,'#0a0618',.6),1))); luz(c,(500,1420)[q],480,700,('#7a9aff','#ffb860')[q],.5,'suma'); s=1 if q==0 else -1; x=(470,1450)[q]; hd=(s*mix(120,(400)/1.3,k),mix(60,-30,k)); persona(c,x,1140,1.35,P,eye='open',look=(s*.8,0),mo='smile',cejas='alza',**({'hr':(hd[0],hd[1]),'hl':(-40,150)} if q==0 else {'hl':(hd[0],hd[1]),'hr':(40,150)})); c.restore()
    c.rectangle(930,LY,60,LH); lin(c,930,0,990,0,((0,'#c9b8a0',1),(.5,'#efe2cc',1),(1,'#a8967c',1))); c.fill(); [line(c,[(x,LY),(x,LY+LH)],12) for x in(930,990)]; luz(c,960,590,260+160*k,'#fff0b0',.7*k,'suma'); vin(c,a=.6)
P_('d15',d15)
# --- E
T40=tu(41); 
P_('e1',E('sala',[(700,860,.98,MAMAV,dict(sentado=True,eye='open',look=(.6,-.2),mo='smile',hl=(-20,140),hr=(20,140))),(1240,860,1.0,dict(HG,pelo='#5a4a44'),dict(sentado=True,eye='open',look=(-.6,-.2),mo='flat',hl=(-20,140),hr=(20,140))),(970,1220,1.2,T40,dict(eye='open',look=(0,.5),mo='sad',cejas='pena',hl=(-40,150),hr=(40,150)))],antes=lambda c,t,u,p:(sofa(c,960,930,1.15),polaroid(c,970,150,.8,.0,en_foto('#ffd98a',OTRO(41),dict(eye='happy',mo='open',hl=(-90,-90),hr=(90,-90))),'¡Te queremos!')),z=(1.03,1.12)),'w')
P_('e2',E('cocina',[(1330,1080,1.2,MAMAV,dict(eye=PARP,look=(-.7,0),mo='open',mop=hab,cejas='pena',hl=(-120,-10),hr=(60,130))),(560,1080,1.2,T40,dict(eye='open',look=(.8,0),mo='flat',cejas='pena',hl=(-40,150),hr=(40,150)))],desp=lambda c,t,u,p:bubble(c,['¿«Ayer»?'],620,130,rg(u,D('e2')*.86,D('e2')*.9),(590,300),70) if u>D('e2')*.86 else None))
P_('e3',E('calle',[(lambda t,u,p:mix(300,640,p),1080,1.2,T40,dict(eye='open',look=(.6,0),mo='flat',step=lambda t,u,p:math.sin(t*8),hl=(-30,140),hr=(30,140))),(1380,1060,1.1,VECINA,dict(eye='happy',mo='smile',hl=(-40,140),hr=lambda t,u,p:(110,-140+30*math.sin(t*9))))],tin=('#ffe6c0',.45)),'w')
P_('e3b',E('calle',[(1080,1250,1.6,VECINA,dict(eye='happy',mo='open',mop=hab,hl=(-40,140),hr=lambda t,u,p:(110,-140+30*math.sin(t*9))))],bl=6,tin=('#ffe6c0',.45),desp=lambda c,t,u,p:bubble(c,['¡Buenos días, profe!'],470,230,rg(u,0,.2),(845,470),74)))
P_('e3c',E('calle',[(960,1260,1.6,T40,dict(eye='wide',ojos=1.1,look=(.5,0),mo='flat',cejas='alza',hl=(-40,150),hr=(-50,-20),cr=(90,60)))],bl=8,tin=('#ffe6c0',.45),z=(1.1,1.25),f=(960,480)))
def e4(c,t,u,p):
    cam(c,1.0+.05*p,960,540); flz(c,'cocina',14); tinte(c,'#ffe6c0',.3); r=random.Random(9); caja(c,120,-60,1680,720,16,'#c98a5e',18,.05,.15)
    for i in range(18):
        k=back(rg(u,.05+i*.06,.25+i*.06)); x,y=250+(i%6)*285,60+(i//6)*220; ro=r.uniform(-.12,.12); cf=r.choice(['#fff3a8','#ffd0dc','#bfe6ff','#d8f5c8'])
        if k>0: c.save(); c.translate(x,y); c.rotate(ro); c.scale(k,k); caja(c,-115,-88,230,176,6,cf,9,0,.05); el(c,-30,-20,26,26); c.set_line_width(7); c.set_source_rgba(*rgb('#18b3a6')); c.stroke(); line(c,[(-30,6),(-30,56)],7,'#18b3a6'); line(c,[(-60,24),(0,24)],7,'#18b3a6'); c.move_to(56,20); c.curve_to(20,-10,36,-40,56,-16); c.curve_to(76,-40,92,-10,56,20); fs(c,'#ff4f7a',0); text(c,'PROFE',10,78,28,'#5a3fd0'); c.restore()
    multitud(c,t,7,1180,.72,lambda i,t:dict(eye='happy',mo='open',mop=.5+.5*abs(math.sin(t*9+i)),hl=(-70,-120+20*math.sin(t*8+i)),hr=(70,-120-20*math.sin(t*8+i))),180,260,1); vin(c,a=.45)
P_('e4',e4,'w')
P_('e5',E('sala',[(1280,1090,1.25,LUCIA,dict(eye=PARP,look=(-.8,0),mo='smile',hl=(-40,150),hr=(40,150),rot=lambda t,u,p:.02*math.sin(t*2))),(600,1090,1.22,T40,dict(eye='open',look=(.8,0),mo='flat',cejas='pena',hl=(-40,150),hr=(-50,-20),cr=(90,60)))],lz=(1280,480,600,'#ffd070',.35),z=(1.02,1.16)))
def e6(c,t,u,p):
    cam(c,1.12-.10*ss(p),960,540); degr(c,((0,'#141040',1),(1,'#2a1f5c',1))); lluvia(c,t,60,.25); c.save(); c.rectangle(560,90,1000,650); c.clip(); c.save(); c.translate(1060,420); c.scale(.62,.62); c.translate(-960,-560); flz(c,'sala',1); luz(c,960,500,1000,'#ffb860',.4,'suma'); persona(c,520,1060,1.1,MAMAV,eye='happy',mo='open',hl=(-40,150),hr=(120,-20)); persona(c,960,1060,1.15,OTRO(41),eye='happy',mo='open',mop=hab(t,u,p),hl=(-150,-30),hr=(150,-30)); persona(c,1400,1060,1.15,LUCIA,eye='happy',mo='smile',hl=(-120,-20),hr=(40,150)); c.restore(); c.restore(); rr(c,560,90,1000,650,10); fs(c,None,46,'#5a3b6b'); rr(c,560,90,1000,650,10); fs(c,None,14); line(c,[(1060,90),(1060,740)],26); line(c,[(1060,90),(1060,740)],12,'#5a3b6b'); luz(c,1060,760,700,'#ffb860',.25,'suma'); persona(c,560,1330,1.35,T40,espalda=True,hl=(-40,150),hr=(40,150)); vin(c,a=.65)
P_('e6',e6)
P_('e7',nota_g(['Devuélveme','mi vida.'],D('e7'),'#fff3a8',-.05,150,'#c0243f',bg='bano',a0=.45,tn=('#6a5ab0',.55)))
P_('e8',S((0,dorm(T40)),(.32,ojos_abre(tu(42))),(.62,E('bano',[(lambda t,u,p:mix(100,820,p),1080,1.2,tu(42),dict(hl=lambda t,u,p:(-60+60*math.sin(t*14),60),hr=lambda t,u,p:(60+60*math.sin(t*14),60),step=lambda t,u,p:math.sin(t*14),rot=.12,mo='open',eye='wide',look=(.8,0)))]))),'')
CARTA=['Creí que tú eras el que me','la estaba quitando.','A mí me pasa igual, pero','al revés. Yo vivo el año','entero. Los lunes, el tráfico,','las cuentas, las filas…']
def e9(c,t,u,p): cam(c,1.0+.25*ss(p),960,mix(520,400,ss(p))); flz(c,'bano',4); espejo(c,t,tu(42),dict(eye='open',look=(-.4,0),mo='flat',hl=(-40,150),hr=(40,150)),lambda c:nota(c,790,350,.68,-.02,CARTA,1,'#bfe6ff',58,'#7a1f3a',tiem=5,t=t),k=1.35,y=1230,x=1275); vin(c,a=.6)
P_('e9',e9)
# --- F  la carta: mundo calido del otro
OO=OTRO(42); CAL=('#ffcf9a',.42)
def f1(c,t,u,p): cam(c,1.05+.1*p,960,480); flz(c,'bano',3); tinte(c,*CAL); espejo(c,t,OO,dict(eye='open',look=(0,.2),mo='flat',cejas='pena',hl=(-40,150),hr=(40,150)),k=1.4,y=1250,bg='#f0b070'); luz(c,960,300,800,'#ffb860',.12,'suma'); vin(c,a=.6)
P_('f1',f1)
def fila(c,t,n,y=1060):
    for i in range(n): multitud(c,t*0+i,1,y,.95,lambda j,t:dict(eye='tired',mo='flat',hl=(-30,140),hr=(30,140)),1700-i*250,0,i)
P_('f2',S((0,E('cuarto',[(960,1080,1.25,OO,dict(eye='tired',mo='flat',hl=(-40,150),hr=(40,150)))],tin=CAL,desp=lambda c,t,u,p:(calendario(c,1520,360,1.0,365,'AÑO','entero'),))),(.40,E('calle',[],antes=lambda c,t,u,p:[coche(c,240+i*760,1030,.95,('#e0243f','#ffc93c','#3f7be0')[i],OO if i==1 else None,t*0,dict(eye='tired',mo='flat')) for i in range(3)],tin=CAL)),(.60,E('cocina',[(960,1200,1.4,OO,dict(eye='open',look=(0,.8),mo='flat',cejas='pena',hl=(60,60),hr=(-60,60)))],bl=6,tin=CAL,desp=lambda c,t,u,p:[caja(c,420+i*190,900+20*(i%2),170,210,6,('#fffdf6','#ffe3e3')[i%2],10) or text(c,'$',505+i*190,1040+20*(i%2),110,'#c0243f') for i in range(6)])),(.78,E('sala',[(560,1060,1.05,OO,dict(eye='tired',mo='flat',hl=(-30,140),hr=(30,140)))],antes=lambda c,t,u,p:fila(c,t,4),tin=CAL,bl=4))),'')
def dias(c,t,u,p,dur,uno):
    cam(c,mix(.98,1.0,p)+uno*.0,960,540); flz(c,'vacio'); tinte(c,'#ffcf9a',.2); q=rg(u,.1,dur*.42); ox,oy=960,420
    for n in range(365):
        i,j=n%28,n//28; x=ox+(i-13.5)*60; y=oy+(j-6)*60; g=n==364
        if n/365>q and not g: continue
        if not g: rr(c,x-24,y-24,48,48,9); fs(c,mezcla(CM[(n//31)%12],'#6a5a7a',.55),5)
    k=back(rg(u,dur*.62,dur*.78)); x=ox; y=oy+(13-6)*60+6; s=1+1.8*k; luz(c,x,y,260*s,'#ffd23c',.8*max(0,k),'suma'); rr(c,x-24*s,y-24*s,48*s,48*s,9*s); fs(c,'#ffd23c',7); (text(c,'TÚ',x,y+17*s*.6,34*s*.62*1.3,INK) if k>.5 else None); vin(c,a=.6)
P_('f3',lambda c,t,u,p:dias(c,t,u,p,D('f3'),0))
P_('f4',E('sala',[(560,1080,1.15,MAMAV,dict(eye='happy',mo='open',mop=hab,hl=(-40,140),hr=(110,-60))),(960,1090,1.2,OO,dict(eye='open',look=(-.4,0),mo='smile',hl=(-40,150),hr=(40,150))),(1370,1080,1.2,dict(HG,pelo='#5a4a44'),dict(eye='happy',mo='open',mop=hab,hl=(-110,-60),hr=(40,140)))],tin=CAL,z=(1.02,1.12)))
def recuerdo(f): 
    def g(c,t,u,p): f(c,t,u,p); c.save(); ident(c); c.push_group(); c.rectangle(0,0,1920,1080); c.set_source_rgba(1,.97,.9,1); c.fill(); c.set_operator(C.OPERATOR_CLEAR); rr(c,70,60,1780,860,40); c.fill(); g_=c.pop_group(); c.set_source(g_); c.paint(); c.restore()
    return g
P_('f5',S((0,recuerdo(lambda c,t,u,p: noche_h(c,t,u,p,dict(eye='happy',mo='open',mop=hab(t,u,p),hl=(-20,140),hr=(40,120)),dict(eye='happy',mo='open',mop=hab(t+.1,u,p),hl=(40,90),hr=(-40,90))))),(.60,recuerdo(E('cocina',[(960,1260,1.6,T25,dict(eye='happy',mo='open',mop=.8,hl=(90,20),hr=(-90,20),cl_=(-40,90),cr=(40,90),rot=lambda t,u,p:.05*math.sin(t*9)))],desp=lambda c,t,u,p:pan(c,960,800,1.35),bl=5,f=(960,560))))))
def abrazo(c,x,y,k,A_,B_,t): persona(c,x+165*k,y,k,B_,eye='happy',mo='smile',hl=(-60,60),hr=(40,140),rot=-.08+.015*math.sin(t*2)); persona(c,x-135*k,y,k*1.04,A_,eye='happy',mo='smile',hl=(-40,140),hr=(215,20),cr=(120,50),rot=.06+.015*math.sin(t*2))
P_('f6',recuerdo(E('cocina',[],bl=4,desp=lambda c,t,u,p:abrazo(c,960,1090,1.35,T25,MAMA,t),lz=(960,400,800,'#ffd070',.4),z=(1.0,1.14))))
P_('f7',S((0,E('cocina',[(700,1100,1.25,OO,dict(eye='open',look=(.7,.2),mo='flat',hl=(-40,150),hr=(170,10)))],tin=CAL,desp=lambda c,t,u,p:(caja(c,1010,430,330,430,10,'#fffdf6',13),text(c,'LUZ',1175,530,100,INK),text(c,'$842',1175,670,120,'#c0243f'),(c.save(),c.translate(1175,770),c.rotate(-.15),caja(c,-150,-44,300,88,12,'#e8ffe8',10),text(c,'PAGADO',0,24,66,'#1f9d5b'),c.restore()) if p>.5 else None))),(.52,E('bano',[(960,1250,1.6,OO,dict(eye='wide',mo='open',mop=1.5,cejas='pena',hl=(-60,60),hr=(60,60)))],tin=CAL,desp=lambda c,t,u,p:(line(c,[(1500,300),(1120,560)],34),line(c,[(1500,300),(1120,560)],18,'#dfe6f5'),el(c,1090,580,40,40),fs(c,'#eaf6ff',9),luz(c,1700,60,700,'#ffffff',.6,'suma'))))),'')
P_('f8',E('vacio',[(1330,1060,1.2,OO,dict(eye='open',look=(-.8,0),mo='sad',cejas='pena',hl=(-40,150),hr=(40,150)))],bl=0,antes=lambda c,t,u,p:(luz(c,600,500,620,'#ffd23c',.6,'suma'),hojita(c,600,480,2.3,-.04+.02*math.sin(t*2),11,29,col='#e0243f')),desp=lambda c,t,u,p:(text(c,'1 de 365',600,860,90,'#ffd23c','#12060f',24)),z=(1.0,1.08)))
def f9(c,t,u,p): cam(c,1.02+.08*p,860,600); flz(c,'cuarto',2.5); tinte(c,'#6a4a9a',.45); luz(c,1080,480,900,'#ffb860',.6,'suma'); cama_c(c,t,tu(42),dict(eye='sleep',mo='smile'),'#3f7be0',160,1060,1.2); persona(c,1300,1080,1.25,OO,eye='open',look=(-.8,.4),mo='smile',hl=(-190,60),hr=(40,140),rot=-.05); caja(c,1560,760,120,300,10,'#8a5a3a',12); caja(c,1530,590,180,130,20,'#ffe08a',12); line(c,[(1620,720),(1620,760)],16); vin(c,a=.6)
P_('f9',f9)
P_('f10',E('bano',[(960,960,1.25,tu(42),dict(sentado=True,eye='open',look=(0,.8),mo='sad',cejas='pena',hl=(30,130),hr=(-30,130)))],antes=lambda c,t,u,p:(caja(c,LX,900,LW,1200,0,'#d9c0a0',14),nota(c,960,880+0*u,.01,0,['.'],1)),desp=lambda c,t,u,p:nota(c,1290,960,.6,.18,['No soy tu ladrón.','Soy el que te','cuida la casa.'],1,'#bfe6ff',52,'#7a1f3a'),z=(1.02,1.14),f=(960,640)),'w')
# --- G
YO44=tu(44)
def g1(c,t,u,p): cam(c,1.05+.1*p,960,470); flz(c,'bano',3); espejo(c,t,YO44,dict(eye='open',look=(-.5,.2),mo='smile' if p>.5 else 'flat',cejas='pena',hl=(-40,150),hr=(60,-60),cr=(120,40)),k=1.4,y=1250); line(c,[(1150,560),(1210,470)],26); line(c,[(1150,560),(1210,470)],13,'#ffc93c'); vin(c,a=.5)
P_('g1',g1); P_('g2',nota_g(['Gracias.','¿Qué te gustaría','hacer a ti?'],D('g2'),'#fff3a8',-.03,120))
P_('g3',E('bano',[],bl=2,antes=lambda c,t,u,p:espejo(c,t,tu(45),dict(eye='wide',look=(-.6,-.2),mo='o',hl=(-40,150),hr=(40,150)),lambda c:nota(c,770,300,.8,.03,['···'],1,'#bfe6ff',120,'#7a1f3a',w=520),k=1.35,y=1230,x=1130),desp=lambda c,t,u,p:hud(c,'HA PASADO OTRO AÑO',u)))
P_('g3b',nota_g(['Ver un amanecer.','Despierto.'],D('g3b')*1.05,'#bfe6ff',.02,140,'#7a1f3a',tn=('#ffcf9a',.3)))
YO,EL=tu(46),OTRO(46)
def g4(c,t,u,p):
    d=D('g4'); m=ss(rg(u,d*.72,d*.95)); cam(c,1.0+.05*p,960,540)
    for q,(cf,cg,P,s) in enumerate((('#1a1a5a','#3a3a9a',YO,1),('#7a4a1a','#ffb040',EL,-1))): c.save(); c.rectangle(LX if q==0 else 960,LY,960-LX if q==0 else 2000,LH); c.clip(); degr(c,((0,cf,1),(1,cg,1))); x=mix((420,1500)[q],(700,1220)[q],m); persona(c,x,1080,1.3,P,eye='open',look=(s*.8,0),mo='smile',hl=(-40,150) if q==0 else (mix(-40,-150,m),mix(150,-20,m)),hr=(mix(40,150,m),mix(150,-20,m)) if q==0 else (40,150)); c.restore()
    line(c,[(960,LY),(960,LY+LH)],14,'#ffffff'); reloj(c,960,250,150,t*1.2,3.14,mix(0,5.2*math.pi/6,m),'#fffaf0','#c0392b'); luz(c,960,560,420,'#fff0b0',.6*m,'suma'); tit(c,'NO TAN TEMPRANO',430,120,70,'#ffffff',back(rg(u,d*.28,d*.34))); tit(c,'NO TAN TARDE',1490,120,70,'#ffffff',back(rg(u,d*.50,d*.56))); vin(c,a=.5)
P_('g4',g4)
def azo(c,t,lz=0,z=1.0,x=960,y=600,otro=False,yo={},gente=None,silla2=True,sol=0):
    cam(c,z,x,y); flz(c,'azotea',1.5)
    if sol>0: c.save(); c.rectangle(LX,LY,LW,1100); c.clip(); lin(c,0,LY,0,760,((0,'#5a7ad8',.95*sol),(.55,'#ff9ab0',.95*sol),(1,'#ffd98a',1*sol))); c.paint(); c.restore(); luz(c,1180,700-190*sol,900,'#ffd070',.8*sol,'suma'); el(c,1180,820-260*sol,110,110); c.set_source_rgba(1,.95,.7,sol); c.fill(); caja(c,LX,716,LW,30,6,'#8f6ca0',12); [caja(c,LX+i*96,740,20,64,4,'#7a5a8a',9) for i in range(30)]; caja(c,LX,800,LW,60,6,'#7a5a8a',14); c.rectangle(LX,860,LW,1200); lin(c,0,860,0,1300,((0,mezcla('#5c4470','#d89a8a',sol),1),(1,mezcla('#2a1c40','#7a4a5a',sol),1))); c.fill()
    silla(c,640,1060,1.05); (silla(c,1120,1060,1.05) if silla2 else None); caja(c,850,880,70,170,8,'#8a5a3a',12); caja(c,790,850,190,40,10,'#b4552f',12)
    persona(c,640,890,1.12,YO,sentado=True,**{**dict(eye='open',look=(.4,0),mo='smile',hl=(-20,140),hr=(20,140)),**yo})
    if gente: gente()
P_('g5',lambda c,t,u,p:(azo(c,t,z=1.0+.08*ss(p)),taza(c,840,852,.55,'#e0488f',1,t),taza(c,930,852,.55,'#5fb0ff',1,t+1),vin(c,a=.55)),'w')
def g6(c,t,u,p): d=D('g6'); azo(c,t,z=1.35+.12*ss(p),x=720,y=560,yo=dict(eye='tired' if u<d*.7 or u%.9<.5 else 'sleep',mo='flat',rot=.08*math.sin(t*1.5)*p,hl=(-20,140),hr=(20,140))); vin(c,a=.65); tit(c,'5:00' if u<d*.35 else '5:30',1500,170,170,'#ffffff')
P_('g6',g6)
def g7(c,t,u,p):
    d=D('g7')
    if u<d*.62: 
        c.save(); c.rectangle(0,0,960,1080); c.clip(); c.translate(-230,0); azo(c,t,z=1.25,x=700,y=600,yo=dict(eye='wide',mo='open',mop=hab(t,u,p),hl=(-20,140),hr=(52,-104),cr=(120,-6))); c.restore(); c.save(); c.rectangle(960,0,960,1080); c.clip(); c.translate(480,0); cam(c,1.15,960,560); flz(c,'cocina',4); persona(c,960,1130,1.4,dict(CHEF,pelo='#7a6a64'),eye='happy',mo='open',mop=hab(t+.3,u,p),hl=(-150,-30),hr=(52,-104),cr=(120,-6)); gorro(c,960,1130-690*1.4+130,1.35); celular(c,960+150*1.4,1130-490*1.4,.26,.12); c.restore(); line(c,[(960,-20),(960,1100)],18,'#ffffff')
    else: v=rg(u,d*.62,d*.62+.7); azo(c,t,z=1.12,x=760,y=600,gente=lambda:(persona(c,mix(1500,960,ss(v)),1080,1.1,MAMAV,eye='happy',mo='smile',hl=(-150,-20),hr=(40,140),step=math.sin(t*10)*(v<1)),caja(c,mix(1290,560,ss(v)),760,190,220,40,'#ff8bd0',13)),silla2=True)
    vin(c,a=.55)
P_('g7',g7)
def g8g(c,t,luc,mam=dict(eye='happy',mo='smile')): 
    return lambda:(persona(c,330,1080,1.05,MAMAV,hl=(-20,140),hr=(60,30),**mam),persona(c,1430,1080,1.15,LUCIA,**luc),caja(c,540,700,200,200,40,'#ff8bd0',13))
P_('g8',lambda c,t,u,p:(azo(c,t,z=1.02+.12*ss(p),x=1040,y=600,yo=dict(eye='open',look=(.9,0),mo='open' if u>D('g8')*.5 else 'smile',mop=hab(t,u,p)),gente=g8g(c,t,dict(eye=PARP(t,u,p),look=(-.8,0),mo='smile',hl=(-40,150),hr=(110,-140+24*math.sin(t*8)) if p<.45 else (40,150)))),(bubble(c,['Lucía'],1430,170,rg(u,D('g8')*.42,D('g8')*.42+.2),(1430,330),96,'#fff3b0')),vin(c,a=.5)))
P_('g9',lambda c,t,u,p:(azo(c,t,z=1.35+.1*ss(p),x=1130,y=560,yo=dict(eye='open',look=(.9,0),mo='smile',cejas='pena'),gente=g8g(c,t,dict(eye='happy' if p>.6 else 'open',look=(-.8,0),mo='open' if p<.8 else 'smile',mop=hab(t,u,p),hl=(-110,-10),hr=(40,150)))),vin(c,a=.6)))
def g10(c,t,u,p):
    d=D('g10'); s=ss(rg(u,0,d*.8))
    if u<d*.42: azo(c,t,z=1.0+.05*p,sol=ss(rg(u,0,d*.42)),yo=dict(eye='wide',look=(.9,-.3),mo='open'),gente=g8g(c,t,dict(eye='open',look=(-.2,-.5),mo='smile',hl=(-40,150),hr=(40,150)))); vin(c,a=.35)
    else: vidrio(c,t,u-d*.42,0,0,1.02+.06*rg(u,d*.42,d+1.8))
def vidrio(c,t,u,a,b,z,gui=False):
    "ventana que refleja el amanecer: tu de espaldas y el reflejo, que es el otro"
    cam(c,z,960,500); degr(c,((0,'#c98a7a',1),(1,'#8a5a5a',1))); caja(c,360,-160,1200,960,20,'#7a4a3a',20); c.save(); rr(c,400,-120,1120,880,10); c.clip(); lin(c,0,-120,0,760,((0,'#6a8ae0',1),(.6,'#ffa8b0',1),(1,'#ffe09a',1))); c.paint(); luz(c,1240,420,520,'#fff0b0',.35,'suma'); el(c,1300,400,84,84); c.set_source_rgba(1,.97,.8,1); c.fill(); hy=mix(10,-150,b); persona(c,960,1130,1.4,EL if True else YO,eye='one' if gui else 'open',look=(0,0),mo='smile',hl=(-40,150),hr=(70,hy),cr=(120,40)); taza(c,960+(98+70)*1.4-20,1130-385*1.4+hy*1.4+46,.72,'#5fb0ff',1,t); c.move_to(500,760); c.line_to(820,-120); c.line_to(900,-120); c.line_to(580,760); c.close_path(); c.set_source_rgba(1,1,1,.16); c.fill(); c.restore(); rr(c,400,-120,1120,880,10); fs(c,None,14); line(c,[(400,330),(1520,330)],0.01)
    hy2=mix(10,-150,a); persona(c,560,1420,1.45,YO,espalda=True,hl=(-40,150),hr=(100,hy2),cr=(130,40)); taza(c,560+(98+100)*1.45-20,1420-385*1.45+hy2*1.45+50,.76,'#e0488f',1,t+1); vin(c,'#3a1020',.35)
P_('g10',g10,'')
P_('g11',lambda c,t,u,p: vidrio(c,t,u,ss(rg(u,.25,.7)),ss(rg(u,D('g11')*.62,D('g11')*.62+.5)),1.10+.05*p))
P_('g12',lambda c,t,u,p: vidrio(c,t,u,1,1,1.18+.10*ss(p),.35<u<1.25))
# --- H
P_('h1',S((0,lambda c,t,u,p:(cam(c,1.2+.05*p,960,540,rot=.05*tem(t,1)),flz(c,'cuarto',9),reloj(c,960,560,330,t*2,.4,3.7),[ (el(c,960+q*230,230,110,90),fs(c,'#ffc93c',14)) for q in(-1,1)],vin(c,a=.5))),(.28,ojos_abre(T20)),(.62,E('cuarto',[(960,1080,1.2,T20,dict(eye='wide',look=lambda t,u,p:(math.sin(t*4),-.3),mo='smile',hl=(-40,150),hr=(40,150)))]))),'')
P_('h2',E('cocina',[(1360,1070,1.12,MAMA,dict(eye=PARP,look=(-.8,0),mo='smile',hl=(-60,120),hr=(60,120))),(lambda t,u,p:mix(200,620,ss(p*1.6)),1080,1.15,T20,dict(eye='wide',look=(.9,0),mo='open',mop=hab,hl=(-120,-40),hr=(120,-60),cejas='pena',step=lambda t,u,p:math.sin(t*14)*(p<.6)))],antes=lambda c,t,u,p:calendario(c,980,300,.8,30,'DIC','2026')),'w')
P_('h2b',E('cocina',[(1150,1250,1.6,MAMA,dict(eye='open',look=(-.7,0),mo='open',mop=hab,cejas='alza',hl=(-60,120),hr=(60,120)))],bl=6))
P_('h2c',E('cocina',[(820,1250,1.6,T20,dict(eye='wide',ojos=1.1,look=(.7,0),mo='open',mop=hab,cejas='pena',hl=(-110,-30),hr=(110,-30)))],bl=6))
P_('h2d',E('cocina',[(1150,1250,1.65,MAMA,dict(eye='tired',look=(-.7,0),mo='open',mop=hab,cejas='alza',hl=(-60,120),hr=(40,40),cr=(110,40)))],bl=6))
def mesa(c,y=930): caja(c,LX,y,LW,700,0,'#b4552f',16); lin(c,0,y,0,y+200,((0,'#ffffff',.18),(1,'#ffffff',0))); c.rectangle(LX,y,LW,200); c.fill()
P_('h3',E('cocina',[(1100,1170,1.25,HN,dict(piernas=False,eye=PARP,look=(-.3,.1),mo='smile',hl=(-60,60),hr=(60,60)))],desp=lambda c,t,u,p:(mesa(c),cargador(c,1210,900,1.2),taza(c,760,1000,.9,'#5fb0ff',1,t)),z=(1.05,1.35),f=((960,600),(1100,560)),bl=4))
P_('h4',E('cuarto',[(960,1230,1.55,T20,dict(eye=lambda t,u,p:'happy' if p>.45 else 'open',mo=lambda t,u,p:'o' if .5<p<.8 else 'smile',hl=(-40,150),hr=(-60,60),cr=(60,80)))],bl=8,tin=('#ffe6c0',.35),z=(1.05,1.16),f=(960,500)))
def h5(c,t,u,p):
    d=D('h5'); q=rg(u,d*.62,d*.95); cam(c,1.0+.04*p,960,500); flz(c,'vacio'); r=random.Random(3); viv=set(r.sample(range(364),13))
    for n in range(365): i,j=n%28,n//28; x=960+(i-13.5)*62; y=430+(j-6)*62; on=n in viv; a=0 if on else cl(q*1.4-r.random()*.4); rr(c,x-25,y-25,50,50,9); fs(c,mezcla(CM[(n//31)%12],'#221a3a',.9*a),5); (luz(c,x,y,60,'#ffd23c',.6*q,'suma') if on and q>0 else None)
    vin(c,a=.55)
P_('h5',h5)
P_('h6',E('vacio',[(560,1080,1.3,T20,dict(eye='open',look=(.8,0),mo='flat',cejas='pena',hl=(-40,150),hr=(40,150))),(1360,1080,1.3,OTRO(20),dict(eye='open',look=(-.8,0),mo='smile',hl=(-40,150),hr=(40,150)))],bl=0,antes=lambda c,t,u,p:(luz(c,560,560,560,'#ffd23c',.45,'suma'),luz(c,1360,560,560,'#5fb0ff',.5,'suma')),desp=lambda c,t,u,p:(tit(c,'¿TÚ?',560,150,150,'#ffd23c',back(rg(u,D('h6')*.1,D('h6')*.2))),tit(c,'¿O ÉL?',1360,150,150,'#8fd0ff',back(rg(u,D('h6')*.45,D('h6')*.55))))))
P_('h7',S((0,E('calle',[],antes=lambda c,t,u,p:([line(c,[((i*337-t*1500)%2700-300,300+(i*97)%640),((i*337-t*1500)%2700-120,300+(i*97)%640)],7,'#ffffff') for i in range(9)],coche(c,960,1040,1.45,'#18b3a6',OTRO(20),t,dict(eye='open',look=(0,0),mo='flat'))),tin=('#a8b8ff',.35))),(.55,E('cocina',[(1330,1080,1.2,MAMA,dict(eye='open',look=(-.7,0),mo='open',mop=hab,hl=(-110,-40),hr=(60,130))),(640,1080,1.2,OTRO(20),dict(eye='open',look=(0,.8),mo='flat',hl=(80,20),hr=(-20,20)))],desp=lambda c,t,u,p:(celular(c,690,800,.26,.05,lambda q:(q.set_source_rgba(*rgb('#bfe9ff')),q.paint())),bubble(c,['ajá'],640,170,rg(u,.6,.8),(640,320),90))))),'w')
def h8(c,t,u,p):
    d=D('h8'); e=ss(rg(u,.2,d*.85)); cam(c,1.02+.08*p,960,560); flz(c,'sala',3); H=dict(HN,bigote=e>.78); k=mix(.72,1.35,e); persona(c,480,1080,k,H,eye='open',look=(.8,0),mo='smile' if e<.8 else 'flat',hl=(-40,150),hr=(120,-60) if e<.75 else (40,150)); persona(c,1300,1280,1.6,T20,eye='open',look=(0,.9),mo='flat',hl=(90,30),hr=(-40,30)); celular(c,1330,1010,.42,.04,lambda q:(q.set_source_rgba(*rgb(('#ff8ab0','#8fd0ff','#ffd98a')[int(t*2.5)%3])),q.paint())); luz(c,1330,960,300,'#bfe9ff',.25,'suma'); vin(c,a=.55); tit(c,f'{int(mix(8,19,e))} años',430,110,100,'#ffffff')
P_('h8',h8)
def h9(c,t,u,p):
    d=D('h9'); q=u>d*.5; cam(c,1.05+.1*p,960,520); flz(c,'sala',6); tinte(c,'#ffe0b0',.3)
    if not q: persona(c,960,1200,1.4,OTRO(20),eye='open',look=(0,0),mo='smile',hl=(-40,150),hr=(120,-60),cr=(110,40)); caja(c,1120,560,200,250,8,'#fffdf6',11); text(c,'LUZ',1220,650,70,INK); text(c,'PAGADO',1220,750,46,'#1f9d5b')
    else: luz(c,960,480,800,'#ffd23c',.6,'suma'); persona(c,960,1200,1.4,T20,eye='happy',mo='open',hl=(-120,-170),hr=(120,-170)); hojita(c,1420,400,1.9,.06*math.sin(t*4),11,30)
    vin(c,a=.5)
P_('h9',h9)
HM=[(1180,1170,1.25,HN,dict(piernas=False,eye=PARP,look=(-.8,0),mo='smile',hl=(-60,60),hr=(60,60)))]
P_('h10',E('cocina',HM,desp=lambda c,t,u,p:mesa(c),bl=4))
P_('h10b',E('cocina',[(960,1230,1.6,HN,dict(piernas=False,eye='brillo',look=(-.4,0),mo='open',mop=hab,hl=(-60,60),hr=(60,60)))],desp=lambda c,t,u,p:mesa(c,960),bl=7))
P_('h10c',E('cocina',[(lambda t,u,p:mix(620,420,p),1090,1.2,T20,dict(eye='open',look=lambda t,u,p:(-.8 if p<.5 else .8,0),mo='flat',step=lambda t,u,p:math.sin(t*9)*(p<.5),hl=(-60,120),hr=(60,120))),(1300,1100,1.0,HN,dict(eye='open',look=(-.9,0),mo='flat',cejas='pena',hl=(-40,140),hr=(40,140)))],bl=4,desp=lambda c,t,u,p:reloj(c,960,150,120,t*3,t*.3,5.4)))
def mesa2(c,t,u,p,yo,el_,z=(1.02,1.12),desp=None): cam(c,mix(*z,ss(p)),960,570); flz(c,'cocina',3); tinte(c,'#ffe6c0',.25); luz(c,1120,200,900,'#ffe0a0',.4,'suma'); persona(c,640,1180,1.3,T20,piernas=False,**yo); persona(c,1290,1180,1.2,HN,piernas=False,**el_); mesa(c,940); (desp(c,t,u,p) if desp else None); vin(c,a=.45)
P_('h10d',lambda c,t,u,p: mesa2(c,t,u,p,dict(eye='open',look=(.8,0),mo='smile',hl=(-60,60),hr=(60,60)),dict(eye='brillo',look=(-.7,0),mo='open',hl=(-60,60),hr=(60,60))))
def cuchara(c,x,y,r): c.save(); c.translate(x,y); c.rotate(r); line(c,[(0,0),(0,130)],30); line(c,[(0,0),(0,130)],15,'#dfe6f5'); el(c,0,-34,34,48); fs(c,'#dfe6f5',10); c.restore()
def h11(c,t,u,p):
    d=D('h11'); a=u<d*.58; f=rg(u,d*.40,d*.62); yy=420*4*f*(1-f) if f<1 else 0; mesa2(c,t,u,p,dict(eye='open' if a else 'happy',look=(.8,0),mo='smile' if a else 'open',mop=hab(t,u,p),hl=(-60,60),hr=(60,60),rot=0 if a else .06*math.sin(t*9)),dict(eye='open' if a else 'happy',look=(-.1,.2 if f<=0 else -.8),mo='flat' if a else 'open',mop=hab(t+.1,u,p),hl=(-60,40),hr=(-40,-10),cr=(60,60),rot=0 if a else -.06*math.sin(t*9)),(1.02,1.10),lambda c,t,u,p:cuchara(c,1240+(-260*f),810-yy+90*(f>=1),.2*math.sin(t*6) if f<=0 else f*9 if f<1 else 1.5))
P_('h11',h11)
P_('h12',lambda c,t,u,p: (mesa2(c,t,u,p,dict(eye='happy',mo='open',mop=.7+.3*math.sin(t*5),hl=(-60,60),hr=(150,20)),dict(eye='happy',mo='open',mop=.7+.3*math.sin(t*5+1),hl=(-60,60),hr=(60,60)),(1.12,1.0),lambda c,t,u,p:(polvo(c,t,40,'#ffe9b8',.7))),tit(c,'MIÉRCOLES, 11:00',960,120,96,'#ffffff',back(rg(u,.3,.55)))))
def h13(c,t,u,p):
    cam(c,1.05+.08*p,960,540); flz(c,'vacio'); luz(c,960,480,900,'#ffd23c',.4,'suma'); polvo(c,t,60,'#ffe9b8',.8); k=back(rg(u,.05,.35)); c.save(); c.translate(960,430); c.scale(max(.01,k),max(.01,k)); c.rotate(.02*math.sin(t*2)); rr(c,-250,-300,500,600,40); fs(c,'#fffdf6',18); c.save(); rr(c,-250,-300,500,600,40); c.clip(); c.rectangle(-260,-310,520,150); fs(c,'#ffb52e',0); c.restore(); rr(c,-250,-300,500,600,40); fs(c,None,18); text(c,'MI DÍA',0,-196,110,'#ffffff'); text(c,'?',0,190,380,mezcla('#ffb52e','#e0243f',.5+.5*math.sin(t*3))); c.restore(); vin(c,a=.55); tit(c,'Escríbelo abajo',960,840,100,'#ffd23c',back(rg(u,1.0,1.3)))
P_('h13',h13)
def h14(c,t,u,p):
    d=D('h14'); dorm(T20,tn=('#5a4ab0',.5),z=(1.0,1.10))(c,t,u,p); hojita(c,1450,360,1.6*max(.02,back(rg(u,d*.5,d*.7))),.05*math.sin(t*1.5),11,30,anio=2026)
    if u>d+.9: v=u-d-.9; c.save(); ident(c); c.set_source_rgba(.03,.02,.08,.75*rg(v,0,.5)); c.paint(); c.restore(); tit(c,'MAÑANA VA A SER MAÑANA',960,480,130,'#ffffff',back(rg(v,.1,.45)))
P_('h14',h14)
# ================= sonido
def audio(wav):
    from sonido import Mezcla,colchon,box,mar,tuba,kick,noise,sl,bell,brass,conga
    M=Mezcla(FIN); 
    for i,*_ in G:
        if i in V: M.habla(I[i],V[i],1.0)
    X=lambda i:max(0,I[i]-.07)
    def pad(a,b,ac,g=.055,comp=4.0):
        x=a; j=0
        while x<b-.05: L=min(comp,b-x); [M.m(x,colchon(m,L+.9),g) for m in ac[j%len(ac)]]; x+=comp; j+=1
    def arp(a,b,ac,g=.075,paso=.25,ins=mar,comp=4.0,dur=.3,bajo=True):
        x=a; j=0
        while x<b-.08:
            A_=ac[int((x-a)/comp)%len(ac)]; M.m(x,ins(A_[(j*2+j//4)%len(A_)]+12,dur),g); 
            if bajo and j%8==0: M.m(x,tuba(A_[0]-12,.35),g*2.2)
            x+=paso; j+=1
    def ritmo(a,b,g=.25):
        x=a; j=0
        while x<b-.1: (M.m(x,kick(),g*1.2) if j%4==0 else None); (M.m(x,bell(),g*.35) if j%2 else None); x+=.25; j+=1
    LAm=((57,60,64,69),(53,57,60,65),(48,55,60,64),(55,59,62,67)); DO=((60,64,67,72),(57,60,64,69),(65,69,72,77),(55,59,62,67)); MI=((52,55,59,64),(48,52,55,60),(50,54,57,62),(47,51,54,59)); FA=((53,57,60,65),(55,59,62,67),(52,55,59,64),(57,60,64,69))
    # A: curiosidad con tictac
    M.golpe(I['a2']+.42,1.0); M.metales(I['a2']+.42,(57,61,64),.5,.06); arp(X('a3'),X('a9b'),LAm,.07); pad(0,X('a9b'),LAm,.035); M.golpe(I['a9b']+.45,1.0); M.metales(I['a9b']+.45,(45,51,57),.8,.07); arp(X('a10'),X('a11'),LAm,.07,.2); pad(X('a11'),X('a13'),((45,52,57),),.06); M.e(I['a12']+.1,sl(200,900,.4),.06)
    d=F['a13']; [M.e(I['a13']+.45+k*.2,brass(72,.13),.10) for k in(0,1)]; q=F['a13']+.5+.33; M.golpe(q,1.0); [M.e(q+k*.2,box(m,1.6),.14) for k,m in enumerate((69,76,81,88))]; pad(q,X('b1'),((45,57,64,69),),.08)
    # B
    arp(X('b1'),X('b6'),DO,.07); pad(X('b1'),X('b6'),DO,.03); ritmo(X('b3'),X('b5'),.2); M.cumbia(X('b5'),max(1,int(X('b5b')-X('b5'))),[57,(50,'m'),52,57],1.0); M.e(I['b5b'],box(60,.8),.10)
    pad(X('b6'),X('b7'),((40,47,52,56),),.08); M.e(I['b6']+D('b6')*.63,box(84,.6),.14); M.e(I['b6']+D('b6')*.63,sl(120,700,.5),.08); arp(X('b7'),X('b13'),FA,.075,.2); ritmo(X('b7'),X('b13'),.22); pad(X('b7'),X('b13'),FA,.03)
    for i in('b7','b8','b9'): M.cristal(I[i]+.1,(79,84,88),.06)
    [M.e(I['b11']+.5+k*.09,mar(72+k,.1),.10) for k in range(16)]; M.golpe(I['b11']+D('b11')*.62,.8); pad(X('b13'),X('c1'),LAm,.07); [M.e(I['b13']+D('b13')*a,noise(.5,[2500,6000],'band',4),.10) for a in(.3,.55,.8)]; [M.golpe(I['b14']+D('b14')*a+.1,.5) for a in(0.02,.18,.34)]; M.golpe(I['b15']+D('b15')*.62,1.1); M.metales(I['b15']+D('b15')*.62,(45,52,57,60),.9,.07)
    # C
    arp(X('c1'),X('c5'),DO,.08,.2); ritmo(X('c1'),X('c4'),.28); pad(X('c1'),X('c5'),DO,.03); M.cristal(I['c2']+D('c2')*.62,(76,81,84,88),.09); pad(X('c5'),X('c7'),MI,.07); arp(X('c5'),X('c7'),MI,.05,.5,box,4.0,1.2,False); M.golpe(X('c7')+.1,1.2); M.metales(X('c7')+.1,(44,50,56),1.0,.08); [M.e(X('c7')+.5+k*.45,box(65,.4),.10) for k in range(3)]; pad(X('c7')+1.2,X('c8'),((48,55,60,64),),.06)
    arp(X('c8'),X('c9'),FA,.09,.125); ritmo(X('c8'),X('c9'),.35); W=((48,55,60,64),(45,52,57,60),(53,57,60,65),(55,59,62,67)); pad(X('c9'),I['c13']+.4,W,.06); arp(X('c9'),I['c13']+.3,W,.075,.5,box,4.0,1.5,False)
    [M.e(I['c14']+k*.7,mar(96,.1),.30) for k in range(int((X('c15')-I['c14'])/.7)+1)]; pad(X('c15'),X('d1'),((45,52,57,60),(41,48,53,57)),.075); [M.m(I['c15']+.3+k*.75,box(m,1.8),.13) for k,m in enumerate((69,68,65,64,60,64,65,69)) if I['c15']+.3+k*.75<X('d1')-.4]
    # D
    arp(X('d1'),X('d3'),MI,.06); pad(X('d1'),X('d3'),MI,.05); arp(X('d3'),X('d9'),DO,.07); pad(X('d3'),X('d9'),DO,.035); M.golpe(I['d8']+D('d8')*.64,1.0); M.metales(I['d8']+D('d8')*.64,(60,64,67,72),.8,.06); arp(X('d9'),X('d12'),FA,.075,.2); ritmo(X('d9'),X('d12'),.22); pad(X('d9'),X('d12'),FA,.03); M.golpe(I['d10']+D('d10')*.72,.8)
    M.e(X('d12'),noise(X('d13')-X('d12'),[80,500],'band',0)*.8,.18); arp(X('d12'),X('d13'),DO,.10,.125); ritmo(X('d12'),X('d13'),.4); pad(X('d13'),X('d14'),DO,.04)
    def guit(m,d=1.1): # cuerda pulsada
        n=int(44100/ (440*2**((m-69)/12))); r=np.random.default_rng(m); b=r.uniform(-1,1,n); o=np.zeros(int(d*44100)); 
        L=len(o)//n+1; w=b.copy(); out=[]
        for _ in range(L): out.append(w); w=.498*(w+np.roll(w,1))
        o=np.concatenate(out)[:len(o)]; return o*np.minimum(1,np.linspace(0,60,len(o)))*np.exp(-np.linspace(0,3.0,len(o)))
    a=X('d14')+.2; seq=((57,64,69,72,69,64),(53,60,65,69,65,60),(48,55,60,64,67,64),(55,59,62,67,71,67)); mel=(76,74,72,71,72,74,76,79,77,76,74,72); x=a; j=0
    while x<X('d15')+2.2: g_=1 if x>F['d14']-.2 else .55; M.m(x,guit(seq[(j//6)%4][j%6]),.30*g_); (M.m(x,guit(mel[(j//3)%12],1.5),.30*g_) if j%3==0 else None); x+=.215; j+=1
    pad(X('d15'),X('e1'),((57,60,64,69),(53,57,60,65)),.07)
    # E
    arp(X('e1'),X('e6'),LAm,.06,.25); pad(X('e1'),X('e6'),LAm,.045); pad(X('e6'),X('f1'),((45,52,57,60),(41,48,53,57),(38,45,50,53)),.08); [M.m(I['e6']+.4+k*.8,box(m,1.8),.12) for k,m in enumerate((69,72,71,67,64,65,64,60)) if I['e6']+.4+k*.8<X('e7')]; M.golpe(I['e7']+D('e7')*.5,.9)
    # F: piano de caja, calido
    K1=((53,57,60,65),(48,55,60,64),(50,57,62,65),(46,53,58,62)); pad(X('f1'),X('g1'),K1,.075); arp(X('f1'),X('f10'),K1,.085,.5,box,4.0,1.7,False); x=X('f9'); [M.m(x+.3+k*.6,box(m,2.0),.16) for k,m in enumerate((77,76,72,69,72,77)) if x+.3+k*.6<X('f10')]
    # G: sube hasta el amanecer
    pad(X('g1'),X('g10'),W,.06); arp(X('g1'),X('g10'),W,.07,.4,box,4.0,1.4,False); S_=((48,55,60,64,67),(53,57,60,65,69),(55,59,62,67,71),(57,60,64,69,72)); a=X('g10'); pad(a,X('h1')+.3,S_,.085,3.0); M.golpe(a,.7); mel=(72,76,79,84,83,79,81,84,88,86,84,79,81,83,84,88,91,88); x=a+.1; j=0
    while x<X('h1')-.3: M.m(x,box(mel[j%18],1.5),.15); M.m(x,mar(mel[j%18]-12,.3),.06); x+=.42; j+=1
    M.cristal(I['g12']+.35,(84,88,91,96),.12)
    # H
    [M.e(X('h1')+k*.13,box(91 if k%2 else 86,.18),.20) for k in range(int(D('h1')*.26/.13))]; arp(X('h2'),X('h4'),DO,.07); pad(X('h2'),X('h4'),DO,.035); pad(X('h4'),X('h9'),((45,52,57,60),(41,48,53,57),(48,55,60,64),(43,50,55,59)),.07); arp(X('h5'),X('h9'),LAm,.05,.5,box,4.0,1.4,False); pad(X('h9'),FIN-.4,W,.06); arp(X('h9'),X('h13'),W,.075,.4,box,4.0,1.4,False); x=X('h11'); [M.e(x+D('h11')*.62+k*.03,box(96-k,.2),.12) for k in range(3)]; arp(X('h13'),FIN-1.2,S_,.075,.4,box,4.0,1.6,False); M.cristal(FIN-2.0,(72,76,79,84),.12)
    for (a_,f_,m_) in PL:
        if m_=='w': M.woosh(a_,.16)
    M.guarda(wav)
PL.sort(key=lambda z:z[0])
if __name__=='__main__': correr(sys.argv,PL,FIN,SUB,audio,'/tmp/dor.wav')
