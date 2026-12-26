"El recalentado, final: gano la A. El primo era el unico que queria los romeritos."
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from finales import *
import sonido as s
from guion import G
V,I,F,FIN=guion_voz(G,'/tmp/voz_recf.pkl'); SUB=trozos_sub(G,I,F)
def at(i,f): return I[i]+(F[i]-I[i])*f
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
def haz(c,x,y,t,a=.2):
    c.save(); c.translate(x,y); c.rotate(t*.2)
    for i in range(12): c.rotate(math.pi/6); c.move_to(0,0); c.line_to(-170,1900); c.line_to(170,1900); c.close_path(); c.set_source_rgba(1,1,.8,a); c.fill()
    c.restore()
def primo(c,x,y,k=1,cobija=False,h=390,**a):
    "el primo del refri: bufanda azul y escarcha"
    c.save(); c.translate(x,y); c.scale(k,k); tamal(c,0,0,**{**dict(h=h,legs=0,eye='open',look=(0,0),mo='flat'),**a}); q=0 if a.get('legs',0)==0 else -a['legs']
    c.translate(0,q); c.rectangle(-150,-120,300,44); fs(c,'#3cc8ff',10); rr(c,40,-110,52,110,10); fs(c,'#3cc8ff',10); line(c,[(50,-20),(82,-20)],8,'#ffffff')
    for j in range(4): el(c,-110+j*70,-330+(j*37)%50,11,11); fs(c,'#ffffff',5,'#a8d8f0')
    if cobija:
        p=lambda:(c.move_to(-215,-88),c.curve_to(-100,-125,100,-125,215,-88),c.line_to(240,26),c.line_to(-240,26),c.close_path()); p(); fs(c,'#e0486f',0); c.save(); p(); c.clip()
        for j in range(-3,4): c.rectangle(j*74-14,-140,28,190); fs(c,'#ffd23c' if j%2 else '#ffffff',0)
        c.restore(); vol(c,p,0,-20,240,.15,.35); p(); fs(c,None,12)
    c.restore()
def lamparita(c,x,y,k=1,on=1):
    c.save(); c.translate(x,y); c.scale(k,k); luz(c,0,-120,260,'#ffd27a',.6*on,'suma'); line(c,[(0,0),(0,-80)],24); line(c,[(0,0),(0,-80)],10,'#c98a3a'); el(c,0,0,50,14); fs(c,'#c98a3a',9); c.move_to(-34,-165); c.line_to(-72,-78); c.line_to(72,-78); c.line_to(34,-165); c.close_path(); fs(c,'#ffb84d' if on else '#8a7a9a',11); c.restore()
def casita(c,t,on=1,**a):
    "el refri por dentro, convertido en cuarto del primo"
    fondo(c,'refri_in')
    for y,sem in((330,31),(1700,33)): c.rectangle(-300,y,1700,30); fs(c,'#cfe6f2',12); topers_fila(c,-60,1200,y,sem,1.5)
    c.rectangle(-300,1330,1700,34); fs(c,'#cfe6f2',12); toper(c,150,1330,230,150,PT[0]); toper(c,935,1330,230,130,PT[4]); lamparita(c,935,1190,1.15,on)
    caja(c,60,760,190,220,10,'#c98a3a',12); caja(c,82,782,146,176,4,'#bfe8ff',7); c.save(); c.translate(155,955); c.scale(.42,.42); concha(c,0,0,mo='smile',look=(0,0)); c.restore()
    primo(c,540,1330,1.18,True,**a)
def z1(c,t,u,p): # abre el refri y vive ahi
    o=min(1,back(rg(u,-.05,.3))); cam(c,1.02+.14*ss(p),590,1100,0,tem(t,4*(1-p))); fondo(c,'cocina'); tinte(c,'#8f9ad8',.6); haz(c,730,1050,t,.13*o); 
    refri(c,730,1590,o,1,lambda c,x,y:primo(c,x,y,.55,True,eye='happy',mo='smile'),t); luz(c,640,1100,800,'#fff0b8',.26*o,'suma'); piso(c,250,1600,190); tamal(c,250,1600,h=430,eye='wide',ojos=1.2,look=(.9,-.35),mo='o',mop=1.1,cejas='alza',hl=(-30,-90),hr=(60,-120)); vineta(c,'#060a24',.45)
def z2(c,t,u,p): # sale con todo y cobija
    st=math.sin(t*12); cam(c,1.05+.1*p,540,1110); fondo(c,'cocina',4); luz(c,760,1000,700,'#fff0b8',.35,'suma'); refri(c,850,1590,1,.95,None,t); piso(c,560,1590,230); piso(c,200,1590,180); x=mix(640,540,ss(rg(u,0,.9))); primo(c,x,1590-8*abs(st),1.12,legs=46,step=st,rot=.05*st,eye='happy',mo='smile',look=(-.7,0),hl=(-90,-50),hr=(-30,30))
    c.save(); c.translate(x,1590-60); c.scale(1.12,1.12); k=lambda:(c.move_to(-165,-215),c.curve_to(-60,-150,60,-150,165,-215),c.line_to(215,-10),c.curve_to(320,20,430,30,520,46),c.line_to(-190,46),c.close_path()); k(); fs(c,'#e0486f',0); c.save(); k(); c.clip(); [ (c.rectangle(j*82-250,-260,30,360),fs(c,'#ffd23c' if j%2 else '#ffffff',0)) for j in range(10)]; c.restore(); vol(c,k,40,-60,330,.15,.35); k(); fs(c,None,12); c.restore()
    tamal(c,205,1590-8*abs(math.cos(t*12)),h=410,w=315,eye='open',look=(.8,-.1),mo='smile',cejas='alza',hl=(-30,50),hr=(95,-40),step=-st); vineta(c,'#0b0416',.35)
def bunuelo(c,x,y,r=130,a0=0,a1=2*math.pi):
    c.save(); c.translate(x,y); p=lambda:(c.move_to(0,0),c.arc(0,0,r,a0,a1),c.close_path()); p(); fs(c,'#e0a04a',0); vol(c,p,0,0,r,.4,.35); p(); fs(c,None,11)
    for i in range(12): b=a0+(a1-a0)*((i*.37)%1); d=r*(.3+.6*((i*.61)%1)); el(c,d*math.cos(b),d*math.sin(b),6,6); fs(c,'#fff6e0',0)
    c.restore()
def z3(c,t,u,p): # la mitad del bunuelo: se come las dos
    cam(c,1.02+.1*p,540,1100); fondo(c,'comedor',4); tinte(c,'#ffb070',.5); h=at('b1',.52)-CT[2]; ch=abs(math.sin(t*17)); com=u>h; q=rg(u,h,h+.75)
    tamal(c,285,1560,legs=0,h=440,w=335,eye='brillo' if not com else 'wide',look=(.8,.2),mo='smile' if not com else 'o',mop=.6,cejas=None if not com else 'pena',hl=(-30,60),hr=(110,-20) if not com else (30,60)); primo(c,780,1560,1.02,w=300+80*q,eye='happy',mo='open',mop=(.2+.9*ch) if com else .5,hl=(-90,-30),hr=(30,-20)); mesa(c,1540)
    if not com:
        for k in(-1,1): c.save(); c.translate(540+k*(20+26*ss(rg(u,.05,.3))),1370); bunuelo(c,0,0,118,(math.pi/2 if k<0 else -math.pi/2),(math.pi*1.5 if k<0 else math.pi/2)); c.restore()
    else:
        r=118*(1-q)
        if r>4: bunuelo(c,600+90*q,1360+30*q,r)
        for k in range(12): a=t*3+k; el(c,650+110*math.cos(a*1.7+k),1390+((t*330+k*47)%150),8,7); fs(c,'#e0a04a',4)
    vineta(c,'#1b0a10',.4)
def z5(c,t,u,p): # oye, la luz: lo deslumbras con la linterna
    m=habla(t,'v1'); cam(c,1.45+.12*back(rg(u,0,.2)),540,1130,0,tem(t,4*(m>0))); fondo(c,'cocina',9); tinte(c,'#4a58a8',.85); luz(c,540,1130,430,'#fffbe0',.95,'suma'); primo(c,540,1590,1.2,eye='apretados',mo='open' if m else 'dientes',mop=1.1*m+.1,cejas='enojo',hl=(20,-190),hr=(60,-60)); cuchara(c,800,1190,.3,1.05); luz(c,540,1150,330,'#fffbe0',.35,'suma'); vineta(c,'#02040c',.85,540,1130,300,820); c.identity_matrix(); letrero(c,'¡LA LUZ!',540,520,190,u,-.05,'#ffd23c',.12)
def z6(c,t,u,p): # cazuela vacia
    cam(c,1.0+.14*p,540,1090); fondo(c,'refri_in'); 
    for y,sem in((560,51),): c.rectangle(-300,y,1700,30); fs(c,'#cfe6f2',12); topers_fila(c,-60,1200,y,sem,1.4)
    c.rectangle(-300,1300,1700,34); fs(c,'#cfe6f2',12); haz(c,540,1100,t,.12); cazuela(c,540,1300,1.35); 
    c.set_dash([30,24],t*60); c.new_sub_path(); c.arc(540,1095,250,math.pi,2*math.pi); c.set_line_width(15); c.set_source_rgba(1,1,1,.95); c.stroke(); c.set_dash([]); text(c,'?',540,1050,170,'#ffffff',INK,20)
    vineta(c,'#0a2a44',.55)
def z7(c,t,u,p): # tres kilos
    cam(c,1.6+.3*back(rg(u,0,.2)),540,1190); fondo(c,'cocina',9); tamal(c,540,1600,h=480,w=350,legs=0,eye='wide',ojos=1.35,look=(0,.2),mo='o',mop=1.4,cejas='alza',hl=(10,-120),hr=(-10,-120)); vineta(c,'#0b0416',.7,540,1190,260,780); c.identity_matrix(); letrero(c,'¡3 KILOS!',540,480,180,u,-.05,'#8be86a',.05)
def z8(c,t,u,p): # escondido con chancla
    cam(c,1.08+.12*p,540,1130); fondo(c,'cocina',3); tinte(c,'#3a4a9a',.9); refri(c,880,1590,0,.92); tinte(c,'#2a3a86',.7); y=1560+20*math.sin(t*3); tamal(c,360,y,legs=0,h=440,w=335,eye='open',ojos=1.1,look=(.5+.5*math.sin(t*4),-.1),mo='flat',cejas='enojo',hl=(-10,60),hr=(40,-190)); chancla(c,395+175,y-330,.3+.12*math.sin(t*6),.95)
    caja(c,40,1470,660,420,20,'#4a2a6b',14); [c.new_path() for _ in()]; 
    for k in range(4): line(c,[(90+k*150,1500),(90+k*150,1860)],8,'#36204f')
    luz(c,220,760,520,'#9fb8ff',.22,'suma'); vineta(c,'#02041a',.8)
def z9(c,t,u,p): # 3 am
    cam(c,1.1+.15*p,540,960,.02*math.sin(t*2)); fondo(c,'cocina',8); tinte(c,'#2c3a86',.92); luz(c,540,900,620,'#9fb8ff',.4,'suma'); pared_reloj(c,540,900,330,3,0,math.floor(t*2)*math.pi/15+1); vineta(c,'#02041a',.8); 
def z10(c,t,u,p): # se abre desde adentro
    o=.02+.42*ss(rg(u,.25,1.4)); cam(c,1.05+.3*ss(p),600,1080,0,tem(t,2)); fondo(c,'cocina',2); tinte(c,'#2c3a86',.92); refri(c,640,1590,o)
    x=640+235-470*(1-2*o)-6; c.move_to(x,590); c.line_to(x,1560); c.line_to(x-500,1900); c.line_to(x-420,420); c.close_path(); lin(c,x,0,x-460,0,((0,'#fff2b0',.75),(1,'#fff2b0',0))); c.fill(); luz(c,x,1080,420,'#fff2b0',.6,'suma')
    if u>.7:
        a=ss(rg(u,.7,1.0)); 
        for k in range(4): el(c,x-6-20*a,1010+k*32,22*a+1,15); fs(c,'#f2dca0',8)
    vineta(c,'#02041a',.75,600,1080,300,950)
def z11(c,t,u,p): # es tu primo con cuchara
    k=back(rg(u,0,.18)); cam(c,1.05+.12*k,540,1120,0,tem(t,8*(1-min(1,u*3)))); fondo(c,'cocina',4); tinte(c,'#6a78c8',.75); luz(c,540,1000,760,'#fff2b0',.45,'suma'); refri(c,860,1560,1,.95); piso(c,480,1570,220)
    primo(c,480,1570,1.22,legs=50,eye='wide',ojos=1.2,look=(-.3,0),mo='dientes',cejas='alza',hl=(-30,-20),hr=(70,-90)); cuchara(c,775,1120,.25,1.15); cazuela(c,250,1590,.72,False); vineta(c,'#060a24',.5)
def z12(c,t,u,p): # a mi si me gustan
    m=habla(t,'v2'); cam(c,1.7+.2*p,540,1200); fondo(c,'cocina',10); tinte(c,'#8a93d0',.6); luz(c,540,1100,520,'#ffe9a8',.3,'suma'); primo(c,540,1600,1.2,eye='brillo',ojos=1.15,look=(.5*math.sin(t*2),.5),mo='open' if m else 'onda',mop=.7*m,cejas='pena',hl=(60,-10),hr=(-60,-10)); vineta(c,'#060a24',.7,540,1200,260,780)
def z13(c,t,u,p): # anos sirviendo
    cam(c,1.02+.08*p,540,1100); fondo(c,'comedor',3); n=int(u*4.2); an=2019+min(7,n); no=math.sin(t*13)
    abuela(c,190,1540,.95,look=(-.7,0),mo='flat',hl=(-10,60),hr=(40,-60+14*no)); tamal(c,545,1500,legs=0,h=400,w=310,eye='open',look=(.4*no,-.5),mo='flat',hl=(-60,-50),hr=(60,-50)); conchita(c,890,1560,1.12,mo='flat',look=(.6,-.3),hl=(-60,-60),hr=(20,40)); mesa(c,1540); romeritos(c,540,1590,5,1.15,t); q=(u*4.2)%1; k=1+.25*max(0,1-q*5); c.save(); c.translate(540,560); c.scale(k,k); text(c,str(an),0,60,220,'#ffd23c',INK,34); c.restore(); vineta(c,'#120616',.45)
def z14(c,t,u,p): # le daba pena
    cam(c,1.25+.2*p,600,1140); fondo(c,'comedor',7); tinte(c,'#5a62a8',.85); luz(c,300,1250,460,'#ffd27a',.5,'suma'); romeritos(c,215,1500,4,.95,t); primo(c,760,1560,.92,eye='brillo',ojos=1.15,look=(-.9,.1),mo='flat',cejas='pena',hl=(60,20),hr=(-60,20)); mesa(c,1500,'#6a2540','#c9a0b0'); vineta(c,'#0b0820',.7,600,1160,330,900)
def z15(c,t,u,p): # la tia llora de gusto
    m=habla(t,'v3'); cam(c,1.05+.14*p,540,1140,0,tem(t,3*(m>0))); rafaga(c,540,1100,'#e0488f','#f06aa8',t,16,.5); c.save(); c.translate(540,1600); c.scale(2.0,2.0); concha(c,0,0,mo='open' if m else 'smile',mop=1.2*m,look=(0,.2),cejas='pena',hl=(10,-60),hr=(-10,60)); c.restore()
    for q in(-1,1):
        for j in range(2): g=(t*1.1+j*.5+.2*(q>0))%1; gota(c,540+q*(215+70*g),1240-90*math.sin(g*3)+190*g*g,1.1*(1-g*.4))
    romeritos(c,540,1650,3,1.15,t)
def z16(c,t,u,p): # se acabo
    b=abs(math.sin(t*9)); cam(c,1.0+.1*p,540,1090); fondo(c,'comedor',3); luz(c,540,900,900,'#ffd27a',.3,'suma'); halo=t*.4; haz(c,540,820,t*2,.16)
    abuela(c,170,1540-20*b,.9,ojo='happy',mo='open',hl=(-10,-130),hr=(10,-130)); conchita(c,925,1580-26*(1-b),1.1,mo='open',mop=1,hl=(-20,-130),hr=(20,-130)); primo(c,545,1560-14*b,1.12,w=350,eye='happy',mo='open',mop=1,hl=(-45,-240),hr=(45,-240)); cazuela(c,545,915-14*b,.92); mesa(c,1560); confeti(c,t); c.identity_matrix(); letrero(c,'¡SE ACABÓ!',540,470,180,u,-.05,'#ffd23c',.05)
def z17(c,t,u,p): # bote de helado
    cam(c,1.08+.12*p,540,1130); rafaga(c,540,1130,'#ff6fae','#ff86bd',t,14,.5); tamal(c,350,1560,h=490,w=360,legs=0,eye='brillo',ojos=1.2,look=(.8,.2),mo='open',mop=1.1,cejas='alza',hl=(-50,-90),hr=(90,-60),sq=.05*math.sin(t*17)); bote(c,770,1540,1.0,0,'helado')
    for k in range(6): a=k*1.05+t; x=770+260*math.cos(a); y=1310+240*math.sin(a); line(c,[(x-16,y),(x+16,y)],8,'#ffffff'); line(c,[(x,y-16),(x,y+16)],8,'#ffffff')
def z18(c,t,u,p): # son frijoles
    o=back(rg(u,0,.22)); e=ss(rg(u,1.05,1.3)); cam(c,1.25+.12*rg(u,0,1)-.12*e,mix(560,590,e),1190,-.02); fondo(c,'cocina',7); tinte(c,'#8a93b8',.7)
    if e>0: primo(c,mix(1330,955,e),1560,1.0,eye='happy',mo='open',mop=.4+.6*abs(math.sin(t*15)),look=(-.8,.2),hl=(-60,-60),hr=(20,40)); cuchara(c,mix(1150,770,e),1150+18*math.sin(t*15),.15,1.0)
    tamal(c,330,1570,h=490,w=360,legs=0,eye='tired',ojos=1.2,look=(.7,.7) if not e else (.8,0),mo='flat',hl=(-30,60),hr=(30,60)); bote(c,710,1570,1.1,o,'helado'); vineta(c,'#0b0416',.55)
PL=[(0,z1,''),(at('a1',.62),z2,'w'),(I['b1']-.12,z3,'w'),(I['c1']-.15,z6,'w'),(at('c1',.70),z7,''),(I['c2']-.12,z8,'w'),(I['c3']-.15,z9,'w'),(at('c3',.40),z10,''),(I['d1']-.12,z11,''),(I['v1']-.12,z5,''),(I['v2']-.18,z12,''),(I['d2']-.14,z13,'w'),(at('d2',.80),z14,''),(I['v3']-.12,z15,'w'),(I['e1']-.12,z16,'w'),(I['f1']-.14,z17,'w'),(I['f2']-.14,z18,'')]
CT,frame0=montar(PL,FIN,SUB)
def frame(c,t): frame0(c,t); rotulo(c,t,'EL RECALENTADO: FINAL',y=-110); u=t; k=back(rg(u,.05,.3))*(1-ss(rg(u,2.0,2.2))); (insignia(c,280,480,'A',NA,1.0*k,'GANÓ LA A') if k>.01 else None)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.1) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']
    m.e(.02,s.noise(.12,1800,'low',30),.7); m.cristal(.08,(60,64,67,72,76),.10); m.golpe(.1,.8); m.pizz(CT[1],CT[2],(60,64,67,64),.09,.22)
    m.pizz(CT[2],CT[3],(62,65,69,65),.08,.2); x=at('b1',.52); m.e(CT[2]+.2,s.noise(.08,[900,3200],'band',30),.6)
    while x<CT[3]-.1: m.e(x,s.noise(.05,[900,3200],'band',40),.4); x+=.17
    m.golpe(CT[9],1.0); m.metales(CT[9],(58,59,64),.35,.05)
    m.golpe(CT[3],.9); m.metales(CT[3],(45,48,51),.7,.06); m.golpe(CT[4],1.3); m.metales(CT[4],(57,60,64),.4,.07)
    x=CT[5]; j=0
    while x<CT[6]-.1: m.m(x,s.mar((45,48,51,48)[j%4],.25),.16); x+=.24; j+=1
    x=CT[6]
    while x<CT[7]+1.3: m.e(x,s.noise(.03,4200,'high',150),.3); x+=.5
    m.e(CT[6]+.1,s.box(57,1.8),.12); m.e(CT[6]+.5,s.box(56,1.8),.12); m.m(CT[7],s.colchon(45,1.9),.10); m.m(CT[7],s.colchon(51,1.9),.08); m.e(CT[7]+.25,s.sl(120,330,1.1,'saw')*(1+.7*np.sign(np.sin(2*np.pi*17*s.T(1.1)))),.045)
    m.golpe(CT[8],1.5); m.metales(CT[8],(60,63,66,69),.5,.07); m.risa(CT[8]+.55)
    a,b=CT[10],CT[13]
    for n in(57,60,64): m.m(a,s.colchon(n,b-a+.4),.06)
    for j,n in enumerate((76,72,69,71,72,76,74,72,71,69,72,76)):
        if a+j*.5<b-.2: m.m(a+.1+j*.5,s.box(n,1.5),.09)
    x=CT[11]
    while x<CT[12]-.1: m.e(x,s.mar(84,.12),.14); x+=1/4.2
    m.cristal(CT[13],(72,76,79,84),.10); m.golpe(CT[14],1.0); q=.21
    m.melodia(CT[14],q,[(72,1),(72,1),(76,1),(79,1),(84,2),(79,1),(84,3),(83,1),(84,1),(86,1),(84,1),(79,1),(76,1),(72,2)][:99],lambda n,d:s.brass(n-12,d),.06); x=CT[14]; j=0
    while x<CT[15]-.1: m.m(x,s.tuba((48,55)[j%2],.25),.16); m.e(x+.21,s.snare(),.10); x+=.42; j+=1
    m.cristal(CT[15]+.05,(79,83,86,91),.10); m.golpe(CT[16],.9); m.e(CT[16]+.12,s.sl(420,150,.5),.12); m.risa(CT[16]+.35); m.e(CT[16]+1.08,s.mar(84,.2),.25); m.e(CT[16]+1.2,s.mar(88,.2),.25)
    m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/rf.wav')
