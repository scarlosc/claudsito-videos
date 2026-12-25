"Pensamientos de tamal 1: la olla de tu abuela"
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from cine import *
import sonido as s
from guion import G
V,I,F,FIN=guion_voz(G,'/tmp/voz_olla.pkl',ini=.3,narr='filosofo'); SUB=trozos_sub(G,I,F,15)
def at(i,f): return I[i]+(F[i]-I[i])*f
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
RJ,AM,VD,GR='#ff4f5e','#ffc23c','#2fb96a','#9aa7b8'
def motas(c,t,n=26,col='#fff2c0',a=.6):
    for k in range(n): x=(k*151+t*(12+k%5*6))%1240-80; y=1500-((k*223+t*(26+k%7*9))%1500); r=3+k%4*1.6; el(c,x,y,r,r); c.set_source_rgba(*rgb(col,a*(.4+.6*abs(math.sin(t*1.3+k))))); c.fill()
def m1(c,t,u,p): # te la regala
    cam(c,1.06+.12*ss(p),540,1140); fondo(c,'cocina',3); tinte(c,'#ffd9a0',.7); luz(c,540,1100,760,'#ffcf7a',.32,'suma'); piso(c,270,1690,230); piso(c,820,1690,210); abuela(c,270,1690,1.12,look=(.8,.1),mo='smile',ojo='happy',hr=(130,-40),hl=(-20,60)); tamal(c,825,1690,h=430,w=325,eye='brillo',look=(-.4,-.2),mo='open',mop=.8,cejas='alza',hl=(-60,-40),hr=(20,-120)); olla(c,560,1500-10*math.sin(t*3),.78); motas(c,t); vineta(c,'#1a0a06',.55)
def m2(c,t,u,p): # toda la vida: pasan los dias
    cam(c,1.0+.16*p,540,1120); f=u*2.3; fondo(c,'cocina',4); n=.5+.5*math.cos(f*math.pi); tinte(c,'#ffe2ac' if n>.5 else '#6a78d0',.35+.5*abs(n-.5)*2); 
    a=f*math.pi; 
    for k,col,r in((0,'#ffd23c',70),(math.pi,'#f3f0ff',54)): x=540+470*math.cos(-math.pi/2+a+k); y=820+330*math.sin(-math.pi/2+a+k); luz(c,x,y,190,col,.5,'suma'); el(c,x,y,r,r); fs(c,col,11)
    abuela(c,540,1390,1.2,look=(0,.8),mo='smile',cejas='alza',hl=(30,30),hr=(-30+20*math.sin(t*9),30)); caja(c,120,1500,840,70,10,'#5b3218',13); olla(c,540,1500,.74,0,None,None,None,0,14+10*abs(math.sin(t*8)),1,t); vineta(c,'#1a0a06',.5)
def m3(c,t,u,p): # asas
    n=u>1.35; cam(c,1.12+.12*p,540,1130,0,tem(t,10*math.exp(-max(0,u-.45)*8)) if .45<u<1 else 0); rafaga(c,540,1130,'#e8a33d','#f0b558',t,16,.25); luz(c,540,1130,560,'#fff4d0',.35,'suma'); q=max(0,u-.45); j=back(rg(u,1.35,1.6))
    olla(c,540,1430,1.45,0,(RJ,AM) if n else None,None,None,0 if not n else 60*(1-j),partes='act' if (n or u<.45) else 'ct')
    if u>=.45 and not n:
        for k in(-1,1): c.save(); c.translate(540+k*(340+260*q),1160-200*q+1500*q*q); c.rotate(k*q*7); c.new_sub_path(); c.arc(0,0,62,-1.57,1.57); c.set_line_width(56); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(28); c.set_source_rgba(*rgb('#2f5fb8')); c.stroke(); c.restore()
    if n:
        for k in range(8): a=k*.785+t; X=540+430*math.cos(a); Y=1180+250*math.sin(a); line(c,[(X-15,Y),(X+15,Y)],8,'#ffffff'); line(c,[(X,Y-15),(X,Y+15)],8,'#ffffff')
    tamal(c,540,1960,legs=0,h=430,w=350,eye='happy' if n else 'wide',ojos=1.1,look=(0,-.9),mo='smile' if n else 'o',hl=(-40,-120),hr=(40,-120))
def m4(c,t,u,p): # la tapa la tiene tu tia
    if u<1.55:
        cam(c,1.12+.1*p,540,1130); rafaga(c,540,1130,'#2f9e8f','#3bb3a2',t,16,.25); luz(c,540,1130,560,'#eafff8',.3,'suma'); q=ss(rg(u,.7,1.2)); olla(c,540,1430,1.45,0,(RJ,AM),VD,None,0,max(0,900*(1-ss(rg(u,.7,1.05))))+22*abs(math.sin((u-1.05)*16))*math.exp(-max(0,u-1.05)*7)*(u>1.05) if u>.7 else 0,partes='act' if u>.7 else 'ac')
        if u<.9: c.save(); c.translate(540+900*max(0,u-.15)**2,1010-700*u); c.rotate(u*2.5); olla(c,0,411,1.45,partes='t'); c.restore()
        tamal(c,540,1960,legs=0,h=430,w=350,eye='open',look=(.4,-.9),mo='flat',hl=(-40,-120),hr=(40,-120))
    else:
        v=u-1.55; cam(c,1.25+.15*rg(v,0,2),540,1080); fondo(c,'boda',2); c.save(); c.translate(540,1420); c.scale(1.65,1.65); concha(c,0,0,mo='smile',look=(-.9 if v<1.1 else .9,.1),hl=(110,20),hr=(-110,20),cejas='alza'); c.restore(); c.save(); c.translate(540,1345); c.scale(1.05,1.05); olla(c,0,284,1,partes='t'); c.restore(); vineta(c,'#2a1206',.65)
def m5(c,t,u,p): # arroz quemado
    e=1.25; v=u-e; k=math.exp(-max(0,v)*5) if v>0 else 0; cam(c,1.06+.14*k,540,1150,0,tem(t,20*k),tem(t+3,20*k)); fondo(c,'cocina',4); tinte(c,'#ff9a5a' if v<0 else '#7d7590',.65)
    if v<0:
        tamal(c,540,1395,legs=0,h=540,w=390,eye='happy',mo='smile',hat=False,hl=(-60,-60),hr=(60,-60)); caja(c,120,1500,840,70,10,'#5b3218',13); olla(c,540,1500,.82,.02*tem(t,1),(RJ,AM),VD,None,0,10+30*u*abs(math.sin(t*20)),1,t)
        for j in range(7): x=300+j*80; h_=60+34*math.sin(t*17+j*2); c.move_to(x-28,1500); c.curve_to(x-34,1500-h_*.6,x-6,1500-h_*.6,x,1500-h_*1.3); c.curve_to(x+8,1500-h_*.6,x+34,1500-h_*.6,x+28,1500); c.close_path(); fs(c,'#ff7a2f',7)
    else:
        for j in range(16): a=j*.7; q=min(1,v*1.4); r=(90+j%4*36)*(.4+q); el(c,540+math.cos(a)*300*q,1230+math.sin(a)*190*q-150*v,r,r*.9); fs(c,('#3b3548','#4d465c','#2b2636')[j%3],0)
        tamal(c,540,1600,legs=0,h=540,w=390,eye='wide',ojos=1.25,look=(0,0),mo='flat',wig=1.5*math.sin(t*20),hl=(-40,60),hr=(40,60)); c.save(); el(c,540,1245,150,108); c.clip(); c.set_source_rgba(.08,.05,.08,.62); c.paint(); c.restore(); eyes(c,540,1236,45,'wide' if not .9<v<1.0 else 'sleep',(0,0),1.25)
        for j in range(46): a=random.Random(j).uniform(-2.8,-.35); w=random.Random(j+50).uniform(500,1300); X=540+math.cos(a)*w*v; Y=1400+math.sin(a)*w*v+1300*v*v; c.save(); c.translate(X,Y); c.rotate(j+v*6); el(c,0,0,17,8); fs(c,'#fffaf0',5); c.restore()
    vineta(c,'#120a10',.5)
def pot_nueva(c,x,y,k,sep=0,**a): olla(c,x,y,k,0,(RJ,AM),VD,GR,sep,**a)
def m6(c,t,u,p): # ni una pieza original
    cam(c,1.0+.10*p,540,1080); rafaga(c,540,1080,'#1c1440','#251b54',t,18,.15); luz(c,540,1060,640,'#7f8cff',.35,'suma'); q=ss(rg(u,.1,.9)); pot_nueva(c,540,1330,1.12,72*q)
    for (x,y,r) in ((180,560,.2),(900,600,-.3)): c.save(); c.translate(x,y+14*math.sin(t*2+x)); c.rotate(r+.1*math.sin(t)); c.restore()
    c.save(); c.translate(540,560+10*math.sin(t*2)); c.scale(.55,.55); c.push_group(); olla(c,0,140,1); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(.42*q+.01); c.restore(); motas(c,t,20,'#cfd6ff',.5); vineta(c,'#05020f',.6)
def m7(c,t,u,p): # sigue siendo?
    cam(c,1.2+.35*ss(p),540,1160); fondo(c,'cocina',9); tinte(c,'#6d74c8',.75); luz(c,540,1300,560,'#ffd48a',.35,'suma'); tamal(c,540,1640,h=560,w=420,legs=0,eye='brillo',ojos=1.25,look=(0,.7),mo='flat',cejas='pena',hl=(20,95),hr=(-20,95)); pot_nueva(c,540,1700,.92); vineta(c,'#07041a',.8,540,1200,260,860); motas(c,t,18)
def barco(c,x,y,k,t,n):
    c.save(); c.translate(x,y+10*math.sin(t*2)); c.scale(k,k); c.rotate(.035*math.sin(t*1.6)); N='#2a1410'
    line(c,[(0,-90),(0,-560)],26,N); v=lambda:(c.move_to(-210,-520),c.line_to(210,-520),c.curve_to(270,-400,250,-280,200,-190),c.line_to(-200,-190),c.curve_to(-150,-280,-150,-400,-210,-520),c.close_path()); v(); fs(c,'#fbe6c2',0); vol(c,v,0,-350,270,.2,.3); v(); fs(c,None,13,N)
    el(c,30,-355,66,40); fs(c,'#ffffff',12,N); el(c,36,-355,24,28); fs(c,N,0); h=lambda:(c.move_to(-330,-150),c.curve_to(-300,20,-200,60,0,60),c.curve_to(200,60,300,20,360,-210),c.curve_to(300,-120,240,-95,180,-95),c.line_to(-240,-95),c.curve_to(-280,-95,-310,-120,-330,-150),c.close_path()); h(); fs(c,N,0); c.save(); h(); c.clip()
    r=random.Random(3); P=[(i,j) for j in range(3) for i in range(9)]; r.shuffle(P)
    for q,(i,j) in enumerate(P): 
        if q<n: caja(c,-330+i*80+(j%2)*30,-98+j*52,74,46,6,('#ffc93c','#ff8a4d','#fbe6c2','#7fd0c2')[q%4],6)
    c.restore(); h(); fs(c,None,13,N)
    for i in range(5): X=-180+i*85; line(c,[(X,-20),(X-60,120+14*math.sin(t*3))],13,N)
    c.restore()
def m8(c,t,u,p): # griegos y barco
    cam(c,1.0+.07*p,540,1050); fondo(c,'griego'); el(c,860,640,92,92); fs(c,'#ffd23c',0); barco(c,560,1330,1.02,t,int(rg(u,1.6,4.6)*27))
    for j in range(3):
        c.move_to(-300,1420+j*62)
        for i in range(18): x=-300+i*100; c.curve_to(x+30,1370+j*62+12*math.sin(t*2+j),x+60,1370+j*62+12*math.sin(t*2+j),x+100,1420+j*62)
        c.line_to(1500,1660); c.line_to(-300,1660); c.close_path(); fs(c,('#3a7f9a','#2c6884','#1f506b')[j],11,'#2a1410')
    X=250; Y=1290+10*math.sin(t*2); 
    c.save(); c.translate(X,Y); c.scale(.74,.74); tamal(c,0,0,h=400,w=320,legs=0,eye='open',look=(.9,-.1),mo='open',mop=.4+.5*abs(math.sin(t*11)),cejas='enojo' if u>2.6 else 'alza',hl=(-70,-40),hr=(110,-60-40*math.sin(t*8))); c.move_to(-165,-120); c.line_to(120,-215); c.line_to(170,-120); c.line_to(150,-10); c.line_to(-150,-10); c.close_path(); fs(c,'#ffffff',11); line(c,[(-120,-100),(110,-175)],7,'#c9c3d6'); line(c,[(-120,-60),(140,-120)],7,'#c9c3d6')
    for q in(-1,1):
        for i in range(4): c.save(); c.translate(q*(52+i*13),-372+i*30); c.rotate(q*(.9-i*.2)); el(c,0,0,26,11); fs(c,'#2fb96a',6); c.restore()
    c.restore(); tinte(c,'#ffd9a8',.25); vineta(c,'#2a0c04',.5)
def m9(c,t,u,p): # piensa en ti
    cam(c,1.0+.75*ss(p),540,1180); c.set_source_rgba(*rgb('#0a0620')); c.paint(); c.move_to(480,-600); c.line_to(210,1720); c.line_to(870,1720); c.line_to(600,-600); c.close_path(); lin(c,0,-200,0,1720,((0,'#fff1c4',.05),(1,'#fff1c4',.34))); c.fill(); piso(c,540,1700,260); tamal(c,540,1700,h=450,w=340,eye='open' if not .7<u<.8 else 'sleep',look=(0,0),mo='flat',hl=(-20,60),hr=(20,60)); motas(c,t,22,'#fff1c4',.5); vineta(c,'#030110',.7)
def m10(c,t,u,p): # miedo a la oscuridad
    cam(c,1.08+.2*ss(p),540,1240); fondo(c,'cuarto'); 
    for q,(x,y,w) in enumerate(((190,1020,120),(890,1050,135))): c.save(); c.translate(x,y+10*math.sin(t*2+q)); c.scale(1+.05*math.sin(t*3),1); c.move_to(-w,300); c.curve_to(-w*1.2,-120,w*1.2,-120,w,300); c.close_path(); fs(c,'#0a0c2a',0); [ (el(c,k*34,20,17,20),fs(c,'#ffe07a',0),el(c,k*34+6*math.sin(t*2),22,7,9),fs(c,'#0a0c2a',0)) for k in(-1,1)]; c.restore()
    caja(c,190,1180,700,330,40,'#6b3a1d',14); caja(c,300,1220,480,130,46,'#f4f1ff',12); nino(c,540,1405,1.18,legs=0,eye='wide',ojos=1.05,look=(math.sin(t*3)*.9,-.1),mo='onda',cejas='pena',hl=(40,-20),hr=(-40,-20)); 
    b=lambda:(c.move_to(170,1440),c.curve_to(330,1395,750,1395,910,1440),c.line_to(930,1760),c.line_to(150,1760),c.close_path()); b(); fs(c,'#e0486f',0); c.save(); b(); c.clip()
    for j in range(5):
        for i in range(7): el(c,190+i*125+(60 if j%2 else 0),1475+j*70,15,15); fs(c,'#ffd23c',0)
    c.restore(); vol(c,b,540,1560,480,.12,.4); b(); fs(c,None,13); tinte(c,'#8f9cf0',.45); vineta(c,'#04061c',.75)
def m11(c,t,u,p): # astronauta
    cam(c,1.05+.12*p,540,1060,.03*math.sin(t)); fondo(c,'cielo'); x=540+30*math.sin(t*1.2); y=1290+26*math.sin(t*1.7); luz(c,x,y-190,480,'#a9b6ff',.35,'suma'); c.save(); c.translate(x,y); c.rotate(.14*math.sin(t*1.1)); nino(c,0,0,1.35,eye='brillo',look=(0,-.5),mo='open',mop=1,hl=(-70,-90),hr=(70,-120)); casco(c,0,-160,1.28); c.restore()
    for k in range(3): q=(u*.55+k*.37)%1.2; line(c,[(1100-1200*q,380+k*150+260*q),(1190-1200*q,360+k*150+240*q)],9,'#ffffff')
def tamal_piezas(c,x,y,e,h=440,w=335,**a):
    B=[(-700,-478,-1.15,-.06),(-478,-414,-.7,.05),(-414,-206,-.05,-.03),(-206,-62,.55,.04),(-62,60,1.0,0)]
    for y0,y1,d,r in B: c.save(); c.translate(x+e*60*r*8,y+d*e*150); c.rotate(r*e); c.rectangle(-420,y0,840,y1-y0); c.clip(); tamal(c,0,0,h=h,w=w,**a); c.restore()
def m12(c,t,u,p): # ya no tienes esa cara...
    cam(c,1.0+.08*p,540,1250); fondo(c,'cielo',2); d=ss(rg(p,.46,.7)); d0=ss(rg(p,.3,.5)); piso(c,540,1700,240)
    c.save(); c.push_group(); nino(c,540,1690,1.25,eye='happy' if p<.3 else 'brillo',look=(0,-.2),mo='smile',cejas=None if p<.5 else 'pena',hl=(-40,40),hr=(40,40)); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(1-d0); c.restore()
    c.save(); c.push_group(); tamal(c,540,1700,h=440,w=335,eye='open',look=(0,.5),mo='flat',cejas='pena',hl=(-30,60),hr=(30,60)); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(d); c.restore()
    for k in range(20): q=(k*.05+u*.27)%1; z=random.Random(k); X=540+(z.uniform(-160,160))+420*q+60*math.sin(q*7+k); Y=1500-z.uniform(0,340)-760*q; c.save(); c.translate(X,Y); c.rotate(q*6+k); c.move_to(0,-34); c.curve_to(22,-10,16,20,0,34); c.curve_to(-16,20,-22,-10,0,-34); c.close_path(); fs(c,('#ecd68c','#c6cf72','#9dbb5a')[k%3],7); c.restore()
    for q0,f in((at('d4',.0),0),(at('d4',.36),1),(at('d4',.68),2)):
        v=t-q0
        if 0<v<2.2:
            X=(230,850,540)[f]; Y=(900,840,700)[f]-150*v; al=max(0,1-v/2.2); c.save(); c.translate(X,Y); c.scale(.8,.8); c.push_group()
            if f==0: el(c,0,0,120,104); fs(c,'#fff1cc',10); eyes(c,0,-14,45,'happy'); mouth(c,0,40,'smile')
            elif f==1: c.move_to(-90,110); c.curve_to(-110,-120,110,-120,90,110); c.close_path(); fs(c,'#0a0c2a',9); [ (el(c,k*30,0,16,19),fs(c,'#ffe07a',0)) for k in(-1,1)]
            else: casco(c,0,0,.8)
            g=c.pop_group(); c.set_source(g); c.paint_with_alpha(al); c.restore()
    vineta(c,'#07031c',.5)
def m13(c,t,u,p): # te cambiaron las piezas
    cam(c,1.0+.10*p,540,1130); rafaga(c,540,1080,'#1c1440','#251b54',t,18,.15); luz(c,540,1160,660,'#7f8cff',.35,'suma'); q=ss(rg(u,.15,1.0)); tamal_piezas(c,540,1470,.95*q,eye='wide' if u<1 else 'open',ojos=1.1,look=(0,.7),mo='o' if u<1 else 'flat',cejas='alza' if u<1 else 'pena',hl=(-40,50),hr=(40,50)); motas(c,t,20,'#cfd6ff',.5); vineta(c,'#05020f',.6)
def m14(c,t,u,p): # atardecer, solo
    cam(c,1.05+.12*p,560,1270); fondo(c,'cielo'); piso(c,380,1650,200); c.save(); c.translate(380,1650); c.scale(1,1); tamal(c,0,0,h=400,w=320,legs=26,eye='open',look=(-.5,-.9),mo='flat',hl=(20,60),hr=(-20,60)); c.restore(); motas(c,t,18,'#fff2a0',.9)
    for k in range(3): v=u-1.0-k*.25; 
    if u>1.0:
        for k in range(3): r=(u-1.0)*260-k*70; 
        for k in range(3):
            r=(u-1.0)*260-k*70
            if r>0: c.new_sub_path(); c.arc(895,1310,60+r,math.pi*.8,math.pi*1.25); c.set_line_width(11); c.set_source_rgba(1,.88,.5,max(0,.9-r/320)); c.stroke()
    vineta(c,'#07031c',.5)
def m15(c,t,u,p): # la abuela llama
    m=habla(t,'v1'); cam(c,1.05+.1*p,540,1090); fondo(c,'puerta'); luz(c,540,1000,760,'#ffd27a',.3,'suma'); abuela(c,540,1590,1.3,look=(0,0),ojo='happy' if u>1.2 else 'open',mo='open' if m else 'smile',mop=1.1*m,hl=(70,-110),hr=(40,-60)); pot_nueva(c,800,1650,.55,vapor=1,t=t); motas(c,t,24)
def m16(c,t,u,p): # y volteas (los dos)
    g=ss(rg(u,.12,.75)); cam(c,1.5-.18*ss(rg(u,.9,1.6)),540,1230); fondo(c,'cielo',6); luz(c,1000,1150,900,'#ffc46a',.55*g,'suma'); lx=mix(-.95,.95,g); x=540
    q=back(rg(u,.95,1.5)); kx=mix(560,325,q)
    if u>.9: nino(c,kx,1650,1.3,legs=0,rot=mix(.1,.04,q),eye='brillo',ojos=.95,look=(.6,-.1),mo='smile',hl=(-20,40),hr=(20,40))
    tamal(c,x+165*ss(rg(u,.95,1.5)),1640,h=500,w=370,legs=0,rot=mix(-.07,.05,g),eye='brillo' if g>.85 else 'open',ojos=1.2,look=(lx if g<.85 else .4,-.1),mo='smile' if g>.6 else 'flat',hl=(20,60),hr=(-20,60))
    motas(c,t,22,'#fff2a0',.9); vineta(c,'#07031c',.6,540,1190,300,820)
def m17(c,t,u,p): # quien es el que voltea
    cam(c,1.0+.09*p,540,1230); fondo(c,'cielo'); q=ss(rg(u,.0,.9)); luz(c,540,1300,620,'#a9b6ff',.22,'suma'); piso(c,540-190*q,1650,170); piso(c,540+190*q,1650,200); tamal(c,540+190*q,1650,h=430,w=325,eye='open' if not 1.2<u<1.3 else 'sleep',look=(-.7,.1),mo='flat',hl=(-30,60),hr=(30,60)); nino(c,540-200*q,1650,1.05,eye='open' if not 1.25<u<1.35 else 'sleep',look=(.7,-.3),mo='flat',hl=(-30,40),hr=(30,40))
    text(c,'?',540,985+12*math.sin(t*2),330*(.9+.05*math.sin(t*3)),'#ffd23c',INK,34); motas(c,t,20,'#fff2a0',.8); vineta(c,'#07031c',.45)
def fA(c,t): # el mismo: su sombra sigue siendo el nino
    fondo(c,'sala',5); tinte(c,'#ffb27a',.7); luz(c,300,1300,620,'#ffd98a',.4,'suma'); c.save(); c.push_group(); nino(c,745,1560,2.5,legs=20,mo='flat',hl=(-40,-60),hr=(40,-60)); g=c.pop_group(); c.set_source_rgba(.12,.04,.16,.62); c.mask(g); c.restore(); piso(c,370,1650,230); tamal(c,370,1650,h=440,w=335,eye='happy',mo='smile',hl=(-60,-70),hr=(60,-70)); motas(c,t,16)
def fB(c,t): # alguien nuevo
    fondo(c,'cielo',4); tinte(c,'#7fe0d2',.6); piso(c,280,1590,170); piso(c,770,1650,220); nino(c,280,1590,1.35,eye='brillo',look=(.5,-.2),mo='smile',hl=(-30,40),hr=(50,-90-25*math.sin(t*5))); tamal(c,780,1650,h=450,w=340,eye='open',look=(-.8,.2),mo='smile',cejas='alza',hl=(-60,-120-25*math.sin(t*5)),hr=(30,60)); motas(c,t,16,'#d8fff6')
def m18(c,t,u,p): opcion(c,t,u,p,'A','EL MISMO',fA)
def m19(c,t,u,p): opcion(c,t,u,p,'B','ALGUIEN NUEVO',fB)
def m20(c,t,u,p): # cierre: la olla servida
    cam(c,1.0+.10*p,540,1130); fondo(c,'cocina',5); tinte(c,'#ffd9a0',.7); luz(c,540,1150,760,'#ffcf7a',.35,'suma'); tamal(c,225,1640,legs=0,h=480,w=350,eye='open' if u<1.4 else 'happy',look=(.8,.3),mo='smile',hl=(-30,50),hr=(60,20)); abuela(c,865,1600,1.0,ojo='happy',mo='smile',look=(-.8,0),hl=(-40,40),hr=(20,60)); mesa(c,1545,'#c2185b','#ffc93c'); pot_nueva(c,525,1545,.74,tapa_op=10+8*abs(math.sin(t*7)),vapor=1,t=t)
    k=max(.01,back(rg(u,.15,.45)))
    for x,L,col in((275,'A',NA),(775,'B',TU)): insignia(c,x,690,L,col,1.02*k*(1+.05*math.sin(t*5+(0 if L=='A' else 3))),('EL MISMO','ALGUIEN NUEVO')[L=='B'])
    motas(c,t,24); vineta(c,'#1a0a06',.5)
PL=[(0,m1,''),(I['a2']-.15,m2,'w'),(I['b1']-.15,m3,'w'),(I['b2']-.12,m4,'w'),(I['b3']-.12,m5,'w'),(I['b4']-.2,m6,'w'),(I['c1']-.2,m7,''),(I['c2']-.3,m8,'w'),(I['d1']-.35,m9,''),(I['d2']-.25,m10,'w'),(I['d3']-.12,m11,''),(I['d4']-.2,m12,''),(I['d5']-.2,m13,''),(I['e1']-.4,m14,''),(I['v1']-.15,m15,'w'),(I['e2']-.35,m16,''),(I['f1']-.45,m17,''),(I['g1']-.25,m18,''),(I['g2']-.15,m19,'w'),(I['h1']-.3,m20,'')]
CT,frame0=montar(PL,FIN,SUB)
def frame(c,t):
    frame0(c,t)
    # rotulo de la serie, solo al inicio y al final
    a=max(ss(rg(t,.1,.5))*(1-ss(rg(t,3.4,3.9))),ss(rg(t,CT[-2]+.8,CT[-2]+1.3)))
    if a>0: c.save(); c.push_group(); rr(c,190,196,700,88,44); fs(c,'#1c1440',11); text(c,'PENSAMIENTOS DE TAMAL',540,258,50,'#ffd98a'); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(a); c.restore()
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.1) for i in I]; [m.woosh(CT[k],.13) for k,x in enumerate(PL) if x[2]=='w']
    # musica original en fa mayor: colchon + cajita
    pr=[(53,57,60,65),(50,57,62,65),(58,62,65,69),(48,55,60,64)]; x=0; k=0
    while x<FIN-.5:
        ch=pr[k%4]; L=min(4.0,FIN-x)
        for n in ch: m.m(x,s.colchon(n,L+.6),.030)
        dens=(0,2,1,3,2,3,1,2) if CT[2]<x<CT[6] else (0,None,2,None,3,None,1,None)
        for j,q in enumerate(dens):
            if q is not None and x+j*.5<FIN-.6: m.m(x+j*.5,s.box(ch[q]+12+(12 if j==4 else 0),1.8),.055)
        if CT[2]<x<CT[6]:
            for j in range(4): m.m(x+j,s.tuba(ch[0]-12,.4),.12); m.m(x+j+.5,s.mar(ch[2]+12,.2),.07)
        x+=4; k+=1
    m.cristal(.3,(72,77,81),.05); m.e(CT[2]+.45,s.mar(60,.2),.4); m.e(CT[2]+.45,s.noise(.12,1500,'high',30),.4); m.cristal(CT[2]+1.35,(79,84,88),.08)
    m.e(CT[3]+.1,s.sl(400,1100,.5),.08); m.e(CT[3]+.98,s.mar(67,.2),.35); m.cristal(CT[3]+1.6,(76,81),.07)
    e=CT[4]+1.25; m.golpe(e,1.4); m.e(e,s.noise(1.2,[200,1400],'band',3),.5)
    for j in range(18): m.e(e+.35+j*.05,s.box(90+(j*7)%12,.15),.035)
    m.e(CT[5]+.1,s.sl(300,600,.7),.05)
    z=s.T(CT[8]-CT[7]); m.e(CT[7],s.filt(s.rn.standard_normal(len(z)),[200,900],'band')*(.5+.5*np.sin(2*np.pi*.35*z))*np.minimum(1,z*2)*np.clip((z[-1]-z)*3,0,1),.13)
    m.golpe(CT[8]+.05,.7); m.cristal(CT[10]+.05,(84,88,91,96,100),.07)
    for j,f0 in enumerate((0,.36,.68)): m.e(at('d4',f0),s.box((81,77,72)[j],1.6),.12)
    m.e(CT[12]+.1,s.sl(500,250,.8),.06)
    m.cristal(CT[15]+.5,(77,81,84,89),.10); m.e(CT[17],s.box(81,1),.10); m.e(CT[18],s.box(84,1),.10); m.cristal(CT[19]+.2,(77,81,84,89,93),.08)
    m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/o.wav')
