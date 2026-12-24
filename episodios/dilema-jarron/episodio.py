"Dilema 1: el jarron de la abuela (A/B, segunda persona)"
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from cine import *
import claudsito as K, sonido as s, voces, pickle
from guion import G
NARR='dilema'; CACHE='/tmp/voz_jarron.pkl'
if not os.path.exists(CACHE): pickle.dump({i:voces.di(NARR if q=='narrador' else q,x) for i,q,x,_ in G},open(CACHE,'wb'))
V=pickle.load(open(CACHE,'rb')); I={}; F={}; t_=.12
for i,q,x,p in G: I[i]=t_; F[i]=t_+len(V[i])/44100; t_=F[i]+p
FIN=math.ceil(t_*30)/30; SUB=trozos_sub(G,I,F)
def at(i,f): return I[i]+(F[i]-I[i])*f
NA,TU='#ff7a2f','#19b5a5'
def tem(t,a=1): return a*math.sin(t*61)+a*.6*math.sin(t*97)
# u = segundos dentro del plano, p = avance 0..1
def p1(c,t,u,p): # el jarron cae
    y=mix(620,1120,p**1.7); cam(c,1.12+.12*p,560,mix(820,1040,p),.03-.06*p); fondo(c,'sala',7)
    tamal(c,380,1430,h=470,w=350,eye='wide',ojos=1.25,look=(.7,-.3+p),mo='o',mop=1.2,cejas='alza',hl=(-60,-120),hr=(170,-150+90*p),rot=.10,legs=0)
    for k in range(5): line(c,[(630+k*42,y-420-k%2*60),(630+k*42,y-330)],8,'#ffffff')
    jarron(c,715,y+130,1.25,.5+p*1.5)
def p2(c,t,u,p): # estalla
    k=math.exp(-u*9); cam(c,1.05+.18*k,540,1290,0,tem(t,16*k),tem(t+1,16*k)); fondo(c,'sala')
    luz(c,600,1600,700,'#fff2c0',.6*k,'suma'); piso(c,600,1690,330); piso(c,240,1660,170)
    tamal(c,250,1660,h=430,eye='apretados',ojos=1.2,mo='dientes',hl=(-10,-190),hr=(10,-190),cejas=None,rot=-.06+.02*math.sin(t*50))
    pedazos(c,640,1690,min(1,.05+u*1.9),330,1.25)
    if u<.12: c.set_source_rgba(1,1,1,.8-u*6); c.paint()
def p3(c,t,u,p): # foto de boda
    cam(c,.98+.10*p,540,980,-.02+.02*p); fondo(c,'boda'); 
    abuela(c,410,1440,.98,velo=True,mo='smile',ojo='happy',hl=(-20,70),hr=(90,30)); jarron(c,745,1440,1.35,.02*math.sin(t*3))
    tinte(c,'#e2b06a',.55); vineta(c,'#2a1206',.75)
    c.save(); c.translate(540,560); kk=max(.01,back(rg(u,.12,.35))); c.scale(kk,kk); c.rotate(-.05); text(c,'50 AÑOS',0,50,170,'#ffd23c',INK,30); c.restore()
def p4(c,t,u,p): # nadie te vio
    cam(c,1.75+.12*p,540,1180,.02*math.sin(t*2)); fondo(c,'sala',9); lk=-1 if u<.42 else 1
    tamal(c,540,1560,h=480,w=350,legs=0,eye='open',ojos=1.15,look=(lk*.95,0),mo='onda',cejas='pena',rot=.05*lk*ss(u*6),hl=(10,60),hr=(-10,60))
    for k,(x,y) in enumerate(((405,1030),(690,1080))): gota(c,x,y+((t*120+k*60)%120),1)
    vineta(c,'#05020c',.93,540,1180,150,620)
def p5(c,t,u,p): # casi nadie
    z=1.0+1.0*back(rg(u,.05,.3)); cam(c,z,560,1270); fondo(c,'sala',3); piso(c,560,1700,230)
    bolillo(c,560,1700,1.12,eye='open' if not .75<u%1.3<.85 else 'sleep',look=(0,0),mo='flat',cola=.1*math.sin(t*3),rot=0); vineta(c,'#0b0416',.7,560,1300,350,900)
def p6(c,t,u,p): # puerta, silueta
    op=ss(rg(u,0,.35)); cam(c,1.0+.12*p,540,1000,0,tem(t,5*(1-p))); fondo(c,'puerta'); 
    c.save(); abuela(c,540,1545,1.05,hl=(-70,90),hr=(70,90)); c.restore()
    c.rectangle(275,378,530,1165); c.save(); c.clip(); c.set_source_rgba(*rgb('#1a0b26',.90)); 
    c.set_operator(C.OPERATOR_ATOP); c.restore(); c.new_path()
    sil(c); 
    for q in(-1,1): el(c,540+q*70,1230,17,20); fs(c,'#ff5a4a',0); luz(c,540+q*70,1230,70,'#ff4a3a',.6,'suma')
    if op<1: rr(c,275,378,530*(1-op),1165,4); fs(c,'#8a4b22',14)
def sil(c): # silueta oscura encima de la abuela
    c.save(); c.translate(540,1545); c.scale(1.05,1.05); 
    for q in(-1,0,1): c.move_to(q*95-38,-95); c.line_to(q*108-20,0); c.line_to(q*108+20,0); c.line_to(q*95+38,-95); c.close_path(); fs(c,'#1a0b26',12,'#1a0b26')
    c.move_to(-205,-400); c.curve_to(-215,-190,-160,-70,-80,-70); c.line_to(80,-70); c.curve_to(160,-70,215,-190,205,-400); c.close_path(); fs(c,'#1a0b26',12,'#1a0b26')
    c.move_to(-222,-345); c.curve_to(-235,-475,-90,-500,0,-500); c.curve_to(90,-500,235,-475,222,-345); c.close_path(); fs(c,'#1a0b26',14,'#1a0b26'); el(c,0,-545,78,68); fs(c,'#1a0b26',14,'#1a0b26')
    for i in range(5): a=i*2*math.pi/5; el(c,150+22*math.cos(a),-455+22*math.sin(a),19,19); fs(c,'#1a0b26',6,'#1a0b26')
    for q in(-1,1): line(c,[(q*180,-215),(q*240,-150),(q*250,-125)],22,'#1a0b26'); el(c,q*250,-125,30,30); fs(c,'#1a0b26',0)
    c.restore()
def p7(c,t,u,p): # ve los pedazos
    cam(c,1.55+.12*p,540,1230,.03); fondo(c,'sala',8); abuela(c,540,1720,1.12,look=(0,1),mo='flat',cejas='alza',ojo='open',hl=(-10,-60),hr=(10,-60)); vineta(c,'#0b0416',.8,540,1250,260,760)
def p8(c,t,u,p): # Bolillo parado encima
    cam(c,1.05+.22*ss(p),560,1360); fondo(c,'sala'); piso(c,560,1720,340); pedazos(c,560,1720,1,300,1.25)
    bolillo(c,560,1640-abs(math.sin(t*9))*10,1.12,eye='happy',mo='lengua',mop=.5+.5*math.sin(t*16),cola=.55*math.sin(t*20)); pedazos(c,560,1770,1,250,1.05)
    if u>.55:
        for q in(-1,1): text(c,'?',560+q*330,960+20*math.sin(t*6+q),190,'#ffd23c',INK,28)
def p9(c,t,u,p): # regano
    z=1.15+.15*back(rg(u,0,.2)); cam(c,z,540,1150,0,tem(t,11),tem(t+3,11)); rafaga(c,470,1100,'#b3122e','#e02b3f',t); m=.45+.55*abs(math.sin(t*16))
    abuela(c,455,1700,1.35,look=(.6,.2),mo='open',mop=1.5*m,cejas='enojo',hl=(-40,-190),hr=(190,-120)); 
    for q in(0,1,2): line(c,[(790+q*30,1290-q*46),(880+q*36,1250-q*70)],16,'#ffffff')
def frio(c,t):
    for k in range(9):
        x=((k*217+t*900)%1700)-300; y=420+k*131; line(c,[(x,y),(x+120,y-14),(x+230,y+4)],6,'#dfe9ff')
    for k in range(26): x=(k*97+t*330+30*math.sin(t*3+k))%1240-80; y=(k*173+t*260)%2000-40; el(c,x,y,7,7); fs(c,'#ffffff',0)
def p10(c,t,u,p): # afuera
    cam(c,1.12+.10*p,560,1230); fondo(c,'patio'); piso(c,560,1690,230); bolillo(c,560,1690,.95,eye='brillo',look=(0,-.5),mo='onda',cejas='pena',tiembla=tem(t,4),cola=-.9); c.identity_matrix(); frio(c,t); tinte(c,'#a9bdf5',.35); vineta(c,'#030615',.7)
def p11(c,t,u,p): # te mira
    cam(c,2.0+.35*p,560,1290); fondo(c,'patio',6); bolillo(c,560,1690,1.05,eye='brillo',look=(.15*math.sin(t*2),-.1),mo='sad',cejas='pena',tiembla=tem(t,2)); luz(c,560,1290,330,'#ffe6b0',.16,'suma'); vineta(c,'#030615',.8,560,1290,200,620)
def p12(c,t,u,p): # sin celular
    cam(c,1.25+.1*p,540,1160); rafaga(c,540,1200,'#3a2170','#4a2c8c',t,14,.5); q=ss(rg(u,.35,1.4)); piso(c,540,1700,240)
    tamal(c,540,1700,h=460,w=340,eye='wide',look=(.4,-.8),mo='o',cejas='pena',hl=(10,-190),hr=(60,-210))
    c.save(); c.translate(mix(610,900,q),mix(1010,560,q)); c.rotate(.2+q*2.2); rr(c,-62,-112,124,224,26); fs(c,INK,11); rr(c,-46,-92,92,184,12); fs(c,'#5fd0ff',0); 
    for kx in range(2):
        for ky in range(3): rr(c,-34+kx*40,-78+ky*46,28,28,8); fs(c,('#ffd23c','#ff5a6e','#ffffff')[ky],0)
    c.restore()
    for k in(-1,1): 
        a=mix(610,900,q); b=mix(1010,560,q); c.save(); c.translate(a+k*92,b-60); c.rotate(k*.4+.25*math.sin(t*34)); el(c,k*30,-20,58,24); fs(c,'#ffffff',8); c.restore()
def p13(c,t,u,p): # sin cena
    cam(c,1.2+.1*p,540,1170); rafaga(c,540,1200,'#7a1f2d','#93293a',-t,14,.5); q=ss(rg(u,.35,.95)); 
    tamal(c,340,1650,legs=0,h=480,w=350,eye='brillo',look=(.8*(1-q)+q,-.1),mo='onda',cejas='pena',hl=(-30,60),hr=(150,40),fork=True)
    c.rectangle(-300,1560,1700,700); fs(c,'#b3122e',12); c.rectangle(-300,1560,1700,46); fs(c,'#ffffff',9)
    X=mix(740,1500,q*q); el(c,X,1590,230,52); fs(c,'#ffffff',12); b=lambda:(c.move_to(X-150,1585),c.curve_to(X-170,1400,X-40,1370,X+20,1390),c.curve_to(X+130,1400,X+170,1500,X+150,1585),c.close_path()); b(); fs(c,'#c9702a',0); vol(c,b,X,1480,160); b(); fs(c,None,12)
    for k in(-1,1): line(c,[(X+k*120,1520),(X+k*205,1450)],34); line(c,[(X+k*120,1520),(X+k*200,1454)],14,'#fff4e0'); 
    for k in range(3): 
        x=X-70+k*70; line(c,[(x,1350),(x+20*math.sin(t*5+k),1310),(x,1265)],9,'#ffffff')
def p14(c,t,u,p): # paga por ti
    cam(c,1.12+.1*p,540,1290); fondo(c,'ficha'); piso(c,540,1700,240); bolillo(c,540,1700,1.15,eye='brillo',look=(0,-.2),mo='sad',cejas='pena',cola=-.9)
    c.save(); c.translate(540,1500); c.rotate(.02*math.sin(t*3)); rr(c,-235,-80,470,160,14); fs(c,'#e9c48c',13); text(c,'CULPABLE',0,34,98,'#b3122e',None); c.restore()
    if u<.10 or .5<u<.58: c.set_source_rgba(1,1,1,.8); c.paint()
    vineta(c,'#14101f',.6)
def p15(c,t,u,p): # que haces
    cam(c,1.85+.25*p,540,1190); 
    for k,col,col2 in((0,'#d9541a','#ff8a3d'),(1,'#0f7f76','#23c4b2')): c.rectangle(-300+840*k,-300,840,2700); lin(c,0,600,0,1700,((0,col,1),(1,col2,1))); c.fill()
    l=math.copysign(1,math.sin(u*11)); tamal(c,540,1570,h=480,w=350,legs=0,eye='wide',ojos=1.15,look=(.9*l,0),mo='dientes',cejas='pena',hl=(10,60),hr=(-10,60),rot=.015*tem(t,1))
    c.save(); c.rectangle(-300,-300,840,2700); c.clip(); tinte(c,'#ffb27a',.45); c.restore(); c.save(); c.rectangle(540,-300,840,2700); c.clip(); tinte(c,'#8df0e2',.45); c.restore()
    for k,(x,y) in enumerate(((405,1050),(680,1040),(420,1160))): gota(c,x,y+((t*140+k*50)%110),.9)
def marco(c,col): c.identity_matrix(); rr(c,14,14,1052,1892,50); c.set_line_width(28); c.set_source_rgba(*rgb(col)); c.stroke()
def escA(c,t,k=1): # callar
    fondo(c,'sala',5); tinte(c,'#ff9d57',.75); luz(c,540,1100,900,'#ff9d3d',.22,'suma'); piso(c,430,1700,230)
    c.save(); rr(c,690,820,330,380,14); fs(c,'#5a3418',14); rr(c,714,844,282,332,8); c.save(); c.clip(); c.set_source_rgba(*rgb('#14205a')); c.paint(); c.save(); c.translate(855,1330); c.scale(.62,.62); bolillo(c,0,0,1,eye='brillo',look=(-.4,.2),mo='sad',cejas='pena',tiembla=tem(t,3)); c.restore()
    for q in range(8): el(c,720+(q*83+t*90)%280,850+(q*57+t*120)%330,6,6); fs(c,'#ffffff',0)
    c.restore(); c.restore()
    tamal(c,430,1700,h=440,w=330,eye='open',look=(-.9,-.5),mo='o',mop=.35,cejas='alza',hl=(-30,60),hr=(110,40),rot=-.04)
    x,y=700,1550; rr(c,x-95,y-250,190,250,18); fs(c,'#e0243f',12); rr(c,x-95,y-250,190,44,12); fs(c,'#ffd23c',9); text(c,'CRO-',x,y-128,56,'#ffffff',INK,10); text(c,'QUETAS',x,y-72,50,'#ffffff',INK,10)
    for q,(dx,dy) in enumerate(((150,-330),(215,-400))): text(c,'♪',430-dx,1400+dy+230+14*math.sin(t*5+q),1) if 0 else nota(c,430-dx,1590+dy-120+14*math.sin(t*5+q))
def nota(c,x,y): el(c,x,y,20,15); fs(c,'#ffffff',8); line(c,[(x+17,y-4),(x+17,y-72),(x+48,y-58)],10,'#ffffff')
def escB(c,t): # confesar
    fondo(c,'sala',5); tinte(c,'#6fd8cc',.8); c.save(); c.move_to(300,-250); c.line_to(80,1760); c.line_to(640,1760); c.line_to(420,-250); c.close_path(); c.set_source_rgba(1,1,.85,.22); c.fill(); c.restore(); piso(c,360,1700,230); piso(c,800,1700,200)
    abuela(c,810,1700,.92,look=(-.9,.2),mo='o',mop=.8,cejas='alza',hl=(-20,70),hr=(20,70))
    tamal(c,350,1700,h=440,w=330,eye='open',look=(.8,-.1),mo='open',mop=.4+.5*abs(math.sin(t*12)),cejas='pena',hl=(-10,60),hr=(20,-250))
def p16(c,t,u,p):
    c.save(); cam(c,1.0+.08*p,540,1100); escA(c,t); c.restore(); vineta(c,'#2a0c02',.55); marco(c,NA); insignia(c,540,430,'A',NA,1.15*back(rg(u,0,.25))+.01,'TE CALLAS')
def p17(c,t,u,p):
    c.save(); cam(c,1.0+.08*p,560,1100); escB(c,t); c.restore(); vineta(c,'#022422',.55); marco(c,TU); insignia(c,540,430,'B',TU,1.15*back(rg(u,0,.25))+.01,'CONFIESAS')
def p18(c,t,u,p):
    for k,(f,cx) in enumerate(((escA,520),(escB,360))):
        c.save(); c.rectangle(540*k,0,540,H); c.clip(); c.translate(270+540*k,1120); c.scale(.69,.69); c.translate(-(610 if k==0 else 590),-1180); f(c,t); c.restore()
    line(c,[(540,-20),(540,1940)],18,'#ffffff'); vineta(c,'#08040f',.45)
    b=u*7; insignia(c,270,560,'A',NA,.95+.12*max(0,math.sin(b)),'TE CALLAS'); insignia(c,810,560,'B',TU,.95+.12*max(0,-math.sin(b)),'CONFIESAS')
    kk=back(rg(u,.1,.35)); c.save(); c.translate(540,300); c.scale(max(.01,kk),max(.01,kk)); rr(c,-440,-72,880,144,72); fs(c,'#ffffff',14); c.select_font_face('Lilita One'); c.set_font_size(96); x=-352
    for z,col in(('COMENTA ',INK),('A',NA),(' O ',INK),('B',TU)): c.move_to(x,34); c.text_path(z); c.set_source_rgba(*rgb(col)); c.fill(); x+=c.text_extents(z)[4]
    c.restore()
PL=[(0,p1,''),(at('a1',.47),p2,''),(I['a2']-.08,p3,'w'),(I['a3']-.12,p4,'w'),(at('a4',.42),p5,''),(I['b1']-.08,p6,'w'),(I['b2']-.06,p7,''),(at('b2',.42),p8,'w'),(I['v1']-.05,p9,''),(I['c1']-.1,p10,'w'),(at('c1',.46),p11,''),(I['d1']-.1,p12,'w'),(at('d1',.60),p13,'w'),(I['d2']-.08,p14,''),(I['e1']-.12,p15,'w'),(I['f1']-.1,p16,'w'),(I['f2']-.1,p17,'w'),(I['g1']-.1,p18,'')]
CT=[round(a*30)/30 for a,_,_ in PL]+[FIN]
K.POST=barrido([CT[k] for k,x in enumerate(PL) if x[2]=='w'])
def frame(c,t):
    k=max(i for i in range(len(PL)) if CT[i]<=t+1e-4); u=t-CT[k]; c.save(); PL[k][1](c,t,u,u/(CT[k+1]-CT[k])); c.restore(); subtitulo(c,t,SUB)
def audio(out):
    m=s.Mezcla(FIN)
    for i in I: m.e(I[i],V[i],1.05)
    def woosh(x,g=.2): z=s.noise(.34,[500,5000],'band',0)*np.sin(np.pi*s.T(.34)/.34)**2; m.e(x-.17,z,g)
    for k,x in enumerate(PL):
        if x[2]=='w': woosh(CT[k])
    def golpe(x,g=1): m.e(x,s.kick(),.7*g); m.e(x,s.noise(.5,260,'low',7),1.1*g)
    m.e(0,s.sl(1300,500,CT[1]),.10)
    for f0,d in((2100,9),(3300,11),(4700,14),(1500,8),(6100,18)): z=s.T(.8); m.e(CT[1],np.sin(2*np.pi*f0*z)*np.exp(-z*d),.09)
    m.e(CT[1],s.noise(.6,3000,'high',8),.5); golpe(CT[1])
    for j in range(7): m.e(CT[1]+.18+j*.07,s.box(98+(j*5)%9,.25),.05)
    # caja musical para la foto
    for j,n in enumerate((76,72,79,76)): m.m(CT[2]+.05+j*.42,s.box(n,1.2),.10)
    # suspenso: pizzicato en re menor
    def pizz(a,b,seq,g=.10,paso=.22):
        x=a; j=0
        while x<b-.05: m.m(x,s.mar(seq[j%len(seq)],.25),g); m.m(x,s.tuba(seq[j%len(seq)]-24,.15),g*.9) if j%2==0 else 0; x+=paso; j+=1
    pizz(CT[3],CT[5]-.3,(62,65,69,68),.09); m.e(CT[4],s.sl(500,900,.12),.14)
    for q in(0,.32): 
        z=s.T(.28); m.e(CT[4]+.45+q,np.sin(2*np.pi*4300*z)*(np.sin(2*np.pi*27*z)>0)*np.sin(np.pi*z/.28),.05)
    m.e(CT[5],s.sl(180,420,.5,'saw')*(1+.6*np.sign(np.sin(2*np.pi*19*s.T(.5)))),.05); golpe(CT[5]+.35,1.3)
    for n in(38,45,50,53): m.e(CT[5]+.35,s.brass(n,1.0),.07)
    pizz(CT[6],CT[8],(62,69,68,65),.09,.2); m.e(CT[7],s.box(88,.5),.12); m.e(CT[7]+.09,s.box(93,.5),.12)
    golpe(CT[8],1.4)
    for n in(50,53,56,62): m.e(CT[8],s.brass(n,.5),.08)
    z=s.T(CT[11]-CT[9]+.3); vi=s.filt(s.rn.standard_normal(len(z)),[250,900],'band')*(.6+.4*np.sin(2*np.pi*.7*z))*np.minimum(1,z*4)*np.clip((z[-1]-z)*5,0,1); m.e(CT[9],vi,.22)
    for j,n in enumerate((69,65,62,65,64,61)): m.m(CT[9]+.1+j*.42,s.box(n,1.4),.10)
    pizz(CT[11],CT[13],(57,60,63,66),.09,.18); m.e(CT[11]+.25,s.sl(500,1500,.5),.10); m.e(CT[12]+.35,s.sl(1200,350,.5),.10)
    for q in(0,.5): m.e(CT[13]+q,s.noise(.09,3000,'high',30),.5); m.e(CT[13]+q+.05,s.noise(.05,1500,'high',60),.4)
    x=CT[14]
    while x<CT[15]-.1: m.e(x,s.kick(),.55); m.e(x+.16,s.kick(),.35); x+=.5
    for q,n in((15,(62,65,69)),(16,(64,67,71))): 
        for j,w_ in enumerate(n): m.e(CT[q]+.05+j*.06,s.box(w_+12,.9),.10)
        pizz(CT[q]+.3,CT[q+1],(n[0],n[2],n[1],n[2]),.08,.21)
    golpe(CT[17],1.1); x=CT[17]; j=0
    while x<FIN-.35: m.e(x,s.mar((86,81)[j%2],.12),.13); x+=.25; j+=1
    m.guarda(out)
if __name__=='__main__':
    print('dur',FIN,[round(x,2) for x in CT])
    if sys.argv[1]=='hoja':
        ts=[CT[k]+(CT[k+1]-CT[k])*float(sys.argv[3]) for k in range(len(PL))] if len(sys.argv)==4 else [float(x) for x in sys.argv[3:]]; hoja(frame,ts,sys.argv[2],6)
    else: audio('/tmp/c.wav'); video(frame,CT,'/tmp/c.wav',sys.argv[1])
