"Dilema: el boton de Nochebuena"
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from cine import *
import sonido as s
from guion import G
V,I,F,FIN=guion_voz(G,'/tmp/voz_boton.pkl'); SUB=trozos_sub(G,I,F)
def at(i,f): return I[i]+(F[i]-I[i])*f
def motas(c,t,n=26,col='#fff2c0',a=.6):
    for k in range(n): x=(k*151+t*(12+k%5*6))%1240-80; y=1700-((k*223+t*(26+k%7*9))%1500); r=3+k%4*1.6; el(c,x,y,r,r); c.set_source_rgba(*rgb(col,a*(.4+.6*abs(math.sin(t*1.3+k))))); c.fill()
def corazon(c,x,y,k,col=ROJO):
    c.save(); c.translate(x,y); c.scale(k,k); c.move_to(0,40); c.curve_to(-95,-30,-40,-100,0,-46); c.curve_to(40,-100,95,-30,0,40); fs(c,col,14); c.restore()
def boton(c,x,y,k=1,ap=0,t=0,br=1):
    "boton rojo en su pedestal. y = base; ap 0..1 apretado"
    c.save(); c.translate(x,y); c.scale(k,k); caja(c,-150,-250,300,250,18,'#3b3f63',13); caja(c,-185,-300,370,66,24,'#ffc93c',13)
    for i in range(6): c.save(); c.rectangle(-172,-288,344,42); c.clip(); c.move_to(-190+i*68,-240); c.line_to(-160+i*68,-240); c.line_to(-126+i*68,-294); c.line_to(-156+i*68,-294); c.close_path(); fs(c,INK,0); c.restore()
    d=52*ap; luz(c,0,-360,330,'#ff3b4e',br*(.35+.15*math.sin(t*6)),'suma')
    p=lambda:(c.move_to(-128,-296),c.curve_to(-128,-430+d*1.6,128,-430+d*1.6,128,-296),c.close_path()); p(); fs(c,'#f0203c',0); vol(c,p,0,-345+d*.5,130,.55,.4,'#4a0010'); p(); fs(c,None,13)
    estrella(c,0,-160,.85,0,br=.3); c.restore()
def silla(c,x,y,k=1,col='#b5652f'):
    c.save(); c.translate(x,y); c.scale(k,k)
    for q in(-1,1): line(c,[(q*108,-250),(q*122,0)],34); line(c,[(q*108,-250),(q*122,0)],15,col)
    caja(c,-128,-660,256,410,30,col,13); 
    for q in(-1,0,1): caja(c,q*72-22,-600,44,280,18,'#7d3f1a',8)
    caja(c,-150,-280,300,58,20,'#ffb84a',13); c.restore()
def letrero(c,n,u):
    k=.9+.1*back(rg(u,0,.18)); c.save(); c.translate(540,390); c.scale(k,k); c.rotate(-.03); w=800+(len(n)-1)*62; k=min(1,980/w); c.scale(k,k); rr(c,-w/2,-76,w,152,34); fs(c,'#1f8f55',13); rr(c,-w/2+20,-58,w-40,116,24); c.set_line_width(6); c.set_source_rgba(1,1,1,.6); c.stroke(); text(c,'NOCHEBUENA Nº '+n,0,30,86,'#ffffff',INK,14); c.restore()
# --- escenas que se repiten igualitas
def familia(c,t,luces=1):
    fondo(c,'nochebuena',3); luz(c,540,1000,900,'#ffd27a',.28,'suma'); arbol(c,560,1560,1.0,t,luces,pisos=5); regalo(c,360,1590,130,100,'#2f5fb8','#ffffff'); regalo(c,765,1590,150,120,ROJO,'#ffd23c')
def cena(c,t,ja=0):
    fondo(c,'comedor',3); luz(c,540,1100,800,'#ffd08a',.25,'suma'); abuelo(c,830,1640,.95,look=(-.7,.1),ojo='happy',mo='smile'); abuela(c,230,1660,.95,look=(.7,.1),mo='smile',ojo='happy'); tamal(c,530,1660,h=440,w=330,legs=0,eye='happy',mo='open',mop=1,hl=(-30,-60),hr=(30,-60)); mesa(c,1530); romeritos(c,330,1545,2,.8,t); pot_=(740,1545); romeritos(c,*pot_,1,.8,t)
def chiste(c,t):
    fondo(c,'comedor',6); luz(c,540,1000,800,'#ffd08a',.3,'suma'); a=abs(math.sin(t*10))
    jarrito(c,360,1640,eye='open',look=(.7,0),mo='open',mop=.5+.7*a,hl=(-60,-110),hr=(70,-90-40*a),rot=.05*math.sin(t*5)); concha(c,800,1640-a*22,mo='open',mop=1.1,look=(-.7,0),hl=(-30,-110),hr=(30,-110),rot=.06*math.sin(t*10)); mesa(c,1600)
    for k,(x,y,z) in enumerate(((760,1090,112),(925,1180,84),(620,1190,78))): c.save(); c.translate(x,y+10*math.sin(t*9+k)); c.rotate((-.12,.14,-.2)[k]); text(c,'JA',0,0,z,'#ffd23c',INK,18); c.restore()
def abrazo(c,t,ye='happy',mo='smile',ce=None):
    fondo(c,'nochebuena',7); arbol(c,850,1640,1.1,t,1,pisos=5); luz(c,540,1100,700,'#ffc86b',.35,'suma'); piso(c,540,1700,330); abuela(c,665,1690,1.12,ojo='happy',mo='smile',look=(-.6,0),hl=(-120,20),hr=(-40,60),rot=-.06); tamal(c,385,1690,h=450,w=335,eye=ye,look=(0,.1),mo=mo,cejas=ce,hl=(-10,60),hr=(110,-20),rot=.07)
# --- planos
def k1(c,t,u,p): # el boton
    cam(c,1.12+.2*ss(p),540,1185,0,tem(t,4*math.exp(-u*7))); fondo(c,'sala',4); tinte(c,'#4c4a8c',.85); luz(c,540,1250,620,'#ff3b4e',.28,'suma'); piso(c,540,1700,300); tamal(c,540,1600,h=470,w=350,eye='wide',ojos=1.15,look=(0,.9),mo='o',mop=.8,cejas='alza',hl=(-60,30),hr=(60,30)); boton(c,540,1800,1.0,0,t); vineta(c,'#07051a',.72)
def k2(c,t,u,p): # vuelve la Nochebuena
    q=ss(rg(u,0,.35)); cam(c,1.0+.08*p,540,1160,0,tem(t,10*math.exp(-u*8))); familia(c,t,q); piso(c,250,1690,170); tamal(c,250,1690-abs(math.sin(t*8))*18,h=400,w=310,eye='brillo',ojos=1.15,look=(.6,-.6),mo='open',mop=1.1,cejas='alza',hl=(-30,-130),hr=(30,-130)); boton(c,860,1760,.72,1-ss(rg(u,.25,.6)),t,.6); motas(c,t,34)
    if u<.3: c.set_source_rgba(1,1,.9,1-u/.3); c.paint()
def k3(c,t,u,p): # todos juntos
    cam(c,1.0+.08*ss(p),540,1220); familia(c,t); 
    for x,r in((150,190),(935,190),(380,150),(560,170),(745,150)): piso(c,x,1700,r)
    abuela(c,165,1690,.92,ojo='happy',look=(.6,0),mo='smile',hl=(-20,-70),hr=(50,-30)); abuelo(c,925,1690,.95,ojo='happy',look=(-.6,0),mo='smile',hl=(-50,-30),hr=(20,-80)); j=abs(math.sin(t*8))*26
    conchita(c,730,1720-j,.72,mo='open',mop=1,hl=(-30,-110),hr=(30,-110)); tamal(c,460,1710,h=390,w=300,eye='happy',mo='open',mop=1,hl=(-30,-140),hr=(30,-140),rot=.05*math.sin(t*8)); motas(c,t,30)
def k4(c,t,u,p): # nadie envejece, nadie se va
    cam(c,1.4+.14*p,540,1290); fondo(c,'nochebuena',8); luz(c,540,1100,700,'#ffd27a',.35,'suma'); abuelo(c,820,1690,1.0,look=(-.5,0),ojo='happy',mo='smile',hl=(-90,-20)); abuela(c,265,1690,1.0,look=(.5,0),ojo='happy',mo='smile',hr=(90,-20)); tamal(c,540,1700,h=420,w=320,eye='brillo',ojos=1.1,look=(0,-.2),mo='smile',cejas='pena',hl=(-60,20),hr=(60,20)); motas(c,t,20); vineta(c,'#2a0c1a',.5)
    for k in range(3): q=(t*.55+k/3)%1; capa(c,math.sin(q*math.pi),lambda:corazon(c,380+k*160,1130-190*q,.36))
def k5(c,t,u,p): cam(c,1.05+.05*p,540,1190); cena(c,t); vineta(c,'#1b0410',.45); c.identity_matrix(); letrero(c,'2',u)
def k6(c,t,u,p): cam(c,1.05+.06*p,560,1240); chiste(c,t); vineta(c,'#1b0410',.45); c.identity_matrix(); letrero(c,'3',u)
def k7(c,t,u,p): cam(c,1.12+.06*p,530,1270); abrazo(c,t); corazon(c,560,1010+10*math.sin(t*5),.55+.05*math.sin(t*9)); c.identity_matrix(); letrero(c,'4',u)
def k8(c,t,u,p): # otra vez
    v=u%.5; m=int(u/.5)%2; cam(c,1.05+.05*v,560 if not m else 540,1240 if not m else 1190); (chiste if not m else cena)(c,t); vineta(c,'#1b0410',.5); c.identity_matrix(); letrero(c,('58','214')[min(1,int(u/.5))],v)
def k9(c,t,u,p): cam(c,1.12+.06*p,530,1270); abrazo(c,t,'open','flat'); corazon(c,560,1010+10*math.sin(t*5),.55); tinte(c,'#b9bfe0',.45); c.identity_matrix(); letrero(c,'1,806',u)
def k10(c,t,u,p): # nada nuevo
    cam(c,1.45+.3*ss(p),540,1290); 
    c.save(); fondo(c,'nochebuena',9); abuelo(c,900,1660,.9,ojo='happy',mo='smile'); abuela(c,180,1660,.9,ojo='happy',mo='smile'); tinte(c,'#6f74a8',.8); c.restore()
    e=u<.55; tamal(c,540,1700,h=460,w=345,eye='open' if not .95<u%1.9<1.08 else 'sleep',ojos=1.12,look=(0,0),mo='smile' if e else 'flat',cejas=None if e else 'pena',hl=(-20,70),hr=(20,70)); gorro(c,540,1700-60-452,.9); vineta(c,'#05020c',.8,540,1240,240,820)
    c.identity_matrix(); letrero(c,f'{36500+int(u*9):,}',1)
def gorro(c,x,y,k): c.save(); c.translate(x,y); c.scale(k,k); c.move_to(-58,0); c.line_to(0,-130); c.line_to(58,0); c.close_path(); fs(c,'#ff3d7f',11); el(c,0,-132,17,17); fs(c,'#ffffff',8); c.restore()
def k11(c,t,u,p): # la vida sigue: calendario
    cam(c,1.04+.08*p,540,1130); fondo(c,'sala',5); luz(c,250,600,900,'#fff0b8',.45,'suma'); piso(c,300,1700,200); tamal(c,300,1690,h=440,w=330,eye='open',ojos=1.1,look=(.8,-.6),mo='smile',cejas='alza',hl=(-20,60),hr=(50,-90)); 
    c.save(); c.translate(745,880); caja(c,-210,-230,420,470,20,'#fffaf0',14); caja(c,-210,-230,420,110,20,ROJO,12); n=min(4,int(u/.32)); text(c,'NAVIDAD',0,-150,72,'#ffffff'); text(c,str(2027+n),0,110,150,INK)
    v=(u-.32*n)/.32
    if n<4 and v<1: c.save(); c.translate(260*v,-120-200*v*(1-v)+520*v*v); c.rotate(1.3*v); capa(c,1-v*.7,lambda:(caja(c,-190,0,380,330,10,'#fffaf0',11),text(c,str(2026+n),0,220,140,INK))); c.restore()
    for q in(-110,110): line(c,[(q,-262),(q,-200)],20,'#6d7a86')
    c.restore()
def mesa_vacia(c,t,u):
    fondo(c,'comedor',4); tinte(c,'#7478b8',.7); luz(c,540,1150,560,'#ffd08a',.42,'suma'); silla(c,540,1740,1.06); abuela(c,185,1660,.86,look=(.9,.1),mo='flat',cejas='pena'); tamal(c,915,1660,h=400,w=300,legs=0,eye='brillo',look=(-.8,.1),mo='sad',cejas='pena'); mesa(c,1530); el(c,540,1560,120,28); fs(c,'#ffffff',11); el(c,540,1556,80,16); fs(c,'#dfe6f2',0)
def k12(c,t,u,p): # la silla vacia
    cam(c,1.0+.12*ss(p),540,mix(1190,1205,p)); mesa_vacia(c,t,u); motas(c,t,14); vineta(c,'#05020c',.75,540,1080,330,1000)
def fA(c,t): # lo aprietas
    cena(c,t); tinte(c,'#ffb27a',.4); boton(c,540,1890,.8,.5+.5*math.sin(t*5),t,.5)
def fB(c,t): # lo dejas pasar
    fondo(c,'cielo'); tinte(c,'#9df0e4',.3); piso(c,400,1690,200); piso(c,690,1690,200); st=math.sin(t*6); tamal(c,370,1690,h=430,w=325,eye='happy',mo='smile',step=st,hl=(-30,40),hr=(70,-10)); abuela(c,715,1690,.98,ojo='happy',mo='smile',look=(-.5,0),hl=(-80,-10),hr=(30,50),rot=.02*st); motas(c,t,24,'#fff2a0',.9)
def k13(c,t,u,p): opcion(c,t,u,p,'A','LO APRIETAS',fA)
def k14(c,t,u,p): opcion(c,t,u,p,'B','LO DEJAS IR',fB)
def k15(c,t,u,p): remate(c,t,u,fA,fB,'LO APRIETAS','LO DEJAS IR',540,540,.66)
PL=[(0,k1,''),(at('a1',.42),k2,''),(I['a2']-.1,k3,'w'),(at('a2',.36),k4,''),(I['b1']-.1,k5,'w'),(at('b1',.42),k6,'w'),(I['b2']-.1,k7,'w'),(at('b2',.44),k8,'w'),(at('b2',.44)+1.0,k9,'w'),(I['b3']-.12,k10,''),(I['c1']-.12,k11,'w'),(I['c2']-.15,k12,''),(I['e1']-.1,duda,'w'),(I['f1']-.1,k13,'w'),(I['f2']-.1,k14,'w'),(I['g1']-.1,k15,'')]
CT,frame=montar(PL,FIN,SUB)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.1) for i in I]; [m.woosh(CT[k],.14) for k,x in enumerate(PL) if x[2]=='w']
    m.latido(0,CT[1]); m.e(CT[1]-.06,s.noise(.12,1800,'low',30),.7); m.golpe(CT[1],1.1); m.cristal(CT[1]+.08,(72,76,79,84,88,91),.11)
    pr=[(48,60,64,67),(45,57,60,64),(53,57,60,65),(55,59,62,67)]; x=CT[1]; k=0   # musica original, cajita
    while x<CT[9]-.2:
        ch=pr[k%4]
        for n in ch: m.m(x,s.colchon(n,2.5),.030)
        for j,q in enumerate((1,3,2,3)):
            if x+j*.5<CT[9]: m.m(x+j*.5,s.box(ch[q]+12+(12 if j==2 else 0),1.4),.065)
        x+=2; k+=1
    for q in(CT[4],CT[5],CT[6],CT[7],CT[7]+.5,CT[8]): m.e(q,s.box(91,.8),.10)      # campanita de repeticion
    m.e(CT[9],s.sl(520,130,.9),.10); m.golpe(CT[9],.8); x=CT[9]+.6
    while x<CT[10]-.1: m.e(x,s.mar(96 if int(x*2)%2 else 91,.08),.10); x+=.4
    x=CT[10]; k=0
    while x<CT[12]-.3:
        ch=[(45,57,60,64),(53,57,60,65)][k%2]
        for n in ch: m.m(x,s.colchon(n,3.2),.036)
        for j,q in enumerate((1,2,3,2)): m.m(x+j*.62,s.box(ch[q]+12,1.8),.055)
        x+=2.6; k+=1
    for j in range(4): m.e(CT[10]+.1+j*.32,s.noise(.12,3000,'high',24),.22)
    m.latido(CT[12],CT[13]); m.cristal(CT[13]+.05,(74,77,81),.10); m.pizz(CT[13]+.3,CT[14],(60,64,67,64),.08,.21); m.cristal(CT[14]+.05,(76,79,83),.10); m.pizz(CT[14]+.3,CT[15],(64,67,72,67),.08,.21)
    m.golpe(CT[15],1.1); x=CT[15]; j=0
    while x<FIN-.35: m.m(x,s.mar((86,81)[j%2],.12),.14); x+=.25; j+=1
    m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/boton.wav')
