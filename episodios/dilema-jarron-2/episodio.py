"Dilema 1, parte 2: gano la B. La abuela tambien tenia un secreto"
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from cine import *
import sonido as s
from guion import G
V,I,F,FIN=guion_voz(G,'/tmp/voz_jar2.pkl'); SUB=trozos_sub(G,I,F)
def at(i,f): return I[i]+(F[i]-I[i])*f
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
CF=[(random.Random(k).uniform(0,6.28),random.Random(k+99).uniform(500,1500),random.Random(k+7).uniform(0,6),(['#ffd23c','#ffffff','#ff5a6e','#8be86a'])[k%4]) for k in range(70)]
def foco(c,x,a=.24): c.move_to(x-60,-560); c.line_to(x-280,1780); c.line_to(x+280,1780); c.line_to(x+60,-560); c.close_path(); c.set_source_rgba(1,1,.82,a); c.fill()
def j1(c,t,u,p): # GANO LA B
    cam(c,1.0+.06*p,540,960,0,tem(t,16*math.exp(-u*8))); rafaga(c,540,740,'#0f7f76','#19a99a',t,16,.9); q=1-math.exp(-(u+.12)*4)
    for a,v,r,col in CF: conf(c,540+math.cos(a)*v*q*.62,860+math.sin(a)*v*q*.62+420*u*u,r+t*7,col,34)
    insignia(c,540,690,'B',TU,2.4*(.75+.25*back(rg(u+.1,0,.3)))); tamal(c,540,1540-abs(math.sin(t*9))*24,h=400,w=320,eye='wide',ojos=1.15,look=(0,-.9),mo='dientes',cejas='pena',hl=(10,-140),hr=(-10,-140))
def j2(c,t,u,p): # confiesas
    cam(c,1.02+.16*ss(p),540,1150); fondo(c,'sala',2); tinte(c,'#5b5fa0',.75); foco(c,330); piso(c,320,1690,230); piso(c,790,1690,240); pedazos(c,560,1790,1,300,1.1)
    abuela(c,800,1690,1.05,look=(-.9,.1),mo='o',mop=.7,cejas='alza',hl=(-30,60),hr=(30,60)); tamal(c,320,1690,h=450,w=340,eye='open',look=(.9,-.1),mo='onda',cejas='pena',hl=(-10,60),hr=(20,-250)); vineta(c,'#07051a',.6)
def j3(c,t,u,p): # abuela, fui yo
    m=habla(t,'c1'); cam(c,1.8+.2*p,540,1200); fondo(c,'sala',9); tinte(c,'#6d6fb0',.7); tamal(c,540,1600,h=480,w=350,legs=0,eye='brillo',ojos=1.25,look=(.3,-.4),mo='open' if m else 'onda',mop=.8*m,cejas='pena',hl=(60,-20),hr=(-60,-20)); luz(c,540,1150,520,'#fff0c0',.12,'suma'); vineta(c,'#07051a',.8,540,1200,240,760)
def j4(c,t,u,p): # no grita
    cam(c,1.7+.45*p,540,1255); fondo(c,'sala',10); tinte(c,'#55508a',.8); abuela(c,540,1700,1.35,look=(0,.15),mo='flat',ojo='open' if not .5<u<.6 else 'sleep',hl=(20,60),hr=(-20,60)); vineta(c,'#05020c',.92,540,1255,170,620)
def j5(c,t,u,p): # da mas miedo: sombra
    cam(c,1.05+.1*p,540,1120); fondo(c,'sala',4); tinte(c,'#4a4684',.8); q=1+.12*p
    c.save(); c.translate(550,1290); c.scale(1.62*q,1.62*q); S='#120a24'
    c.move_to(-205,-400); c.curve_to(-215,-190,-160,-70,-80,-70); c.line_to(80,-70); c.curve_to(160,-70,215,-190,205,-400); c.close_path(); c.set_source_rgba(*rgb(S,.8)); c.fill(); c.move_to(-222,-345); c.curve_to(-235,-475,-90,-500,0,-500); c.curve_to(90,-500,235,-475,222,-345); c.close_path(); c.set_source_rgba(*rgb(S,.8)); c.fill(); el(c,0,-545,78,68); c.set_source_rgba(*rgb(S,.8)); c.fill()
    for k in(-1,1): el(c,k*66,-300,24,26); fs(c,'#ffffff',0); el(c,k*66,-292,9,10); fs(c,S,0)
    c.restore(); piso(c,540,1490,130); tamal(c,540,1490,h=270,w=230,legs=36,eye='wide',ojos=.8,look=(0,-.9),mo='dientes',cejas='pena',hl=(10,-90),hr=(-10,-90),rot=.03*tem(t,1)); vineta(c,'#05020c',.7)
def j6(c,t,u,p): # Bolillo corre
    sal=rg(u,.75,1.25); cam(c,1.08+.06*p,540,1180,0,0,8*abs(math.sin(t*14))*(sal<1)); fondo(c,'puerta'); 
    for k in range(18): el(c,(k*97+t*200)%700+200,(k*131+t*300)%1100+400,7,7); fs(c,'#ffffff',0)
    x=mix(560,470,ss(rg(u,0,1.2))); y=mix(1540,1690,ss(rg(u,0,.7)))-abs(math.sin(t*13))*60*(1-sal*.8); k=mix(.55,1.15,ss(rg(u,0,.9)))
    piso(c,760,1700,200); tamal(c,770,1700,h=440,w=335,eye='happy' if u>.9 else 'wide',look=(-.8,.2),mo='open',mop=1,cejas=None if u>.9 else 'alza',hl=(-90,-60),hr=(20,-150),rot=.08*ss(rg(u,1.0,1.3))); piso(c,x,1705,200*k)
    bolillo(c,x,y,k,eye='happy',mo='lengua',mop=1,cola=.7*math.sin(t*22),rot=.08*math.sin(t*13))
    for j in range(4):
        q=(t*.8+j/4)%1
        if u>1: X=620+(j-1.5)*70; Y=1080-260*q; c.save(); c.translate(X,Y); c.scale(.36,.36); c.move_to(0,40); c.curve_to(-95,-30,-40,-100,0,-46); c.curve_to(40,-100,95,-30,0,40); fs(c,ROJO,14); c.restore()
def carton(c,x,y,k,ab):
    c.save(); c.translate(x,y); c.scale(k,k); caja(c,-190,-250,380,250,12,'#d9a066',13); c.rectangle(-24,-250,48,120); fs(c,'#f2d6a2',7)
    for q in(-1,1): c.move_to(q*190,-250); c.line_to(q*(190+110*ab),-250-70*ab); c.line_to(q*(20+130*ab),-250-90*ab); c.line_to(q*4,-250); c.close_path(); fs(c,'#e9b87e',11)
    text(c,'NO ABRIR',0,-70,64,ROJO); c.restore()
def j7(c,t,u,p): # saca una caja
    cam(c,1.05+.1*p,540,1130); fondo(c,'sala',4); luz(c,540,1000,800,'#ffc86b',.14,'suma'); abuela(c,540,1510,1.35,look=(.5*math.sin(t*4),.4),mo='smile',cejas='alza',hl=(20,60),hr=(-20,60)); carton(c,540,1560+30*(1-ss(rg(u,0,.4))),1.05,0); vineta(c,'#1a0a16',.5)
def j8(c,t,u,p): # otro jarron identico
    q=back(rg(u,.05,.5)); cam(c,1.05+.14*p,540,1080); rafaga(c,540,1000,'#c9782a','#e39a3e',t,16,.5); luz(c,540,950,620,'#fff3c0',.6,'suma')
    c.save(); c.rectangle(-300,-600,1700,600+1250); c.clip(); jarron(c,540,1340-190*q,1.75,.03*math.sin(t*4)); c.restore(); carton(c,540,1500,1.3,1)
    for k in range(7): a=k*.9+t*1.3; X=540+350*math.cos(a); Y=960+300*math.sin(a); line(c,[(X-20,Y),(X+20,Y)],9,'#ffffff'); line(c,[(X,Y-20),(X,Y+20)],9,'#ffffff')
def j9(c,t,u,p): # secreto de la abuela
    m=habla(t,'v1'); cam(c,1.45+.14*p,520,1150,-.03); fondo(c,'sala',9); tinte(c,'#c98aa8',.55); abuela(c,480,1620,1.35,look=(.8,.1),mo='open' if m else 'smile',mop=.7*m,cejas='alza',hl=(-20,60),hr=(-25,-35),rot=.05); vineta(c,'#1b0410',.7,520,1150,280,850)
def j10(c,t,u,p): # hace veinte anos
    cam(c,1.02+.1*p,540,1020,.02-.03*p); fondo(c,'boda'); piso(c,430,1500,230); abuela(c,420,1500,1.15,velo=False,look=(.8,.6),ojo='wide',mo='dientes',cejas='alza',hl=(-10,-120),hr=(170,30)); line(c,[(800,980),(745,1450)],30); line(c,[(800,980),(745,1450)],13,'#b87440'); c.move_to(700,1440); c.line_to(800,1450); c.line_to(840,1530); c.line_to(640,1520); c.close_path(); fs(c,'#e9c48c',11); pedazos(c,720,1560,1,170,.9); tinte(c,'#e2b06a',.6); vineta(c,'#2a1206',.75)
    c.save(); c.translate(540,560); k=max(.01,back(rg(u,.05,.25))); c.scale(k,k); c.rotate(-.05); text(c,'HACE 20 AÑOS',0,45,130,'#ffd23c',INK,26); c.restore()
def j11(c,t,u,p): # el abuelo nunca supo
    cam(c,1.05+.12*p,540,1010); fondo(c,'boda'); jarron(c,540,1450,1.15); abuelo(c,290,1470,1.0,ojo='happy',mo='smile',hl=(-20,60),hr=(60,-40)); abuela(c,800,1470,.9,look=(-.8,0),mo='dientes',cejas='alza',hl=(20,60),hr=(20,60)); tinte(c,'#e2b06a',.35); vineta(c,'#2a1206',.65)
    for k in range(3): text(c,'?',300+(k-1)*130,740-40*(k==1)+12*math.sin(t*5+k),110,'#ffffff',INK,18)
def j12(c,t,u,p): # entra el abuelo
    op=ss(rg(u,0,.3)); cam(c,1.0+.22*ss(p),540,1020,0,tem(t,6*(1-p))); fondo(c,'puerta'); st=math.sin(t*9); abuelo(c,540,1560,1.45,look=(0,.1),mo='flat',cejas='enojo',step=st,rot=.03*st,hl=(-60,40),hr=(60,40))
    if op<1: caja(c,275,378,530*(1-op)+1,1165,6,'#8a4b22',14)
    vineta(c,'#0b0416',.5)
def j13(c,t,u,p): # quien rompio que
    m=habla(t,'v2'); cam(c,1.75+.2*back(rg(u,0,.2)),540,1190,.04); rafaga(c,540,1190,'#4b2a6b','#5d3784',t,14,.6); abuelo(c,540,1600,1.25,look=(math.sin(t*6)*.8,0),mo='open' if m else 'flat',mop=.9*m,cejas='enojo',hl=(-30,-110),hr=(30,60)); vineta(c,'#0b0416',.6,540,1190,300,800)
def j14(c,t,u,p): # la abuela te mira
    a=u<.95
    if a: cam(c,1.7+.25*p,540,1235); fondo(c,'sala',9); tinte(c,'#c98aa8',.4); abuela(c,540,1690,1.3,ojo='brillo',look=(0,-.1),mo='smile',cejas='pena',hl=(110,-50),hr=(-110,-50)); vineta(c,'#1b0410',.75,540,1235,250,780)
    else: 
        cam(c,1.0+.1*p,540,1130); fondo(c,'sala',3); piso(c,540,1700,190); piso(c,200,1690,170); piso(c,880,1690,190); abuela(c,190,1690,1.05,ojo='brillo',look=(.9,0),mo='smile',cejas='pena',hl=(80,-40),hr=(-60,-40)); abuelo(c,890,1690,1.15,look=(-.9,0),cejas='enojo',mo='flat',hl=(20,-20),hr=(-20,-20)); tamal(c,540,1700,h=400,w=310,eye='wide',ojos=1.15,look=(math.copysign(.9,math.sin(u*13)),0),mo='dientes',cejas='pena',hl=(10,60),hr=(-10,60)); vineta(c,'#0b0416',.5)
def fA(c,t): # te echas la culpa
    fondo(c,'sala',4); tinte(c,'#ff9d57',.7); piso(c,540,1700,200); piso(c,190,1690,180); piso(c,890,1690,190); abuela(c,180,1690,1.0,ojo='happy',mo='smile',hl=(40,-20),hr=(-30,-60)); abuelo(c,900,1690,1.1,look=(-.9,.1),cejas='enojo',mo='open',mop=.4+.5*abs(math.sin(t*13)),hl=(-110,-60),hr=(20,50)); tamal(c,540,1700,h=400,w=310,eye='sleep',mo='onda',cejas='pena',hl=(95,20),hr=(10,-190)); el(c,540,1160+8*math.sin(t*4),92,20); c.set_line_width(15); c.set_source_rgba(*rgb('#ffd23c')); c.stroke()
def fB(c,t): # dices la verdad
    fondo(c,'sala',4); tinte(c,'#6fd8cc',.75); piso(c,540,1700,200); piso(c,190,1690,180); piso(c,890,1690,190); abuela(c,190,1690,1.0,ojo='wide',look=(.6,0),mo='o',mop=1.2,cejas='alza',hl=(20,-130),hr=(-20,-130)); abuelo(c,890,1690-abs(math.sin(t*10))*22,1.1,ojo='wide',look=(-.9,0),cejas='alza',mo='open',mop=1.3,hl=(-20,-150),hr=(20,-150)); tamal(c,540,1700,h=400,w=310,eye='open',look=(-.8,-.2),mo='open',mop=.4+.5*abs(math.sin(t*13)),cejas='alza',hl=(-95,-60),hr=(40,60))
    for k in range(5): a=-2.6+k*.5; line(c,[(890+250*math.cos(a),1330+250*math.sin(a)),(890+315*math.cos(a),1330+315*math.sin(a))],14,'#ffffff')
def j16(c,t,u,p): opcion(c,t,u,p,'A','LA CUBRES',fA)
def j17(c,t,u,p): opcion(c,t,u,p,'B','LA VERDAD',fB)
def j18(c,t,u,p): remate(c,t,u,fA,fB,'LA CUBRES','LA VERDAD',540,540,.66)
PL=[(0,j1,''),(I['a2']-.08,j2,'w'),(I['c1']-.12,j3,''),(I['a3']-.42,j4,''),(at('a3',.5),j5,''),(I['b1']-.12,j6,'w'),(I['b2']-.08,j7,'w'),(at('b2',.42),j8,''),(I['v1']-.12,j9,'w'),(at('v1',.6),j10,'w'),(I['b3']-.08,j11,''),(I['d1']-.12,j12,'w'),(I['v2']-.08,j13,''),(I['d2']-.12,j14,'w'),(I['e1']-.1,duda,'w'),(I['f1']-.1,j16,'w'),(I['f2']-.1,j17,'w'),(I['g1']-.1,j18,'')]
CT,frame=montar(PL,FIN,SUB)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.1) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']
    m.golpe(0,1.2); m.metales(.02,(60,64,67,72),.55,.08); m.cristal(.05,(84,88,91),.09); m.pizz(CT[1],CT[2],(57,60,64,60),.09,.2)
    x=CT[3]
    while x<CT[4]: m.e(x,s.mar(96,.1),.13); x+=.4
    m.golpe(CT[4],1.4); m.metales(CT[4],(38,45,50),1.0,.07)
    m.e(CT[5],s.noise(.12,1800,'low',30),.7); m.pizz(CT[5],CT[6],(67,72,76,72),.12,.13)
    for q in(.95,1.12): m.e(CT[5]+q,s.sl(700,320,.09,'saw'),.10)
    m.pizz(CT[6],CT[7],(60,63,66,63),.09,.2); m.cristal(CT[7]+.1,(72,76,79,84,88,91),.11)
    m.pizz(CT[8],CT[9],(57,61,64,61),.08,.22); m.e(CT[9]+.1,s.noise(.5,3000,'high',9),.45); m.cristal(CT[9]+.12,(98,103,96,101),.05)
    for j,n in enumerate((76,72,79)): m.m(CT[10]+.05+j*.36,s.box(n,1.2),.10)
    m.e(CT[11],s.sl(180,420,.4,'saw')*(1+.6*np.sign(np.sin(2*np.pi*19*s.T(.4)))),.05); m.golpe(CT[11]+.3,1.3); m.metales(CT[11]+.3,(38,45,50,53),.9,.07); m.golpe(CT[12],1.1)
    m.pizz(CT[13],CT[14],(62,65,69,68),.09,.18); m.latido(CT[14],CT[15]); m.cristal(CT[15]+.05,(74,77,81),.10); m.pizz(CT[15]+.3,CT[16],(62,69,65,69),.08,.21); m.cristal(CT[16]+.05,(76,79,83),.10); m.pizz(CT[16]+.3,CT[17],(64,71,67,71),.08,.21); m.golpe(CT[16]+1.6,1.0)
    m.golpe(CT[17],1.1); x=CT[17]; j=0
    while x<FIN-.35: m.m(x,s.mar((86,81)[j%2],.12),.14); x+=.25; j+=1
    m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/j2.wav')
