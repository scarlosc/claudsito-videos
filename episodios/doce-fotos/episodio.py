"Doce fotos: un dia cualquiera de cada mes, y en todas sale el primo. Remate: vive ahi desde enero."
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from familia import *
import sonido as s
from guion import G
B=1.1; M0=3.7; T1=M0+12*B; T2=T1+1.6; T3=T2+1.65; T4=T3+1.62
V,I,F=voces_en(G,'/tmp/voz_12.pkl',{'a1':.15,'a2':2.4,'v1':T2+.1,'v2':T3+.1,'e1':T4+.1}); FIN=round((T4+2.0)*30)/30
SUB=trozos_sub(G,I,F,14)
MES=[('ENERO','sin un peso'),('FEBRERO','la noche romántica'),('MARZO','40 grados'),('ABRIL','la playa'),('MAYO','se fue la luz'),('JUNIO','mi paraguas'),('JULIO','la hamaca'),('AGOSTO','los útiles'),('SEPTIEMBRE','el pozole'),('OCTUBRE','mi disfraz'),('NOVIEMBRE','el primer frío'),('DICIEMBRE','la foto familiar')]
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
def yo(c,x,y,k,**a): c.save(); c.translate(x,y); c.scale(k,k); r=a.pop('rot',0); c.rotate(r); tamal(c,0,0,**{**dict(h=440,w=320,legs=0),**a}); c.restore()
def mast(t): return .25+.75*abs(math.sin(t*13))
def torta(c,x,y,k=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); caja(c,-78,4,156,36,16,'#c98238',9); caja(c,-86,-12,172,22,10,'#5fae3f',8); caja(c,-80,-24,160,18,8,'#e0486f',7); p=lambda:(c.move_to(-82,-22),c.curve_to(-80,-92,80,-92,82,-22),c.close_path()); p(); fs(c,'#e2a24e',0); vol(c,p,0,-40,85,.4,.3); p(); fs(c,None,10); c.restore()
def pri(c,x,y,k,t,come=True,**a):
    "el primo, siempre comiendo"
    A={**dict(mo='open',mop=mast(t),eye='open',hl=(-10,60),hr=(-60,-10)),**a}; primazo(c,x,y,k,**A)
    if come: hd=A['hr']; torta(c,x+k*(174+hd[0]),y+k*(-185+hd[1]),k*.95,-.2+.05*math.sin(t*13))
def ola(c,y,t,col,a=16):
    c.move_to(-300,y); [c.line_to(-300+i*60,y+a*math.sin(i*.9+t*5)) for i in range(30)]; c.line_to(1500,2400); c.line_to(-300,2400); c.close_path(); fs(c,col,11)
def manga(c,a,b,col='#fff1cc'): line(c,[a,b],17); el(c,*b,20,20); fs(c,col,9)
# ---- doce fotos
def m1(c,t,u): # cartera vacia
    fondo(c,'sala',3); pri(c,800,1500,1.05,t,look=(-.9,.4)); yo(c,370,1530,1.35,eye='wide',look=(.3,.9),mo='sad',cejas='pena',hl=(60,40),hr=(-40,40)); 
    c.save(); c.translate(400,1395); [ (c.save(),c.rotate(q*.16),caja(c,-150 if q<0 else 0,-80,150,120,14,'#7a4526',11),c.restore()) for q in(-1,1)]; c.restore()
    x,y=555+70*u,1230-260*u; f=abs(math.sin(t*22)); [(el(c,x+q*26*f,y-10,30*f+4,24),fs(c,'#e8e0f4',8)) for q in(-1,1)]; el(c,x,y,8,22); fs(c,'#6d6978',6)
def m2(c,t,u): # cena romantica
    fondo(c,'nochebuena',5); luz(c,540,1000,700,'#ff5a8a',.35,'suma'); corazones(c,540,900,t,4,860); pri(c,770,1480,1.15,t,come=False,eye='happy',hr=(-60,60)); yo(c,310,1480,1.2,eye='tired',look=(0,0),mo='flat',hl=(10,50),hr=(-10,50)); 
    c.rectangle(-300,1350,1700,900); fs(c,'#fff4f6',12); caja(c,505,1210,40,145,6,'#fff8ec',9); luz(c,525,1170,170,'#ffd27a',.9,'suma'); el(c,525,1178,13,28+4*math.sin(t*20)); fs(c,'#ffb52e',7)
    [(el(c,q,1375,110,24),fs(c,'#ffffff',10)) for q in(290,790)]; corazon(c,790,1345,.7); el(c,290,1368,16,9); fs(c,'#7a4526',6)
def m3(c,t,u): # un solo ventilador
    fondo(c,'sala',3); tinte(c,'#ff9a5a',.55); luz(c,540,500,900,'#ffb04a',.5,'suma'); yo(c,290,1520,1.25,eye='tired',mo='open',mop=1.1,cejas='pena',hl=(-30,80),hr=(0,80),sq=.06); [gota(c,x,1040+((t*260+k*70)%230),1.2) for k,x in enumerate((150,300,430))]
    pri(c,800,1500,1.05,t,come=False,eye='happy',mo='smile',hl=(-40,-40),hr=(40,-40),wig=1.6*math.sin(t*30)); c.save(); c.translate(560,1280); caja(c,-16,60,32,170,8,'#dfe6f2',10); el(c,0,240,90,24); fs(c,'#dfe6f2',10); el(c,0,0,118,118); c.set_source_rgba(1,1,1,.35); c.fill_preserve(); c.set_line_width(14); c.set_source_rgba(*rgb(INK)); c.stroke(); c.rotate(t*29); [(c.rotate(2.0944),el(c,0,-55,28,50),fs(c,'#3cc8ff',8)) for _ in range(3)]; el(c,0,0,20,20); fs(c,'#ffffff',8); c.restore()
def m4(c,t,u): # la playa es una tina en la azotea
    lin(c,0,-400,0,1500,((0,'#38b6ff',1),(1,'#c9f2ff',1))); c.paint(); luz(c,880,620,330,'#fff6c0',.8); el(c,880,620,80,80); fs(c,'#ffe45a',0); c.rectangle(-300,1330,1700,900); fs(c,'#c9704a',12); [line(c,[(-300,1330+j*90),(1400,1330+j*90)],6,'#a9553a') for j in range(1,8)]; caja(c,60,1090,190,250,20,'#2b2f3a',12); caja(c,90,1060,130,44,16,'#2b2f3a',11)
    line(c,[(300,900),(620,960),(1200,880)],7); [caja(c,x,915+(i%2)*14,80,110,8,q,9) for i,(x,q) in enumerate(((330,'#ff8bd0'),(960,'#ffd23c')))]
    pri(c,740,1440,1.05,t,hl=(10,40),eye='happy'); yo(c,350,1440,1.15,eye='open',look=(.9,-.1),mo='flat',hl=(20,60),hr=(0,40)); c.save(); c.translate(540,1330); p=lambda:(c.move_to(-440,0),c.line_to(-370,330),c.line_to(370,330),c.line_to(440,0),c.close_path()); p(); fs(c,'#aab6c6',0); vol(c,p,0,150,440,.4,.35,'#20304a'); p(); fs(c,None,13); caja(c,-460,-26,920,50,24,'#d6e2ec',12); c.restore()
def m5(c,t,u): # apagon: solo ojos
    c.set_source_rgba(*rgb('#0b0716')); c.paint(); luz(c,540,1100,800,'#2a2050',.8); pk=lambda:0 if (t*3)%3<2.8 else 1
    for x,y,sz,lk in((330,1080,1.9,(.95 if u>.45 else 0,0)),(790,1010,1.9,(0,0))): eyes(c,x,y,82,'wide' if x<500 else 'open',lk,sz)
    m=mast(t); el(c,790,1170,50,14+44*m); fs(c,'#8c2233',9,'#4a3a6a'); rr(c,752,1158-12*m,76,18,8); fs(c,'#ffffff',0)
    if u>.3: letrero(c,'ñam ñam',800,1300,84,u,.05,'#b9a8ff',.3)
def lluvia(c,t,n=60):
    for k in range(n): x=(k*197)%1300-100; y=((k*331+t*2600)%2300)-200; line(c,[(x,y),(x-14,y+80)],6,'#cfeaff')
def m6(c,t,u): # el paraguas es del primo
    fondo(c,'calle',3); tinte(c,'#5a6aa8',.85); yo(c,250,1530,1.15,eye='tired',mo='sad',cejas='pena',hl=(-10,80),hr=(10,80)); lluvia(c,t); pri(c,730,1530,1.1,t,look=(-.8,0),hl=(40,-60)); c.save(); c.translate(560,960); c.rotate(-.05); line(c,[(0,-120),(0,300)],20); line(c,[(0,-120),(0,300)],8,'#ffffff'); c.translate(130,0); p=lambda:(c.move_to(-420,0),c.curve_to(-380,-330,380,-330,420,0),c.curve_to(350,-60,220,-60,140,0),c.curve_to(70,-60,-70,-60,-140,0),c.curve_to(-220,-60,-350,-60,-420,0),c.close_path()); p(); fs(c,'#e0243f',0); vol(c,p,0,-100,420,.35,.35); p(); fs(c,None,13); c.restore()
    el(c,250,1545,200,26); c.set_source_rgba(.8,.93,1,.55); c.fill()
def m7(c,t,u): # hamaca
    fondo(c,'patio',3); tinte(c,'#ffd9a0',.4); a=.05*math.sin(t*4); [caja(c,x,560,70,1100,20,'#7a4526',13) for x in(-10,1020)]; c.save(); c.translate(540,700); c.rotate(a); c.translate(-540,-700); pri(c,790,1500,1.0,t,eye='happy',rot=-.10); yo(c,330,1500,1.15,eye='apretados',mo='onda',rot=.22,hl=(10,50),hr=(-20,40))
    p=lambda:(c.move_to(30,900),c.curve_to(120,1500,300,1620,560,1620),c.curve_to(820,1620,980,1500,1050,900),c.curve_to(940,1300,800,1370,560,1370),c.curve_to(300,1370,140,1300,30,900),c.close_path()); p(); fs(c,'#ff8a3d',0); c.save(); p(); c.clip(); [c.rectangle(60+i*110,850,44,900) or fs(c,('#19b5a5','#ffd23c','#ff3d7f')[i%3],0) for i in range(9)]; c.restore(); vol(c,p,540,1300,560,.2,.35); p(); fs(c,None,13); c.restore()
def m8(c,t,u): # torre de cuadernos con el primo arriba
    fondo(c,'calle',4); w=.03*math.sin(t*9); c.save(); c.translate(540,1620); c.rotate(w); pri(c,0,-536,.85,t,look=(0,.8)); r=random.Random(4)
    for j in range(4): caja(c,-210+r.uniform(-26,26),-536+j*52,420,52,8,PT[j],11); 
    c.translate(0,60); yo(c,0,0,1.2,h=400,eye='apretados',mo='dientes',cejas='enojo',hl=(-30,-170),hr=(30,-170)); c.restore(); [gota(c,540+q*250,1330+((t*200)%120),1.2) for q in(-1,1)]
def m9(c,t,u): # el primo sale del pozole
    fondo(c,'comedor',3); e=back(rg(u,.05,.35)); yo(c,235,1430,1.1,eye='wide',look=(.9,.2),mo='o',mop=1.2,hl=(-10,40),hr=(0,30)); el(c,640,1330,370,92); fs(c,'#8a3b1c',14); el(c,640,1330,330,72); fs(c,'#e0452a',0); c.save(); c.rectangle(-300,-300,1800,1640); c.clip(); pri(c,650,1330+150+330*(1-e),1.05,t,come=False,hl=(-20,-20),hr=(20,-20)); c.restore()
    r=random.Random(8); [(el(c,640+310*math.cos(a)*q,1345+58*abs(math.sin(a))*q,24,17),fs(c,'#fff6e0',7)) for a,q in((r.uniform(0,3.14),r.uniform(.8,.95)) for _ in range(12))]; [(el(c,640+x,1362,30,15),fs(c,'#ffffff',6,'#e0243f')) for x in(-150,20,170)]
    p=lambda:(c.move_to(270,1335),c.curve_to(290,1600,460,1680,640,1680),c.curve_to(820,1680,990,1600,1010,1335),c.curve_to(960,1450,320,1450,270,1335),c.close_path()); p(); fs(c,'#b2542a',0); vol(c,p,640,1480,380,.3,.4); p(); fs(c,None,14); steam(c,640,980,t*1.5,4)
def fant(c,x,y,k,t,look,band=False,mop=0):
    "sabana de fantasma con hojas de tamal arriba"
    c.save(); c.translate(x,y); c.scale(k,k)
    for a in(-34,34,0): c.save(); c.translate(0,-470); c.rotate(math.radians(a)); c.move_to(-14,0); c.curve_to(-46,-50,-22,-90,0,-112); c.curve_to(22,-90,46,-50,14,0); c.close_path(); fs(c,'#c6cf72',10); c.restore()
    p=lambda:(c.move_to(-190,0),c.curve_to(-200,-300,-130,-490,0,-490),c.curve_to(130,-490,200,-300,190,0),[c.curve_to(190-i*76-19,-50-10*math.sin(t*8+i),190-i*76-57,-50,190-(i+1)*76,0) for i in range(5)],c.close_path()); p(); fs(c,'#f6f4ff',0); vol(c,p,0,-240,300,.3,.3,'#3a3070'); p(); fs(c,None,12)
    eyes(c,0,-300,52,'open',look,1.35)
    if band: c.move_to(-128,-392); c.curve_to(-60,-366,60,-366,128,-392); c.line_to(143,-350); c.curve_to(70,-324,-70,-324,-143,-350); c.close_path(); fs(c,'#3c8bff',10); mouth(c,0,-215,'open',mop)
    c.restore()
def m10(c,t,u): # fantasmas
    fondo(c,'patio',2); luz(c,540,1000,800,'#8a5aff',.25,'suma'); fant(c,310,1530+10*math.sin(t*5),1.15,t,(.95,-.1)); fant(c,780,1530+10*math.sin(t*5+2),1.3,t,(0,0),True,mast(t)); torta(c,955,1330,1.0,-.2)
def m11(c,t,u): # cobija del tigre
    fondo(c,'cuarto',3); q=tem(t,3); pri(c,740+q,1500,1.1,t,come=False,eye='happy',mo='smile'); yo(c,330-q,1500,1.2,eye='wide',look=(.8,.1),mo='dientes',cejas='pena')
    p=lambda:(c.move_to(90,1310),c.curve_to(300,1390,420,1300,540,1370),c.curve_to(680,1310,840,1390,1000,1290),c.curve_to(1090,1500,1080,1800,1100,2100),c.line_to(-20,2100),c.curve_to(0,1800,0,1500,90,1310),c.close_path()); p(); fs(c,'#b5342e',0); c.save(); p(); c.clip(); c.translate(0,130); el(c,540,1690,250,210); fs(c,'#f29a34',13); [(el(c,540+k*180,1530,58,54),fs(c,'#f29a34',12)) for k in(-1,1)]
    for k in(-1,1):
        for j in range(3): line(c,[(540+k*238,1620+j*60),(540+k*150,1640+j*48)],20)
        el(c,540+k*85,1650,38,36); fs(c,'#ffe45a',9); el(c,540+k*85,1650,11,28); fs(c,INK,0)
    [line(c,[(540+k*40,1490),(540+k*28,1560)],18) for k in(-1,0,1)]; el(c,540,1735,40,26); fs(c,'#ff8bb0',9); c.restore(); vol(c,p,540,1600,650,.12,.4); p(); fs(c,None,13)
    [ (el(c,x,1060-60*((t*1.5)%1),24+20*((t*1.5)%1),20+16*((t*1.5)%1)),c.set_source_rgba(1,1,1,.5*(1-(t*1.5)%1)),c.fill()) for x in(420,)]
def m12(c,t,u): # foto familiar tapada
    fondo(c,'nochebuena',2); arbol(c,540,1330,.78,t); c.save(); c.translate(175,1420); c.scale(1.05,1.05); jarrito(c,0,0,look=(.8,0),mo='smile'); c.restore(); abuela(c,905,1420,.82,look=(-.8,0),mo='smile'); c.save(); c.translate(350,1310); c.scale(.95,.95); concha(c,0,0,look=(.8,0),mo='smile',hl=(-20,40),hr=(20,40)); c.restore()
    yo(c,760,1330,1.0,eye='wide',look=(-.9,.1),mo='open',mop=.8,cejas='enojo',hl=(-20,-60),hr=(60,-160)); e=ss(rg(u,.1,.45)); pri(c,mix(420,560,e),1640,1.55*(.8+.2*e),t,eye='happy',hl=(-50,-110))
FO=[m1,m2,m3,m4,m5,m6,m7,m8,m9,m10,m11,m12]
def rot(c,n,u):
    k=max(.01,back(rg(u,0,.16))); z=MES[n][0]; c.save(); c.identity_matrix(); c.translate(540,390); c.scale(k,k); c.rotate(-.03 if n%2 else .03); c.select_font_face('Lilita One'); c.set_font_size(116); w=c.text_extents(z)[2]+100; caja(c,-w/2,-90,w,176,26,'#e0243f',13,.1,.1); caja(c,-w/2,-90,w,34,16,'#ffffff',10,0,0); text(c,z,0,64,104,'#ffffff',INK,16); c.restore()
def foto(n):
    def f(c,t,u,p):
        c.save(); cam(c,1.02+.07*p,540,1100,(-.012,.012)[n%2]); FO[n](c,t,u); c.restore(); vineta(c,'#12061a',.38); 
        [(c.rectangle(*q),c.set_source_rgba(1,1,1,1),c.fill()) for q in((0,0,1080,26),(0,1894,1080,26),(0,0,26,1920),(1054,0,26,1920))]; rot(c,n,u)
        z=MES[n][1]; sz=104; c.select_font_face('Lilita One'); c.set_font_size(sz); w=c.text_extents(z)[2]; sz*=min(1,840/w); k=back(rg(u,.08,.22)); c.save(); c.translate(540,1500); c.scale(max(.01,k),max(.01,k)); text(c,z,0,30,sz,'#ffffff','#170a14',30); c.restore()
        fl=1-rg(u,0,.13); 
        if fl>0: c.set_source_rgba(1,1,1,.85*fl); c.paint()
    return f
_mini={}
def mini(n):
    if n not in _mini:
        S,q=lienzo(270,340); q.save(); q.scale(.25,.25); q.translate(0,-440); FO[n](q,M0+n*B+.6,.8); q.restore(); S.flush(); _mini[n]=S
    return _mini[n]
def h1(c,t,u,p): # selfie, el primo se va asomando
    e=ss(rg(u,.1,1.1)); cam(c,1.05+.08*p,540,1080); fondo(c,'sala',6); luz(c,300,800,800,'#ffe0a8',.35,'suma'); pri(c,mix(1330,850,e),1560,1.35,t,look=(-.5,0)); yo(c,380,1680,1.5,eye='happy',mo='smile',hl=(-160,-90),hr=(20,60)); vineta(c,'#1b0a10',.4); c.identity_matrix(); letrero(c,'TU AÑO',540,350,190,u+.2,-.04,'#ffffff'); letrero(c,'EN 12 FOTOS',540,515,140,u+.2,-.04,'#ffd23c')
def h2(c,t,u,p): # el primo llena la pantalla
    e=ss(rg(u,0,.16)); c.save(); cam(c,mix(1.0,1.18,e)+.06*p,540,1080,.02,tem(t,8*(u<.2))); rafaga(c,540,1080,'#ff7a2f','#ffc93c',t,16,.25); yo(c,150,1700,1.1,eye='wide',look=(.9,-.3),mo='o',mop=1.3,cejas='enojo',hl=(-10,40)); pri(c,600,1750,2.05*mix(.7,1,back(rg(u,0,.2))),t,eye='open',look=(0,0),hr=(-70,60)); c.restore(); vineta(c,'#5a1005',.35)
def album(c,t,u,p): # las doce fotos y un circulo en cada primo
    cam(c,.94+.05*p,540,1000); c.set_source_rgba(*rgb('#3a7f78')); c.paint(); luz(c,540,800,1000,'#7fd8c8',.5); XY=[]
    PX=[(800,1175),(770,1150),(800,1170),(740,1130),(790,1060),(730,1190),(790,1210),(540,830),(650,1190),(780,1110),(740,1190),(560,1210)]
    for n in range(12):
        x,y=190+350*(n%3)-0,430+390*(n//3); c.save(); c.translate(x,y); c.scale(.98,.98); c.rotate((-.05,.03,.05,-.03)[(n*3)%4]); caja(c,-150,-182,300,372,6,'#ffffff',9,0,.08); c.rectangle(-135,-168,270,310); c.save(); c.clip(); c.set_source_surface(mini(n),-135,-172); c.paint(); c.restore(); text(c,MES[n][0][:3],0,182,40,INK)
        q=rg(u,.12+n*.085,.2+n*.085)
        if q>0: a,b=-135+PX[n][0]*.25,-172+(PX[n][1]-440)*.25; c.new_sub_path(); c.arc(a,b,58*(1.5-.5*back(q)),-1.2,-1.2+6.5*q); c.set_line_width(17); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(10); c.set_source_rgba(*rgb('#ff2a3e')); c.stroke()
        c.restore()
def r1(c,t,u,p): # Claudsito voltea y pregunta
    m=habla(t,'v1'); cam(c,1.05+.1*p,540,1080); fondo(c,'sala',4); pri(c,820,1560,1.25,t,look=(-.7,0),come=True); yo(c,350,1600,1.55,eye='open',look=(.95,-.05),mo='open' if m else 'flat',mop=.2+m,cejas='enojo' if u>.7 else 'alza',hl=(-10,60),hr=(40,-60)); vineta(c,'#1b0a10',.4)
def cama(c,t,m,e,mir):
    "el cuarto del primo en plena sala"
    fondo(c,'sala',0); rr(c,630,350,350,320,10); fs(c,'#c98a2b',13); rr(c,654,374,302,272,4); fs(c,'#ffe3a6',8); c.save(); c.rectangle(658,378,294,264); c.clip(); primazo(c,805,760,.72,eye='happy',mo='smile'); c.restore()
    line(c,[(560,860),(760,890),(1100,850)],8); [ (c.move_to(x-60,870),c.line_to(x+60,870),c.line_to(x+36,980),c.line_to(x-36,980),c.close_path(),fs(c,q,9)) for x,q in((650,'#3c8bff'),(960,'#ff8bd0'))]
    caja(c,300,1180,60,470,14,'#7a4526',12); caja(c,1010,1240,60,410,14,'#7a4526',12); caja(c,340,1350,250,130,50,'#ffffff',12); primazo(c,640,1640,1.12,eye='happy' if not m else 'open',look=(-.8,0),mo='open' if m else 'smile',mop=.2+m,hl=(-60,20),hr=(60,10)); p=lambda:(c.move_to(350,1500),c.curve_to(560,1440,800,1470,1030,1470),c.line_to(1030,1680),c.line_to(350,1680),c.close_path()); p(); fs(c,'#3c8bff',0); c.save(); p(); c.clip(); [c.rectangle(380+i*130,1400,50,320) or fs(c,'#ffd23c',0) for i in range(6)]; c.restore(); vol(c,p,690,1560,400,.2,.3); p(); fs(c,None,13)
    torta(c,960,1450,1.0,.1)
def r2(c,t,u,p): # el primo en su cama, en la sala
    m=habla(t,'v2'); e=ss(rg(u,0,.25)); cam(c,1.02+.05*p,540+80*(1-e),1130); cama(c,t,m,e,0); yo(c,165,1590,1.0,eye='wide',look=(.9,.1),mo='o',mop=.8,hl=(-10,60),hr=(10,60)); vineta(c,'#1b0a10',.4)
def r3(c,t,u,p): # Claudsito mira a camara; el primo mastica atras
    cam(c,1.05+.16*ss(p),520,1080); fondo(c,'sala',7); pri(c,840,1480,1.0,t,eye='happy'); yo(c,400,1640,1.7,eye='tired' if u<1.1 else 'open',look=(0,0) if u<1.1 else (.95,-.1),mo='flat',hl=(-10,60),hr=(10,60)); vineta(c,'#1b0a10',.45)
PL=[(0,h1,''),(2.33,h2,'')]+[(M0+n*B,foto(n),'') for n in range(12)]+[(T1,album,''),(T2,r1,'w'),(T3,r2,'w'),(T4,r3,'')]
CT,frame=montar(PL,FIN,SUB)
def cumbia(m,t0,n,R,q=B,g=1):
    "cumbia de motor/sonido.py a otro pulso: q = segundos por compas"
    for b in range(n):
        r=R[b%len(R)]; T0=t0+b*q
        for p,k in((0,r),(.5,r+7),(.75,r)): m.m(T0+p*q,s.tuba(k-12,.24),.36*g)
        for h in(.25,.75): [m.m(T0+h*q,s.acord(r+12+k,.09),.05*g) for k in(0,4,7)]
        for h in(0,.5): m.m(T0+h*q,s.kick(),.38*g); m.m(T0+h*q,s.guiro(),.12*g); m.m(T0+(h+.25)*q,s.guiro(.06),.11*g); m.m(T0+(h+.375)*q,s.guiro(.06),.11*g)
        for p,F0 in((.25,300),(.625,220),(.75,300),(.875,340)): m.m(T0+p*q,s.conga(F0),.16*g)
def click(m,x): m.e(x,s.noise(.05,[2500,9000],'band',60),.5); m.e(x+.07,s.noise(.07,[1500,7000],'band',45),.4); m.e(x+.02,s.sl(5200,6400,.16),.02)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.15) for i in I]
    click(m,.03); m.pizz(.2,2.3,(60,64,67,64),.1,.22); m.golpe(CT[1]+.05,1.2); m.metales(CT[1]+.05,(60,64,67),.4,.07); [m.e(CT[1]+.3+j*.24,s.noise(.07,[500,2600],'band',40),.25) for j in range(4)]
    cumbia(m,CT[2],12,(48,53,55,48)); mel=((76,.25),(79,.25),(84,.25),(79,.25)),((77,.25),(81,.25),(84,.25),(81,.25)),((79,.25),(83,.25),(86,.25),(83,.25)),((84,.5),(79,.5))
    for n in range(12): click(m,CT[2+n]); m.melodia(CT[2+n],B,mel[n%4],s.mar,.17)
    a=lambda n:CT[1+n]
    m.e(a(5)+.02,s.sl(500,60,.35,dec=3),.35); [m.e(a(5)+.4+j*.2,s.noise(.07,[500,2600],'band',40),.45) for j in range(3)]; m.e(a(6),s.noise(B,[1200,8000],'band',.6),.10); m.e(a(9)+.12,s.sl(260,900,.18),.16); m.e(a(3),s.noise(B,[300,900],'band',.3),.06); m.e(a(10)+.1,s.sl(500,760,.5),.06); [m.e(a(11)+j*.09,s.mar(96,.05),.05) for j in range(10)]; m.metales(a(12),(60,64,67),.5,.05)
    for n in range(12): m.e(CT[14]+.12+n*.085,s.mar(72+n,.2),.2); m.e(CT[14]+.12+n*.085,s.noise(.04,[1500,5000],'band',60),.15)
    m.golpe(CT[14]+1.2,1.0); m.woosh(CT[15]); m.woosh(CT[16]); m.pizz(CT[15],CT[16],(50,53),.07,.35)
    m.e(F['v2']+.02,s.sl(700,180,.25),.10); m.m(CT[17],s.tuba(48,.4),.4); m.pizz(CT[17]+.1,FIN-.4,(48,55,52,55),.08,.22); m.m(FIN-.45,s.mar(84,.4),.2); m.guarda(out)
def _porta(c): pri(c,790,1700,1.45,0,mop=1,hr=(-30,30)); yo(c,330,1800,1.35,eye='wide',look=(.9,-.2),mo='o',mop=1.2,cejas='enojo')
if __name__=='__main__' and sys.argv[1]=='portada': portada(sys.argv[2],'¿QUIÉN SALE EN','TODAS TUS FOTOS?',('#ff7a2f','#ffa63c'),_porta)
elif __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/12.wav')
