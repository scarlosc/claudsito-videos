"El jarron, final: gano la A (la cubres). El abuelo siempre lo supo."
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from cine import *
import sonido as s
from guion import G
V,I,F,FIN=guion_voz(G,'/tmp/voz_jarf.pkl'); SUB=trozos_sub(G,I,F)
def at(i,f): return I[i]+(F[i]-I[i])*f
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
# ---------------- utileria nueva
def pegado(c,x,y,k=1,rot=0):
    "el jarron de la boda, pegado chueco: grietas, cinta y curitas"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); jarron(c,0,0,1)
    for q in([(-46,-270),(-20,-225),(-58,-190),(-30,-150),(-84,-110),(-60,-60)],[(-30,-150),(20,-130),(40,-170),(96,-150),(122,-120)],[(20,-130),(8,-80),(48,-46),(36,-8)],[(30,-292),(12,-250),(34,-215),(40,-170)]):
        line_(c,q,12,'#ffd77a'); line_(c,q,4,INK)
    for a,b,r,w in((-62,-168,.5,70),(70,-92,-.6,78),(-8,-250,-.15,62),(-40,-44,.2,58)):
        c.save(); c.translate(a,b); c.rotate(r); caja(c,-w/2,-13,w,26,12,'#f3c39a',6,.2,.1); caja(c,-12,-11,24,22,4,'#fbe0c4',0,.1,.1); c.restore()
    c.restore()
def line_(c,pts,lw,col):
    c.set_line_width(lw); c.set_source_rgba(*rgb(col)); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
def nido(c,x,y,k,t,rot=0,ojo='sleep'):
    "Bolillo dormido dentro del jarron pegado; x,y base del jarron"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); r=1+.02*math.sin(t*2.6)
    c.save(); c.rectangle(-400,-900,800,900-292); c.clip(); bolillo(c,0,-226+3*math.sin(t*2.6),.33*r,eye=ojo,mo='flat' if ojo=='sleep' else 'o'); c.restore()
    pegado(c,0,0,1)
    for q in(-1,1): el(c,q*34,-292,17,14); fs(c,'#e6a552',8)
    c.restore()
def zetas(c,x,y,t,k=1):
    for j in range(3):
        q=(t*.45+j/3)%1; capa(c,math.sin(q*math.pi),lambda: text(c,'Z',x+90*k*q+18*math.sin(q*6),y-230*k*q,(50+70*q)*k,'#ffffff',INK,14*k))
def lampara(c,x,y,sw=0):
    c.save(); c.translate(x,-560); c.rotate(sw); L=y+560; line(c,[(0,0),(0,L-60)],10); c.move_to(-60,L-40); c.line_to(-520,L+1500); c.line_to(520,L+1500); c.line_to(60,L-40); c.close_path(); lin(c,0,L-40,0,L+1300,((0,'#fff0b0',.55),(1,'#fff0b0',.03))); c.fill()
    c.move_to(-46,L-80); c.line_to(-120,L); c.line_to(120,L); c.line_to(46,L-80); c.close_path(); fs(c,'#1f8f7a',13); el(c,0,L+4,56,26); fs(c,'#fff6cf',9); luz(c,0,L,240,'#fff0b0',.5,'suma'); c.restore()
def lupa(c,x,y,r,rot,dentro):
    c.save(); c.translate(x,y); c.save(); c.rotate(rot); caja(c,-28,r,56,r*1.35,24,'#7a4526',13); c.restore()
    c.save(); el(c,0,0,r,r); c.clip(); dentro(); c.set_source_rgba(.7,.92,1,.14); c.paint(); c.restore(); el(c,0,0,r,r); fs(c,None,46); el(c,0,0,r,r); fs(c,None,22,'#e0a92e'); c.new_sub_path(); c.arc(0,0,r*.78,-2.7,-1.9); c.set_line_width(18); c.set_source_rgba(1,1,1,.7); c.stroke(); c.restore()
def taza(c,x,y,k,t):
    c.save(); c.translate(x,y); c.scale(k,k); c.new_sub_path(); c.arc(62,-52,30,-1.5,1.5); c.set_line_width(28); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(12); c.set_source_rgba(*rgb('#2f5fb8')); c.stroke(); caja(c,-62,-104,124,104,20,'#2f5fb8',11); el(c,0,-102,58,14); fs(c,'#4a1f14',8)
    for i in range(12): el(c,-48+(i*37)%98,-80+(i*23)%66,3.5,3.5); fs(c,'#ffffff',0)
    for j in range(2): line(c,[(-20+j*36,-130),(-8+j*36+12*math.sin(t*4+j),-165),(-20+j*36,-200)],8,'#ffffff')
    c.restore()
def ropero(c,op,dentro,cx=540,base=1560):
    "op 0..1; dentro() dibuja lo que hay adentro"
    w,h=640,1120; caja(c,cx-w/2-30,base-h-50,w+60,h+70,22,'#6b3a1d',16); caja(c,cx-w/2-60,base-h-90,w+120,66,18,'#8a4b22',14); c.save(); c.rectangle(cx-w/2,base-h,w,h); c.clip(); lin(c,0,base-h,0,base,((0,'#ffe9a0',1),(1,'#e0913a',1))); c.paint()
    line(c,[(cx-w/2,base-h+70),(cx+w/2,base-h+70)],16,'#8a4b22')
    for i,(q,col) in enumerate(((-250,'#2f5fb8'),(-165,'#c2185b'),(175,'#1f8f55'),(255,'#7a3fe0'))): X=cx+q; line(c,[(X,base-h+70),(X,base-h+110)],8); c.move_to(X,base-h+105); c.line_to(X-64,base-h+160); c.line_to(X-54,base-h+520+i%2*50); c.line_to(X+54,base-h+520+i%2*50); c.line_to(X+64,base-h+160); c.close_path(); fs(c,col,11)
    dentro(); c.restore()
    for q in(-1,1):
        a=w/2*(1-op)
        if a>8: caja(c,cx-w/2 if q<0 else cx+w/2-a,base-h,a,h,8,'#94502c',13); el(c,cx-w/2+a-28 if q<0 else cx+w/2-a+28,base-h/2,13 if a>60 else 1,20 if a>60 else 1); fs(c,'#ffc93c',7 if a>60 else 0)
        if op>.35: b=150*op; caja(c,cx-w/2-b if q<0 else cx+w/2,base-h+8,b,h-16,8,'#7a3f22',13)
def marca(c,t,u,L,rot):
    col,vi=((NA,'#2a0c02'),(TU,'#022422'))[L=='B']; vineta(c,vi,.55); rr(c,14,14,1052,1892,50); c.set_line_width(28); c.set_source_rgba(*rgb(col)); c.stroke(); insignia(c,540,400,L,col,1.05*back(rg(u,0,.25))+.01,rot)
def esquina(c,L): 
    col=(NA,TU)[L=='B']; c.identity_matrix(); rr(c,14,14,1052,1892,50); c.set_line_width(28); c.set_source_rgba(*rgb(col)); c.stroke(); insignia(c,170,330,L,col,.72)
# ---------------- planos
def k1(c,t,u,p): # interrogatorio
    c.save(); cam(c,1.02+.1*p,540,1120,0,tem(t,10*math.exp(-u*7))); fondo(c,'sala',6); tinte(c,'#3a3a78',.85); lampara(c,540,640,.05*math.sin(t*3.2))
    abuela(c,775,1560,1.02,look=(-.9 if u<.8 else .1,.1),ojo='wide',mo='dientes',cejas='pena',hl=(20,60),hr=(-20,60)); tamal(c,310,1560,h=450,w=340,eye='wide',ojos=1.15,look=(.9 if u<.8 else 0,.1),mo='dientes',cejas='pena',hl=(10,60),hr=(-10,60),rot=.012*tem(t,1))
    for k,(x,y) in enumerate(((190,1120),(430,1100),(935,1190))): gota(c,x,y+((t*140+k*50)%110),1)
    mesa(c,1540,'#4a2a6b','#7d5aa8'); pedazos(c,300,1725,1,190,1.0); pedazos(c,790,1725,1,190,1.0); vineta(c,'#05020c',.75,540,1150,420,1100); c.restore()
    k=max(.01,1.0-.0*u); c.save(); c.translate(540,300); c.scale(k,k); caja(c,-330,-70,660,140,70,'#ffffff',14,0,.05); text(c,'EL JARRÓN: FINAL',0,28,78,ROJO); c.restore()
def k2(c,t,u,p): # lupa
    q=back(rg(u,0,.35)); cam(c,1.25+.12*p,540,1130,.03); fondo(c,'sala',9); tinte(c,'#5a4a90',.8); abuelo(c,560,1580,1.45,look=(-.2,.1),mo='flat',cejas='enojo',hl=(-40,-10),hr=(40,60)); vineta(c,'#0b0416',.65,540,1130,300,850)
    X=mix(60,470,q)+30*math.sin(t*2.4); Y=1120
    def ojo():
        c.set_source_rgba(*rgb('#8f8a9c')); c.paint(); el(c,0,0,150,158); fs(c,'#ffffff',16); a=.35*math.sin(t*5); el(c,a*110,8,74,78); fs(c,'#3a1c12',12); el(c,a*110-22,-18,22,24); fs(c,'#ffffff',0); line(c,[(-170,-128),(170,-186)],54); line(c,[(-170,-128),(170,-186)],34,'#f6f3fa')
    lupa(c,X,Y,205,.5,ojo)
def k3(c,t,u,p): # A: la cubres
    c.save(); cam(c,1.0+.08*p,540,1100); fondo(c,'sala',4); tinte(c,'#ff9d57',.65); piso(c,540,1570,200); piso(c,190,1560,180); piso(c,890,1560,190)
    abuela(c,175,1560,1.0,ojo='happy',mo='smile',hl=(40,-20),hr=(-10,-70)); abuelo(c,905,1560,1.08,look=(-.9,.1),cejas='enojo',mo='flat',hl=(-20,30),hr=(20,50)); x=mix(420,540,ss(rg(u,.1,.5))); tamal(c,x,1560,h=420,w=320,eye='sleep',mo='onda',cejas='pena',hl=(50,70),hr=(10,-190),step=math.sin(t*14)*(u<.5)); el(c,x,985+8*math.sin(t*4),92,20); c.set_line_width(15); c.set_source_rgba(*rgb('#ffd23c')); c.stroke(); c.restore(); marca(c,t,u,'A','GANÓ LA A')
    k=1-ss(rg(t,1.9,2.1))
    if k>0: capa(c,k,lambda:(caja(c,210,96,660,124,62,'#ffffff',14,0,.05),text(c,'EL JARRÓN: FINAL',540,184,74,ROJO)))
def k4(c,t,u,p): # fui yo
    m=habla(t,'c1'); c.save(); cam(c,1.8+.2*p,540,1200); fondo(c,'sala',9); tinte(c,'#ff9d57',.6); tamal(c,540,1600,h=480,w=350,legs=0,eye='brillo',ojos=1.2,look=(.5,-.4),mo='open' if m else 'onda',mop=.9*m,cejas='pena',hl=(60,-20),hr=(-60,-20)); vineta(c,'#2a0c02',.75,540,1200,240,760); c.restore(); esquina(c,'A')
def k5(c,t,u,p): # cual de los dos
    m=habla(t,'v1'); c.save(); cam(c,1.7+.35*ss(p),540,1190,-.03); fondo(c,'sala',10); tinte(c,'#ff9d57',.5); abuelo(c,540,1600,1.25,look=(-.2,.1),mo='open' if m else 'smile',mop=.9*m,cejas='alza',hl=(-20,-60),hr=(30,60)); vineta(c,'#2a0c02',.7,540,1190,280,800); c.restore(); esquina(c,'A')
def k6(c,t,u,p): # se congelan
    c.save(); cam(c,1.3+.12*p,540,1190); rafaga(c,540,1150,'#2b4f86','#345d9c',t,14,.12); a=u<.45
    abuela(c,790,1570,1.0,ojo='wide',look=(-.95 if not a else 0,0),mo='o',mop=.9,cejas='alza',hl=(20,60),hr=(-20,60)); tamal(c,310,1570,h=460,w=340,eye='wide',ojos=1.3,look=(.95 if not a else 0,0),mo='o',mop=.7,cejas='alza',hl=(-10,60),hr=(10,60)); vineta(c,'#050a1c',.6)
    c.restore(); k=max(.01,back(rg(u,.05,.3))); c.save(); c.translate(540,470); c.scale(k,k); c.rotate(-.04); text(c,'¿¿DOS??',0,60,190,'#ffd23c',INK,32); c.restore()
def k7(c,t,u,p): # B: la verdad
    c.save(); cam(c,1.0+.08*p,540,1100); fondo(c,'sala',4); tinte(c,'#6fd8cc',.7); piso(c,540,1570,200); piso(c,190,1560,180); piso(c,890,1560,190)
    abuela(c,175,1560,1.0,ojo='wide',look=(.6,0),mo='dientes',cejas='pena',hl=(20,-60),hr=(-20,-60)); abuelo(c,905,1560,1.08,look=(-.9,0),cejas='alza',mo='flat',hl=(-20,40),hr=(20,50)); tamal(c,540,1560,h=420,w=320,eye='open',look=(.8,-.2),mo='o',mop=.4,cejas='pena',hl=(-55,-30),hr=(30,60)); c.restore(); marca(c,t,u,'B','LA VERDAD')
def k8(c,t,u,p): # lo rompio mi abuela
    m=habla(t,'c2'); c.save(); cam(c,1.5+.15*p,500,1190,.02); fondo(c,'sala',9); tinte(c,'#6fd8cc',.6); abuela(c,160,1600,1.0,ojo='wide',look=(.9,.1),mo='dientes',cejas='alza',hl=(20,50),hr=(-40,-80)); tamal(c,610,1600,h=480,w=350,legs=0,eye='wide' if p>.5 else 'open',look=(.7,-.2),mo='open',mop=.9*m+.1,cejas='pena',hl=(-75,-50),hr=(-30,30)); vineta(c,'#022422',.7,540,1190,280,820); c.restore(); esquina(c,'B')
def k9(c,t,u,p): # ya lo sabia, con cafe
    m=habla(t,'v2'); b=ss(rg(t,F['v2']+.12,F['v2']+.4)); c.save(); cam(c,1.6+.15*p,540,1180); fondo(c,'sala',10); tinte(c,'#e6b06a',.4); abuelo(c,540,1600,1.25,look=(.2,.1),ojo='open' if not b else 'sleep',mo='open' if m else 'flat',mop=.7*m,cejas=None,hl=(-20,60),hr=(mix(30,-75,b),mix(20,-22,b))); taza(c,mix(715,630,b),mix(1420,1365,b),1.15,t); vineta(c,'#2a0c02',.7,540,1180,280,820); c.restore()
def k9b(c,t,u,p): # la abuela confiesa
    m=habla(t,'w0'); c.save(); cam(c,1.45+.22*ss(p),560,1180,.015); fondo(c,'sala',9); tinte(c,'#c98aa8',.45); tamal(c,215,1640,h=430,w=325,legs=0,eye='wide',ojos=1.25,look=(.9,-.2),mo='o',mop=.7,cejas='alza',hl=(-20,40),hr=(20,60)); abuela(c,650,1640,1.22,ojo='brillo',look=(.5,-.2),mo='open' if m else 'flat',mop=.9*m+.1,cejas='pena',hl=(40,-60),hr=(-40,60)); vineta(c,'#1b0410',.7,560,1180,290,840); c.restore()
def mitad(c,t,u,k):
    fondo(c,'sala',3); tinte(c,('#ff9d57','#6fd8cc')[k],.65); piso(c,300,1560,180); piso(c,790,1560,180); x=700+u*75; tamal(c,330+u*55,1560,h=400,w=310,eye='open' if k==0 else 'wide',look=(.9,-.1),mo='onda' if k==0 else 'o',mop=.5,cejas='pena' if k==0 else 'alza',hl=(-30,50),hr=(40,40),step=math.sin(t*12)); abuelo(c,x,1560,1.1,look=(.8,0),mo='flat',step=math.sin(t*11),rot=.03*math.sin(t*11),hl=(-40,40),hr=(60,20))
def k10(c,t,u,p): # digas lo que digas
    for k in(0,1): c.save(); c.rectangle(0,960*k,W,960); c.clip(); c.translate(540,(470,1225)[k]); c.scale(.82,.82); c.translate(-560,-1230); mitad(c,t,u,k); c.restore()
    line(c,[(-20,960),(1100,960)],20,'#ffffff'); insignia(c,140,180,'A',NA,.75); insignia(c,140,1140,'B',TU,.75); vineta(c,'#08040f',.35)
def k11(c,t,u,p): # ropero
    op=ss(rg(u,.1,.6)); cam(c,1.0+.14*p,540,1080,0,tem(t,5*(u<.5))); fondo(c,'sala',4); tinte(c,'#4d4488',.75); ropero(c,op,lambda: pegado(c,540,1530,1.15)); luz(c,540,1150,760,'#ffdf8a',.5*op,'suma')
    tamal(c,185,1600,h=400,w=310,eye='wide',ojos=1.15,look=(.8,-.4),mo='o',mop=.8,cejas='alza',hl=(-20,40),hr=(30,-110)); abuelo(c,925,1610,1.0,look=(-.8,0),mo='smile',hl=(-60,-80),hr=(20,60)); vineta(c,'#0b0416',.55)
def k12(c,t,u,p): # el jarron pegado
    q=back(rg(u,0,.4)); cam(c,1.05+.12*p,540,1000); rafaga(c,540,900,'#c9782a','#e39a3e',t,16,.4); luz(c,540,880,640,'#fff3c0',.6,'suma'); pegado(c,540,1330-60*q,2.35,.05+.03*math.sin(t*3)); 
    for k in range(7): a=k*.9+t*1.1; X=540+430*math.cos(a); Y=900+400*math.sin(a); line(c,[(X-20,Y),(X+20,Y)],9,'#ffffff'); line(c,[(X,Y-20),(X,Y+20)],9,'#ffffff')
def k13(c,t,u,p): # Claudsito mira una curita
    cam(c,1.35+.15*p,520,1150,-.02); fondo(c,'sala',8); tinte(c,'#d69a5a',.45); pegado(c,800,1420,2.1,.05); tamal(c,350,1620,h=480,w=350,legs=0,eye='brillo',ojos=1.25,look=(.8,-.1),mo='o',mop=.5,cejas='alza',hl=(-20,40),hr=(150,-70+10*math.sin(t*9))); vineta(c,'#1b0a10',.65,540,1150,320,900)
def k14(c,t,u,p): # hace 20 anos: encuentra los pedazos
    cam(c,1.04+.12*p,540,1080,.02-.03*p); fondo(c,'sala',2); tinte(c,'#4a4a90',.85); ox=250; c.save(); c.translate(ox-250,0); piso(c,330,1560,220); pedazos(c,690,1590,1,190,1.0); abuelo(c,330,1560,1.15,joven=True,look=(.7,.7),mo='o',mop=.7,cejas='pena',hl=(-20,50),hr=(110,-20)); c.restore()
    x,y=600,1270; luz(c,x,y+60,560,'#ffc45a',.55,'suma'); line(c,[(x-28,y-10),(x,y-58),(x+28,y-10)],9); caja(c,x-36,y-10,72,96,12,'#ffd877',11,.4,.1); caja(c,x-44,y+76,88,22,8,'#7a4526',9)
    tinte(c,'#e2b06a',.45); vineta(c,'#0a0618',.75); c.save(); c.translate(540,470); k=max(.01,back(rg(u,.05,.25))); c.scale(k,k); c.rotate(-.05); text(c,'HACE 20 AÑOS',0,45,130,'#ffd23c',INK,26); c.restore()
def k15(c,t,u,p): # la ve llorar por la puerta
    cam(c,1.05+.14*p,560,1080); fondo(c,'boda',5); tinte(c,'#6a5a9a',.6); abuela(c,740,1550,1.0,ojo='sleep',flor=True,mo='sad',cejas='pena',hl=(120,-60),hr=(-120,-60),rot=.02*math.sin(t*5)); 
    for q in(-1,1): g=(t*.9+.5*(q>0))%1; gota(c,740+q*78,1290+100*g,.9*(1-g*.4))
    caja(c,-300,-300,560,2500,4,'#4a2a18',16); abuelo(c,270,1560,1.1,joven=True,look=(.9,-.1),mo='flat',cejas='pena',hl=(-10,60),hr=(-60,-60)); tinte(c,'#e2b06a',.4); vineta(c,'#120818',.7)
def k16(c,t,u,p): # pega el jarron, con un pedazo en el bigote
    cam(c,1.2+.1*p,540,1130); fondo(c,'cocina',5); tinte(c,'#6a5a9a',.7); luz(c,640,1000,620,'#ffc45a',.4,'suma'); abuelo(c,360,1610,1.3,joven=True,look=(.8,.1),mo='flat',cejas='enojo',hl=(20,40),hr=(150,-60+14*math.sin(t*12))); trozo(c,285,1310,.6,TROZOS[1][3],36,1); trozo(c,500,985,-.3,TROZOS[4][3],32,2); mesa(c,1560,'#7a4526','#b87440'); pegado(c,760,1580,1.55,.04+.02*math.sin(t*12))
    caja(c,470,1500,64,110,12,'#ffffff',10); caja(c,488,1462,28,44,8,'#ff5a4a',9); tinte(c,'#e2b06a',.4); vineta(c,'#120818',.7)
def k17(c,t,u,p): # veinte anos sin decirme nada
    m=habla(t,'w1'); cam(c,1.5+.2*p,540,1190); fondo(c,'sala',9); tinte(c,'#c98aa8',.45); abuela(c,540,1650,1.3,ojo='brillo',look=(.4,-.1),mo='open' if m else 'o',mop=.9*m+.2,cejas='pena',hl=(-40,-130),hr=(40,-130)); vineta(c,'#1b0410',.7,540,1190,280,820)
def k18(c,t,u,p): # los mismos que tu
    m=habla(t,'v3'); fin=t>F['v3']+.13; cam(c,1.2+.12*p,540,1170); fondo(c,'sala',7); tinte(c,'#e6b06a',.35); luz(c,540,1000,700,'#ffd27a',.2,'suma')
    abuelo(c,300,1590,1.15,look=(.9,0),mo='open' if m else 'smile',mop=.8*m,cejas='alza',hl=(-20,50),hr=(30,50)); abuela(c,800,1590,1.05,look=(-.9,-.1),ojo='wide' if fin else 'brillo',mo='dientes' if fin else 'flat',cejas='alza' if fin else 'pena',hl=(20,50),hr=(-20,60))
    if fin: 
        k=ss(rg(t,F['v3']+.13,F['v3']+.33)); tamal(c,555,mix(1980,1690,k),h=360,w=290,eye='wide',look=(math.copysign(.9,math.sin(u*9)),-.4),mo='dientes',cejas='alza',hl=(10,60),hr=(-10,60))
    vineta(c,'#1b0a10',.55)
def corazon(c,x,y,k): c.save(); c.translate(x,y); c.scale(k,k); c.move_to(0,40); c.curve_to(-95,-30,-40,-100,0,-46); c.curve_to(40,-100,95,-30,0,40); fs(c,ROJO,14); c.restore()
def k19(c,t,u,p): # abrazo
    cam(c,1.12+.1*p,540,1170); fondo(c,'sala',5); luz(c,540,1000,800,'#ffc86b',.25,'suma'); piso(c,540,1570,420); b=.025*math.sin(t*4); abuelo(c,370,1560,1.12,ojo='happy',mo='smile',rot=.10+b,hl=(-20,50),hr=(70,30)); abuela(c,740,1560,1.02,ojo='happy',mo='smile',rot=-.08+b,hl=(-60,-10),hr=(-20,50))
    tamal(c,560,1585,h=330,w=275,eye='happy',mo='open',mop=.8,hl=(-70,-40),hr=(70,-40),rot=b*2)
    for j in range(4): q=(t*.7+j/4)%1; corazon(c,300+j*160+20*math.sin(q*6+j),960-330*q,.5*math.sin(q*math.pi)+.01)
def k20(c,t,u,p): # Bolillo duerme en el jarron
    cam(c,1.0+.22*ss(p),560,1010); fondo(c,'sala',4); tinte(c,'#5a5aa0',.55); luz(c,620,900,640,'#ffd27a',.35,'suma'); piso(c,620,1575,260); nido(c,620,1570,2.05,t); tamal(c,215,1590,h=390,w=300,eye='happy',mo='smile',look=(.8,-.4),hl=(-20,50),hr=(40,-120),rot=.05); zetas(c,760,780,t,1.1); vineta(c,'#0b0416',.55)
def familia(c,t,til,susto):
    piso(c,170,1545,190); piso(c,440,1560,190); piso(c,860,1570,190)
    e=dict(ojo='wide',mo='o',mop=1.1,cejas='alza') if susto else dict(ojo='happy',mo='smile')
    abuelo(c,95,1500,.95,hl=(-20,-120) if susto else (-20,50),hr=(120,-130) if susto else (30,50),look=(.9,0),**e); abuela(c,335,1450,.84,hl=(-30,-130) if susto else (-10,50),hr=(110,-120) if susto else (20,50),look=(.9,0),**e)
    nido(c,860,1570,1.4,t,til)
def k21(c,t,u,p): # y en tu casa
    cam(c,1.02+.1*p,540,1100); fondo(c,'sala',4); luz(c,540,1000,900,'#ffc86b',.2,'suma'); familia(c,t,0,False); m=.4+.5*abs(math.sin(t*13)) if t<F['g1'] else 0
    tamal(c,570,1640,h=430,w=325,eye='open',ojos=1.1,look=(0,0),mo='open' if m else 'smile',mop=m,cejas='alza',hl=(-60,-110),hr=(70,-90)); zetas(c,940,960,t,.8); vineta(c,'#1b0a10',.45)
def k22(c,t,u,p): # se recarga y casi se rompe otra vez
    a=ss(rg(u,.12,.42)); w=.30*a+.05*math.sin(u*16)*a; cam(c,1.06+.12*back(rg(u,.3,.5)),mix(560,610,a),1110,0,tem(t,9*(u>.3)*math.exp(-(u-.3)*3) if u>.3 else 0)); fondo(c,'sala',4); familia(c,t,w,u>.35)
    s2=u>.35; tamal(c,570+60*a,1640,h=430,w=325,eye='wide' if s2 else 'happy',ojos=1.3 if s2 else 1,look=(.9,-.4),mo='dientes' if s2 else 'smile',cejas='alza' if s2 else None,hl=(-60,-130) if s2 else (-30,50),hr=(120,-90) if s2 else (90,-60),rot=.12*a); vineta(c,'#1b0a10',.45)
    if s2:
        for k in range(5): an=-2.3+k*.4; line(c,[(950+190*math.cos(an),1080+190*math.sin(an)),(950+250*math.cos(an),1080+250*math.sin(an))],15,'#ffffff')
PL=[(0,k3,''),(at('a1',.60),k2,'w'),(I['c1']-.1,k4,''),(I['v1']-.1,k5,''),(F['v1']+.12,k6,''),(I['w0']-.14,k9b,'w'),(I['v2']-.1,k9,''),(I['b2']-.12,k11,'w'),(I['b3']-.12,k12,'w'),(at('b3',.48),k13,''),(I['d1']-.12,k14,'w'),(at('d1',.40),k16,'w'),(at('d1',.68),k15,'w'),(I['w1']-.12,k17,'w'),(I['v3']-.1,k18,''),(I['e1']-.62,k19,'w'),(I['e1']+.35,k20,'w'),(I['g1']-.12,k21,'w'),(F['g1']+.3,k22,'')]
CT,frame=montar(PL,FIN,SUB)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.1) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']
    m.golpe(0,1.2); m.pizz(.1,CT[1],(62,65,69,65),.08,.2); m.metales(CT[1],(38,45,50),.8,.06); m.pizz(CT[1]+.3,CT[2],(50,53,57,56),.09,.24)
    m.golpe(CT[3],.9); m.golpe(CT[4],1.5); m.metales(CT[4],(63,66,69),.5,.07); x=CT[4]+.35
    for q in range(3): m.e(x+q*.16,s.sl(3900,4100,.06),.03)
    for n in(57,60,64): m.m(CT[5],s.colchon(n,CT[6]-CT[5]+.2),.06)
    m.golpe(CT[6],.8); m.e(F['v2']+.25,s.noise(.3,[900,3000],'band',5)*(1+np.sin(2*np.pi*28*s.T(.3))),.18)
    m.e(CT[7]+.1,s.sl(170,400,.45,'saw')*(1+.6*np.sign(np.sin(2*np.pi*19*s.T(.45)))),.05); m.cristal(CT[8]+.05,(72,76,79,84,88,91),.11); m.m(CT[8],s.colchon(60,CT[10]-CT[8]+.3),.07); m.m(CT[8],s.colchon(64,CT[10]-CT[8]+.3),.06)
    a,b=CT[10],CT[13]
    for n in(57,60,64): m.m(a,s.colchon(n,b-a+.5),.075)
    for j,n in enumerate((76,72,69,71,72,76,79,77,76,72)):
        if a+j*.52<b: m.m(a+.1+j*.52,s.box(n,1.5),.10)
    for n in(53,57,60): m.m(CT[13],s.colchon(n,CT[15]-CT[13]),.06)
    m.e(F['v3']+.12,s.kick(),.7); m.m(F['v3']+.12,s.mar(84,.4),.16); m.m(F['v3']+.3,s.mar(79,.4),.16)
    a=CT[15]; q=.24
    m.melodia(a,q,[(72,1),(76,1),(79,1),(84,1),(83,1),(79,1),(76,1),(79,1),(81,1),(79,1),(77,1),(76,1),(74,1),(76,1),(77,1),(79,1),(84,1),(79,1),(76,1),(72,1),(74,1),(76,1),(74,1),(72,1),(76,1),(79,1),(84,1),(88,1)][:int((CT[18]-a)/q)],lambda n,d:s.box(n,1.0),.085)
    x=a; j=0
    while x<CT[18]-.1: m.m(x,s.tuba((48,55,53,55)[j%4],.3),.14); x+=.48; j+=1
    m.e(CT[18]+.15,s.sl(300,700,.3,'saw'),.05); m.golpe(CT[18]+.36,1.2); m.metales(CT[18]+.36,(60,63,66,69),.5,.07)
    for q in range(4): m.e(CT[18]+.55+q*.13,s.mar(91-q%2*3,.1),.16)
    m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/j3.wav')
