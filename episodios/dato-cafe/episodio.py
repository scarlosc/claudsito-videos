"Dato curioso: el cafe no da energia, le roba la silla al sueño. Forma: juego de las sillas dentro de la cabeza."
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from familia import *
import sonido as s
from guion import G
V,I,F,FIN=guion_voz(G,'/tmp/voz_cafe.pkl',ini=.03); SUB=trozos_sub(G,I,F,14)
def at(i,f): return I[i]+(F[i]-I[i])*f
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
def yo(c,x,y,k,**a): c.save(); c.translate(x,y); c.scale(k,k); c.rotate(a.pop('rot',0)); tamal(c,0,0,**{**dict(h=440,w=320,legs=0),**a}); c.restore()
def tia(c,x,y,k,**a): c.save(); c.translate(x,y); c.scale(k,k); c.rotate(a.pop('rot',0)); concha(c,0,0,**a); c.restore()
def ojo(c,x,y,r,pr,lx=0,ly=0,rojo=True):
    p=lambda:el(c,x,y,r,r*1.06); p(); fs(c,'#ffffff',0); vol(c,p,x,y,r,.2,.18,'#7a5a90')
    if rojo:
        for a in(.3,1.2,2.2,3.4,4.2,5.3): line(c,[(x+r*.95*math.cos(a),y+r*.95*math.sin(a)),(x+r*.75*math.cos(a+.12),y+r*.75*math.sin(a+.12)),(x+r*.6*math.cos(a-.05),y+r*.6*math.sin(a-.05))],5,'#ff6a6a')
    p(); fs(c,None,14); el(c,x+lx,y+ly,pr,pr); fs(c,INK,0); el(c,x+lx-pr*.35,y+ly-pr*.4,pr*.3,pr*.3); fs(c,'#ffffff',0)
def taza(c,x,y,k=1,rot=0,t=0,col='#e0243f',humo=True):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); c.new_sub_path(); c.arc(110,-85,48,0,7); c.set_line_width(42); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(20); c.set_source_rgba(*rgb(col)); c.stroke()
    p=lambda:(c.move_to(-112,-170),c.line_to(-98,-30),c.curve_to(-94,4,94,4,98,-30),c.line_to(112,-170),c.close_path()); p(); fs(c,col,0); vol(c,p,0,-80,130,.4,.35); p(); fs(c,None,12); el(c,0,-170,112,30); fs(c,'#ffffff',11); el(c,0,-167,90,20); fs(c,'#4a2412',0); r=random.Random(2); [(el(c,r.uniform(-85,85),r.uniform(-120,-30),4,4),fs(c,'#ffffff',0)) for _ in range(16)]
    if humo:
        for j in range(3): q=(t*.9+j/3)%1; el(c,-50+j*50+16*math.sin(q*7+j),-210-150*q,14+18*q,14+18*q); c.set_source_rgba(1,1,1,.5*math.sin(q*math.pi)); c.fill()
    c.restore()
def silla(c,x,y,k=1,rot=0,col='#ff4f5e'):
    "silla de plastico; x,y = suelo"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); [line(c,[(q*56,-86),(q*72,0)],26) for q in(-1,1)]; [line(c,[(q*56,-86),(q*72,0)],10,col) for q in(-1,1)]; caja(c,-74,-232,148,140,30,col,10); [caja(c,-44+i*34,-208,20,82,9,'#8f1c2e',0,0,0) for i in range(3)]; caja(c,-84,-104,168,32,15,col,10); c.restore()
def sue(c,x,y,k=1,rot=0,eye='tired',mo='flat',mop=1,look=(0,0),br=0,paso=0,cejas=None,num=None):
    "un sueñito: nubecita azul con gorro de dormir; x,y = pies. br: brazos arriba 0..1"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); [el(c,q*30,-8-max(0,q*paso)*16,24,14) or fs(c,'#3f5fc9',8) for q in(-1,1)]
    p=lambda:(c.move_to(-78,-20),c.curve_to(-112,-90,-80,-176,0,-176),c.curve_to(80,-176,112,-90,78,-20),c.curve_to(40,-4,-40,-4,-78,-20),c.close_path()); p(); fs(c,'#7fa6ff',0); vol(c,p,0,-90,105,.45,.35,'#101a50'); p(); fs(c,None,10)
    g=lambda:(c.move_to(-72,-140),c.curve_to(-50,-230,40,-250,104,-190+8*paso),c.curve_to(70,-196,62,-170,72,-140),c.close_path()); g(); fs(c,'#ffd23c',10); el(c,108,-182+8*paso,18,18); fs(c,'#ffffff',8); rr(c,-84,-156,168,28,14); fs(c,'#ffffff',9)
    eyes(c,0,-98,30,eye,look,.72)
    if cejas: cejas_(c,0,-128,30,cejas,.7)
    c.save(); c.translate(0,-58); c.scale(.62,.62); mouth(c,0,0,mo,mop); c.restore()
    for q in(-1,1): e=(q*(100+8*br),mix(-44,-150,br)); line(c,[(q*76,-76),e],12); el(c,*e,12,12); fs(c,'#7fa6ff',7)
    if num: caja(c,-34,-46,68,44,6,'#ffffff',7,0,0); text(c,str(num),0,-12,34,INK)
    c.restore()
def grano(c,x,y,k=1,rot=0,br=0,mo='smile',mop=1,maleta=False,paso=0):
    "el cafe: grano con lentes oscuros; x,y = pies"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); [(line(c,[(q*28,-30),(q*32,-8-max(0,q*paso)*16)],12),el(c,q*38,-8-max(0,q*paso)*16,22,12),fs(c,'#ffffff',8)) for q in(-1,1)]
    p=lambda:el(c,0,-112,84,98); p(); fs(c,'#8a4a24',0); c.save(); p(); c.clip(); c.move_to(20,-220); c.curve_to(-34,-170,54,-70,-8,0); c.set_line_width(12); c.set_source_rgba(*rgb('#4a2010')); c.stroke(); c.restore(); vol(c,p,0,-112,96,.45,.4,'#1a0802'); p(); fs(c,None,10)
    line(c,[(-80,-136),(80,-136)],8); [(caja(c,q*36-32,-152,64,42,15,INK,5,.5,0)) for q in(-1,1)]; c.save(); c.translate(0,-76); c.scale(.75,.75); mouth(c,0,0,mo,mop); c.restore()
    for q in(-1,1): e=(q*(108),mix(-60,-160,br)); line(c,[(q*76,-92),e],12); el(c,*e,12,12); fs(c,'#8a4a24',7)
    if maleta: caja(c,84,-60,92,72,12,'#19b5a5',9); caja(c,112,-76,36,18,8,'#ffffff',7)
    c.restore()
def cerebro(c,t,dentro,luzc='#ffd0e0'):
    "ventana al cerebro encima de Claudsito"
    P=lambda:([ (c.line_to if i else c.move_to)(540+(455+22*math.cos(i*math.pi/5))*math.cos(i*math.pi/60),615+(300+16*math.cos(i*math.pi/5))*math.sin(i*math.pi/60)) for i in range(120)],c.close_path()); P(); c.set_line_width(56); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(34); c.set_source_rgba(*rgb('#ff9ab8')); c.stroke(); c.save(); P(); c.clip(); lin(c,0,300,0,920,((0,'#7a3fa8',1),(1,'#c95a9a',1))); c.paint(); luz(c,540,480,520,luzc,.55,'suma')
    for j in range(5): c.move_to(40,360+j*80); c.curve_to(300,300+j*80,420,430+j*80,640,350+j*80); c.curve_to(800,300+j*80,900,420+j*80,1080,350+j*80); c.set_line_width(12); c.set_source_rgba(*rgb('#ffb6dc',.22)); c.stroke()
    c.rectangle(0,815,1080,200); fs(c,'#8a3a78',10); dentro(); c.restore(); P(); fs(c,None,12)
SX=(270,540,810)
def fondoc(c,t,col=('#ffb84a','#ffc96a')): rafaga(c,540,1200,col[0],col[1],t,18,.12)
def ojon(c,t,u,k=1): # primer plano de ojos enormes
    b=abs(math.sin(t*11)); yo(c,540,1960,2.6,eye='sleep',mo='dientes',wig=2.4*math.sin(t*34),hl=(20,60),hr=(-20,60)); ojo(c,385,1185,(178+26*b)*k,(22+8*(1-b))*k,14*math.sin(t*41),10*math.cos(t*37)); ojo(c,715,1165,(208-26*b)*k,(30-8*b)*k,-14*math.sin(t*39),10*math.cos(t*43))
# ---- planos
def z1(c,t,u,p): # ojos de cafe
    e=back(rg(u,0,.22)); cam(c,mix(.82,1.0,e)+.12*p,540,1130,.012*tem(t,1),tem(t,10),tem(t+1,9)); rafaga(c,540,1150,'#ff5a3a','#ffb02e',t,18,1.1); ojon(c,t,u,mix(.92,1,e)); taza(c,215,1740,1.5,.10+.05*math.sin(t*37),t); [gota(c,540+q*(470+20*math.sin(t*9)),900+((t*300+q*70)%240),1.6) for q in(-1,1)]; vineta(c,'#4a0a02',.4)
def z2(c,t,u,p): # el grano le jala la silla
    q=ss(rg(u,.32,.5)); f=rg(u,.42,.62); cam(c,.98+.10*p,630,1120,0,tem(t,16*(1-rg(u,.62,1.0)) if u>.62 else 0)); fondoc(c,t,('#b04ad8','#c86aec')); piso(c,500,1500,300); silla(c,mix(500,810,q),1500,2.1,.22*math.sin(q*3.14)); 
    y=mix(1330,1500,f*f); sue(c,480,y,2.5,-.5*f if u<.62 else -.32,eye='sleep' if u<.4 else 'wide',mo='smile' if u<.4 else 'o',mop=1.4,br=f,cejas=None if u<.4 else 'pena'); grano(c,mix(1200,960,rg(u,0,.25)),1500,2.0,.12*q,br=.2+.5*q,mo='open' if u>.55 else 'smile')
    if u>.6: [line(c,[(480+math.cos(a)*230,1480+math.sin(a)*70),(480+math.cos(a)*(330+80*(u-.6)),1480+math.sin(a)*130)],14,'#ffffff') for a in(2.6,2.95,3.3,.0,.35)]; letrero(c,'¡PUM!',330,800,170,u-.6,-.12,'#ffd23c')
    vineta(c,'#2a0838',.4)
def cabeza(c,t,dentro,k=1.5,y=1610,**a): yo(c,540,y,k,**a); cerebro(c,t,dentro)
def z3(c,t,u,p): # el sueño busca silla
    cam(c,1.0+.05*p,540,1000); fondoc(c,t,('#3a6fd8','#4a80ea'))
    def d(): 
        [silla(c,x,860,1.02) for x in SX]; 
        for j,x in enumerate(SX): q=ss(rg(u,.15+.35*j,1.0+.35*j)); X=mix(-120-60*j,x,q); sue(c,X,860-(62 if q>=1 else 10*abs(math.sin(t*12))),1.02,.05*math.sin(t*10)*(q<1),paso=math.sin(t*12) if q<1 else 0,eye='sleep' if q>=1 else 'tired',mo='smile' if q>=1 else 'flat',look=(.8,0))
    n=rg(u,.6,1.8); cabeza(c,t,d,eye='tired' if u<1.5 else 'sleep',mo='o',mop=.4+1.6*math.sin(n*3.14),hl=(-10,60),hr=(10,60)); vineta(c,'#0a1238',.35)
def z4(c,t,u,p): # caen los granos en las sillas
    pp=(.75,1.05,1.35); cam(c,1.0+.05*p,540,1000,0,tem(t,10) if any(0<u-a<.15 for a in pp) else 0); fondoc(c,t,('#ff8a2a','#ffa84a') if u>pp[0] else ('#3a6fd8','#4a80ea'))
    def d():
        [silla(c,x,860,1.02) for x in SX]
        for j,x in enumerate(SX):
            a=pp[j]; q=rg(u,a-.2,a); f=rg(u,a,a+.45)
            sue(c,x+(-1 if j==0 else 1)*(170 if j!=1 else 130)*f,798+62*f-150*math.sin(f*3.14),1.02*(1-.12*f),(5 if j else -5)*f*(1-f),eye='sleep' if u<a else 'wide',mo='smile' if u<a else 'o',cejas=None if u<a else 'enojo')
            if u>a-.2: grano(c,x,mix(300,800,q*q),1.0,br=.0 if q>=1 else 1,mo='smile')
    k=sum(u>a for a in pp); cabeza(c,t,d,eye='tired' if k==0 else 'wide',ojos=1+.17*k,mo=('flat','o','dientes','dientes')[k],wig=(0,.6,1.4,2.2)[k]*math.sin(t*30),hl=(-10-20*k,60-40*k),hr=(10+20*k,60-40*k)); vineta(c,'#3a1402',.35)
def z5(c,t,u,p): # invencible
    cam(c,1.05+.12*p,540,1100,.03*math.sin(t*3)); rafaga(c,540,1300,'#e0243f','#ff5a4a',t,18,.9); b=30*math.sin(t*5); w=lambda:(c.move_to(420,1080+b),c.curve_to(300,1250+b,130+40*math.sin(t*9),1500+b,60+50*math.sin(t*8),1680+b),c.line_to(1020+50*math.sin(t*8+1),1680+b),c.curve_to(950+40*math.sin(t*9),1500+b,780,1250+b,660,1080+b),c.close_path()); w(); fs(c,'#2456b8',0); vol(c,w,540,1350,520,.3,.35); w(); fs(c,None,14)
    yo(c,540,1570+b,1.75,eye='wide',ojos=1.3,look=(0,-.2),mo='dientes',cejas='enojo',hl=(-90,-110),hr=(50,-150),wig=1.6*math.sin(t*26)); taza(c,540+1.75*(150+50)-20,1570+b-1.75*(185+150)+50,.95,.12*math.sin(t*20),t); [estrella(c,x,y,.9+.2*math.sin(t*9+x),t*2) for x,y in((160,780),(930,1420),(120,1300))]; vineta(c,'#3a0208',.35)
def z6(c,t,u,p): # la fila del sueño
    c.save(); x0=mix(0,900,p); cam(c,1.0,540+x0,1080); lin(c,0,300,0,1600,((0,'#5a3f9a',1),(1,'#a85aa8',1))); c.paint(); c.rectangle(-900,1330,4000,1200); fs(c,'#3f2f74',12); 
    for j in range(14):
        x=170+j*205; sue(c,x,1340+(j%2)*26,1.42-.12*(j%3),.03*math.sin(t*4+j),paso=math.sin(t*9+j),eye=('tired','open','sleep')[j%3],look=(-.9,0),mo=('flat','sad','onda')[j%3],cejas='enojo' if j%2 else None,num=41+j)
    for j in range(15): caja(c,60+j*205,1390,18,170,8,'#ffd23c',9); line(c,[(69+j*205,1410),(171+j*205,1465),(274+j*205,1410)],15,'#e0243f')
    c.restore(); vineta(c,'#140a30',.45); c.save(); c.translate(540,480); c.rotate(-.03); caja(c,-330,-120,660,230,30,INK,14,.1,0); text(c,'TURNO 3',0,-10,120,'#ff5a3a'); text(c,'sin sillas',0,76,68,'#ffd23c'); c.restore()
def z7(c,t,u,p): # se va el cafe
    cam(c,1.0+.05*p,540,1000); fondoc(c,t,('#ff8a2a','#ffa84a')); 
    def d():
        [silla(c,x,860,1.02) for x in SX]; [sue(c,x,860,.8,eye='open',look=(.9,-.1),mo='o',br=.5+.5*math.sin(t*14+x)) for x in(60,150)]
        for j,x in enumerate(SX): q=ss(rg(u,.1+.12*(2-j),.95+.1*(2-j))); grano(c,mix(x,1300,q),mix(800,860,rg(q,0,.2)),1.0,maleta=True,paso=math.sin(t*15)*(q>0),br=.6*(q>0),mo='smile')
    cabeza(c,t,d,eye='wide',ojos=1.3,look=(.6,-.9),mo='onda',cejas='pena',hl=(-40,20),hr=(40,20)); vineta(c,'#3a1402',.35)
def z8(c,t,u,p): # avalancha de sueños
    cam(c,1.0+.10*p,540,1000,.02*tem(t,1),tem(t,16),tem(t+2,12)); fondoc(c,t,('#26389a','#3148b8'))
    def d():
        [silla(c,x,860,1.02) for x in SX]; r=random.Random(6)
        for j in range(30): a=j*.032; f=rg(u,a,a+.24); Y=850-(j//7)*105; sue(c,90+(j%7)*150+r.uniform(-30,30),mix(100,Y,f*f),1.0,r.uniform(-.6,.6)*f+(1-f)*3,eye='happy' if j%2 else 'sleep',mo='open',mop=1,br=1)
    q=rg(u,.35,1.0); cabeza(c,t,d,y=1610+70*q,eye='wide' if u<.45 else 'tired' if u<.8 else 'sleep',ojos=1.3 if u<.45 else 1,mo='o' if u<.6 else 'flat',mop=1.4,rot=.14*q,hl=(-20,60),hr=(20,60)); vineta(c,'#080e30',.45)
def z9(c,t,u,p): # azota en la mesa
    f=rg(u,0,.14)**2; h=math.exp(-max(0,u-.14)*7)*(u>.14); cam(c,1.1+.12*p,540,1150,0,0,30*h*math.sin(u*70)); fondo(c,'cocina',4); tinte(c,'#8a90d8',.45); yo(c,mix(500,300,f),1600,1.75,rot=mix(.1,.92,f),eye='sleep',mo='open',mop=.6+.4*math.sin(t*4),hl=(0,60),hr=(0,60)); mesa(c,1470,'#c96a3a','#e08a55'); taza(c,190,1475-90*h,1.1,-.25*h,t,humo=False)
    for j in range(3): q=(t*.55+j/3)%1; capa(c,math.sin(q*3.14),lambda:text(c,'Z',700+130*q+40*math.sin(q*6),1000-420*q,110+120*q,'#ffffff',INK,20))
    vineta(c,'#0a0e30',.45)
def z10(c,t,u,p): # la tia de noche con su tazota
    m=habla(t,'v1'); cam(c,1.05+.1*p,540,1090); fondo(c,'cocina',3); tinte(c,'#6a70c8',.5); luz(c,560,950,700,'#ffd890',.4,'suma'); pared_reloj(c,250,560,140,11,0,t*3); tia(c,600,1590,2.0,mo='open' if m else 'smile',mop=.2+m,look=(-.3,-.1),hl=(30,20),hr=(-20,-60),rot=.02*math.sin(t*7)); taza(c,820,1660,1.75,.04*math.sin(t*5),t,'#19b5a5'); yo(c,150,1640,1.0,eye='tired',look=(.9,-.5),mo='flat',hl=(-10,60),hr=(10,60)); vineta(c,'#0a0a28',.4)
def z11(c,t,u,p): # tres de la mañana
    cam(c,1.05+.28*p,560,1120,0,tem(t,3)); c.set_source_rgba(*rgb('#10163e')); c.paint(); luz(c,540,900,900,'#3a4aa0',.6,'suma'); [line(c,[(-200+i*150,-200),(-200+i*150,1250)],5,'#1c2458') for i in range(11)]; caja(c,60,900,960,600,60,'#6b3a24',14); caja(c,150,1000,780,330,90,'#e8ecff',13); tia(c,540,1560,2.15,mo='flat',look=(0,-.1)); 
    b=.5+.5*abs(math.sin(t*10)); ojo(c,540-107,1560-55*2.15-150*2.15,118+10*b,20,rojo=True); ojo(c,540+107,1560-55*2.15-150*2.15,118+10*b,20,rojo=True)
    w=lambda:(c.move_to(-60,1410),c.curve_to(300,1340,780,1340,1140,1410),c.line_to(1200,2300),c.line_to(-100,2300),c.close_path()); w(); fs(c,'#ff8bd0',0); vol(c,w,540,1700,700,.2,.4); w(); fs(c,None,14); [sue(c,x,1790,1.25,.04*math.sin(t*4+x),eye='tired',mo='flat',look=(0,-.9),cejas='enojo') for x in(140,390,690,940)]
    vineta(c,'#04061a',.5); c.identity_matrix(); a=.6+.4*(int(t*3)%2); caja(c,250,250,580,230,34,'#0a0a14',14,.1,0); text(c,'3:00 AM',540,408,140,'#ff3a2a')
def z12(c,t,u,p): # la tia trapeando de madrugada; Claudsito toma cafe y vuelve al inicio
    T=CT[-1]-CT[-2]; q=rg(u,T-.62,T-.3); g=ss(rg(u,T-.38,T-.03)); X=790+190*math.sin(t*7)
    if q<1 or g<.3:
        cam(c,1.05+.9*g,mix(540,330,g),mix(1100,1230,g)); fondo(c,'cocina',3); tinte(c,'#6a70c8',.45); tia(c,X,1400,1.25,rot=.12*math.cos(t*7),mo='open',mop=1.2,look=(0,0),hl=(-60,40),hr=(-160,60),step=math.sin(t*20)); [ojo(c,X+k*62,1400-1.25*205,62,11) for k in(-1,1)]; line(c,[(X-150,1040),(X-170-70*math.cos(t*7),1440)],30); line(c,[(X-150,1040),(X-170-70*math.cos(t*7),1440)],14,'#d8a060'); el(c,X-170-70*math.cos(t*7),1455,110,40); fs(c,'#ffffff',11)
        yo(c,310,1660,1.6,eye='tired' if q<.6 else 'wide',ojos=1 if q<.6 else 1.5,mo='flat',look=(0,0),hl=(-10,60),hr=(10,60)); taza(c,mix(420,330,q),mix(1690,1480,q),1.0,-.5*q,t); vineta(c,'#0a0a28',.4)
    else: cam(c,.82+.1*g,540,1130,0,tem(t,9)); rafaga(c,540,1150,'#ff5a3a','#ffb02e',t,18,1.1); ojon(c,t,u,.92); taza(c,215,1740,1.5,.1,t); vineta(c,'#4a0a02',.4)
PL=[(0,z1,''),(I['a2']-.06,z2,''),(I['b1']-.08,z3,'w'),(I['b2']-.08,z4,''),(I['b3']-.08,z5,''),(at('b3',.52),z6,'w'),(I['c1']-.1,z7,'w'),(at('c1',.5),z8,''),(F['c1']+.05,z9,''),(I['v1']-.12,z10,'w'),(I['d1']-.1,z11,''),(I['e1']-.1,z12,'')]
if __name__=='__main__' or 1: CT,frame=montar(PL,FIN,SUB)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.2) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']; C_=CT
    m.golpe(0,1.2); m.metales(0,(60,64,67,72),.3,.07); m.pizz(.1,C_[1],(72,76,79,76),.12,.09); m.e(.05,s.sl(300,1500,C_[1]-.1),.06)
    m.e(C_[1]+.32,s.sl(1200,300,.2),.2); m.golpe(C_[1]+.62,1.4); m.e(C_[1]+.62,s.sl(400,90,.3),.3)
    m.pizz(C_[2],C_[3],(53,57,60,57),.12,.26); [m.m(C_[2]+1.0+.35*j,s.mar(65+4*j,.4),.25) for j in range(3)]
    for j,a in enumerate((.75,1.05,1.35)): m.golpe(C_[3]+a,1.0); m.m(C_[3]+a,s.mar(72+5*j,.4),.35); m.e(C_[3]+a+.05,s.sl(500,1100,.25),.10)
    m.pizz(C_[3]+.1,C_[3]+.6,(53,57),.1,.24); m.metales(C_[4],(60,64,67),.3,.08); m.metales(C_[4]+.32,(65,69,72),.7,.08); m.cumbia(C_[4],max(1,int(C_[5]-C_[4])),(53,),.7)
    m.pizz(C_[5],C_[6],(48,51,55,51),.12,.3); [m.m(C_[5]+.1+j*.12,s.mar(84,.2),.12) for j in(0,1)]
    m.pizz(C_[6],C_[7],(65,64,62,60),.13,.2); m.e(C_[7],s.sl(1200,120,1.0),.16); [m.m(C_[7]+j*.055,s.mar(84-j,.15),.2) for j in range(20)]; m.e(C_[7],s.noise(1.1,[80,600],'band',1),.5)
    m.golpe(C_[8]+.14,1.7); m.e(C_[8]+.2,s.sl(180,90,.7,'saw'),.10); 
    for n in(53,57,60): m.m(C_[9],s.colchon(n,C_[10]-C_[9]),.08)
    x=C_[9]
    while x<C_[11]: m.e(x,s.noise(.03,[2500,6000],'band',80),.2); x+=.5
    m.golpe(C_[10],1.1); m.metales(C_[10],(48,54),.5,.06); m.cumbia(C_[11],max(1,int(FIN-.6-C_[11])),(48,53),.8); m.e(FIN-.6,s.sl(200,320,.2),.15); m.e(FIN-.38,s.sl(300,1900,.36),.14); m.guarda(out)
def _porta(c): ojon(c,.07,0,1); taza(c,215,1780,1.5,.1,.3)
if __name__=='__main__' and sys.argv[1]=='portada': portada(sys.argv[2],'EL CAFÉ','NO DA ENERGÍA',('#ff5a3a','#ffb02e'),_porta)
elif __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/cafe.wav')
