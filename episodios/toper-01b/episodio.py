"El toper perdido, capitulo 1 (estetica dilema)"
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from cine import *
import sonido as s
from guion import G
V,I,F,FIN=guion_voz(G,'/tmp/voz_top1c.pkl'); SUB=trozos_sub(G,I,F,14)
def at(i,f): return I[i]+(F[i]-I[i])*f
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
def tia(c,x,y,k,**a): c.save(); c.translate(x,y); c.scale(k,k); concha(c,0,0,**a); c.restore()
def halo(c,x,y,t,a=.28,n=12):
    c.save(); c.translate(x,y); c.rotate(t*.3)
    for i in range(n): c.rotate(2*math.pi/n); c.move_to(0,0); c.line_to(-110,900); c.line_to(110,900); c.close_path(); c.set_source_rgba(1,.95,.65,a); c.fill()
    c.restore()
def pedestal(c,x,y): 
    c.move_to(x-120,y+420); c.line_to(x-95,y+40); c.line_to(x+95,y+40); c.line_to(x+120,y+420); c.close_path(); fs(c,'#e9d3a4',0); caja(c,x-150,y,300,50,14,'#fff3d6',12); c.move_to(x-120,y+420); c.line_to(x-95,y+50); c.line_to(x+95,y+50); c.line_to(x+120,y+420); c.close_path(); fs(c,None,12)
def k1(c,t,u,p): # ya no esta
    cam(c,1.25+.25*back(rg(u,0,.25)),540,1150,0,tem(t,5*(1-p))); fondo(c,'cocina',8); tinte(c,'#7f86c8',.7); luz(c,540,1000,420,'#ffffff',.18,'suma')
    tamal(c,540,1575,h=460,w=345,legs=0,eye='wide',ojos=1.25,look=(0,-.8),mo='o',mop=1.3,cejas='pena',hl=(-30,-210),hr=(30,-210)); silueta_toper(c,540,945,1.15,t); vineta(c,'#0b0416',.7)
def k2(c,t,u,p): # la tia y su toper
    cam(c,1.05+.1*p,540,1020,.02-.03*p); fondo(c,'boda'); tia(c,540,1390,1.5,mo='smile',look=(0,.6),hl=(110,40),hr=(-110,40)); toper_tia(c,540,1360,1.15); 
    for j in range(5): q=(t*.7+j/5)%1; x=300+j*120; y=1050-330*q; c.save(); c.translate(x,y); c.scale(.42,.42); c.move_to(0,40); c.curve_to(-95,-30,-40,-100,0,-46); c.curve_to(40,-100,95,-30,0,40); fs(c,ROJO,14); c.restore()
    vineta(c,'#2a1206',.6)
def k3(c,t,u,p): # 30 anos
    cam(c,1.05+.14*p,540,1080); rafaga(c,540,1080,'#0f7f76','#17958a',t,14,.4); halo(c,540,1080,t); pedestal(c,540,1240); toper_tia(c,540,1240-8*math.sin(t*4),1.7); el(c,540,955-8*math.sin(t*4),120,26); c.set_line_width(18); c.set_source_rgba(*rgb('#ffd23c')); c.stroke()
    kk=max(.01,back(rg(u,.05,.25))); c.save(); c.translate(540,640); c.scale(kk,kk); c.rotate(-.04); text(c,'30 AÑOS',0,55,180,'#ffd23c',INK,30); c.restore()
def k4(c,t,u,p): # mudanzas
    cam(c,1.05,540,1080,.03*math.sin(t*9),0,14*abs(math.sin(t*13))); fondo(c,'calle',3); 
    for q in range(4): line(c,[(60+(q*310+int(t*900))%1100,1650),(180+(q*310+int(t*900))%1100,1650)],10,'#ffffff')
    caja(c,120,860,620,600,20,'#f2f0ea',14); caja(c,740,1080,270,380,40,'#3aa6d8',14); caja(c,800,1130,170,140,20,'#cfeeff',10); text(c,'MUDANZA',430,1010,110,'#e0243f',INK,14)
    for x in(290,870): el(c,x,1470,92,92); fs(c,INK,0); el(c,x,1470,42,42); fs(c,'#c9c3d6',8)
    y=1350-150*abs(math.sin(t*8)); caja(c,300,1160,260,250,8,'#d9a066',12); toper_tia(c,430,min(1180,y-60),.95,.35*math.sin(t*8)); caja(c,300,1260,260,150,8,'#c98d52',12); text(c,'x2',430,1370,100,'#ffffff',INK,16)
def k5(c,t,u,p): # mole
    cam(c,1.08+.12*p,540,1120); fondo(c,'cocina',5); tinte(c,'#ffc890',.5); abuela(c,420,1420,1.15,mo='smile',look=(.6,.7),hl=(20,60),hr=(212,-58)); mesa(c,1500,'#c2185b','#ffc93c'); toper_tia(c,560,1490,1.5,0,False); q=ss(rg(u,.1,.6))
    c.move_to(715,1120); c.curve_to(705,1200,650,1240,625,1330); c.line_to(560,1330); c.curve_to(600,1240,655,1190,665,1120); c.close_path(); fs(c,'#5b2412',10); caja(c,640,1040,180,95,40,'#8fa3b5',11); line(c,[(815,1080),(960,1030)],26); line(c,[(815,1080),(960,1030)],10,'#8fa3b5')
    for i,(x,y,r) in enumerate(((400,1330,60),(480,1305,76),(580,1298,84),(680,1312,70),(740,1350,48),(420,1405,34),(710,1420,30))): el(c,x,y,r*q+.1,r*.72*q+.1); fs(c,'#6b2a14',0)
    for i in range(12): el(c,410+i*28,1302+(i*13)%30,6,4); fs(c,'#f7e2b0',0) if q>.8 else c.new_path()
def k6(c,t,u,p): # promesa
    cam(c,1.05+.08*p,540,1130); fondo(c,'sala',3); piso(c,280,1700,230); piso(c,800,1700,200); luz(c,540,1000,800,'#ffc86b',.14,'suma'); tia(c,285,1700,1.25,mo='smile',look=(.9,-.1),hr=(110,-40)); toper_tia(c,575,1450,.95); tamal(c,810,1700,h=450,w=335,eye='happy',mo='open',mop=1,cejas='alza',hl=(-70,-50),hr=(10,-230))
def k7(c,t,u,p): # tres semanas
    cam(c,1.05+.1*p,540,1080); fondo(c,'sala',8); tinte(c,'#7480cc',.75); caja(c,240,560,600,690,30,'#fffaf0',15); rr(c,240,560,600,160,30); fs(c,ROJO,15); text(c,'DÍA',540,680,120,'#ffffff',INK,14); text(c,str(min(21,int(rg(u,0,.85)*21)+1)),540,1110,380,INK)
    for i in range(5):
        q=u*2.1-i*.28
        if 0<q<1.4: c.save(); c.translate(540+780*q*(1 if i%2 else -1),900-420*q+640*q*q); c.rotate(q*3.4); caja(c,-190,-210,380,420,16,'#fffaf0',11); c.restore()
    tamal(c,540,1830,h=430,w=340,legs=0,eye='sleep',mo='smile',hl=(20,40),hr=(-20,40)); vineta(c,'#060a24',.5)
_r=random.Random(8); TP=[(_r.uniform(-1,1),_r.uniform(.75,1.3),_r.uniform(0,6),_r.choice(PT+['#ffffff']),_r.uniform(0,.75)) for _ in range(47)]
def cajon(c,op):
    caja(c,120,1500,840,420,26,'#b87440',15); y=1530+80*op; rr(c,150,1500,780,60+80*op,18); fs(c,'#3a1d0c',10); 
def cajonf(c,op): y=1545+80*op; caja(c,80,y,920,300,30,'#d9975a',15); caja(c,440,y+120,200,56,26,'#ffc93c',11)
def k8(c,t,u,p): # abre cajon y explotan
    e=.42; v=u-e; k=math.exp(-max(0,v)*6) if v>0 else 0; cam(c,1.03+.16*k,540,1180,0,tem(t,14*k),tem(t+2,14*k)); fondo(c,'cocina',4); op=ss(rg(u,.15,e))
    tamal(c,540,1560,legs=0,h=560,w=400,eye='open' if v<0 else 'wide',ojos=1.25,look=(0,.9) if v<0 else (.5*math.sin(t*9),-.8),mo='smile' if v<0 else 'o',mop=1.3,cejas='alza',hl=(-60,50) if v<0 else (-50,-170),hr=(60,50) if v<0 else (50,-170)); cajon(c,op)
    if v>0:
        for dx,vy,r,col,dl in TP:
            q=v-dl*.9
            if q>0: tapa(c,540+dx*q*560,1560-vy*1500*q+900*q*q,r+q*7,col,1.15)
        text(c,str(min(47,int(rg(v,0,1.15)*47)+1)),540,720,330,'#ffd23c',INK,40)
    cajonf(c,op)
def monton(c):
    for i,(dx,vy,r,col,dl) in enumerate(TP): tapa(c,20+(i*139)%1060,1660+(i*47)%230,r,col,1.2)
def k9(c,t,u,p): # ningun toper
    cam(c,1.55+.12*p,540,1270); fondo(c,'cocina',9); tinte(c,'#7f86c8',.8); monton(c); tamal(c,540,1690,h=470,w=350,legs=0,eye='tired' if .8<u else 'open',ojos=1.15,look=(0,.2),mo='flat',hl=(-40,70),hr=(40,70)); y=1080-(1-min(1,u/.45)**2)*700; tapa(c,545,y+8,.12,'#3cc8ff',1.5); vineta(c,'#0b0416',.75,540,1270,280,800)
def k10(c,t,u,p): # telefono
    cam(c,1.0+.1*p,540,1060); rafaga(c,540,1060,'#33285e','#43367a',t,16,.9); telefono(c,540,1020,1.22,.08*math.sin(t*75)*((t*1.4)%1<.65),lambda c: concha(c,0,60,mo='smile',look=(0,0),hl=(-10,60),hr=(10,60)))
    for q in(-1,1):
        for j in range(2): c.new_sub_path(); c.arc(540,1020,370+j*70+20*math.sin(t*20),(0 if q>0 else math.pi)-.35,(0 if q>0 else math.pi)+.35); c.set_line_width(16); c.set_source_rgba(1,1,1,.9); c.stroke()
def k11(c,t,u,p): # es ella: cara
    cam(c,1.9+.5*ss(p),540,1190,0,tem(t,4),0); fondo(c,'cocina',10); tamal(c,540,1590,h=480,w=350,legs=0,eye='wide',ojos=1.35,look=(0,.3),mo='dientes',cejas='pena',hl=(10,-120),hr=(-10,-120)); tinte(c,'#ff9db8',.5); vineta(c,'#1b0410',.85,540,1190,180,640)
def k12(c,t,u,p): # la tia en camino
    m=habla(t,'v1'); cam(c,1.04+.06*p,560,1090,0,0,12*abs(math.sin(t*9))); c.save(); c.translate(-((t*160)%60),0); fondo(c,'calle',3); c.restore(); st=math.sin(t*9)
    c.save(); c.translate(540,1690); c.scale(1.75,1.75); concha(c,0,0,rot=.04*st,mo='open' if m else 'smile',mop=1.1*m,step=st,look=(.6,0),hr=(-8,-110),hl=(-50,30),cejas='enojo' if t>at('v1',.55) else None); caja(c,142,-250,58,116,14,INK,6,.2,.1); caja(c,-262,-60,96,100,18,'#7a2bbf',9); line(c,[(-248,-58),(-214,-112),(-180,-58)],9); c.restore()
    for k in range(5): line(c,[(30,900+k*150),(150+30*(k%2),900+k*150)],11,'#ffffff')
def k13(c,t,u,p): # reloj
    cam(c,1.0+.08*p,540,1080,.01*math.sin(t*30)); rafaga(c,540,1000,'#1b1030','#2a1a48',t,14,.4); reloj(c,540,760,.98+.04*max(0,math.sin(t*12.5)),u); st=math.sin(t*16); piso(c,540,1560,200); tamal(c,540+60*math.sin(t*5),1560,h=360,w=310,legs=50,eye='wide',ojos=1.15,look=(math.sin(t*5),-.8),mo='dientes',cejas='pena',hl=(10,-150),hr=(-10,-150),step=st,rot=.06*st)
def fA(c,t): # confesar
    fondo(c,'sala',4); tinte(c,'#ff9d57',.7); piso(c,290,1700,240); piso(c,800,1700,200); a=.35*math.sin(t*8); tia(c,290,1700,1.25,mo='flat',look=(.9,-.1),cejas='enojo',hr=(60,-190),hl=(-40,40)); chancla(c,610,1240+18*math.sin(t*8),.4+a,1.05)
    for k in range(3): c.new_sub_path(); c.arc(560,1330,200+k*32,-1.1,-.55); c.set_line_width(9); c.set_source_rgba(1,1,1,.8); c.stroke()
    tamal(c,820,1700,h=410,w=325,eye='apretados',mo='onda',hl=(5,-150),hr=(-5,-150),rot=.03*math.sin(t*40),sq=.06)
def fB(c,t): # comprar otro
    fondo(c,'tienda',4); tinte(c,'#8fe6da',.55); c.rectangle(-300,1130,1700,34); fs(c,'#9a5a2c',12)
    for i in range(3): toper_tia(c,200+i*340,1128,1.05)
    piso(c,540,1720,240); tamal(c,540,1720,h=450,w=340,eye='open',shades=True,mo='flat',hl=(-10,-60),hr=(90,-60),rot=.03*math.sin(t*4)); toper_tia(c,810,1490,.95,.06*math.sin(t*4)); caja(c,850,1262,130,62,12,'#ffe07a',9); text(c,'$39',915,1310,50,INK); line(c,[(860,1322),(846,1352)],6)
    for k,(x,y) in enumerate(((400,1240),(690,1250))): gota(c,x,y+((t*130+k*55)%110),1)
def k14(c,t,u,p): opcion(c,t,u,p,'A','CONFIESAS',fA)
def k15(c,t,u,p): opcion(c,t,u,p,'B','FINGES',fB)
def k16(c,t,u,p): # toc toc
    g=sum(math.exp(-(t-x)*13) for x in TOC if t>=x); m=habla(t,'v2'); cam(c,1.05+.12*ss(p),520,1080,0,tem(t,18*g)); fondo(c,'entrada',2); caja(c,205,265,670,1200,8,'#b5622c',15)
    for y,h in((330,360),(740,300),(1090,310)): caja(c,265,y,250,h,16,'#c97840',10); caja(c,565,y,250,h,16,'#c97840',10)
    el(c,800,1010,34,34); fs(c,'#ffc93c',10); c.rectangle(205,1440,670,30); c.set_source_rgba(1,.85,.4,.9); c.fill()
    for x in(430,650): c.rectangle(x-50,1440,100,30); fs(c,'#1a0b26',0)
    for k in range(3): 
        if g>.15: line(c,[(540+(k-1)*120,560-30*(k==1)),(540+(k-1)*170,470-50*(k==1))],16,'#ffffff')
    piso(c,270,1640,200); tamal(c,270,1640,h=430,w=335,eye='wide',ojos=1.25,look=(.7,-.6),mo='o' if m else 'dientes',cejas='pena',hl=(10,-150),hr=(-10,-150),rot=.02*tem(t,1)); vineta(c,'#0b0416',.55)
def k17(c,t,u,p): remate(c,t,u,fA,fB,'CONFIESAS','FINGES',560,560,.66)
TOC=[I['v2']-.42,I['v2']-.2]
PL=[(0,k1,''),(at('a1',.56),k2,''),(I['a2']-.06,k3,'w'),(I['a3']-.06,k4,'w'),(at('a3',.54),k5,''),(I['b1']-.12,k6,'w'),(I['b2']-.06,k7,''),(I['c1']-.14,k8,'w'),(I['c2']-.14,k9,''),(I['d1']-.18,k10,'w'),(at('d1',.62),k11,''),(I['v1']-.1,k12,'w'),(I['e1']-.12,k13,'w'),(I['f1']-.1,k14,'w'),(I['f2']-.1,k15,'w'),(TOC[0]-.05,k16,''),(I['g1']-.12,k17,'')]
CT,frame=montar(PL,FIN,SUB)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.1) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']
    m.golpe(0,1.1); m.metales(0,(50,53,56),.6,.06); m.e(CT[0]+.1,s.sl(900,300,.6),.08); m.cristal(CT[1],(72,76,79),.09); m.cristal(CT[2],(72,76,79,84,88),.11)
    for k in range(5): m.e(CT[3]+.1+k*.24,s.noise(.08,500,'low',35),.9)
    m.e(CT[4]+.2,s.sl(400,140,.5),.12); m.e(CT[4]+.3,s.noise(.5,[200,900],'band',5),.5); m.pizz(CT[5],CT[6],(60,64,67,64),.10,.2); m.cristal(CT[5],(79,84),.08)
    for k in range(5): m.e(CT[6]+.05+k*.17,s.noise(.1,2500,'high',25),.35)
    m.e(CT[7]+.2,s.noise(.25,[300,1200],'band',8),.5); m.golpe(CT[7]+.42,1.1)
    for x in TP: m.e(CT[7]+.42+x[4],s.mar(70+int(x[1]*20),.1),.09)
    m.risa(CT[8]+.55); m.e(CT[8]+.45,s.mar(72,.2),.3)
    x=CT[9]
    while x<CT[10]: 
        for j in range(8): m.e(x+j*.05,s.box((88,93)[j%2],.1),.09)
        x+=.6
    m.golpe(CT[10],1.4); m.metales(CT[10],(49,55,58),.5,.08); m.pizz(CT[11],CT[12],(57,60,64,60),.09,.166)
    x=CT[12]
    while x<CT[13]-.1: m.e(x,s.mar(96,.1),.14); m.e(x+.25,s.mar(91,.1),.11); x+=.5
    m.cristal(CT[13]+.05,(74,77,81),.10); m.pizz(CT[13]+.3,CT[14],(62,69,65,69),.08,.21); m.cristal(CT[14]+.05,(76,79,83),.10); m.pizz(CT[14]+.3,CT[15],(64,71,67,71),.08,.21)
    for x in TOC: m.e(x,s.noise(.13,350,'low',26),2.0); m.e(x,s.mar(40,.2),.4)
    m.metales(I['v2'],(50,56,59),.5,.06); m.golpe(CT[16],1.1); x=CT[16]; j=0
    while x<FIN-.35: m.m(x,s.mar((86,81)[j%2],.12),.14); x+=.2; j+=1
    m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/t.wav')
