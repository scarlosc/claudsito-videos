"El toper perdido, final: que pasaba con A, que pasaba con B y un solo desenlace. La tia venia por la tapa."
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from finales import *
import sonido as s
from guion import G
V,I,F,FIN=guion_voz(G,'/tmp/voz_topf.pkl'); SUB=trozos_sub(G,I,F,14)
def at(i,f): return I[i]+(F[i]-I[i])*f
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
def tia(c,x,y,k,**a): c.save(); c.translate(x,y); c.scale(k,k); concha(c,0,0,**a); c.restore()
def halo(c,x,y,t,a=.28,n=12):
    c.save(); c.translate(x,y); c.rotate(t*.3)
    for i in range(n): c.rotate(2*math.pi/n); c.move_to(0,0); c.line_to(-110,900); c.line_to(110,900); c.close_path(); c.set_source_rgba(1,.95,.65,a); c.fill()
    c.restore()
def bolsa(c,x,y,k=1,op=0):
    c.save(); c.translate(x,y); c.scale(k,k); c.new_sub_path(); c.arc(0,-150-30*op,74,math.pi,2*math.pi); c.set_line_width(30); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(14); c.set_source_rgba(*rgb('#5b1f96')); c.stroke()
    p=lambda:(c.move_to(-120,-150),c.line_to(-150,0),c.line_to(150,0),c.line_to(120,-150),c.close_path()); p(); fs(c,'#7a2bbf',0); vol(c,p,0,-70,150,.3,.35); p(); fs(c,None,12); el(c,0,-150,120,20+16*op); fs(c,'#2b0d4a',10); el(c,0,-78,17,17); fs(c,'#ffc93c',8); c.restore()
def abierto(c,x,y,k=1,rot=0): # el toper sagrado, sin tapa
    toper_tia(c,x,y,k,rot,False); c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); el(c,0,-118,112,22); fs(c,'#a3240f',10); c.restore()
_r=random.Random(8); TP=[(_r.uniform(-1,1),_r.uniform(.75,1.3),_r.uniform(0,6),_r.choice(PT+['#ffffff']),_r.uniform(0,.75)) for _ in range(47)]
def monton(c,y=1640):
    for i,(dx,vy,r,col,dl) in enumerate(TP): tapa(c,20+(i*139)%1060,y+(i*47)%260,r,col,1.2)
def chan(c,x,y,r,k): 
    for j in range(3): c.save(); c.push_group(); chancla(c,x+34*(j+1),y-46*(j+1),r-.35*(j+1),k*(1-.07*j)); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(.22-.06*j); c.restore()
    chancla(c,x,y,r,k)
def y1(c,t,u,p): # la tia en la puerta
    cam(c,1.04+.10*p,560,1060,0,tem(t,6*math.exp(-u*6))); fondo(c,'entrada',2); caja(c,205,205,670,1300,8,'#1b1030',15); lin(c,0,205,0,1500,((0,'#ffcf7a',1),(1,'#ff8a4a',1))); c.rectangle(221,221,638,1276); c.fill(); luz(c,540,900,620,'#fff0b0',.5,'suma')
    tia(c,575,1500,2.15,mo='smile',look=(-.5,.6),cejas='enojo',hl=(-10,-60),hr=(20,50)); caja(c,120,190,88,1330,6,'#b5622c',14); caja(c,872,190,88,1330,6,'#b5622c',14)
    piso(c,190,1640,150); tamal(c,190,1640,h=330,w=265,eye='wide',ojos=1.2,look=(.8,-.7),mo='dientes',cejas='pena',hl=(10,-90),hr=(-10,-90),rot=.02*tem(t,1)); vineta(c,'#0b0416',.5)
def y2(c,t,u,p): # manos vacias
    cam(c,1.5+.2*p,540,1190); fondo(c,'sala',9); tinte(c,'#7f86c8',.6); tamal(c,540,1600,h=480,w=350,legs=0,eye='wide',ojos=1.3,look=(.6*math.sin(t*6),.5),mo='onda',cejas='pena',hl=(-60,-30),hr=(60,-30))
    for k,(x,y) in enumerate(((360,1130),(715,1110),(340,1240))): gota(c,x,y+((t*140+k*50)%110),1)
    silueta_toper(c,540,900,.9,t); vineta(c,'#0b0416',.65,540,1190,260,780)
def y3(c,t,u,p): # A: vuela la chancla
    c.save(); cam(c,1.0+.08*p,540,1100); fondo(c,'sala',4); tinte(c,'#ff9d57',.65); piso(c,235,1570,200); piso(c,830,1570,190); q=rg(u,.45,1.1); tia(c,235,1570,1.2,mo='open',mop=.5+.5*abs(math.sin(t*14)),look=(.9,0),cejas='enojo',hr=(60,-190) if u<.5 else (120,-20),hl=(-40,40))
    tamal(c,840,1570,h=400 if u<.55 else 300,w=315 if u<.55 else 350,eye='open' if u<.45 else 'apretados',look=(-.9,-.2),mo='o' if u<.45 else 'onda',mop=.5,cejas='pena',hl=(5,-60) if u<.45 else (5,-130),hr=(-5,-60) if u<.45 else (-5,-130)); X=mix(350,1210,q); Y=mix(1230,1060,math.sin(q*3.14)*.8); chan(c,X,Y,.4+q*13,1.15); c.restore(); marca(c,t,u,'A','CONFIESAS')
def y4(c,t,u,p): # B: el igualito
    c.save(); cam(c,1.0+.08*p,540,1100); fondo(c,'sala',4); tinte(c,'#6fd8cc',.7); piso(c,240,1570,200); piso(c,830,1570,190); sn=math.sin(t*16); tia(c,250,1570,1.25,mo='flat',look=(.9,.1),cejas='enojo',hr=(110,-30),hl=(-40,40),rot=.04); tamal(c,830,1570,h=420,w=320,eye='open',shades=True,mo='smile',hl=(-80,-40),hr=(20,50)); toper_tia(c,560,1410,1.15,.02*sn); caja(c,600,1300,112,56,12,'#ffe07a',9); text(c,'$39',656,1343,44,INK)
    for j in range(3): q=(t*1.3+j/3)%1; c.new_path(); c.move_to(520-110*q,1250-30*j); c.curve_to(480-110*q,1215-30*j,450-110*q,1275-30*j,410-110*q,1235-30*j); c.set_line_width(11); c.set_source_rgba(1,1,1,.9*(1-q)); c.stroke()
    c.restore(); marca(c,t,u,'B','FINGES')
def y5(c,t,u,p): # no huele a mole
    m=habla(t,'v1'); c.save(); cam(c,1.05+.16*p,540,1130); fondo(c,'sala',10); tinte(c,'#6fd8cc',.55); tia(c,540,1560,2.25,mo='open' if m else 'flat',mop=1.1*m,look=(0,.7),cejas='enojo',hl=(110,40),hr=(-110,40)); toper_tia(c,540,1610,1.35,.03*math.sin(t*5)); vineta(c,'#022422',.65); c.restore(); esquina(c,'B')
def y6(c,t,u,p): # abre la bolsa
    o=ss(rg(u,.2,.8)); cam(c,1.05+.25*ss(p),560,1100); fondo(c,'sala',6); tinte(c,'#5a4a90',.75); luz(c,560,1250,620,'#ffe28a',.7*o,'suma'); tia(c,330,1560,1.75,mo='smile',look=(.8,.5),hr=(60,20),hl=(-20,50)); 
    if o>.1: halo(c,700,1300,t,.3*o)
    bolsa(c,700,1550,1.5,o); vineta(c,'#0b0416',.6)
def y7(c,t,u,p): # el toper, sin tapa
    q=back(rg(u,0,.35)); cam(c,1.05+.12*p,540,1020); rafaga(c,540,980,'#0f7f76','#17958a',t,14,.4); halo(c,540,980,t); abierto(c,540,1160-60*q,2.5,.03*math.sin(t*3))
    for k in range(7): a=k*.9+t*1.1; X=540+410*math.cos(a); Y=960+330*math.sin(a); line(c,[(X-20,Y),(X+20,Y)],9,'#ffffff'); line(c,[(X,Y-20),(X,Y+20)],9,'#ffffff')
def y8(c,t,u,p): # me lo regresaste
    m=habla(t,'v2'); cam(c,1.05+.12*p,540,1120); fondo(c,'sala',5); tinte(c,'#e6b06a',.3); piso(c,280,1560,260); piso(c,840,1560,190); tia(c,300,1560,1.75,mo='open' if m else 'smile',mop=1.1*m,look=(.9,-.1),hr=(80,-20),hl=(-30,40)); abierto(c,630,1385,.95,.03*math.sin(t*5)); tamal(c,860,1560,h=400,w=310,eye='wide' if p>.5 else 'open',look=(-.9,-.1),mo='o',mop=.5,cejas='alza',hl=(-20,40),hr=(20,40)); vineta(c,'#1b0a10',.4)
def y9(c,t,u,p): # a que vino
    cam(c,1.55+.2*p,540,1180,.03); fondo(c,'sala',9); tinte(c,'#8a93d0',.5); tamal(c,540,1590,h=480,w=350,legs=0,eye='open',ojos=1.15,look=(.5,-.7),mo='onda',cejas='alza',hl=(-30,60),hr=(-55,-60)); vineta(c,'#0b0416',.6,540,1180,280,820); c.identity_matrix()
    for j,(x,y) in enumerate(((250,560),(540,440),(835,560))): letrero(c,'?',x,y+12*math.sin(t*5+j),190,u,.1*(j-1),'#ffffff',.08*j)
def y10(c,t,u,p): # por la tapa
    m=habla(t,'v3'); q=ss(rg(u,0,.5)); cam(c,1.1+.35*q,540,1120); rafaga(c,540,1090,'#c22f7a','#e0488f',t,14,.12); tia(c,540,1580,2.2,mo='open' if m else 'smile',mop=.9*m,look=(0,0),cejas=None,hl=(-20,40),hr=(20,40)); vineta(c,'#22020f',.65)
def y11(c,t,u,p): # la tapa
    cam(c,1.75+.35*ss(p),540,1190); fondo(c,'sala',10); tinte(c,'#7f86c8',.75); tamal(c,540,1590,h=480,w=350,legs=0,eye='wide' if not .42<u<.5 else 'sleep',ojos=1.3,look=(0,0),mo='flat',hl=(-40,60),hr=(40,60)); vineta(c,'#0b0416',.8,540,1190,220,720)
def y12(c,t,u,p): # 47 tapas
    k=int(u*7); q=(u*7)%1; cam(c,1.02+.08*p,540,1090,0,tem(t,3)); fondo(c,'cocina',4); luz(c,540,900,620,'#fff0b0',.2,'suma'); monton(c,1580); tamal(c,540,1610,h=440,w=330,legs=0,eye='wide' if k%2 else 'apretados',look=(0,-.7),mo='dientes',cejas='enojo',hl=(-30,-150),hr=(30,-150),rot=.02*tem(t,1)); abierto(c,540,1040,1.6)
    col=(PT+['#ffffff'])[(k*5)%(len(PT)+1)]; w=(1.0,2.2,1.35,.8,1.9)[k%5]; tapa(c,540+(8 if k%2 else -8),838-90*(1-min(1,q*3)),.08*(-1)**k,col,w)
    if q>.4: 
        for a in(-1,1): line(c,[(700-46*a,800-46),(700+46*a,800+46)],40); line(c,[(700-46*a,800-46),(700+46*a,800+46)],22,ROJO)
    text(c,f'{min(47,int(rg(u,0,max(.5,CT[12]-CT[11]-.7))*47)+1)}/47',540,560,170,'#ffd23c',INK,28)
def masking(c,x,y,k,s_): 
    c.save(); c.translate(x,y); c.rotate(-.05); c.scale(k,k); w=270; c.move_to(-w,-62); 
    for i in range(5): c.line_to(w+(10 if i%2 else -8),-62+i*31)
    for i in range(5): c.line_to(-w-(10 if i%2 else -8),62-i*31)
    c.close_path(); fs(c,'#f2e6c2',9); text(c,s_,0,30,92,'#2b3f8a'); c.restore()
def fondo_toper(c,x,y,k): # visto por debajo
    c.save(); c.translate(x,y); c.scale(k,k); p=lambda:rr(c,-330,-230,660,460,90); p(); fs(c,'#ff4f33',0); vol(c,p,0,0,350,.35,.4,'#4a0c04'); p(); fs(c,None,15); rr(c,-270,-172,540,344,60); fs(c,None,9,'#b52c14'); c.restore()
def y13(c,t,u,p): # lo voltea
    r=mix(0,math.pi,ss(rg(u,.05,.5))); cam(c,1.05+.12*p,540,1060); fondo(c,'cocina',8); tinte(c,'#ffd9a0',.5); luz(c,540,1000,620,'#fff0b0',.35,'suma'); tamal(c,540,1640,h=480,w=350,legs=0,eye='open',look=(0,-.8),mo='o',mop=.5,cejas='alza',hl=(-20,-190),hr=(20,-190)); c.save(); c.translate(540,970); c.rotate(r); abierto(c,0,95,1.75); c.restore(); vineta(c,'#1b0a10',.5)
def y14(c,t,u,p): # el nombre
    cam(c,1.0+.22*ss(p),540,960); fondo(c,'cocina',10); tinte(c,'#ffd9a0',.6); fondo_toper(c,540,930,1.35); masking(c,540,930,1.22,'DE LA ABUELA'); vineta(c,'#1b0a10',.6,540,930,420,1100)
def y15(c,t,u,p): # la abuela
    m=habla(t,'v4'); fl=u<.10 or .18<u<.24; cam(c,1.12+.2*p,540,1090,0,tem(t,5*math.exp(-u*4))); fondo(c,'entrada',5); tinte(c,'#3a2f7a',.85); luz(c,540,900,700,'#b9a6ff',.55,'suma'); abuela(c,540,1570,1.6,ojo='open',look=(0,.1),mo='open' if m else 'flat',mop=.9*m,cejas='enojo',hl=(-40,40),hr=(40,40)); vineta(c,'#07031c',.8,540,1080,300,900)
    if fl: c.identity_matrix(); c.set_source_rgba(1,1,1,.75); c.paint()
CASAS=(('#ff8a4a','TÍA'),('#19b5a5','TÚ'),('#e0488f','VECINA'),('#7a5af0','PRIMO'))
def casa(c,x,y,col,n,k=1):
    c.save(); c.translate(x,y); c.scale(k,k); caja(c,-150,-230,300,230,10,col,13); c.move_to(-190,-222); c.line_to(0,-370); c.line_to(190,-222); c.close_path(); fs(c,'#8a3b1c',13); caja(c,-38,-130,76,130,8,'#5b2f12',10); text(c,n,0,-158,54,'#ffffff',INK,10); c.restore()
def y16(c,t,u,p): # cambia de casa
    cam(c,1.0+.05*p,540,1050); fondo(c,'cielo'); P=((250,930),(830,1010),(250,1330),(830,1390)); c.rectangle(-300,1380,1700,900); fs(c,'#2f7a4a',12,'#123018')
    for a,b in zip(P,P[1:]): 
        c.set_dash([26,22],0); c.move_to(a[0],a[1]-120); c.curve_to((a[0]+b[0])/2,a[1]-420,(a[0]+b[0])/2,b[1]-420,b[0],b[1]-120); c.set_line_width(10); c.set_source_rgba(1,1,1,.55); c.stroke(); c.set_dash([])
    for (x,y),(col,n) in zip(P,CASAS): casa(c,x,y,col,n,.95)
    v=min(2.999,u*3/max(.5,(CT[16]-CT[15])*.82)); i=int(v); q=ss(v-i); a,b=P[i],P[i+1]; x=mix(a[0],b[0],q); y=mix(a[1],b[1],q)-200-260*math.sin(q*math.pi); luz(c,x,y-50,220,'#ffe9a0',.5,'suma'); abierto(c,x,y,1.0,.3*math.sin(q*6)); vineta(c,'#07031c',.4)
def y17(c,t,u,p): # la chancla se hereda
    st=math.sin(t*15); cam(c,1.0+.06*p,540,1080,0,0,10*abs(st)); c.save(); c.translate(-((t*520)%900)*.0,0); fondo(c,'patio' if 0 else 'sala',5); c.restore(); tinte(c,'#ffd9a0',.35)
    for k in range(6): X=((k*260-t*900)%1500)-200; line(c,[(X,1000+k*90),(X+190,1000+k*90)],10,'#ffffff')
    x=mix(40,150,p); piso(c,x+170,1570,220); piso(c,x+640,1570,200); abuela(c,x+170,1570-14*abs(st),1.12,ojo='open',look=(.9,0),mo='open',mop=.8,cejas='enojo',rot=.10,hl=(-60,20),hr=(60,-210)); chancla(c,x+510,1050-14*abs(st),.4+.25*st,1.0)
    tia(c,x+680,1570-18*abs(math.cos(t*15)),1.25,mo='open',mop=1.2,look=(-.9,-.1),cejas='pena',rot=.12,step=st,hl=(-30,-130),hr=(40,-120))
def y18(c,t,u,p): # le toca a el tambien
    h=.62; g=u>h; cam(c,1.12+.12*rg(u,0,h)+(.10*math.exp(-(u-h)*7) if g else 0),540,1130,0,tem(t,12*math.exp(-(u-h)*6)) if g else 0); fondo(c,'sala',5); luz(c,540,1000,700,'#ffd27a',.25,'suma'); piso(c,540,1580,210)
    tamal(c,540,1580,h=440 if not g else 400,w=335,eye='happy' if not g else 'apretados',mo='smile' if not g else 'onda',hl=(-50,-30),hr=(50,-30),rot=0 if not g else .10); abierto(c,540,1560,1.1)
    if u>h-.22 and not g: q=rg(u,h-.22,h); chan(c,mix(-150,410,q),mix(620,1130,q),q*7,1.1)
    if g: q=u-h; chancla(c,430-190*q,1080-330*q+760*q*q,7+q*5,1.1); [line(c,[(455+130*math.cos(a),1150+130*math.sin(a)),(455+205*math.cos(a),1150+205*math.sin(a))],16,'#ffffff') for a in [k*.78 for k in range(8)] if q<.22]
PL=[(0,y1,''),(at('a1',.62),y2,''),(I['b1']-.12,y3,'w'),(I['b2']-.12,y4,'w'),(I['v1']-.12,y5,''),(I['c1']-.14,y6,'w'),(at('c1',.80),y7,''),(I['v2']-.12,y8,'w'),(I['c2']-.12,y9,''),(I['v3']-.12,y10,''),(F['v3']+.06,y11,''),(I['d1']-.12,y12,'w'),(I['e1']-.14,y13,'w'),(at('e1',.55),y14,''),(I['v4']-.14,y15,''),(I['f1']-.14,y16,'w'),(I['f2']-.14,y17,'w'),(F['f2']+.12,y18,'w')]
CT,frame0=montar(PL,FIN,SUB)
def frame(c,t): frame0(c,t); rotulo(c,t,'EL TÓPER: FINAL')
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.1) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']
    m.golpe(0,1.3); m.metales(.02,(50,53,57),.7,.07); m.golpe(CT[1],.8); m.pizz(CT[1]+.1,CT[2],(57,60,63,60),.09,.22)
    m.pizz(CT[2],CT[3],(62,65,69,65),.08,.2); m.e(CT[2]+.45,s.sl(300,1500,.55),.14); m.e(CT[2]+1.02,s.noise(.12,500,'low',26),1.5); m.pizz(CT[3],CT[4],(64,67,71,67),.08,.2)
    for j in range(3): m.e(CT[3]+.35+j*.26,s.noise(.12,[1200,4200],'band',14),.3)
    m.golpe(CT[4],.8); m.e(F['v1']+.06,s.mar(57,.3),.25)
    for n in(57,60,64): m.m(CT[5],s.colchon(n,CT[7]-CT[5]+.2),.06)
    m.cristal(CT[6]+.02,(72,76,79,84,88,91),.12); m.golpe(CT[6],.7); m.pizz(CT[7],CT[8],(60,64,67,64),.09,.2)
    for j,n in enumerate((69,72,75)): m.e(CT[8]+.08*j,s.box(n+12,.9),.10)
    m.golpe(CT[9],1.0); m.m(CT[9],s.colchon(45,1.6),.08); m.golpe(CT[10],1.5); m.metales(CT[10],(49,55,58),.5,.08)
    x=CT[11]; j=0
    while x<CT[12]-.15: m.e(x+.05,s.mar(70+(j*5)%14,.12),.24); m.e(x+.10,s.sl(210,150,.05,'saw'),.05); x+=1/7; j+=1
    x=CT[11]
    while x<CT[12]-.1: m.m(x,s.tuba((45,52)[int((x-CT[11])/.29)%2],.2),.14); x+=.29
    a,b=CT[12],CT[14]
    for n in(57,60,65): m.m(a,s.colchon(n,b-a+.2),.065)
    for j,n in enumerate((76,72,77,76,72,69,72)):
        if a+j*.45<b-.2: m.m(a+.1+j*.45,s.box(n,1.5),.09)
    m.e(CT[14],s.noise(1.3,[60,700],'band',2.2),1.0); m.golpe(CT[14],1.7); m.metales(CT[14],(45,51,57),.8,.09)
    q=.2; sq=[(72,1),(76,1),(79,1),(76,1),(74,1),(77,1),(81,1),(77,1),(79,1),(83,1),(86,1),(83,1),(84,2),(79,2)]
    m.melodia(CT[15],q,sq[:int((CT[16]-CT[15])/q)],lambda n,d:s.box(n,1.0),.09)
    for j in range(3): m.e(CT[15]+.05+j*(CT[16]-CT[15])*.82/3,s.sl(300,620,.22),.12)
    x=CT[16]; j=0
    while x<CT[17]-.02: m.m(x,s.tuba((48,55)[j%2],.16),.17); m.m(x+.1,s.mar((79,76,74,72)[j%4],.12),.13); m.e(x+.1,s.snare(),.10); x+=.2; j+=1
    for j,n in enumerate((72,76,79)): m.m(CT[17]+.06+j*.13,s.box(n,.8),.10)
    h=CT[17]+.62; m.e(h-.25,s.sl(400,1600,.25),.12); m.e(h,s.noise(.14,900,'low',22),1.9); m.golpe(h,.9); m.risa(h+.2)
    m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/tf.wav')
