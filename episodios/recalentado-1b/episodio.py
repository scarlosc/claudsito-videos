"El recalentado, dia 1 (estetica dilema)"
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from cine import *
import sonido as s
from guion import G
V,I,F,FIN=guion_voz(G,'/tmp/voz_rec1c.pkl'); SUB=trozos_sub(G,I,F)
def at(i,f): return I[i]+(F[i]-I[i])*f
def haz(c,x,y,t,a=.2):
    c.save(); c.translate(x,y); c.rotate(t*.2)
    for i in range(12): c.rotate(math.pi/6); c.move_to(0,0); c.line_to(-170,1900); c.line_to(170,1900); c.close_path(); c.set_source_rgba(1,1,.8,a); c.fill()
    c.restore()
def primo_(t,eye='sleep',k=.52,mo='onda'):
    def f(c,x,y):
        c.save(); c.translate(x+tem(t,3),y); c.scale(k,k); tamal(c,0,0,h=390,legs=0,eye=eye,look=(-.7,-.1),mo=mo,mop=.3+.6*abs(math.sin(t*14)),cejas='pena',hl=(30,20),hr=(-30,20))
        c.rectangle(-150,-120,300,44); fs(c,'#3cc8ff',10); rr(c,40,-110,52,120,10); fs(c,'#3cc8ff',10); line(c,[(50,-20),(82,-20)],8,'#ffffff'); 
        for q in range(5): el(c,-110+q*55,-330+(q*37)%60,12,12); fs(c,'#ffffff',5,'#a8d8f0')
        c.restore()
    return f
def r1(c,t,u,p): # llega de puntitas
    cam(c,1.05+.05*p,540,1130); fondo(c,'cocina'); refri(c,730,1640,0); x=mix(60,300,ss(p)); st=math.sin(t*13); piso(c,x,1690,190)
    tinte(c,'#6f86d8',.75); tamal(c,x,1690-abs(st)*10,h=430,step=st,rot=.05*st,eye='open',look=(.95,-.2),mo='smile',cejas='alza',hat=True,hl=(-10,-70),hr=(40,-80)); vineta(c,'#060a24',.7)
def r2(c,t,u,p): # abre
    o=min(1,back(rg(u,0,.4))); cam(c,1.02+.12*ss(p),560,1130,0,tem(t,4*(1-p))); fondo(c,'cocina'); tinte(c,'#6f86d8',.7); haz(c,730,1130,t,.13*o); refri(c,730,1640,o,1,None,t); luz(c,640,1150,800,'#fff0b8',.26*o,'suma'); piso(c,270,1690,190)
    tamal(c,270,1690,h=430,eye='wide',ojos=1.2,look=(.9,-.3),mo='open',mop=1.1,cejas='alza',hat=True,hl=(-40,-130),hr=(20,-140)); vineta(c,'#060a24',.45)
def r3(c,t,u,p): # desde adentro del refri
    cam(c,1.0+.10*p,540,1000); fondo(c,'refri_in'); haz(c,540,1000,t,.25); tamal(c,540,1560,h=620,w=470,legs=0,eye='brillo',ojos=1.35,look=(.3*math.sin(t*5),-.2),mo='open',mop=1.2,cejas='alza',hl=(-60,-170),hr=(60,-170))
    for y,sem in((330,31),(1700,33)): c.rectangle(-300,y,1700,30); fs(c,'#cfe6f2',12); topers_fila(c,-60,1200,y,sem,1.5)
    for k in(-1,1):
        for j in range(4): toper(c,540+k*470,700+j*230,230,120,PT[(j*2+k)%6])
    vineta(c,'#0a2a44',.55)
def gancho(c,t,u,p,tipo): # emocion
    cam(c,1.08+.12*p,540,1160); rafaga(c,540,1150,*(('#ff6fae','#ff86bd') if tipo=='helado' else ('#2c66d8','#3f7cf0')),t,14,.5)
    tamal(c,360,1580,h=500,w=370,legs=0,eye='brillo',ojos=1.2,look=(.8,.2),mo='open',mop=1.1,cejas='alza',hl=(-50,-90),hr=(90,-60),sq=.05*math.sin(t*17),hat=True); bote(c,770,1560,1.0,0,tipo)
    for k in range(6): a=k*1.05+t; x=770+260*math.cos(a); y=1330+240*math.sin(a); line(c,[(x-16,y),(x+16,y)],8,'#ffffff'); line(c,[(x,y-16),(x,y+16)],8,'#ffffff')
def sorpresa(c,t,u,p,tipo): # decepcion
    o=back(rg(u,0,.22)); cam(c,1.25+.18*p,560,1230,-.02); fondo(c,'cocina',7); tinte(c,'#8a93b8',.8)
    tamal(c,330,1640,h=500,w=370,legs=0,eye='tired',ojos=1.2,look=(.7,.7),mo='flat',hl=(-30,60),hr=(30,60),hat=True); bote(c,740,1640,1.12,o,tipo); vineta(c,'#0b0416',.6)
def r4(c,t,u,p): gancho(c,t,u,p,'helado')
def r5(c,t,u,p): sorpresa(c,t,u,p,'helado')
def r6(c,t,u,p): gancho(c,t,u,p,'galletas')
def r7(c,t,u,p): sorpresa(c,t,u,p,'galletas')
def comida(c,t,u,p,k):
    cam(c,1.05+.08*p,540,1080); fondo(c,'comedor',2); tinte(c,('#ffe29a','#ffffff','#5566c8')[k],.8); ch=abs(math.sin(t*15))
    tamal(c,540,1640,legs=0,h=540,w=370+k*75,eye=('happy','open','tired')[k],ojos=1.2,look=(0,.8),mo=('open','open','onda')[k],mop=.3+.7*ch,cejas=(None,None,'pena')[k],hl=(-60,40),hr=(70,-20-50*ch),fork=True,hat=k==0); mesa(c); romeritos(c,540,1610,1,1.1,t)
    kk=max(.01,back(rg(u,0,.18))); c.save(); c.translate(540,640); c.scale(kk,kk); c.rotate(-.03); text(c,('8 AM','3 PM','9 PM')[k],0,60,190,'#ffd23c',INK,30); c.restore(); vineta(c,'#120616',.5)
def r8(c,t,u,p): comida(c,t,u,p,0)
def r9(c,t,u,p): comida(c,t,u,p,1)
def r10(c,t,u,p): comida(c,t,u,p,2)
def r11(c,t,u,p): # ya no puedes mas
    cam(c,1.75+.15*p,540,1200,.02*math.sin(t*5)); fondo(c,'comedor',9); tamal(c,540,1640,legs=0,h=500,w=460,eye='apretados',mo='onda',ojos=1.15,sq=.03*math.sin(t*8)); tinte(c,'#c9f0a8',.5)
    for k,(x,y) in enumerate(((370,1080),(710,1060),(350,1200))): gota(c,x,y+((t*130+k*50)%110),1)
    vineta(c,'#0b1405',.8,540,1200,240,760)
def r12(c,t,u,p): # tia con plato
    cam(c,1.1+.12*p,540,1130); fondo(c,'comedor',5); luz(c,540,1100,700,'#ff9d4a',.35,'suma');     c.save(); c.translate(540,1510); c.scale(1.85,1.85); concha(c,0,0,mo='smile',hl=(10,60),hr=(-10,60),look=(0,.1)); c.restore(); romeritos(c,540,1560,min(5,1+int(u*8)),1.2,t); vineta(c,'#1c0410',.6)
def r13(c,t,u,p): # andale
    cam(c,1.0+.1*back(rg(u,0,.2)),585,1130,0,tem(t,7)); rafaga(c,540,1100,'#c22f7a','#e0488f',t); m=.4+.6*abs(math.sin(t*15))
    c.save(); c.translate(300,1690); c.scale(1.5,1.5); concha(c,0,0,mo='open',mop=1.3*m,hr=(110,-70),look=(.9,-.1),cejas='alza'); c.restore(); romeritos(c,690,1430,4,.85,t); tamal(c,905,1690,h=430,w=390,eye='wide',ojos=1.1,look=(-.9,-.1),mo='dientes',cejas='pena',hl=(-10,-60),hr=(10,60))
def r14(c,t,u,p): # algo se mueve
    cam(c,1.0+.55*ss(p),540,1010); fondo(c,'refri_in'); tinte(c,'#29406e',.88)
    for y,sem in((620,41),(1700,43)): c.rectangle(-300,y,1700,30); fs(c,'#54749a',12); topers_fila(c,-240,1400,y,sem,1.4)
    c.rectangle(-300,1190,1700,30); fs(c,'#54749a',12); j=tem(t,7)*(math.sin(t*5)>-.2)
    for x,w,k in((60,210,0),(300,190,3),(780,190,4),(1020,210,1)): toper(c,x+(j if x in(300,780) else 0),1190,w,150,PT[k]); toper(c,x+(j if x in(300,780) else 0),1020,w-30,110,PT[(k+2)%6])
    tinte(c,'#2b4270',.6)
    if not(.55<u<.65):
        for q in(-1,1): el(c,540+q*46,1085,30,33); fs(c,'#ffffff',8); el(c,540+q*46+8*math.sin(t*4),1085,12,13); fs(c,INK,0)
    vineta(c,'#02060f',.9,540,1060,150,820)
def r15(c,t,u,p): # primo
    cam(c,1.45+.12*p,540,1080); fondo(c,'refri_in'); c.rectangle(-300,1330,1700,34); fs(c,'#cfe6f2',12); 
    for x,k in((110,0),(960,4)): toper(c,x,1330,220,150,PT[k]); toper(c,x,1160,190,110,PT[(k+3)%6])
    primo_(t,'open' if t>I['v2']-.05 else 'sleep',1.0,'open' if I['v2']<t<F['v2'] else 'onda')(c,540,1330)
    for k in range(3): q=(t*.6+k/3)%1; el(c,640+130*q,1010-60*q,26+40*q,18+26*q); c.set_source_rgba(1,1,1,.55*(1-q)); c.fill()
    vineta(c,'#0a2a44',.6)
def r16(c,t,u,p): # es tu primo: reaccion
    cam(c,1.7+.35*back(rg(u,0,.2)),540,1200); fondo(c,'cocina',9); tamal(c,540,1600,h=480,w=350,legs=0,eye='wide',ojos=1.35,look=(0,0),mo='o',mop=1.4,cejas='alza',hl=(10,-120),hr=(-10,-120)); luz(c,540,1200,500,'#cfeaff',.08,'suma'); vineta(c,'#0b0416',.75,540,1200,240,760)
def fA(c,t): # compartir bunuelo
    fondo(c,'comedor',4); tinte(c,'#ffb070',.6); tamal(c,300,1640,legs=0,h=460,w=350,eye='open',look=(.8,.4),mo='onda',cejas='pena',hl=(-30,60),hr=(110,10)); primo_(t,'happy',.92,'open')(c,790,1640); mesa(c,1560); X=545; Y=1480
    for q in(-1,1): 
        c.save(); c.translate(X+q*46,Y); c.rotate(q*.18); w=lambda:(c.move_to(q*4,-86),c.curve_to(q*120,-96,q*130,60,q*4,66),c.close_path()); w(); fs(c,'#e0a04a',0); vol(c,w,q*50,0,90,.4,.35); w(); fs(c,None,11)
        for i in range(6): el(c,q*(22+(i*29)%70),-60+i*20,6,6); fs(c,'#fff6e0',0)
        c.restore()
def fB(c,t): # cerrar
    fondo(c,'cocina',4); tinte(c,'#7fdccf',.65); refri(c,760,1640,.13); luz(c,585,1130,330,'#fff6c8',.35,'suma')
    for q in(-1,1): el(c,588+q*25,1105,23,27); fs(c,'#ffffff',8); el(c,588+q*25-7,1108,10,11); fs(c,INK,0)
    piso(c,300,1690,200); tamal(c,300,1690,h=440,w=330,eye='open',look=(-.9,-.6),mo='o',mop=.35,cejas='alza',hl=(-40,50),hr=(205,-30),rot=-.05)
    for q,(x,y) in enumerate(((150,1180),(95,1100))): y+=14*math.sin(t*5+q); el(c,x,y,20,15); fs(c,'#ffffff',8); line(c,[(x+17,y-4),(x+17,y-72),(x+48,y-58)],10,'#ffffff')
def r18(c,t,u,p): opcion(c,t,u,p,'A','LO SACAS',fA)
def r19(c,t,u,p): opcion(c,t,u,p,'B','CIERRAS',fB)
def r20(c,t,u,p): remate(c,t,u,fA,fB,'LO SACAS','CIERRAS',540,540,.66)
PL=[(0,r1,''),(at('a1',.62),r2,''),(I['a2']-.08,r3,'w'),(I['b1']-.1,r4,'w'),(I['b2']-.12,r5,''),(I['c1']-.1,r6,'w'),(I['c2']-.12,r7,''),(I['d1']-.08,r8,'w'),(I['d2']-.04,r9,''),(I['d3']-.04,r10,''),(I['e1']-.1,r11,'w'),(at('e1',.47),r12,''),(I['v1']-.05,r13,''),(I['f1']-.12,r14,'w'),(I['v2']-.15,r15,''),(I['f2']-.05,r16,''),(I['g1']-.12,duda,'w'),(I['h1']-.1,r18,'w'),(I['h2']-.1,r19,'w'),(I['i1']-.1,r20,'')]
CT,frame=montar(PL,FIN,SUB)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.1) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']
    for j in range(5): m.e(.1+j*.24,s.noise(.05,600,'low',60),.6); m.m(.1+j*.24,s.mar((57,60,63,62,60)[j],.2),.12)
    m.e(CT[1],s.noise(.12,1800,'low',30),.7); m.cristal(CT[1]+.1,(60,64,67,72,76,79),.09); m.cristal(CT[2],(72,76,79,84),.09)
    for a,b in((3,4),(5,6)): m.cristal(CT[a]+.05,(79,83,86,91),.10); m.golpe(CT[b],.8); m.risa(CT[b]+.12)
    m.pizz(CT[7],CT[10],(57,64,60,64),.10,.18)
    for k in(7,8,9): m.e(CT[k],s.box(88-2*k,.5),.14)
    m.e(CT[10]+.1,s.sl(120,60,.6,'saw'),.10); m.golpe(CT[11]); m.metales(CT[11],(45,48,52),.7,.07); m.golpe(CT[12],1.3); m.metales(CT[12],(57,60,64),.4,.08)
    z=s.T(CT[14]-CT[13]+.2); m.e(CT[13],s.filt(s.rn.standard_normal(len(z)),[200,700],'band')*np.minimum(1,z*3)*np.clip((z[-1]-z)*6,0,1),.16)
    for j in range(6): m.e(CT[13]+.5+j*.17,s.mar(50+j%2,.08),.16)
    m.metales(CT[14],(56,57,62),.35,.05); m.golpe(CT[15],1.1); m.e(CT[15],s.box(93,.6),.12); m.latido(CT[16],CT[17])
    m.cristal(CT[17]+.05,(74,77,81),.10); m.pizz(CT[17]+.3,CT[18],(62,69,65,69),.08,.21); m.cristal(CT[18]+.05,(76,79,83),.10); m.pizz(CT[18]+.3,CT[19],(64,71,67,71),.08,.21); m.e(CT[18]+1.6,s.noise(.15,400,'low',25),1.2)
    m.golpe(CT[19],1.1); x=CT[19]; j=0
    while x<FIN-.35: m.m(x,s.mar((86,81)[j%2],.12),.13); x+=.25; j+=1
    m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/r.wav')
