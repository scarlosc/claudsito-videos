"Le toco a Bolillo: la familia se pasa el muñeco a escondidas hasta que cae en el mas inocente."
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from familia import *
import sonido as s
from guion import G
V,I,F=voces_en(G,'/tmp/voz_rp.pkl',{'a1':.15,'v1':8.0,'v2':12.35}); FIN=13.9; SUB=trozos_sub([g for g in G if g[0]!='v1'],I,F,14)
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
def tia(c,x,y,k,**a): c.save(); c.translate(x,y); c.scale(k,k); c.rotate(a.pop('rot',0)); concha(c,0,0,**a); c.restore()
def tio(c,x,y,k,**a): c.save(); c.translate(x,y); c.scale(k,k); c.rotate(a.pop('rot',0)); jarrito(c,0,0,**a); c.restore()
def mantel(c,y=1290): c.rectangle(-300,y,1700,900); fs(c,'#c81e3c',12); [(c.rectangle(-300+i*170,y+6,70,900),c.set_source_rgba(1,1,1,.10),c.fill()) for i in range(10)]; c.rectangle(-300,y,1700,26); fs(c,'#ffffff',10)
def reb(c,x,y,k=1,rot=0):
    "rebanada de rosca en plato"
    c.save(); c.translate(x,y); c.scale(k,k); el(c,0,20,150,46); fs(c,'#ffffff',11); c.rotate(rot); p=lambda:(c.move_to(-100,14),c.curve_to(-116,-76,-52,-104,0,-104),c.curve_to(52,-104,116,-76,100,14),c.close_path()); p(); fs(c,'#dd9142',0); vol(c,p,0,-50,110,.4,.35,'#6a2a05'); p(); fs(c,None,11); caja(c,-62,-92,54,24,12,'#e0243f',7); caja(c,10,-92,54,24,12,'#2f9d4e',7); c.restore()
def vuela(c,a,b,q,h,k=1,vueltas=1):
    x=mix(a[0],b[0],q); y=mix(a[1],b[1],q)-4*h*q*(1-q); muneco(c,x,y,k,vueltas*6.283*q)
    for j in range(1,4):
        z=q-.07*j
        if z>0: el(c,mix(a[0],b[0],z),mix(a[1],b[1],z)-4*h*z*(1-z)-70*k,20-4*j,20-4*j); c.set_source_rgba(1,1,1,.55-.12*j); c.fill()
def nota(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); el(c,0,0,22,17); fs(c,'#ffffff',9); line(c,[(19,-4),(19,-84),(56,-70)],17); line(c,[(19,-4),(19,-84),(56,-70)],6,'#ffffff'); c.restore()
def chifla(c,x,y,t): [nota(c,x+40*math.sin(t*3+i*2),y-130*((t*.9+i*.5)%1),.8+.2*i) for i in range(2)]
def q1(c,t,u,p): # el muñeco se asoma del pan y se miran
    q=back(rg(u,.12,.42)); cam(c,1.05+.13*p,560,1080,.01*tem(t,.5)); fondo(c,'comedor',8); luz(c,560,900,800,'#ffe0a8',.35,'suma'); tio(c,370,1580,2.15,look=(.95,.25),eye='wide',mo='o',mop=1.4,hl=(10,60),hr=(-10,60)); mantel(c,1500)
    muneco(c,835,1345-88*q,1.55,.06*math.sin(t*9),br=1+.4*math.sin(t*14),look=(-.9,0)); reb(c,835,1400,1.75); vineta(c,'#1b0a10',.5,600,1080,380,950)
def q2(c,t,u,p): # el tio se hace el que no y se lo pasa a la tia
    q=ss(rg(u,.45,.95)); cam(c,1.04+.06*p,540,1110); fondo(c,'comedor',4); tio(c,265,1520,1.35,look=(math.sin(u*9)*.9,-.3) if u<.5 else (-.8,-.7),mo='o',mop=.5,hl=(-20,60),hr=(-30+90*q,-20)); tia(c,815,1520,1.35,look=(.7,-.4) if u<1.0 else (-.8,.9),mo='smile' if u<1.0 else 'o',mop=1.3,hl=(-10,60),hr=(30,40)); mantel(c,1400); reb(c,265,1470,1.05); reb(c,815,1470,1.05); chifla(c,430,1010,t)
    if u>.45: vuela(c,(400,1390),(815,1400),q,210,.95,1)
    vineta(c,'#1b0a10',.4)
def q3(c,t,u,p): # la tia lo avienta para atras
    q=ss(rg(u,.18,.72)); cam(c,1.04+.06*p,540,1110,-.012); fondo(c,'comedor',4); tia(c,250,1520,1.35,look=(-.8,-.8),mo='flat' if u<.2 else 'smile',hl=(-20,60),hr=(20,-150*q-20),rot=-.05*q); primazo(c,800,1520,1.12,look=(.9,-.3) if u<.72 else (-.6,.7),eye='open' if u<.72 else 'wide',mo='smile' if u<.72 else 'o',hl=(-20,60),hr=(30,-60)); mantel(c,1400); reb(c,800,1470,1.05); vuela(c,(430,1330),(800,1395),q,330,.95,-1); vineta(c,'#1b0a10',.4)
def q4(c,t,u,p): # el primo lo saca con el biceps
    q=ss(rg(u,.22,.75)); e=back(rg(u,.14,.3)); cam(c,1.04+.06*p,540,1110,.012); fondo(c,'comedor',4); abuela(c,800,1500,1.05,look=(0,-.6) if u<.7 else (-.3,.6),mo='flat',ojo='open',hl=(-10,40),hr=(10,40)); primazo(c,250,1520,1.12,eye='happy',mo='dientes',hl=(-10,60),hr=(60,-20-130*e),rot=.05*e)
    b=(250+185*1.12+10,1230); c.save(); c.translate(b[0]+8,b[1]-60*e); el(c,0,0,44+22*e,38+22*e); fs(c,'#fdeccb',11); c.restore(); mantel(c,1400); reb(c,800,1470,1.05); vuela(c,(480,1150),(800,1395),q,250,.95,2); vineta(c,'#1b0a10',.4)
def q5(c,t,u,p): # la abuela lo batea con la chancla
    q=ss(rg(u,.05,.26)); f=rg(u,.26,.7); cam(c,1.08+.12*p,540,1090,0,tem(t,10 if .24<u<.45 else 0)); fondo(c,'comedor',6); 
    if u>.24: rafaga(c,540,1000,'#ffd23c','#ff7a2f',t,14,.2)
    abuela(c,420,1560,1.4,look=(.6,-.4),mo='open' if u>.24 else 'flat',mop=1.1,cejas='enojo',hl=(-20,60),hr=(mix(10,150,q),mix(-260,-60,q))); chancla(c,mix(700,860,q),mix(760,1050,q),mix(-1.2,.5,q),1.35); muneco(c,mix(820,1250,f),mix(1120,250,f),1.15*(1+.3*f),9*f); 
    if u>.24: letrero(c,'¡PAZ!',390,400,215,u,-.08,'#ffffff',.24)
    vineta(c,'#1b0a10',.4)
def q6(c,t,u,p): # vuelo en camara lenta y todos lo siguen con los ojos
    q=ss(p); cam(c,1.04,540,1080); fondo(c,'comedor',5); luz(c,540,650,800,'#fff0c0',.55,'suma'); lx=mix(-.95,.95,q); a=dict(look=(lx,-.95)); tio(c,130,1590,1.0,mo='o',**a); tia(c,390,1590,1.0,mo='open',mop=.7,**a); primazo(c,680,1600,.92,eye='wide',mo='o',**a); abuela(c,950,1610,.72,mo='flat',look=(lx,-.95)); mantel(c,1480); rosca(c,540,1620,.95)
    x,y=mix(60,1000,q),1000-1500*q*(1-q)
    for j in range(1,7):
        z=max(0,q-.035*j); el(c,mix(60,1000,z),1000-1500*z*(1-z)-80,26-3*j,26-3*j); c.set_source_rgba(1,1,1,.5-.07*j); c.fill()
    muneco(c,x,y,1.35,mix(-.6,1.0,q),br=1.4); vineta(c,'#1b0a10',.35)
def q7(c,t,u,p): # le cae a Bolillo
    y0=870; q=rg(u,0,.3)**2; pl=u>.3; sq=.10*math.exp(-max(0,u-.3)*9)*math.cos((u-.3)*30) if pl else 0; cam(c,1.05+.12*p,540,1110); fondo(c,'sala',3); piso(c,540,1560,280); c.save(); c.translate(540,1560); c.scale(1+sq,1-sq); bolillo(c,0,0,1.32,look=(0,-1) if u<.55 else (0,0),mo='lengua',cola=.35*math.sin(t*16)); c.restore(); muneco(c,540,mix(200,y0+40*sq*10,q) if not pl else y0+140*sq,1.25,0 if pl else 3*(1-q),br=1.3)
    if pl and u<.6: [line(c,[(540+math.cos(a)*170,y0-60+math.sin(a)*120),(540+math.cos(a)*(230+90*(u-.3)),y0-60+math.sin(a)*(170+90*(u-.3)))],12,'#ffffff') for a in(-2.8,-2.3,-.85,-.35)]
    vineta(c,'#0a1a2a',.4)
def q8(c,t,u,p): # todos señalan
    m=habla(t,'v1'); e=back(rg(u,0,.18)); cam(c,1.02+.12*p,540,1110,0,tem(t,4*(m>0))); rafaga(c,540,1500,'#ff5a7a','#ff8a5a',t,16,.12); tio(c,170,1420,1.12,look=(.4,.9),mo='open',mop=.3+m,hl=(10,40),hr=(70*e,110*e)); abuela(c,905,1430,.86,look=(-.4,.9),mo='open',mop=.3+m,hl=(-60*e,130*e),hr=(10,40)); tia(c,430,1330,1.12,look=(.3,.9),mo='open',mop=.3+1.1*m,cejas='alza',hl=(-50,-70),hr=(-20*e,150*e)); primazo(c,700,1340,.95,look=(-.3,.9),mo='open',mop=.3+m,hl=(10*e,170*e),hr=(20,40))
    bolillo(c,540,1880,.98,eye='open',look=(math.sin(t*6),-.6),mo='lengua',cola=.3*math.sin(t*14)); muneco(c,540,1368,.95,.05*math.sin(t*9)); vineta(c,'#3a0510',.35); c.identity_matrix(); letrero(c,'¡LE TOCÓ',540,480,150,u,-.04,'#ffffff',.05); letrero(c,'A BOLILLO!',540,650,180,u,-.04,'#ffd23c',.25)
def q9(c,t,u,p): # carita de Bolillo
    cam(c,1.35+.25*ss(p),540,1010); fondo(c,'sala',9); luz(c,540,900,700,'#ffe9c8',.45,'suma'); bolillo(c,520,1560,1.36,eye='brillo',look=(0,-.2),mo='smile' if 0 else 'lengua',cejas='pena',cola=.2*math.sin(t*8),rot=.10*ss(rg(u,.15,.45))); q=ss(rg(u,.15,.45)); muneco(c,520+82*q,852+6*q,1.1,.10*q); vineta(c,'#1b0a05',.55,540,1010,280,800)
def q10(c,t,u,p): # 2 de febrero: Bolillo pone los tamales
    m=habla(t,'v2'); cam(c,1.02+.08*p,540,1120); fondo(c,'cocina',3); luz(c,540,900,800,'#ffe0a0',.3,'suma'); steam(c,330,880,t*1.6,4)
    tamal(c,330,1420,legs=0,h=430,w=310,eye='tired',ojos=1.1,look=(.8,.1) if u<1.2 else (0,0),mo='open' if m else 'flat',mop=1.0*m+.1,hl=(-10,60),hr=(10,60)); 
    pz=lambda:(c.move_to(90,1270),c.line_to(112,1590),c.curve_to(130,1640,530,1640,548,1590),c.line_to(570,1270),c.close_path()); pz(); fs(c,'#8f9bb8',0); vol(c,pz,330,1430,260,.45,.35,'#20304a'); pz(); fs(c,None,13); caja(c,66,1244,528,50,20,'#c3cad8',12); [(caja(c,x,1360,60,96,18,'#5a6480',11)) for x in(36,562)]
    bolillo(c,800,1610,.98,eye='happy' if 0 else 'open',look=(-.7,-.1),mo='lengua',cola=.4*math.sin(t*14)); d=lambda:(c.move_to(706,1420),c.line_to(894,1420),c.curve_to(930,1500,926,1570,908,1600),c.line_to(692,1600),c.curve_to(674,1570,670,1500,706,1420),c.close_path()); d(); fs(c,'#ffffff',11); el(c,800,1500,26,24); fs(c,ROJO,0); [line(c,[(800+q*92,1424),(800+q*128,1380)],11,'#ffffff') for q in(-1,1)]
    muneco(c,800,1098,.95,.05*math.sin(t*7)); vineta(c,'#1b0a05',.35); c.identity_matrix(); letrero(c,'2 DE FEBRERO',540,470,126,u,-.03,'#ffd23c',.08)
PL=[(0,q1,''),(1.85,q2,''),(3.15,q3,'w'),(4.15,q4,'w'),(5.15,q5,''),(5.95,q6,''),(7.1,q7,''),(7.95,q8,''),(9.45,q9,''),(10.85,q10,'w')]
CT,frame=montar(PL,FIN,SUB)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.15) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']
    m.golpe(.02,.8); m.e(.16,s.sl(300,1500,.16),.22); m.m(.34,s.mar(84,.4),.2); m.pizz(.5,CT[1],(50,53,57,53),.09,.22)
    m.pizz(CT[1],CT[2],(50,57,53,58),.13,.2); m.pizz(CT[2],CT[3],(52,59,55,60),.14,.17); m.pizz(CT[3],CT[4],(54,61,57,62),.15,.14)
    for j in range(3): m.e(CT[1]+.05+j*.17,s.sl(1500+200*(j%2),1750+200*(j%2),.13),.045)   # el tio chifla
    for a in(CT[1]+.45,CT[2]+.18,CT[3]+.22): m.e(a,s.sl(420,1300,.3),.12); m.m(a+.5,s.mar(79,.3),.2)
    m.golpe(CT[4]+.25,1.5); m.e(CT[4]+.25,s.noise(.12,[900,5000],'band',24),.9); m.e(CT[4]+.32,s.sl(500,2200,.5),.08)
    for n in(60,64,67,71): m.m(CT[5],s.colchon(n,CT[6]-CT[5]),.09)
    m.e(CT[5],s.sl(1500,520,CT[6]-CT[5]+.2),.07); m.e(CT[6]+.3,s.sl(700,220,.14),.30); m.m(CT[6]+.31,s.mar(60,.4),.3); m.e(CT[6]+.55,s.sl(620,980,.09),.12); m.e(CT[6]+.68,s.sl(700,1080,.09),.12)
    m.golpe(CT[7],1.2); m.metales(CT[7],(60,64,67),.45,.08); m.metales(CT[7]+.22,(62,65,69),.5,.06)
    m.m(CT[8]+.05,s.box(76,1.4),.16); m.m(CT[8]+.35,s.box(79,1.4),.15); m.m(CT[8]+.65,s.box(84,1.4),.15); m.e(CT[8]+.3,s.sl(900,1250,.12),.06); [m.m(CT[8],s.colchon(n,CT[9]-CT[8]),.05) for n in(60,64,67)]
    m.cumbia(CT[9],2,(48,53),.9); m.golpe(CT[9],.8); i=int(12.25*s.S); m.mus[i:]*=.25; m.m(FIN-.42,s.tuba(48,.4),.5); m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/rp.wav')
