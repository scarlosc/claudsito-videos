"La toalla de las visitas. VAR=A|B|C elige el arranque; el cuerpo es el mismo."
import sys,os,math,pickle; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from familia import *
import sonido as s
from guion import H as HK,C as GC
VAR=os.environ.get('VAR','B'); V0=pickle.load(open('/tmp/voz_toalla.pkl','rb')); G=HK[VAR]+GC; V={g[0]:V0['h'+VAR if g[0]=='h1' else g[0]] for g in G}
I={};F={}; t_={'A':.12,'B':.18,'C':.15}[VAR]
for i,q,x,p in G:
    I[i]=t_; F[i]=t_+len(V[i])/44100; t_=F[i]+p
    if i=='h1': t_=max(t_,{'A':1.95,'B':2.75,'C':0}[VAR])      # aire para el golpe del arranque
FIN=math.ceil(t_*30)/30
SUB=[(a,b,z.replace('dos mil nueve.','2009.'),q) for a,b,z,q in trozos_sub([(i,q,x.replace('dos mil nueve','2009'),p) for i,q,x,p in G],I,F,14)]
def habla(t,i): return .3+.7*abs(math.sin(t*16)) if I[i]<=t<F[i] else 0
AG='#8fe0ff'
def _bano(q):
    lin(q,0,BY,0,1300,((0,'#1f8f98',1),(1,'#4cc7c0',1))); q.paint()
    for j in range(20):
        for i in range(14): caja(q,BX+i*120,BY+j*105,116,101,8,'#63d2c9' if (i+j)%7 else '#ffd98a',4,.25,.12)
    caja(q,610,330,360,500,180,'#e9b23c',14); rr(q,640,360,300,440,150); lin(q,640,360,940,800,((0,'#d9f7ff',1),(.5,'#a5def0',1),(1,'#e8fcff',1))); q.fill_preserve(); q.set_line_width(9); q.set_source_rgba(*rgb(INK)); q.stroke(); line(q,[(700,640),(820,440)],16,'#ffffff'); line(q,[(745,690),(880,470)],9,'#ffffff')
    q.rectangle(BX,1490,BW,BH); fs(q,'#f3ead6',0)
    for j in range(7):
        y0=1490+j*70+j*j*10; y1=1490+(j+1)*70+(j+1)**2*10
        for i in range(-10,12):
            if (i+j)%2: a=1+(y0-1490)/900; b=1+(y1-1490)/900; q.move_to(540+i*130*a,y0); q.line_to(540+(i+1)*130*a,y0); q.line_to(540+(i+1)*130*b,y1); q.line_to(540+i*130*b,y1); q.close_path(); fs(q,'#e0567e',0)
    line(q,[(BX,1490),(BX+BW,1490)],13)
FONDOS['bano']=_bano
def toalla(c,x,y,k=1,rot=0,huella=0,ond=0,polvo=0):
    "la toalla sagrada; x,y = centro de arriba (de donde cuelga)"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); w,h=300,430; o=ond
    p=lambda:(c.move_to(-w/2,0),c.line_to(w/2,0),c.curve_to(w/2+18*o,h*.35,w/2-18*o,h*.7,w/2+10*o,h),c.line_to(-w/2+10*o,h),c.curve_to(-w/2-18*o,h*.7,-w/2+18*o,h*.35,-w/2,0),c.close_path())
    for i in range(8): el(c,-w/2+w*(i+.5)/8+10*o,h+4,24,30); fs(c,'#ffffff',9)
    p(); fs(c,'#ff9ccb',0); vol(c,p,0,h*.45,w*.85,.4,.3); c.save(); p(); c.clip()
    for yy,hh,col in((40,14,'#ffffff'),(h-70,14,'#ffffff'),(h-44,26,'#ffd23c')): c.rectangle(-w,yy,2*w,hh); fs(c,col,0)
    c.restore(); p(); fs(c,None,12)
    for i in range(5): a=i*2*math.pi/5-.3; el(c,26*math.cos(a),118+26*math.sin(a),19,19); fs(c,'#ffffff',7)
    el(c,0,118,14,14); fs(c,'#ffc93c',6); text(c,'VISITAS',0,240,74,'#ffffff','#a8175a',15)
    for q in(-1,1): c.move_to(0,20); c.curve_to(q*50,-44,q*104,-20,q*88,24); c.curve_to(q*60,46,q*30,34,0,20); c.close_path(); fs(c,'#e0243f',9)
    el(c,0,20,17,17); fs(c,'#ff5a72',8)
    if huella:
        for q in(-1,1):
            c.save(); c.translate(q*70,325); c.rotate(q*.2); el(c,0,14,30,28); c.set_source_rgba(.25,.2,.5,.55*huella); c.fill()
            for f in range(4): el(c,-27+f*18,-24-(4 if f in(1,2) else 0),8,17); c.set_source_rgba(.25,.2,.5,.55*huella); c.fill()
            c.restore()
    if polvo:
        c.set_source_rgba(1,1,1,.9); c.set_line_width(4)
        for n in range(5): c.move_to(-w/2,0); c.line_to(-w/2+170*math.cos(.1+n*.36),170*math.sin(.1+n*.36)); c.stroke()
        for r_ in(55,95,135): c.new_sub_path(); c.arc(-w/2,0,r_,.05,1.55); c.stroke()
    c.restore()
def mojadas(c,t,x,y,n=3):
    for i in range(n): z=(t*1.5+i*.37)%1; gota(c,x+(i-1)*24,y+150*z*z,.75*(1-z*.4))
def tia(c,x,y,k,**a): c.save(); c.translate(x,y); c.scale(k,k); concha(c,0,0,**a); c.restore()
def sirena(c,t,a=.45): luz(c,540+500*math.cos(t*9),500,1300,'#ff1e2e',a); luz(c,540-500*math.cos(t*9),500,1000,'#3c6bff',a*.6)
def riel(c,x,y,w=420): line(c,[(x-w/2,y),(x+w/2,y)],30); line(c,[(x-w/2,y),(x+w/2,y)],13,'#ffd98a'); [(el(c,x+q*w/2,y,21,21),fs(c,'#ffc93c',9)) for q in(-1,1)]
def vel(c,t,n=16,a=.5):
    "lineas de velocidad radiales"
    r=random.Random(int(t*15)); c.save(); c.translate(540,960)
    for _ in range(n): g=r.uniform(0,6.283); d=r.uniform(520,700); c.save(); c.rotate(g); c.move_to(d,-r.uniform(3,10)); c.line_to(1300,-20); c.line_to(1300,20); c.line_to(d,4); c.close_path(); c.set_source_rgba(1,1,1,a); c.fill(); c.restore()
    c.restore()
# ---------- arranque A: el regaño ya empezo
def a1(c,t,u,p):
    m=habla(t,'h1'); g=1-.6*rg(u,0,1); cam(c,1.0+.16*ss(p),540,960,.02*tem(t,g),tem(t,11*g),tem(t+2,11*g)); rafaga(c,540,840,'#e0243f','#ff5a4a',t,18,.9); tia(c,540,1690+18*math.sin(t*19)*(m>0),3.3,look=(0,.7),mo='open' if m else 'dientes',mop=.5+1.0*m,cejas='enojo',hl=(-20,40),hr=(20,-90)); vineta(c,'#3a0010',.5)
    tamal(c,270,1960,h=450,w=340,legs=0,eye='wide',ojos=1.25,look=(.5,-1),mo='onda',cejas='pena',hl=(60,40),hr=(-60,40),rot=.02*tem(t,1)); toalla(c,270,1800,.42,.05*math.sin(t*30),1); c.identity_matrix(); vel(c,t)
def a2(c,t,u,p): # la prueba, con lupa
    cam(c,1.25+.35*ss(p),540,1000,-.05); fondo(c,'bano',7); toalla(c,540,540,1.7,.02*math.sin(t*6),1,.4*math.sin(t*4)); mojadas(c,t,660,1240); vineta(c,'#2a0418',.5)
    x=mix(-150,650,ss(rg(u,0,.4))); y=1080+20*math.sin(t*5); line(c,[(x+120,y+130),(x+260,y+300)],48); line(c,[(x+120,y+130),(x+260,y+300)],26,'#8a4a22'); el(c,x,y,190,190); c.set_source_rgba(.8,.97,1,.28); c.fill_preserve(); c.set_line_width(46); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(24); c.set_source_rgba(*rgb('#ffc93c')); c.stroke()
    if u>.3: c.identity_matrix(); letrero(c,'¡ESTÁ MOJADA!',540,330,122,u-.3,-.05,'#ffd23c',0)
# ---------- arranque B: laseres
LA=[(-100,620,1180,900),(-100,1240,1180,1010),(120,-100,420,2020),(1010,-100,700,2020),(-100,860,1180,1420),(-100,1560,1180,1330)]
def laser(c,t,al=1,rojo=1):
    c.save(); c.set_operator(C.OPERATOR_ADD); f=.75+.25*math.sin(t*22)
    for i,(a,b,d,e) in enumerate(LA):
        o=26*math.sin(t*1.7+i)
        for w,z in((40,.13),(18,.35),(6,.95)): c.move_to(a,b+o); c.line_to(d,e-o); c.set_line_width(w); c.set_source_rgba(1,.10+(.5 if w==6 else 0),.16+(.4 if w==6 else 0),z*al*f); c.stroke()
    c.restore()
def altar(c,t): 
    fondo(c,'bano',9); tinte(c,'#1a1246',.80); luz(c,640,1120,620,'#ffe08a',.85,'suma'); c.move_to(560,-200); c.line_to(720,-200); c.line_to(980,1560); c.line_to(300,1560); c.close_path(); c.set_source_rgba(1,.93,.6,.16); c.fill()
    caja(c,440,1560,400,420,14,'#7a3b20',14); caja(c,410,1520,460,60,14,'#e9b23c',12); riel(c,640,1010,360); toalla(c,640,1010,1.05,0,0,.25*math.sin(t*3))
def colgado(c,x,y,t,**a):
    line(c,[(x,-300),(x,y-470)],24); line(c,[(x,-300),(x,y-470)],10,'#ffe9c4'); c.save(); c.translate(x,y); c.rotate(math.pi+a.pop('gi',0)); c.translate(0,470); tamal(c,0,0,**a); c.restore()
def b1(c,t,u,p):
    q=ss(rg(u,0,1.7)); cam(c,1.02+.22*q,mix(540,500,q),mix(960,900,q),-.02*math.sin(u*2)); altar(c,t); y=mix(690,800,q); sw=.05*math.sin(t*4)
    colgado(c,330,y,t,gi=sw,h=430,w=325,legs=60,eye='wide',ojos=1.2,look=(-.9,-.9),mo='onda',cejas='alza',hl=(-mix(90,190,q),-60),hr=(30,-90)); laser(c,t); mojadas(c,t*.8,330+mix(120,215,q),y+230,1); vineta(c,'#05021a',.55)
def b2(c,t,u,p): # cae la gota, truena la alarma
    k=u>.3; cam(c,1.55-.35*ss(rg(u,.3,.5)),500,1060,0,tem(t,20*k*(1-rg(u,.3,.9))),tem(t+1,20*k*(1-rg(u,.3,.9)))); altar(c,t)
    if not k: laser(c,t); gota(c,520,mix(650,1130,(u/.3)**2),2.4)
    else: sirena(c,t,.6); laser(c,t*3,1)
    colgado(c,330,790,t,h=430,w=325,legs=60,eye='wide',ojos=1.35,look=(-.7,-.5),mo='open' if k else 'flat',mop=1.6,cejas='pena',hl=(-190,-60),hr=(60,60)); vineta(c,'#1a0208',.5)
    if k: c.identity_matrix(); vel(c,t); letrero(c,'¡ALERTA!',560,1500,215,u-.3,-.05,'#ffd23c',0)
# ---------- arranque C: la huida
def c1(c,t,u,p):
    st=math.sin(t*24); c.save(); cam(c,1.06+.05*math.sin(t*5),540,1000,.025*st,0,14*abs(st)); x0=(t*1500)%330; c.translate(0,0); fondo(c,'calle',5); c.restore(); tinte(c,'#ffb27a',.25)
    c.save(); c.translate(540,1000); vv=(t*2.2)%1; [ (c.rectangle(-900,560+((i/7+vv/7*7)%1)**2*600,1800,8+26*((i/7+vv)%1)),c.set_source_rgba(1,1,1,.22),c.fill()) for i in range(7)]; c.restore()
    k=mix(1.5,2.1,ss(p)); m=.6+.4*math.sin(t*20); ty=mix(1180,1330,ss(p))-26*abs(st); tx=530+24*math.sin(t*9); tia(c,tx,ty,k,look=(-.2,.8),mo='open',mop=1.3*m,cejas='enojo',step=st,hl=(-60,-20),hr=(6,-215)); chancla(c,tx+182*k,ty-415*k,.5*math.sin(t*13),.8*k)
    toalla(c,215,1110-30*abs(st),.7,.9+.18*math.sin(t*17),1,1.2*math.sin(t*15)); tamal(c,440,1755-46*abs(st),h=600,w=420,legs=70,step=-st,eye='wide',ojos=1.25,look=(-.2 if u%1<.6 else .8,-.3),mo='open',mop=1.35,cejas='pena',hl=(-110,-250),hr=(110,-190),rot=-.05*st,wig=st); mojadas(c,t,640,1560); vineta(c,'#2a0a10',.35); vel(c,t,20,.6)
def c2(c,t,u,p):
    cam(c,1.5+.3*p,540,1180,.03*math.sin(t*20)); rafaga(c,540,1200,'#19a5b5','#3cc8d6',t,16,1.6); tamal(c,540,1700,h=620,w=450,legs=0,eye='wide',ojos=1.35,look=(math.copysign(1,math.sin(u*13)),0),mo='dientes',cejas='pena',hl=(70,-120),hr=(-70,-120),rot=.015*tem(t,1)); toalla(c,540,1390,.6,.04*math.sin(t*25),1); mojadas(c,t,740,1250); vineta(c,'#02202a',.45)
# ---------- cuerpo
def s1(c,t,u,p): # la tia sale de la cortina
    m=habla(t,'v1'); q=back(rg(u,0,.22)); cam(c,1.0+.12*p,540,1000,0,tem(t,10*(1-p)),tem(t+1,10*(1-p))); fondo(c,'bano',5); sirena(c,t,.18); tia(c,700,mix(1900,1590,q),2.25,look=(-.8,.5),mo='open' if m else 'flat',mop=.4+1.1*m,cejas='enojo',hl=(-150,-20),hr=(-10,60))
    for i in range(8): x=620+i*90+mix(0,330+i*24,q); p_=lambda:(c.move_to(x,120),c.curve_to(x-20,700,x+20,1200,x-8,1560),c.line_to(x+82,1560),c.curve_to(x+100,1200,x+60,700,x+80,120),c.close_path()); p_(); fs(c,('#ffd23c','#ff8a3d')[i%2],10)
    line(c,[(400,120),(1300,120)],30); line(c,[(400,120),(1300,120)],13,'#dfe6f2'); tamal(c,235,1690,h=450,w=330,eye='wide',ojos=1.25,look=(.9,-.5),mo='o',mop=1.4,cejas='pena',hl=(40,60),hr=(0,30),rot=-.12*q); toalla(c,330,1480,.55,-.12*q,1,math.sin(t*12)); vineta(c,'#2a0418',.4)
def s2(c,t,u,p): # ¿cuales visitas?
    m=habla(t,'v2'); cam(c,1.35+.12*p,620,1240,-.04); fondo(c,'bano',9); tamal(c,540,1740,h=640,w=470,legs=0,eye='open',ojos=1.25,look=(.7*math.sin(u*9)*(u<.3),-.2),mo='open' if m else 'flat',mop=.35+.7*m,cejas='alza',hl=(-40,-60),hr=(110,-330-14*math.sin(t*9))); toalla(c,872,1150-14*math.sin(t*9),.62,.05*math.sin(t*9),1); vineta(c,'#02202a',.45)
def s3(c,t,u,p): # telaraña y calendario
    q=ss(rg(u,0,.3)); cam(c,1.12+.12*p,540,1000,.02*math.sin(u)); fondo(c,'bano',8); tinte(c,'#6b5a3a',.55); luz(c,700,700,700,'#ffe9b0',.4,'suma'); riel(c,720,560,420); toalla(c,720,560,1.35,.015*math.sin(t*3),0,.1,1)
    y=mix(560,760,back(rg(u,.5,.9))); line(c,[(600,560),(600,y)],5,'#ffffff'); el(c,600,y+24,30,28); fs(c,'#5a3a8a',9); [line(c,[(600+z*24,y+20+j*10),(600+z*50,y+4+j*18),(600+z*56,y+30+j*18)],6) for z in(-1,1) for j in range(3)]; [(el(c,600+z*11,y+20,8,9),fs(c,'#ffffff',4),el(c,600+z*11,y+22,3,4),fs(c,INK,0)) for z in(-1,1)]
    c.save(); c.translate(275,mix(-200,640,back(rg(u,.12,.45)))); c.rotate(-.07+.03*math.sin(t*4)); caja(c,-190,-60,380,400,18,'#fffaf0',13); caja(c,-190,-60,380,110,18,'#e0243f',12); [(el(c,z*100,-60,16,26),fs(c,'#dfe6f2',8)) for z in(-1,1)]; text(c,'2009',0,205,140,INK); c.restore()
    tamal(c,250,1760,h=450,w=335,eye='tired' if u>1.3 else 'wide',ojos=1.15,look=(.8,-.9),mo='flat',cejas='alza',hl=(-10,60),hr=(70,-120)); r=random.Random(4)
    for i in range(16): x=(r.uniform(0,1080)+30*math.sin(t+i)); el(c,x,(r.uniform(200,1700)+t*60)%1700,5,5); c.set_source_rgba(1,1,1,.5); c.fill()
    vineta(c,'#1a1005',.5)
def s4(c,t,u,p): # din don
    for q,fn in enumerate((lambda:tia(c,540,1740,2.7,look=(1,0) if u>.1 else (0,0),mo='o',mop=1.1,cejas='alza',hl=(-10,60),hr=(10,60)),lambda:tamal(c,540,1740,h=640,w=465,legs=0,eye='wide',ojos=1.3,look=(1,0) if u>.16 else (0,0),mo='o',mop=1.2,cejas='alza',hl=(0,60),hr=(0,60)))):
        c.save(); c.rectangle(0,960*q,1080,960); c.clip(); rafaga(c,540,480+960*q,('#ff5a8a','#19a5b5')[q],('#ff7ba3','#35c0cf')[q],t,14,.25); c.translate(540,480+960*q); z=.80+.05*p; c.scale(z,z); c.translate(-540,-(1330 if q==0 else 1130)); fn(); c.restore()
    line(c,[(-20,960),(1100,960)],20,'#ffffff')
    if u>.02:
        k=u%.42; letrero(c,'¡DIN!' if u<.42 else '¡DON!',540,1010,250,.5 if k>.3 else k+.12,-.07 if u<.42 else .06,'#ffd23c',0)
def s5(c,t,u,p): # montaje: a dejarla perfecta
    k=min(2,int(u/(DUR5/3))); v=u-k*DUR5/3; st=math.sin(t*26)
    if k==0: # corre
        cam(c,1.06,540,1050,0,0,10*abs(st)); fondo(c,'bano',12); x=mix(-150,1150,rg(v,0,DUR5/3)); tia(c,x,1640-20*abs(st),2.0,look=(1,0),mo='dientes',cejas='alza',step=st,hl=(-120,-90),hr=(140,-100)); toalla(c,x+330,1290,.62,.5+.2*st,1,1.4*st); vel(c,t,18,.6)
    if k==1: # plancha con vapor
        cam(c,1.15+.1*v,540,1100,0,tem(t,5),0); rafaga(c,540,1100,'#a06bff','#b98bff',t,16,.8); caja(c,60,1420,960,90,40,'#ffffff',13); c.save(); c.translate(540,1420); c.scale(1.7,.5); toalla(c,0,-430,1,0,0); c.restore(); x=620+190*math.sin(v*17); c.save(); c.translate(x,1300); p_=lambda:(c.move_to(-170,60),c.curve_to(-150,-60,60,-90,190,60),c.close_path()); p_(); fs(c,'#3c8bff',0); vol(c,p_,0,0,180,.5,.3); p_(); fs(c,None,13); caja(c,-90,-130,170,50,24,'#ff4f33',12); c.restore(); [ (el(c,x-120+i*70,1230-((v*900+i*90)%420),40+i*6,40+i*6),c.set_source_rgba(1,1,1,.6),c.fill()) for i in range(5)]
        tamal(c,170,1880,h=520,w=390,legs=0,eye='apretados',mo='dientes',hl=(-10,40),hr=(120,-150))
    if k==2: # perfecta
        cam(c,1.0+.12*back(rg(v,0,.2)),540,1000); fondo(c,'bano',9); luz(c,540,900,900,'#ffe9a8',.8,'suma'); riel(c,540,560,480); toalla(c,540,560,1.6); [ chispa_(c,190+((i*283)%720),520+((i*197)%760),46*math.sin(math.pi*((t*1.6+i*.31)%1))) for i in range(9)]; tamal(c,200,1840,h=430,w=315,legs=0,eye='brillo',look=(.6,-.6),mo='smile',hl=(0,60),hr=(40,-150)); tia(c,860,1840,1.5,look=(-.6,-.8),mo='smile',hl=(-40,-150),hr=(10,60))
    vineta(c,'#1b0a20',.35)
def chispa_(c,x,y,r):
    if r<2: return
    c.move_to(x,y-r)
    for a,b in(((1,0)),((0,1)),((-1,0)),((0,-1))): c.curve_to(x,y,x,y,x+a*r,y+b*r)
    c.close_path(); c.set_source_rgba(1,1,1,.95); c.fill()
def tio(c,x,y,k,**a): c.save(); c.translate(x,y); c.scale(k,k); jarrito(c,0,0,**a); c.restore()
def s6(c,t,u,p): # la visita: el tio con las manos mojadas
    m=habla(t,'v3'); cam(c,1.05+.10*p,540,1080); fondo(c,'bano',6); riel(c,250,600,340); toalla(c,250,600,1.0,.01*math.sin(t*5)); luz(c,250,820,430,'#ffe08a',.6,'suma'); st=8*math.sin(t*30); tio(c,660,1650,2.15,look=(-.7 if u>.45 else 0,-.4 if u>.45 else .2),eye='open',mo='open' if m else 'smile',mop=.4+.7*m,hl=(-90,-150+st),hr=(70,-150-st)); mojadas(c,t,150,1000); mojadas(c,t+.3,1010,1000)
    tamal(c,170,1890,h=400,w=300,legs=0,eye='wide',ojos=1.25,look=(.8,-.7),mo='dientes',cejas='pena',hl=(20,-60),hr=(-20,-60)); vineta(c,'#02202a',.4)
def s7(c,t,u,p): # ¡con el pantalon!
    m=habla(t,'v4'); g=1-rg(u,0,.7); cam(c,1.0+.12*p,540,960,0,tem(t,16*g),tem(t+2,16*g)); rafaga(c,540,900,'#ff7a1e','#ffae3c',t,18,1); tia(c,540,1700,3.0,look=(0,.3),mo='open' if m else 'flat',mop=.6+1.1*m,cejas='enojo',hl=(-60,-170),hr=(60,-170)); vineta(c,'#3a1000',.45); c.identity_matrix(); vel(c,t)
def s8(c,t,u,p): # otra vez en su altar
    q=ss(rg(u,0,1.5)); cam(c,1.28-.26*q,mix(640,540,q),mix(1120,960,q)); altar(c,t); laser(c,t,ss(rg(u,.35,.9))); y=1910
    tio(c,205,y,1.1,eye='open',look=(.7,-.5),mo='sad',hl=(20,30+8*math.sin(t*18)),hr=(-20,30-8*math.sin(t*18))); el(c,205,y-85,46,30); c.set_source_rgba(.1,.3,.6,.4); c.fill(); tamal(c,885,y,h=360,w=275,eye='tired',look=(-.7,-.4),mo='flat',hl=(-40,-50),hr=(-10,50)); vineta(c,'#05021a',.55)
hb=I['v1']-.06; DUR5=None
AR={'A':[(0,a1,''),(F['h1']+.08,a2,'')],'B':[(0,b1,''),(F['h1']+.12-.05,b2,'')],'C':[(0,c1,''),(1.5,c2,''),(2.35,c1,'')]}[VAR]
c5=I['n2']+.62; c6=I['v3']-.12; DUR5=c6-c5
PL=AR+[(hb,s1,'w'),(I['v2']-.08,s2,''),(I['n1']-.05,s3,''),(F['n1']+.12,s4,''),(c5,s5,''),(c6,s6,'w'),(I['v4']-.05,s7,''),(I['n3']-.15,s8,'')]
# mientras el narrador dice 'y justo ese dia... tocaron' siguen las dos caras quietas
CT,frame=montar(PL,FIN,SUB); N=len(AR)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.18 if i in('h1','v4','v1') else 1.1) for i in I]; [m.woosh(CT[k],.26) for k,x in enumerate(PL) if x[2]=='w']
    def alarma(a,b): 
        x=a
        while x<b-.1: m.e(x,s.sl(620,980,.17,'saw'),.07); m.e(x+.18,s.sl(980,620,.17,'saw'),.07); x+=.36
    if VAR=='A': m.golpe(0,1.6); m.metales(0,(38,45,51),.8,.10); m.golpe(CT[1],.9); m.pizz(CT[1],hb,(50,53,56,53),.10,.13); m.e(CT[1]+.3,s.sl(900,500,.2),.12)
    if VAR=='B':
        m.m(0,s.colchon(38,CT[1]+.3),.12); m.pizz(.05,CT[1],(50,53,57,56),.12,.16); [m.e(.1+j*.42,s.sl(2400,2300,.05),.05) for j in range(5)]; m.e(CT[1]+.02,s.sl(1500,420,.27),.14); m.golpe(CT[1]+.3,1.5); alarma(CT[1]+.3,hb+.4)
    if VAR=='C':
        m.golpe(0,1.3)
        for j in range(int(hb/.13)): m.e(j*.13,s.kick(),.30); m.e(j*.13+.065,s.noise(.04,[2500,7000],'band',50),.10)
        m.pizz(0,hb,(62,65,69,65,62,60,57,60),.10,.13); m.metales(1.5,(50,53,56),.5,.08); alarma(0,hb)
    m.golpe(hb+.05,1.5); m.metales(hb+.05,(41,47,53),.6,.09); m.e(hb,s.noise(.25,[2000,8000],'band',9),.22)
    a=I['v2']; m.m(F['v2']+.02,s.mar(76,.2),.18); k3=CT[N+2]; [m.m(k3,s.colchon(n,CT[N+3]-k3),.075) for n in(57,60,64)]; [m.e(k3+.6+j*.5,s.noise(.02,[3000,8000],'band',60),.12) for j in range(3)]; m.golpe(k3+.4,.7)
    d=CT[N+3]; [ (m.e(d+z,s.box(n,1.4),.34)) for z,n in((.02,76),(.44,72))]; m.latido(d+.95,c5,.42)
    m.golpe(c5,1); w=DUR5/3; m.pizz(c5,c6,(64,67,71,72,74,76,79,83),.12,.09); m.e(c5+w,s.noise(w,[3000,9000],'band',3),.22); m.cristal(c5+2*w,(76,79,84,88,91),.13)
    [m.m(c6,s.mar(n,.3),.10) for n in(55,59,62)]; m.golpe(I['v4']-.03,1.6); m.metales(I['v4']-.03,(43,49,55),.7,.10)
    e=CT[-2]; m.m(e,s.colchon(38,FIN-e),.12); m.pizz(e+.1,FIN-.1,(50,53,57,56),.11,.16); m.e(e+.4,s.sl(300,1500,.3),.08); m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,f'/tmp/toalla{VAR}.wav')
