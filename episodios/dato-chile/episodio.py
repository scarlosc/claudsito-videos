"Dato curioso: el chile no quema, le miente a tu lengua. Los dos mentirosos: el tio y el chile."
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from finales import *
import sonido as s
from guion import G
V,I,F,FIN=guion_voz(G,'/tmp/voz_chile.pkl'); 
# frases ancladas a las pausas reales de la voz: (fraccion de inicio, fraccion de fin, texto)
FR={'a1':[(0,.38,'El chile no quema.'),(.51,1,'¡Le miente a tu lengua!')],'v1':[(0,.55,'¡Éntrale, sobrino!'),(.69,1,'No pica.')],'b2':[(0,.19,'Número dos:'),(.26,.38,'el chile.'),(.49,1,'Prende el sensor que te avisa del calor…')],'b3':[(0,.58,'y tu cerebro grita: ¡incendio!'),(.72,1,'Pero no hay fuego.')],'c1':[(0,.47,'¿Y a los pájaros?'),(.61,1,'Ni les pica.')]}
G2=[];I2={};F2={}
for i,q,x,_ in G:
    for n,(a,b,z) in enumerate(FR.get(i,[(0,1,x)])): k=f'{i}{n}'; G2.append((k,q,z,0)); I2[k]=I[i]+(F[i]-I[i])*a; F2[k]=I[i]+(F[i]-I[i])*b
SUB=trozos_sub(G2,I2,F2)
def at(i,f): return I[i]+(F[i]-I[i])*f
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
def fuego(c,x,y,k,t,rot=0,L=1):
    "llamarada que sale de (x,y) hacia arriba (rot la gira)"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); luz(c,0,-260*L,460,'#ff8a1e',.55,'suma')
    for col,w,h,lw in(('#ff4a1e',190,620,14),('#ff9a1e',130,470,0),('#ffe45a',72,310,0)):
        h*=L; a=[math.sin(t*23+i*1.9)*w*.22 for i in range(5)]
        c.move_to(-34,0); c.curve_to(-w*.9,-h*.18,-w+a[0],-h*.45,-w*.72+a[1],-h*.78); c.curve_to(-w*.5,-h*.62,-w*.42,-h*.6,-w*.3,-h*.56); c.curve_to(-w*.3,-h*.8,-w*.1+a[2],-h*.92,a[2],-h*(1.02+.06*math.sin(t*31)))
        c.curve_to(w*.12+a[3],-h*.86,w*.3,-h*.76,w*.32,-h*.55); c.curve_to(w*.46,-h*.6,w*.6,-h*.7,w*.74+a[4],-h*.82); c.curve_to(w+a[3],-h*.45,w*.9,-h*.18,34,0); c.close_path(); fs(c,col,lw)
    c.restore()
def chile(c,x,y,k=1,rot=0,eye='open',look=(0,0),mo='smile',mop=1,cejas='enojo',hl=(-60,40),hr=(60,40),legs=True,step=0):
    "el chile mentiroso. x,y = pies"
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(rot); R='#d3202f'
    if legs:
        for q in(-1,1): l=max(0,step*q)*26; line(c,[(q*34,-70),(q*42,-36-l),(q*40,-8-l)],14); el(c,q*52,-8-l,32,16); fs(c,'#1f7a3d',9)
    b=lambda:(c.move_to(-100,-400),c.curve_to(-150,-270,-120,-110,-40,-58),c.curve_to(0,-34,60,-30,122,-66),c.curve_to(70,-84,80,-120,104,-200),c.curve_to(128,-290,124,-360,100,-400),c.curve_to(50,-440,-50,-440,-100,-400),c.close_path())
    b(); fs(c,R,0); vol(c,b,0,-240,215,.4,.42); c.save(); b(); c.clip(); c.move_to(-88,-360); c.curve_to(-112,-280,-100,-200,-78,-150); c.set_line_width(16); c.set_source_rgba(1,1,1,.55); c.stroke(); c.restore(); b(); fs(c,None,12)
    c.move_to(-14,-440); c.curve_to(-20,-500,16,-530,52,-540); c.set_line_width(44); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(22); c.set_source_rgba(*rgb('#2f9d4e')); c.stroke()
    c.move_to(-114,-388); c.curve_to(-110,-470,110,-470,114,-388); c.curve_to(80,-412,60,-376,34,-372); c.curve_to(10,-400,-14,-400,-34,-370); c.curve_to(-60,-378,-84,-410,-114,-388); c.close_path(); fs(c,'#2f9d4e',11)
    eyes(c,0,-290,45,eye,look,1.05)
    if cejas: cejas_(c,0,-338,45,cejas)
    mouth(c,0,-218,mo,mop)
    for q,hd in((-1,hl),(1,hr)): a=(q*108,-210); e=(a[0]+hd[0],a[1]+hd[1]); limb(c,a,((a[0]+e[0])/2+q*22,(a[1]+e[1])/2+16),e); el(c,*e,19,19); fs(c,'#ff6a5e',9)
    c.restore()
def tio(c,x,y,k=1,rojo=0,**a):
    c.save(); c.translate(x,y); c.scale(k,k); jarrito(c,0,0,**a)
    if rojo:
        for q in(-1,1): el(c,q*96,-172,30,22); c.set_source_rgba(1,.12,.1,.75*rojo); c.fill()
    c.restore()
def pajaro(c,x,y,k=1,t=0,pico=0,lentes=False,look=(-.6,0),chilito=True,rot=0):
    "pajaro verde, pico a la izquierda. x,y = patas"
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(rot)
    c.move_to(60,-120); c.line_to(150,150); c.line_to(210,130); c.line_to(130,-150); c.close_path(); fs(c,'#2456b8',12)
    b=lambda:(c.move_to(0,0),c.curve_to(-150,-10,-170,-170,-130,-290),c.curve_to(-100,-430,110,-440,135,-280),c.curve_to(170,-140,120,-5,0,0),c.close_path()); b(); fs(c,'#35b44a',0); c.save(); b(); c.clip(); el(c,-60,-90,90,120); fs(c,'#ffd23c',0); c.restore(); vol(c,b,0,-210,225,.35,.4,'#04211a'); b(); fs(c,None,12)
    w=lambda:(c.move_to(30,-220),c.curve_to(150,-230,190,-90,120,-20),c.curve_to(60,-40,20,-120,30,-220),c.close_path()); w(); fs(c,'#1f8f3a',11)
    for q in(-34,0,34): c.move_to(q*.5-5,-385); c.curve_to(q-26,-440,q-10,-470,q+14,-478); c.set_line_width(26); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(12); c.set_source_rgba(*rgb('#ff4f5e')); c.stroke()
    if chilito: c.save(); c.translate(-222,-232+18*pico); c.rotate(1.3); c.scale(.42,.42); c.move_to(-60,-20); c.curve_to(-60,120,20,220,110,240); c.curve_to(60,160,70,80,60,-20); c.close_path(); fs(c,'#d3202f',20); el(c,0,-24,66,26); fs(c,'#2f9d4e',18); c.restore()
    c.save(); c.translate(-118,-262); c.rotate(-.35*pico); c.move_to(20,14); c.curve_to(-30,30,-70,34,-86,18); c.line_to(-10,-8); c.close_path(); fs(c,'#e08a1e',10); c.restore()
    c.move_to(-96,-318); c.curve_to(-190,-330,-226,-270,-206,-214); c.curve_to(-180,-250,-140,-250,-100,-252); c.close_path(); fs(c,'#ffb52e',11)
    if lentes: caja(c,-112,-352,124,66,24,INK,8,.4,0); line(c,[(10,-326),(110,-338)],12)
    else: el(c,-52,-318,40,42); fs(c,'#ffffff',9); el(c,-52+look[0]*18,-318+look[1]*16,16,17); fs(c,INK,0)
    for q in(-1,1): line(c,[(q*36-12,8),(q*36-12,-14)],14,'#e08a1e'); line(c,[(q*36+12,8),(q*36+12,-14)],14,'#e08a1e')
    c.restore()
def salsa(c,x,y,k=1):
    c.save(); c.translate(x,y); c.scale(k,k); p=lambda:(c.move_to(-120,-90),c.curve_to(-110,-20,-60,0,0,0),c.curve_to(60,0,110,-20,120,-90),c.close_path()); p(); fs(c,'#4b4656',0); vol(c,p,0,-45,120,.3,.3); p(); fs(c,None,11); el(c,0,-90,122,30); fs(c,'#6b6478',10); el(c,0,-88,98,20); fs(c,'#d3202f',0)
    for i in range(6): el(c,-66+i*26,-90+(i*7)%13,6,5); fs(c,'#ffe07a',0)
    c.restore()
def letrero_ficha(c,x,y,n,rot=0,k=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); caja(c,-215,-85,430,170,16,INK,12,.12,0); text(c,'MENTIROSO',0,-14,72,'#ffffff'); text(c,f'No. {n}',0,62,70,'#ffd23c'); c.restore()
def flash(c,u):
    a=1-rg(u,0,.18)
    if a>0: c.identity_matrix(); c.set_source_rgba(1,1,1,.9*a); c.paint()
def boca(c,x,y,k=1): el(c,x,y,58*k,50*k); fs(c,'#8c2233',11)
def lengua(c,x,y,x1,y1,w=120):
    p=lambda:(c.move_to(x-44,y),c.curve_to(x-70,y+150,x1-w*1.2,y1-60,x1-w*.7,y1+20),c.curve_to(x1-20,y1+80,x1+w*.8,y1+50,x1+w*.7,y1-60),c.curve_to(x1+w*.4,y1-160,x+70,y+90,x+44,y),c.close_path()); p(); fs(c,'#ff7f9c',0); vol(c,p,(x+x1)/2,(y+y1)/2,230,.35,.3,'#5a0a20'); p(); fs(c,None,13)
# ---- planos
def z1(c,t,u,p): # echa fuego
    cam(c,1.32+.1*p,540,1090,.012*tem(t,1),tem(t,9),tem(t+1,7)); fondo(c,'comedor',5); tinte(c,'#ffb070',.5); 
    tamal(c,440,1530,h=500,w=370,legs=0,eye='wide',ojos=1.3,look=(.4,-.4),mo='open',mop=1.5,cejas='pena',hl=(-70,-150),hr=(80,60),rot=-.05); fuego(c,466,1268,1.25,t+.4,1.22,.92+.08*math.sin(t*19)); mesa(c,1540); salsa(c,800,1600,1.15); vineta(c,'#2a0505',.55)
def z2(c,t,u,p): # el chile le cuenta mentiras a la lengua
    cam(c,1.15+.12*p,560,1090); fondo(c,'comedor',9); tinte(c,'#ff9a8a',.6); tamal(c,330,1560,h=560,w=410,legs=0,eye='wide',ojos=1.25,look=(.9,.5),mo=None,cejas='alza',hl=(-30,60),hr=(20,70)); boca(c,330,1245); b=6*math.sin(t*14); lengua(c,330,1245,600,1325+b,125)
    chile(c,880,1500,1.15,-.16+.03*math.sin(t*9),look=(-.95,.3),mo='open',mop=.3+.7*abs(math.sin(t*16)),hl=(-20,-110),hr=(30,60),legs=False)
    k=back(rg(u,.1,.3)); c.save(); c.translate(660,690); c.scale(max(k,.01),max(k,.01)); c.rotate(-.04); text(c,'psst…',0,0,120,'#ffffff',INK,20); text(c,'¡estás ardiendo!',-150,110,104,'#ffd23c',INK,18); c.restore(); vineta(c,'#2a0510',.5)
def z3(c,t,u,p): # el tio ofrece
    m=habla(t,'v1'); cam(c,1.05+.1*p,540,1110); fondo(c,'comedor',3); tamal(c,255,1560,legs=0,h=450,w=335,eye='wide',ojos=1.1,look=(.9,.1),mo='onda',cejas='pena',hl=(-10,60),hr=(-30,50)); tio(c,760,1580,1.42,look=(-.7,0),mo='open' if m else 'smile',mop=1.1*m+.1,hl=(-110,-20),hr=(10,-90)); mesa(c,1540); salsa(c,505,1430+8*math.sin(t*8),.95); vineta(c,'#1b0a10',.4)
def z4(c,t,u,p): # sudando antes de probar: primerisimo de Claudsito con la cuchara
    cam(c,1.7+.2*p,540,1190); fondo(c,'comedor',10); luz(c,540,1100,520,'#ffe0a8',.3,'suma'); tamal(c,540,1590,h=480,w=350,legs=0,eye='wide',ojos=1.25,look=(.7,.7),mo='o',mop=1.1,cejas='pena',hl=(10,60),hr=(-10,60)); cuchara(c,790-90*ss(p),1300,-.9,1.05); el(c,770-90*ss(p),1282,26,30); fs(c,'#d3202f',8); gota(c,395,1130+60*p,.9); vineta(c,'#1b0a10',.65,540,1190,260,800)
def z5(c,t,u,p): # ficha 1
    cam(c,1.05+.1*p,540,1090,.01); fondo(c,'ficha'); luz(c,600,900,800,'#ffffff',.3,'suma'); tio(c,620,1560,1.75,look=(-.6,-.5),mo='flat',hl=(20,-20),hr=(-20,-20)); 
    tamal(c,185,1600,legs=0,h=440,w=320,eye='tired',look=(.9,-.2),mo='flat',cejas='enojo',hl=(-10,60),hr=(110,-90)); letrero_ficha(c,640,770,1,-.04,back(rg(u,.1,.32))+.01); vineta(c,'#1d2030',.45); flash(c,u)
def z6(c,t,u,p): # ficha 2
    cam(c,1.05+.1*p,540,1090,-.01); fondo(c,'ficha'); luz(c,500,900,800,'#ffffff',.3,'suma'); chile(c,430,1570,1.62,.05*math.sin(t*3),look=(.7,-.3),mo='smile',hl=(-30,60),hr=(40,60))
    tamal(c,890,1600,legs=0,h=440,w=320,eye='wide',look=(-.9,-.2),mo='o',cejas='enojo',hl=(-110,-90),hr=(10,60)); letrero_ficha(c,520,600,2,.04,back(rg(u,.05,.27))+.01); vineta(c,'#1d2030',.45); flash(c,u)
def z7(c,t,u,p): # aprieta el sensor de la lengua
    q=ss(rg(u,.35,.6)); on=u>.55; cam(c,1.04+.16*p,540,1110,0,tem(t,5*on),0); rafaga(c,540,1100,'#c2386a','#d64c7f',t,14,.15); c.translate(0,-140); el(c,930,1590,170,150); fs(c,'#ff7f9c',12)
    for i in range(9): el(c,-60+i*150,1640+(i%2)*40,120,90); fs(c,'#ff7f9c',12)
    c.rectangle(-300,1640,1700,900); fs(c,'#ff7f9c',0)
    if on: luz(c,330,1200,620,'#ff3a1e',.75,'suma')
    caja(c,150,1330,360,240,30,'#e9ecf3',13); el(c,330,1330-60+44*q,118,44); fs(c,'#ff2a1e' if on else '#a02838',13); c.rectangle(212,1330-60+44*q,236,60-44*q); fs(c,'#ff2a1e' if on else '#a02838',0)
    caja(c,120,700,420,190,26,'#241a2e',13); text(c,'SENSOR',330,775,66,'#ffffff'); text(c,'DE CALOR',330,850,76,'#ff5a3a' if on and int(u*8)%2==0 else '#ffd23c')
    chile(c,640,1580-40*q,1.2,-.12-.1*q,look=(-.8,.5),mo='smile' if not on else 'open',mop=1,hl=(-175,-70+90*q),hr=(40,-60)); nino(c,935,1465,1.0,eye='wide',look=(-.9,-.3),mo='o',cejas='pena',hl=(-10,-90),hr=(10,-90)); vineta(c,'#3a0418',.5)
def z8(c,t,u,p): # termometro
    q=ss(rg(u,.05,.9)); cam(c,1.12+.12*p,540,1100); fondo(c,'comedor',7); tinte(c,'#ff8a6a',.55*q+.01); tamal(c,400,1570,h=500,w=370,legs=0,eye='wide',ojos=1.2,look=(.95,-.1),mo='dientes',cejas='pena',hl=(-10,60),hr=(110,-60),rot=.01*tem(t,1)); 
    caja(c,745,700,110,640,55,'#ffffff',13); el(c,800,1370,105,105); fs(c,'#ffffff',13); el(c,800,1370,78,78); fs(c,'#ff2a1e',0); h=120+430*q; caja(c,772,1340-h,56,h,24,'#ff2a1e',0,.3,.1)
    for i in range(7): line(c,[(862,780+i*78),(900,780+i*78)],9)
    gota(c,238,1160+((t*220)%160),1); gota(c,566,1130+((t*220+80)%160),.9); vineta(c,'#2a0505',.5)
def z9(c,t,u,p): # cerebro: central de bomberos
    al=.5+.5*math.sin(t*20); cam(c,1.25+.12*p,540,1110,0,tem(t,8),tem(t+2,6)); fondo(c,'cuarto',3); tinte(c,'#ff5a4a',.75); luz(c,540,760,800,'#ff2a1e',.35+.4*al,'suma')
    tamal(c,540,1560,h=470,w=350,legs=0,eye='wide',ojos=1.3,look=(0,0),mo='open',mop=1.4,cejas='pena',hl=(-70,-190),hr=(70,-190),wig=math.sin(t*20)); casco_b(c,540,1130); caja(c,-80,1500,1300,420,20,'#3b3560',14)
    for i in range(9): el(c,70+i*120,1550,26,26); fs(c,('#ff2a1e','#ffd23c')[(i+int(t*9))%2],9)
    vineta(c,'#2a0208',.55); c.identity_matrix(); letrero(c,'¡INCENDIO!',540,430,190,u,-.05,'#ffd23c',.02)
def casco_b(c,x,y):
    c.save(); c.translate(x,y); el(c,0,4,165,34); fs(c,'#c4182a',12); p=lambda:(c.move_to(-122,0),c.curve_to(-120,-150,120,-150,122,0),c.close_path()); p(); fs(c,ROJO,0); vol(c,p,0,-60,125,.35,.35); p(); fs(c,None,12); caja(c,-34,-86,68,70,14,'#ffd23c',9); c.restore()
def z10(c,t,u,p): # no hay fuego: espuma por todos lados
    cam(c,1.2+.1*p,540,1120); fondo(c,'comedor',4); r=random.Random(8); tamal(c,540,1560,h=470,w=350,legs=0,eye='tired',ojos=1.2,look=(.0,.1),mo='flat',hl=(-60,50),hr=(60,50))
    for i in range(46): x=-20+(i*397)%1120; y=1545-85*math.exp(-((x-540)/300)**2)+(i*7)%90; z=r.uniform(60,96); el(c,x,y,z,z*.9); fs(c,'#ffffff',9,'#a9c6dc')
    c.rectangle(-300,1572,1700,800); fs(c,'#ffffff',0)
    for X,Y,Z in((455,1130,44),(625,1130,44),(500,1095,54),(580,1095,54),(540,1050,50)): el(c,X,Y,Z,Z*.9); fs(c,'#ffffff',9,'#a9c6dc')
    q=min(1,rg(u,.1,1)); el(c,690,1235+120*q,16,18); fs(c,'#ffffff',7,'#a9c6dc'); vineta(c,'#0a2a44',.4)
def z11(c,t,u,p): # el pajaro traga chiles
    ch=abs(math.sin(t*13)); cam(c,1.06+.1*p,540,1110); fondo(c,'calle',4); line(c,[(-100,1500),(1200,1470)],46); line(c,[(-100,1500),(1200,1470)],24,'#8a5a2b')
    pajaro(c,760,1470,1.45,t,ch,rot=.05*math.sin(t*6.5)); tamal(c,235,1505,legs=0,h=430,w=320,eye='wide',ojos=1.2,look=(.9,-.3),mo='o',mop=1.3,cejas='alza',hl=(-10,60),hr=(40,-70))
    for k in range(5): q=(t*1.4+k/5)%1; el(c,520-60*math.sin(k*2)*q*2,1190+260*q,8,7); fs(c,'#ffe07a',4)
    vineta(c,'#3a1a05',.4)
def z12(c,t,u,p): # ni les pica: lentes
    q=ss(rg(u,.0,.22)); cam(c,1.52+.12*p,590,1040); fondo(c,'calle',10); luz(c,700,900,520,'#fff4c8',.4,'suma'); pajaro(c,760,1470,1.45,t,abs(math.sin(t*13)),lentes=u>.12); tamal(c,335,1440,legs=0,h=430,w=290,eye='tired',look=(.8,-.6),mo='flat',hl=(-10,60),hr=(10,60)); vineta(c,'#3a1a05',.5,640,1040,300,760)
def z13(c,t,u,p): # el tio sudando
    m=habla(t,'v2'); cam(c,1.25+.15*p,560,1150,0,tem(t,4)); fondo(c,'comedor',8); tinte(c,'#ff8a6a',.55); luz(c,560,1050,620,'#ff4a2a',.35,'suma'); tio(c,690,1590,1.45,1,eye='wide',look=(-.1+.7*math.sin(t*5),-.4),mo='open' if m else 'dientes',mop=.9*m+.1,hl=(-30,60),hr=(30,60),rot=.01*tem(t,1)); steam(c,690,1080,t*2.2,3)
    for k in range(6): q=(t*1.5+k*.37)%1; gota(c,690+(-1 if k%2 else 1)*(150+25*(k%3)),1190+280*q,1.15)
    tamal(c,300,1540,legs=0,h=420,w=300,eye='tired',look=(.9,-.2),mo='flat',hl=(-10,60),hr=(10,60)); vineta(c,'#2a0505',.55,560,1160,330,900)
def z14(c,t,u,p): # los dos mentirosos posan; Claudsito se la vuelve a creer
    q=ss(rg(u,1.05,1.5)); cam(c,1.02+.25*ss(rg(u,1.0,1.9)),540,1110); fondo(c,'comedor',3); luz(c,540,900,900,'#ffd27a',.25,'suma')
    chile(c,200,1570,1.12,.05*math.sin(t*6),look=(.8,.1),mo='smile',hl=(-20,60),hr=(90,-20)); tio(c,880,1580,1.2,.9,look=(-.8,0),mo='smile',hl=(-60,-30),hr=(20,60)); gota(c,1010,1240+((t*200)%180),.9)
    tamal(c,540,1560,legs=0,h=460,w=335,eye='open' if q<.5 else 'wide',ojos=1.15,look=(.9*math.sin(u*5),0) if q<.1 else (0,.6),mo='flat' if q<.4 else 'open',mop=1.2,cejas='alza',hl=(-20,60),hr=(40+-70*q,30-70*q)); mesa(c,1540); salsa(c,700,1600,.9)
    if q>0: cuchara(c,mix(720,588,q),mix(1420,1352,q),-.9,.9); el(c,mix(705,572,q),mix(1405,1338,q),22,25); fs(c,'#d3202f',7)
    vineta(c,'#1b0a10',.4)
PL=[(0,z1,''),(at('a1',.49),z2,''),(I['v1']-.12,z3,'w'),(at('v1',.67),z4,''),(I['b1']-.1,z5,''),(I['b2']-.1,z6,''),(at('b2',.46),z7,'w'),(at('b2',.76),z8,''),(at('b3',.3),z9,'w'),(at('b3',.69),z10,''),(I['c1']-.14,z11,'w'),(at('c1',.59),z12,''),(I['v2']-.15,z13,'w'),(I['e1']-.14,z14,'w')]
CT,frame=montar(PL,FIN,SUB)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.1) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']
    def llama(a,d,g): x=s.noise(d,[120,2600],'band',0); e=np.minimum(1,s.T(d)*30)*np.clip((d-s.T(d))*8,0,1); m.e(a,x*e*(.8+.2*np.sin(2*np.pi*13*s.T(d))),g)
    llama(0,CT[1],.42); m.golpe(.02,1.1); m.pizz(CT[1],CT[2],(50,53,56,53),.10,.17)
    m.pizz(CT[2],CT[3],(60,64,67,64),.10,.2); m.latido(CT[3],CT[4],.26)
    for k in(4,5): m.e(CT[k],s.noise(.16,5000,'high',22),.55); m.golpe(CT[k]+.1,1.0); m.metales(CT[k]+.1,(48,55,60) if k==4 else (47,54,59),.4,.06)
    m.pizz(CT[4]+.3,CT[5],(48,55,51,55),.10,.2); m.pizz(CT[5]+.3,CT[6],(47,54,50,54),.10,.2)
    m.e(CT[6]+.55,s.sl(500,900,.12),.2); 
    for j in range(5): m.e(CT[6]+.62+j*.2,s.mar(88,.15),.2)
    m.e(CT[7]+.05,s.sl(200,900,CT[8]-CT[7]-.05,'saw'),.05)
    x=CT[8]
    while x<CT[9]-.2: m.e(x,s.sl(620,980,.24,'saw'),.07); x+=.25
    m.golpe(CT[8],1.4); m.e(CT[9],s.noise(.5,2500,'high',5),.25); m.e(CT[9]+.45,s.mar(55,.4),.25)
    a,b=CT[10],CT[12]; m.cumbia(a,int(b-a+.6),(48,53,55),.75)
    for j in range(5): m.e(a+.1+j*.24,s.noise(.05,[1200,3800],'band',40),.4)
    for j in range(3): m.e(a+.25+j*.12,s.sl(1900,2600,.09),.06)
    m.cristal(CT[11]+.12,(79,83,86,91),.09); m.golpe(CT[12],1.0); m.e(CT[12]+.1,s.noise(1.5,[3500,8000],'band',1),.10); m.metales(CT[12],(57,60,64),.35,.05)
    m.pizz(CT[13],FIN-.75,(60,64,67,64),.10,.21); m.e(FIN-.5,s.sl(300,1100,.4),.10); llama(FIN-.16,.16,.35)
    m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/dc.wav')
