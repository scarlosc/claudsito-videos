"Dato curioso: te tragaron vivo. Seis segundos reales por dentro del tio, estomago, moco y eructo. Termina donde empieza."
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from familia import *
import sonido as s
from guion import G
V=guion_voz(G,'/tmp/voz_tr.pkl')[0]; L={i:len(V[i])/44100 for i in V}
K0=L['a1']+.28; I={'a1':.03,'a2':K0+.05}; I['b1']=max(K0+2.35,I['a2']+L['a2']+.1); I['b2']=I['b1']+L['b1']+.12; KF=max(K0+6,I['b2']+L['b2']+.1); I['c1']=KF+.3; I['c2']=I['c1']+L['c1']+.15; ER=I['c2']+L['c2']+.75; I['v1']=ER+1.05; I['e1']=I['v1']+L['v1']+.2
F={i:I[i]+L[i] for i in I}; FIN=math.ceil((F['e1']+.75)*30)/30; SUB=trozos_sub(G,I,F,14)
def at(i,f): return I[i]+(F[i]-I[i])*f
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
def yo(c,x,y,k,**a): c.save(); c.translate(x,y); c.scale(k,k); c.rotate(a.pop('rot',0)); tamal(c,0,0,**{**dict(h=440,w=320,legs=0),**a}); c.restore()
def tio(c,x,y,k=1,**a): c.save(); c.translate(x,y); c.scale(k,k); c.rotate(a.pop('rot',0)); jarrito(c,0,0,**a); c.restore()
CA,CB,CO='#d8486a','#a12348','#4a0a22'
def diente(c,x,y,w,h,arr=True):
    c.save(); c.translate(x,y); c.scale(1,1 if arr else -1); p=lambda:(c.move_to(-w/2,-60),c.line_to(-w/2,h*.55),c.curve_to(-w/2,h*1.08,w/2,h*1.08,w/2,h*.55),c.line_to(w/2,-60),c.close_path()); p(); fs(c,'#fffbe9',0); vol(c,p,0,h*.4,w*.95,.3,.3,'#7a5a20'); p(); fs(c,None,12); c.restore()
def boca(c,t,ap,dentro,cy=960):
    "vista desde adentro de la boca hacia afuera; ap 0 cerrada..1 abierta; dentro() se dibuja entre los dientes y la lengua"
    c.set_source_rgba(*rgb('#5a0f2a')); c.paint(); A=mix(40,470,ap)
    c.save(); el(c,540,cy,520,A+30); c.clip(); lin(c,0,cy-500,0,cy+500,((0,'#bff0ff',1),(1,'#fff2b8',1))); c.paint(); luz(c,540,cy,560,'#ffffff',.8,'suma'); c.restore()
    N=7
    def fila(arr):
        g=-1 if arr else 1; b=cy+g*A
        q=lambda:(c.move_to(-500,b+g*20),c.curve_to(100,b+g*150-g*230,980,b+g*150-g*230,1580,b+g*20),c.line_to(1580,cy+g*2200),c.line_to(-500,cy+g*2200),c.close_path())
        for i in range(N):
            u=(i-(N-1)/2)/((N-1)/2); w=182-34*abs(u); diente(c,540+u*560,b-g*52+g*110*u*u,w,(205-55*abs(u)),arr)
        q(); fs(c,CA,0); c.save(); q(); c.clip(); lin(c,0,b,0,b+g*900,((0,'#ff8fa6',.7),(.25,'#ff8fa6',0),(1,'#3a0418',.85))); c.paint()
        if arr: [ (c.move_to(-200,b-190-j*150),c.curve_to(200,b-330-j*150,880,b-330-j*150,1280,b-190-j*150),c.set_line_width(16),c.set_source_rgba(*rgb(CB,.8)),c.stroke()) for j in range(5)]
        c.restore(); q(); fs(c,None,14)
    fila(False); lp=lambda:(c.move_to(60,2300),c.curve_to(-60,1700,140,1400+30*math.sin(t*9),540,1400+30*math.sin(t*9)),c.curve_to(940,1400+30*math.sin(t*9),1140,1700,1020,2300),c.close_path()); lp(); fs(c,'#ff7f9c',0); vol(c,lp,540,1800,560,.3,.4,'#5a0a20'); lp(); fs(c,None,14); r=random.Random(3); [(el(c,r.uniform(200,880),r.uniform(1560,2000),12,8),c.set_source_rgba(*rgb('#d84a70',.7)),c.fill()) for _ in range(34)]
    dentro(); fila(True)
def tunel(c,t,v=1.5,cx=540,cy=960,tw=0):
    "garganta en primera persona: anillos que vienen hacia la camara"
    c.set_source_rgba(*rgb('#1c0310')); c.paint(); N=9
    for j in range(N,-1,-1):
        z=(j-(t*v)%1); k=2.6*math.exp(-z*.42); a=cx+90*math.sin((z+math.floor(t*v))*.6*0+t*1.3+z*.5)*(1-k/2.6 if k<2.6 else 0); b=cy+70*math.cos(t*1.1+z*.5)*(1-k/2.6 if k<2.6 else 0); n=j+math.floor(t*v)
        sh=cl(k/1.8); col='#%02x%02x%02x'%tuple(int(mix(p,q,sh)) for p,q in zip((60,8,32),((214,72,106) if n%2 else (184,48,88))))
        c.save(); c.translate(a,b); c.rotate(.05*math.sin(n)); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.rectangle(-3000,-3000,6000,6000); c.new_sub_path()
        [c.line_to((560*k+26*k*math.sin(i*1.047*1.0+n))*math.cos(i*math.pi/18),(600*k+30*k*math.sin(i*math.pi/18*5+n))*math.sin(i*math.pi/18)) for i in range(36)]; c.close_path(); fs(c,col,max(2,13*min(1,k))); c.set_fill_rule(C.FILL_RULE_WINDING); c.restore()
def conteo(c,t):
    r=max(0,KF-t); D_=KF-K0; n=min(6,math.ceil(r/D_*6)); u=(D_/6)-((r%(D_/6)) or D_/6); c.save(); c.identity_matrix(); c.translate(540,330); el(c,0,0,128,128); fs(c,'#ffffff',14); c.new_sub_path(); c.arc(0,0,106,-math.pi/2,-math.pi/2+2*math.pi*r/D_); c.set_line_width(24); c.set_source_rgba(*rgb(ROJO)); c.stroke(); k=1+.35*(1-rg(u,0,.2)); c.scale(k,k); text(c,str(n),0,56,160,INK); c.restore()
def lineas(c,t,n=22,a=.35):
    r=random.Random(int(t*15)); c.save(); c.translate(540,960)
    for _ in range(n): g=r.uniform(0,6.28); d=r.uniform(620,900); line(c,[(d*math.cos(g),d*math.sin(g)),((d+260)*math.cos(g),(d+260)*math.sin(g))],r.uniform(6,14),'#ffd0da')
    c.restore()
# ---- planos
def z1(c,t,u,p): # los dientes se cierran, Claudsito se agarra
    m=[(0,.95),(.28,.55),(.42,.88),(.75,.42),(.92,.75),(L['a1']+.28,.0)]; ap=0
    for (a,x),(b,y) in zip(m,m[1:]):
        if a<=u<=b: ap=mix(x,y,ss(rg(u,a,b)))
    cam(c,1.0+.16*p,540,1000,.012*tem(t,1),tem(t,9),tem(t+1,7)); q=ss(rg(u,m[-1][0]-.35,m[-1][0]))
    boca(c,t,max(.02,ap),lambda:(luz(c,540,1150,520,'#ffe0b0',.35,'suma'),yo(c,540,1590+60*q,1.75,eye='wide',ojos=1.35,look=(.25*math.sin(t*20),-.5),mo='open',mop=1.9,cejas='pena',hl=(-150,-190),hr=(150,-190),wig=math.sin(t*25))))
    vineta(c,'#1c0310',.6)
def z2(c,t,u,p): # resbala por la garganta
    cam(c,1+.1*p,540,960,.10*math.sin(t*3)); tunel(c,t,2.6); lineas(c,t); k=mix(1.75,1.2,ss(rg(u,0,.6))); c.save(); c.translate(540+60*math.sin(t*4),1000); c.rotate(.5*math.sin(t*3.2)); yo(c,0,300*k*.9,k,eye='wide',ojos=1.35,look=(0,.9),mo='open',mop=1.8,cejas='pena',hl=(-110,-170+40*math.sin(t*22)),hr=(110,-170-40*math.sin(t*22)),wig=2*math.sin(t*25)); c.restore(); vineta(c,'#1c0310',.7); conteo(c,t)
def tubo(c,t,yc,cx=540,w=300,ap=.36,desf=False):
    "corte del esofago: se cierra justo arriba de yc"
    def e(y): return w*(1-(1-ap)*math.exp(-((y-(yc-330))/150)**2))*(1+.16*math.exp(-((y-yc)/230)**2))
    c.set_source_rgba(*rgb(CB)); c.paint(); [ (c.move_to(-200,y),c.curve_to(200,y+30,880,y+30,1280,y),c.set_line_width(10),c.set_source_rgba(*rgb('#7a1436',.7)),c.stroke()) for y in range(-200,2300,90)]
    def P():
        ys=list(range(-300,2400,40)); c.move_to(cx-e(ys[0]),ys[0]); [c.line_to(cx-e(y)+7*math.sin(y*.03),y) for y in ys]; [c.line_to(cx+e(y)-7*math.sin(y*.03+1),y) for y in reversed(ys)]; c.close_path()
    P(); c.set_line_width(110); c.set_source_rgba(*rgb(INK)); c.stroke(); P(); c.set_line_width(86); c.set_source_rgba(*rgb('#ff8fa6')); c.stroke(); P(); fs(c,'#3a0820',12); return e
def z3(c,t,u,p): # el musculo lo empuja
    q=(u*1.9)%1; yc=1020+90*ss(rg(q,0,.45))-90*ss(rg(q,.55,1)); cam(c,1.12+.1*p,540,1040); e=tubo(c,t,yc,ap=.30-.08*math.sin(q*6.28)); luz(c,540,1100,500,'#ffb0b8',.3,'suma')
    for k in(-1,1):
        x=540+k*(e(yc-330)+150); f=20*math.sin(q*6.28); c.save(); c.translate(x-k*f,yc-330); c.scale(-k,1); c.move_to(-110,-46); c.line_to(20,-46); c.line_to(20,-100); c.line_to(130,0); c.line_to(20,100); c.line_to(20,46); c.line_to(-110,46); c.close_path(); fs(c,'#ffd23c',13); c.restore()
    yo(c,540,yc+330,1.45,sq=.10*math.sin(q*6.28),eye='apretados' if q<.5 else 'wide',ojos=1.3,look=(0,.8),mo='dientes',cejas='enojo',hl=(-40,60),hr=(40,60)); vineta(c,'#1c0310',.55); conteo(c,t)
def z4(c,t,u,p): # el tio de cabeza, radiografia
    cam(c,1.02+.08*p,540,1080,0,tem(t,3)); fondo(c,'sala',4); c.save(); c.translate(540,1070); c.rotate(math.pi+.05*math.sin(t*7)); c.translate(0,560); tio(c,0,0,2.7,eye='wide',look=(math.sin(t*5)*.6,-.3),mo='flat',hl=(-30,-120),hr=(30,-120),step=math.sin(t*14)); c.restore()
    c.save(); c.translate(540,850); c.scale(.92,.9); el(c,0,0,250,205); fs(c,'#0b2a4a',18,'#ffffff'); el(c,0,0,250,205); c.set_line_width(8); c.set_source_rgba(*rgb(INK)); c.stroke(); el(c,0,0,240,196); c.clip(); luz(c,0,0,260,'#5fd0ff',.55,'suma'); [line(c,[(k*88+8*math.sin(j),-240+j*48),(k*88-8*math.sin(j),-192+j*48)],15,'#a8ecff') for k in(-1,1) for j in range(11)]; q=(u*.75)%1; yo(c,0,320-230*q,.78,eye='wide',ojos=1.3,look=(0,-.9),mo='o',mop=1.2,cejas='pena',hl=(-10,-60),hr=(10,-60)); c.restore()
    for j in range(3): y=1230-((t*180+j*90)%270); line(c,[(850,y+40),(900,y),(950,y+40)][0:1]+[(900,y),],16) if 0 else (c.move_to(850,y+44),c.line_to(900,y),c.line_to(950,y+44),c.set_line_width(34),c.set_source_rgba(*rgb(INK)),c.stroke_preserve(),c.set_line_width(16),c.set_source_rgba(*rgb('#ffd23c')),c.stroke())
    vineta(c,'#0a1a2a',.45); conteo(c,t)
def estomago(c,t,rojo=0):
    c.set_source_rgba(*rgb('#c23a62')); c.paint(); luz(c,540,500,900,'#ff9ab0',.5,'suma')
    for j in range(8): y=-150+j*170; c.move_to(-300,y); c.curve_to(100,y+190+20*math.sin(t*2+j),420,y-120,700,y+70); c.curve_to(900,y+190,1150,y-30,1400,y+60); c.set_line_width(56); c.set_source_rgba(*rgb('#8f1c44',.75)); c.stroke_preserve(); c.set_line_width(20); c.set_source_rgba(*rgb('#ff8fa6',.55)); c.stroke()
    if rojo: tinte(c,'#ff5a4a',rojo)
def acido(c,t,y=1330,a=18):
    for dy,col in((0,'#7ed321'),(60,'#5cb512'),(190,'#418a0a')): ola(c,y+dy,t+dy,col,a,12 if dy==0 else 0)
    for k in range(12): q=(t*.7+k*.083)%1; r=(14+16*(k%3))*(1-.2*q); el(c,(k*263)%1080,y+420-400*q,r,r); c.set_source_rgba(*rgb('#d8ff7a',.85)); c.fill_preserve(); c.set_line_width(6); c.set_source_rgba(*rgb('#2f6a08')); c.stroke()
def ola(c,y,t,col,a,lw):
    c.move_to(-300,y); [c.line_to(-300+i*50,y+a*math.sin(i*.8+t*4)) for i in range(36)]; c.line_to(1500,2500); c.line_to(-300,2500); c.close_path(); fs(c,col,lw)
def totopo(c,x,y,k,r):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(k,k); p=lambda:(c.move_to(-240,0),c.curve_to(-120,-36,120,-36,240,0),c.curve_to(120,90,-120,90,-240,0),c.close_path()); p(); fs(c,'#f0b440',0); vol(c,p,0,20,240,.35,.35); p(); fs(c,None,12); [(el(c,-140+j*70,18+(j%2)*18,9,6),fs(c,'#b9761a',0)) for j in range(5)]; c.restore()
def z5(c,t,u,p): # cae al acido; la cuchara se deshace
    f=rg(u,0,.28); cam(c,1.04+.12*p,540,1110,0,tem(t,12*(1-rg(u,.28,.7)) if u>.28 else 0)); estomago(c,t); b=12*math.sin(t*3); q=rg(u,.5,1.9)
    c.save(); c.translate(845,1180+90*q+b); c.rotate(.12); el(c,0,-150,62,88); fs(c,'#dfe6f0',12); el(c,-16,-172,16,34); fs(c,'#ffffff',0); line(c,[(0,-60),(0,300)],44); line(c,[(0,-60),(0,300)],22,'#cfd8e3')
    r=random.Random(5)
    for j in range(int(9*q)): el(c,r.uniform(-62,62),r.uniform(-230,-60),r.uniform(16,30),r.uniform(16,30)); fs(c,'#c23a62',8,'#7ed321')
    c.restore(); steam(c,845,1010,t*1.7,3)
    y=mix(300,1360,f*f)+b; yo(c,380,y,1.35,eye='wide',ojos=1.35,look=(.95,.1) if u>.6 else (0,.8),mo='open' if u<.6 else 'dientes',mop=1.6,cejas='pena',hl=(-60,-110) if u<.6 else (0,50),hr=(60,-110) if u<.6 else (0,50),rot=.05*math.sin(t*3)+(1-f)*.6); 
    if u>.2: totopo(c,380,1352+b,1.15,.05*math.sin(t*3))
    acido(c,t,1385)
    if .26<u<.75: [gt(c,380+math.cos(a)*560*(u-.26),1330+math.sin(a)*760*(u-.26)+1300*(u-.26)**2,1.7) for a in(-2.7,-2.3,-1.9,-1.57,-1.2,-.8,-.4)]
    vineta(c,'#1c0310',.45)
def gt(c,x,y,k): c.save(); c.translate(x,y); el(c,0,0,17*k,20*k); fs(c,'#a6f03a',9); c.restore()
def z6(c,t,u,p): # acercamiento: gota de acido viene hacia el
    cam(c,1.55+.4*p,400,1010); estomago(c,t); b=12*math.sin(t*3); yo(c,380,1360+b,1.35,eye='wide',ojos=1.4,look=(.1+.5*math.sin(u*9),-.8),mo='onda',cejas='pena',hl=(0,50),hr=(0,50)); q=rg(u,.05,.8)**2; gt(c,392,mix(560,905,q),2.0 if q<1 else .01); gota(c,250,1090+80*p,1.1); acido(c,t,1385); vineta(c,'#1c0310',.55,400,1010,300,850)
MO='#b8e07a'
def z7(c,t,u,p): # forrado de moco: pegado a la pared
    e=back(rg(u,0,.3)); cam(c,1.06+.12*p,540,1090); estomago(c,t)
    def bor(x): return 700+sum(h*math.exp(-((x-a)/w)**2)*(1+.12*math.sin(t*2.4+a)) for a,h,w in((40,420,60),(190,170,55),(330,60,60),(560,40,120),(760,90,60),(905,210,55),(1060,470,60),(-120,200,80),(1220,200,80)))
    pr=lambda:(c.move_to(-300,-400),c.line_to(1400,-400),[c.line_to(1400-i*10,bor(1400-i*10)) for i in range(171)],c.close_path()); pr(); fs(c,MO,0); c.save(); pr(); c.clip(); lin(c,0,200,0,1100,((0,'#e6ffb0',.7),(.5,'#e6ffb0',0),(1,'#5a9a1e',.55))); c.paint(); [(el(c,x,y,r_,r_*.7),c.set_source_rgba(1,1,1,.55),c.fill()) for x,y,r_ in((170,560,34),(880,610,40),(930,560,16),(430,520,20),(690,600,26))]; c.restore(); pr(); fs(c,None,14,'#3f7a12')
    yo(c,540,1560+20*math.sin(t*5),1.5*(.8+.2*e),eye='apretados' if u<.9 else 'wide',ojos=1.3,look=(0,-.9),mo='onda' if u<.9 else 'sad',cejas='pena',hl=(-60,-170),hr=(60,-170),rot=.05*math.sin(t*4))
    for k in(-1,1): line(c,[(540+k*290,1100),(540+k*300,900),(540+k*250,780)],40,'#3f7a12'); line(c,[(540+k*290,1100),(540+k*300,900),(540+k*250,780)],20,MO)
    h=80*rg(u,.2,1.2); c.move_to(400,930); c.curve_to(430,880,650,880,690,930); c.curve_to(700,960+h,660,960+h,640,950); c.curve_to(600,930,480,930,460,965+h*.6); c.curve_to(440,985+h*.6,410,970,400,930); c.close_path(); c.set_source_rgba(*rgb(MO)); c.fill_preserve(); c.set_line_width(11); c.set_source_rgba(*rgb('#3f7a12')); c.stroke()
    vineta(c,'#1c2a08',.45)
def z8(c,t,u,p): # retumba
    f=math.sin(t*26)*.5+.5; cam(c,1.25+.35*p,540,1080,.02*tem(t,1),tem(t,24),tem(t+3,20)); estomago(c,t,.75*f+.01); acido(c,t*2.4,1385-260*p,46); yo(c,540,1500-300*p,1.4,eye='wide',ojos=1.45,look=(0,.95),mo='o',mop=1.7,cejas='pena',hl=(-110,-60),hr=(110,-60),wig=2*math.sin(t*30)); totopo(c,540,1490-300*p,1.2,.12*math.sin(t*20)); vineta(c,'#2a0208',.6)
def z9(c,t,u,p): # eructo: sale volando a camara
    q=rg(u,.04,.62); cam(c,1.08+.1*p,540,1060,0,tem(t,18*(1-p)),tem(t+2,14*(1-p))); rafaga(c,540,1200,'#b6e84a','#7ed321',t,18,.4); tio(c,540,1880,3.3,eye='apretados' if 0 else 'wide',look=(0,-.6),mo=None,hl=(-10,60),hr=(10,60)); el(c,540,1520,190,170); fs(c,'#8c2233',16); el(c,540,1590,120,66); fs(c,'#ff7f8a',0); [diente(c,540+k*62,1372,58,58) for k in(-1,0,1)]
    c.save(); c.translate(mix(540,560,q),mix(1500,900,back(q) if q<1 else 1)); c.rotate(7.5*q-.0); k=mix(.35,1.55,q); yo(c,0,300*k*.75,k,eye='wide',ojos=1.4,look=(0,0),mo='open',mop=1.9,hl=(-120,-120),hr=(120,-120)); c.restore()
    for a in range(14): z=a*.449+.2; d=200+(500+160*(a%4)+40*a)*rg(u,.03,.9); gt(c,540+d*math.cos(z)*.7,1500-abs(d*math.sin(z)),1.8)
    vineta(c,'#12300a',.35); c.identity_matrix(); letrero(c,'¡BURRRP!',540,310,200,u,-.05,'#ffffff',.02)
def baba(c,x,y,k,t): # Claudsito embarrado
    for a,b,h in((-58,-392,95),(0,-410,60),(74,-385,70),(122,-300,130),(-122,-290,100)): X,Y=x+a*k,y+b*k; H_=(h+16*math.sin(t*3+a))*k; c.move_to(X-34*k,Y); c.curve_to(X-26*k,Y+H_*.6,X-20*k,Y+H_,X,Y+H_); c.curve_to(X+20*k,Y+H_,X+26*k,Y+H_*.6,X+34*k,Y); c.curve_to(X+20*k,Y-24*k,X-20*k,Y-24*k,X-34*k,Y); c.close_path(); c.set_source_rgba(*rgb(MO,.95)); c.fill_preserve(); c.set_line_width(9*k); c.set_source_rgba(*rgb('#3f7a12')); c.stroke()
def z10(c,t,u,p): # con permiso
    m=habla(t,'v1'); cam(c,1.05+.1*p,540,1090); fondo(c,'comedor',4); tio(c,740,1600,1.75,eye='open',look=(-.2,-.7),mo='open' if m else 'smile',mop=.2+m*.9,hl=(-10,50),hr=(-80,20)); yo(c,280,1580,1.3,eye='tired',look=(0,0),mo='flat',hl=(-30,60),hr=(30,60)); baba(c,280,1580,1.3,t); vineta(c,'#1b0a10',.4)
def z11(c,t,u,p): # la boca vuelve a abrirse sobre el; termina como empieza
    D2=FIN-CT[-2]; q=ss(rg(u,D2-1.15,D2-.1)); cam(c,1.1+.12*p,540,1090); fondo(c,'comedor',7); tio(c,540,1700+0*q,2.5+1.2*q,eye='happy',look=(0,.6),mo='smile',hl=(10,60),hr=(-10,60)); 
    yo(c,540,1680,1.45,eye='tired' if q<.2 else 'wide',ojos=1.1+.3*q,look=(0,-.9*q),mo='flat' if q<.2 else 'o',mop=1.4,cejas=None if q<.2 else 'pena',hl=(-30,60),hr=(30,60)); baba(c,540,1680,1.45,t)
    if q>0:
        y=mix(-900,560,q); [diente(c,540+(i-3)*180,y,170,230) for i in range(7)]; c.rectangle(-300,y-2200,1700,2190); fs(c,CA,14); y=mix(2900,1640,q); [diente(c,540+(i-3)*180,y,170,200,False) for i in range(7)]; c.rectangle(-300,y+10,1700,2200); fs(c,CA,14)
    vineta(c,'#1b0a10',.45)
PL=[(0,z1,''),(K0,z2,''),(I['b1']-.08,z3,''),(I['b2']-.08,z4,'w'),(KF,z5,''),(I['c2']-.05,z6,''),(at('c2',.52),z7,'w'),(ER-.72,z8,''),(ER,z9,''),(I['v1']-.12,z10,''),(I['e1']-.1,z11,'w')]
CT,frame=montar(PL,FIN,SUB)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.2) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']
    m.golpe(0,1.3); m.metales(0,(48,54,60),.35,.08); [(m.golpe(a,1.2),m.e(a,s.noise(.05,[1800,7000],'band',60),.6)) for a in(.28,.75,L['a1']+.24)]; m.latido(.1,K0,.32)
    m.e(K0,s.sl(420,120,.35),.35); m.e(K0,s.noise(1.6,[300,1500],'band',.8),.12); n=(KF-K0)/6
    for j in range(6): m.e(K0+j*n,s.mar(76+2*j,.2),.35); m.e(K0+(j+.5)*n,s.mar(69+2*j,.15),.2); m.m(K0+j*n,s.tuba(36+j,.4),.45); m.m(K0+(j+.5)*n,s.kick(),.35)
    m.m(K0,s.sl(90,330,KF-K0,'saw'),.035); [m.e(CT[2]+j*.52+.1,s.sl(170,90,.2),.35) for j in range(3)]; m.e(CT[3]+.1,s.sl(900,300,.4),.10)
    m.golpe(KF+.27,1.4); m.e(KF+.27,s.noise(.7,[600,6000],'band',5),.5); [m.e(KF+.6+j*.21,s.sl(300+70*(j%4),700+90*(j%3),.07),.12) for j in range(int((ER-.8-KF-.6)/.21))]; m.e(KF+.9,s.noise(1.6,[4000,11000],'band',1),.08); m.pizz(KF+.8,CT[6],(45,51,48,54),.11,.24)
    m.e(at('c2',.5),s.sl(500,140,.3),.25); m.pizz(CT[6]+.2,CT[7],(48,55,51,55),.10,.22); m.e(CT[7],s.sl(45,150,.7,'saw'),.35); m.e(CT[7],s.noise(.7,[60,400],'band',0),.8)
    t=s.T(.85); f0=88+16*np.sin(2*np.pi*5*t)-34*t; b=np.sign(np.sin(2*np.pi*np.cumsum(f0)/s.S))*(.55+.45*np.sin(2*np.pi*23*t)); b=s.filt(b,[150,900],'band')+.5*s.filt(b,[60,220],'band'); m.e(ER,b*np.minimum(1,t*60)*np.clip((.85-t)*6,0,1),1.0); m.golpe(ER,1.4); m.e(ER+.05,s.sl(300,1500,.5),.12)
    m.m(CT[9]+.05,s.mar(60,.4),.25); m.m(CT[9]+.3,s.mar(55,.4),.25); m.pizz(CT[10],FIN-1.1,(48,55,52,55),.10,.22); m.m(FIN-1.1,s.sl(80,300,1.0,'saw'),.07); m.golpe(FIN-.12,1.3); m.guarda(out)
def _porta(c):
    c.identity_matrix(); boca(c,0,.8,lambda:yo(c,540,1800,1.7,eye='wide',ojos=1.35,look=(0,-.4),mo='open',mop=1.9,cejas='pena',hl=(-150,-190),hr=(150,-190)),1130)
if __name__=='__main__' and sys.argv[1]=='portada': portada(sys.argv[2],'¡TE TRAGARON','VIVO!',('#7ed321','#a6f03a'),_porta)
elif __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/tr.wav')
