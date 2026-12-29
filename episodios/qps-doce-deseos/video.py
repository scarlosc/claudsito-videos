"python3 episodios/qps-doce-deseos/video.py salida.mp4 | hoja out.png .5 | hoja out.png t1 t2 | audio x"
import sys,os,pickle; os.environ['LARGO_VERT']='1'; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
from largo import *
from guion import G
V=pickle.load(open('/tmp/voz_dd.pkl','rb')); I={}; F={}; t_=.12
for i,q,x,p in G: I[i]=t_; F[i]=t_+len(V[i])/44100; t_=F[i]+p
FIN=math.ceil(t_*30)/30; SUB=[z for z in trozos(G,I,F,21) if z[0]<I['h2']-.01]; AZ=random.Random(12)
def ident(c): c.identity_matrix()
def flash(c,a,col='#ffffff'):
    if a>0: c.save(); ident(c); c.set_source_rgba(*rgb(col,a)); c.paint(); c.restore()
def uva(c,x,y,r,al=1):
    p=lambda: el(c,x,y,r*.92,r*1.16); p(); fs(c,'#a6d957',0); vol(c,p,x,y,r*1.1,.75,.42,'#2c6a14'); p(); fs(c,None,max(5,r*.15)); el(c,x,y-r*1.0,r*.16,r*.09); fs(c,'#7a5a2a',0)
def barra(c,n,pulso=0):
    "doce uvas arriba: las que faltan por pedir"
    c.save(); ident(c); rr(c,96,196,888,92,46); c.set_source_rgba(.07,.03,.10,.62); c.fill()
    for i in range(12):
        x=147+i*71.5; 
        if i<n: uva(c,x,244,25*(1+(.28*pulso if i==n-1 else 0)))
        else: el(c,x,244,22,23); c.set_line_width(5); c.set_source_rgba(1,1,1,.32); c.stroke()
    c.restore()
def sello(c,k,x=540,y=560,z='CONCEDIDO',rot=-.16,col='#e0243f'):
    if k<=0: return
    c.save(); ident(c); c.translate(x,y); c.rotate(rot); s=mix(2.6,1,min(1,k*1.0)**.6); c.scale(s,s); c.push_group(); rr(c,-330,-88,660,176,26); c.set_source_rgba(1,.97,.92,.94); c.fill_preserve(); c.set_line_width(16); c.set_source_rgba(*rgb(col)); c.stroke(); rr(c,-306,-64,612,128,16); c.set_line_width(6); c.stroke(); text(c,z,0,37,102,col); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(min(1,k*2)); c.restore()
def deseo(c,ls,p,x=540,y=520,sz=92):
    "nube con el deseo escrito"
    if p<=0: return
    c.save(); ident(c); c.translate(x,y); s=back(p); c.scale(max(.01,s),max(.01,s)); w=390; h=len(ls)*54+72
    for lw,cc in((26,INK),(0,'#ffffff')):
        for a in range(10): 
            an=a*math.pi/5; el(c,w*.82*math.cos(an),h*.72*math.sin(an),118,100); c.set_source_rgba(*rgb(cc)); 
            if lw: c.set_line_width(lw); c.stroke()
            else: c.fill()
    el(c,0,0,w*.86,h*.8); c.set_source_rgba(1,1,1,1); c.fill()
    for i,z in enumerate(ls): text(c,z,0,(i-(len(ls)-1)/2)*sz*1.08+sz*.34,sz,INK)
    c.restore()
def moneda(c,x,y,r,rot=0,g=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(max(.12,abs(g)),1); p=lambda: el(c,0,0,r,r); p(); fs(c,'#ffc93c',0); vol(c,p,0,0,r,.6,.35,'#7a3a00'); p(); fs(c,None,max(6,r*.13)); el(c,0,0,r*.74,r*.74); fs(c,None,max(4,r*.06),'#b87a10'); text(c,'$',0,r*.40,r*1.12,'#b87a10'); c.restore()
PAL=[('#e3aa80','#120c14','gorra','#2b2b3a','#e0243f'),('#d99c70','#7a2f1c','largo','#ff8bd0','#e0488f'),('#c98a5e','#2a1a22','mechon','#ffc93c','#c98a10'),('#efc09a','#c9762a','chongo','#5fb0ff','#2f6fe0'),('#b87a50','#17131c','largo','#7be05a','#3f9a35'),('#e8b088','#4a2a5a','mechon','#ff7a4d','#c04a20'),('#dba07a','#3a2830','gorra','#a77bff','#6a3fd0')]
def gente(i): a=PAL[i%7]; return dict(piel=a[0],pelo=a[1],estilo=a[2],ropa=a[3],ropa2=a[4],gorra=a[4],pant=('#33467e','#3a3f55','#5b2a6e')[i%3],zap='#ffffff',capucha=i%2==0)
NARIZ=dict(hr=(-60,-116),cr=(74,-20))     # mano a la nariz
# 1. flotas
def p1(c,t,u,p):
    b=math.sin(t*2.7); cam(c,1.20+.05*p,950,480,rot=.02*math.sin(t*1.7)); flz(c,'sala',1.5); caja(c,LX,-760,LW,600,0,'#f1dcc0',16); caja(c,LX,-176,LW,44,6,'#c98a2b',12)
    for i in range(6): a=i*1.05+t*.5; uva(c,955+400*math.cos(a),330+330*math.sin(a*1.3),25)
    x,y=920+26*math.sin(t*1.9),690+14*b; hx,hy=1010+16*b,905; line(c,[(x+50,y-16),(x+130,y+110),(hx,hy)],16); line(c,[(x+50,y-16),(x+130,y+110),(hx,hy)],8,'#ffc93c')
    c.save(); c.translate(x,y); c.rotate(.17+.08*math.sin(t*2.1)); persona(c,0,0,1.14,TU,eye='wide',ojos=1.1,look=(.3*math.sin(t*4),.6),mo='open',mop=1.1,cejas='pena',hl=(-150+20*math.sin(t*9),-30+40*math.cos(t*9)),hr=(150-20*math.sin(t*8),-40+40*math.cos(t*8)),step=math.sin(t*7),viento=20*math.sin(t*3)); c.restore()
    for k in range(5): a=math.pi*(.1+k*.2); q=1+.25*abs(b); line(c,[(x+140+150*q*math.cos(a),-120+34*q*math.sin(a)),(x+140+205*q*math.cos(a),-116+62*q*math.sin(a))],10,'#ffd23c')
    persona(c,1230,1430,1.08,TIA,eye='wide',look=(-.6,-.9),mo='open',mop=.9,cejas='alza',hl=((hx-(1230-98*1.08))/1.08,(hy-(1430-385*1.08))/1.08),cl_=(-90,-20),hr=(60,130),rot=.03*b); persona(c,640,1440,1.0,ABUELO,eye='wide',look=(.4,-.9),mo='o',hl=(-60,130),hr=(70,-90),rot=-.03*b)
    vin(c,a=.45); sello(c,rg(u,1.75,1.95),y=1230)
# 2. la premisa
def p2(c,t,u,p):
    d=F['a2']-I['a2']; s=ss(rg(u,d*.40,d*.56)); c.save(); cam(c,1.18-.02*p,960,540,rot=.04*math.sin(t)); flz(c,'noche',3)
    for k,(cx,cy) in enumerate(((610,40),(1310,-80),(960,-330),(560,900))): q=(t*.8+k*.27)%1; R=300*ss(q*1.6); al=1-q; [ (line(c,[(cx+R*.72*math.cos(a),cy+R*.72*math.sin(a)+60*q*q),(cx+R*math.cos(a),cy+R*math.sin(a)+70*q*q)],8,mezcla('#1a1748',('#ffd23c','#ff4f7a','#5fd0ff','#7be05a')[k],al))) for a in [i*math.pi/9 for i in range(18)]]
    z=1+.25*s; c.translate(960,430); c.scale(z,z); p_=lambda: el(c,0,0,400,400); p_(); fs(c,'#c98a2b',18); vol(c,p_,0,0,400,.4,.4); el(c,0,0,348,348); fs(c,'#fffaf0',14)
    for i in range(12): a=(i+1)*math.pi/6; r=278; b=back(rg(u,.05+i*.06,.25+i*.06)); uva(c,r*math.sin(a),-r*math.cos(a),44*b+.1)
    m=(1-ss(rg(u,0,.9)))*-.7; 
    for a,l,w in((m*.25,.42,30),(m,.60,22)): line(c,[(0,0),(348*l*math.sin(a),-348*l*math.cos(a))],w)
    el(c,0,0,28,28); fs(c,'#e0243f',10); c.restore(); vin(c,a=.6)
    k=ss(rg(u,d*.40,d*.56)); 
    if k>0:
        c.save(); ident(c); c.translate(0,mix(1100,0,back(k))); persona(c,540,1980,1.62,TU,eye='happy' if (t*1.7)%1<.35 else 'open',look=(0,-.7),mo='o' if u<d*.8 else 'smile',mop=1.1,hl=(-40,150),hr=(-10,-70),cr=(110,30)); uva(c,540+98*1.62-20,1980-385*1.62-118,46); c.restore()
    barra(c,12); sello(c,rg(u,d*.74,d*.80),y=640,z='AL PIE DE LA LETRA') if False else None
# 3-4. dinero
def p3(c,t,u,p):
    cam(c,1.34+.12*ss(p),960,440); flz(c,'calle',4); tinte(c,'#ffd9b0',.25)
    luz(c,960,-200,1300,'#ffd070',.55,'suma'); 
    for i in range(18): a=random.Random(i); q=(t*.35+a.random())%1; el(c,560+a.random()*800,-300+q*1300,5,5); c.set_source_rgba(1,.88,.5,.8*math.sin(q*math.pi)); c.fill()
    persona(c,960,1120,1.24,TU,eye='happy',mo='smile',hl=(-150,-150),hr=(150,-150),rot=.02*math.sin(t*3),viento=8*math.sin(t*4)); vin(c,a=.5); barra(c,11,1-rg(u,0,.4)); deseo(c,['QUE ME','LLUEVA DINERO'],rg(u,.35,.6),y=500,sz=88)
MO=[(AZ.uniform(430,1490),AZ.uniform(0,1),AZ.uniform(36,74),AZ.uniform(1.5,2.4),AZ.uniform(-5,5)) for _ in range(46)]
def p4(c,t,u,p):
    sh=10*tem(t,1); cam(c,1.22+.10*p,960,480,dx=sh,dy=sh*.6); flz(c,'calle',4); tinte(c,'#ffd9b0',.2)
    for x,q0,r,v,sp in MO[:26]: q=(q0+u*v*.8)%1; moneda(c,x,-420+q*1700,r*.62,sp*t,math.cos(sp*t*1.7))
    for i in range(26): moneda(c,520+(i*97)%900,1190+(i%4)*36-90*rg(p,0,1)*(i%3)*.4,46,i,.55+.4*((i*7)%3)/2)
    d=abs(math.sin(u*17)); persona(c,960,1150+14*d,1.24,TU,eye='apretados',mo='dientes',hl=(-30,-190+16*d),cl_=(-150,-60),hr=(30,-190+16*d),cr=(150,-60),rot=.03*tem(t,1),step=math.sin(t*16))
    for x,q0,r,v,sp in MO[26:40]: 
        q=(q0+u*v)%1; y=-420+q*1750; X=960+(x-960)*.8
        if abs(X-960)<230 and y>300: k=rg(y,300,900); X+=(1 if X>960 else -1)*k*340; y=300-260*4*k*(1-k)+k*560
        moneda(c,X,y,r,sp*t,math.cos(sp*t*1.4))
    for k in range(3): a=t*6+k*2.1; text(c,'✦',960,0,1); c.save(); c.translate(960+190*math.cos(a),250+46*math.sin(a)); c.rotate(a); [c.line_to((34 if i%2==0 else 14)*math.cos(i*math.pi/5),(34 if i%2==0 else 14)*math.sin(i*math.pi/5)) for i in range(10)]; c.close_path(); fs(c,'#ffd23c',8); c.restore()
    vin(c,a=.45); barra(c,10); sello(c,rg(u,.12,.30),y=520)
# 5-6. los ex
def puerta(c,ab=0,luzz=0):
    caja(c,650,-60,620,1010,10,'#5a2f22',16); c.rectangle(690,-20,540,960); lin(c,0,-20,0,940,((0,'#2a1f5c',1),(1,'#8a5bc0',1))); c.fill_preserve(); c.set_line_width(12); c.set_source_rgba(*rgb(INK)); c.stroke()
    if luzz: luz(c,960,420,620,'#ffd0f0',luzz,'suma')
def hoja_puerta(c,ab):
    c.save(); c.translate(690,-20); c.transform(C.Matrix(xx=max(.05,1-ab*.95),yx=.16*ab)); caja(c,0,0,540,960,6,'#b4552f',15); [caja(c,60+230*i,70+430*j,190,360,10,'#c96a3c',11) for i in(0,1) for j in(0,1)]; el(c,486,500,24,24); fs(c,'#ffc93c',10); c.restore()
def p5(c,t,u,p):
    kn=max(0,math.sin(u*20))*(u>.9); cam(c,1.30+.08*ss(p),960,470,dx=5*kn); flz(c,'sala',3); puerta(c); hoja_puerta(c,0); persona(c,860,1290,1.2,TU,espalda=True,hl=(-70,-60+20*math.sin(t*9)),hr=(70,-60-20*math.sin(t*9)),rot=.03*math.sin(t*8))
    for k in range(3): q=(t*.8+k/3)%1; x,y=1080+k*60,560-300*q; s=.9*math.sin(q*math.pi); c.save(); c.translate(x,y); c.scale(max(.01,s),max(.01,s)); c.move_to(0,30); c.curve_to(-60,-14,-26,-50,0,-16); c.curve_to(26,-50,60,-14,0,30); fs(c,'#ff4f7a',9); c.restore()
    vin(c,a=.5); barra(c,10,1-rg(u,0,.4)); deseo(c,['QUE REGRESE','MI EX'],rg(u,.35,.6),y=480,sz=92)
def p6(c,t,u,p):
    o=back(rg(u,0,.18)); z=1.42-.24*ss(rg(p,0,.6)); cam(c,z,960,440,dx=8*tem(t,1)*(u<.25)); flz(c,'sala',3); puerta(c,1,.35)
    c.save(); c.rectangle(690,-20,540,960); c.clip()
    for k,(i,x,y,s) in enumerate(((0,800,900,1.0),(1,1120,900,1.0),(3,960,880,1.06))): persona(c,x,y-40+10*math.sin(t*8+k*2),s,gente(i),eye='happy',mo='open',hl=(-40,-160+24*math.sin(t*11+k)),hr=(50,-150+24*math.cos(t*11+k)))
    for k,(i,x,y,s) in enumerate(((2,830,1130,1.0),(4,1100,1130,1.0))): persona(c,x,y+12*math.sin(t*9+k),s,gente(i),eye='happy' if k else 'open',mo='open',mop=1,hl=(-30,-120+30*math.sin(t*10+k)),hr=(40,-130-30*math.sin(t*10+k)))
    c.restore(); c.save(); c.translate(690,-20); c.transform(C.Matrix(xx=-.30,yx=.10)); caja(c,0,0,540,960,6,'#b4552f',15); c.restore()
    for k,(i,x) in enumerate(((5,600),(6,1330))): persona(c,mix(960,x,ss(rg(u,.15,.5))),1200+10*math.sin(t*9+k),1.08,gente(i),eye='happy',mo='open',hl=(-50,-140+24*math.sin(t*10+k)),hr=(50,-140-24*math.sin(t*10+k)))
    persona(c,960,1420,1.28,TU,espalda=True,hl=(-20,-150),cl_=(-130,-30),hr=(20,-150),cr=(130,-30),rot=.02*tem(t,1),viento=20*(u<.3)); vin(c,a=.5); barra(c,9); sello(c,rg(u,.30,.48),y=470)
# 7-8. carro
def monio(c,x,y,k=1):
    c.save(); c.translate(x,y); c.scale(k,k)
    for q in(-1,1): c.move_to(0,0); c.curve_to(q*60,-120,q*190,-110,q*170,-10); c.curve_to(q*180,70,q*60,60,0,0); c.close_path(); fs(c,'#e0243f',12); c.move_to(0,0); c.line_to(q*90,130); c.line_to(q*40,120); c.line_to(q*20,10); c.close_path(); fs(c,'#b81634',11)
    el(c,0,0,34,32); fs(c,'#ff5a70',11); c.restore()
def p7(c,t,u,p):
    cam(c,1.20+.05*p,960,480); flz(c,'calle',3); tinte(c,'#ffe0c0',.2); luz(c,960,500,900,'#ffd070',.4,'suma'); s=lambda:(c.move_to(600,1040),c.curve_to(600,860,640,800,740,770),c.curve_to(790,600,860,560,960,560),c.curve_to(1080,560,1140,610,1190,770),c.curve_to(1300,800,1330,870,1330,1040),[c.curve_to(1330-i*73-20,1075,1330-i*73-53,1005,1330-(i+1)*73,1040) for i in range(10)],c.close_path()); s(); fs(c,'#f3ecff',0); vol(c,s,900,720,420,.4,.35,'#3a2a6a'); s(); fs(c,None,15)
    for x in(720,860,1040,1200): line(c,[(x,800),(x+(x-960)*.12,980)],8,'#b9add6')
    monio(c,960,585,1.1); persona(c,960,1330,1.12,TU,eye='brillo',mo='open',hl=(-120,-110+20*math.sin(t*12)),hr=(120,-110-20*math.sin(t*12)),step=math.sin(t*12)) if False else None
    persona(c,620,1330,1.10,TU,eye='brillo',look=(.6,-.3),mo='open',hl=(-50,-120+20*math.sin(t*12)),hr=(60,-130-20*math.sin(t*12)),rot=.04*math.sin(t*9)); vin(c,a=.45); barra(c,9,1-rg(u,0,.4)); deseo(c,['UN CARRO','NUEVO'],rg(u,.35,.6),y=500,sz=98)
def carrito(c,x,y,k=1,t=0):
    c.save(); c.translate(x,y); c.scale(k,k); b=lambda:(c.move_to(-150,-24),c.curve_to(-156,-80,-120,-92,-84,-96),c.curve_to(-60,-160,-30,-170,20,-170),c.curve_to(76,-170,92,-140,106,-96),c.curve_to(150,-90,158,-66,152,-24),c.close_path()); b(); fs(c,'#e0243f',0); vol(c,b,-10,-90,150,.5,.35); b(); fs(c,None,11); c.move_to(-58,-98); c.curve_to(-44,-140,-26,-148,14,-148); c.line_to(14,-98); c.close_path(); fs(c,'#bfe6ff',8); c.move_to(26,-98); c.line_to(26,-148); c.curve_to(60,-146,72,-130,82,-98); c.close_path(); fs(c,'#bfe6ff',8); el(c,140,-62,12,14); fs(c,'#ffe08a',6)
    for q in(-84,88): el(c,q,-18,34,34); fs(c,'#2b2b3a',9); el(c,q,-18,14,14); fs(c,'#dfe3ee',6); line(c,[(q-10*math.cos(t*14),-18-10*math.sin(t*14)),(q+10*math.cos(t*14),-18+10*math.sin(t*14))],5)
    c.restore()
def p8(c,t,u,p):
    d=F['d2']-I['d2']; a=u<d*.38
    if a:
        cam(c,1.7+.5*ss(rg(u,0,.4)),960,860); flz(c,'calle',6); k=rg(u,0,.28)
        c.save(); c.translate(960+900*k*k,700-500*k); c.rotate(.6*k); c.move_to(-360,340); c.curve_to(-340,0,-120,-200,0,-200); c.curve_to(140,-200,340,0,360,340); c.close_path(); fs(c,'#f3ecff',14); c.restore()
        el(c,960,1000,120,18); c.set_source_rgba(0,0,0,.35); c.fill(); carrito(c,960,1002,.62*(.7+.3*back(rg(u,.1,.35))),0); luz(c,960,900,240,'#ffe9a0',.35,'suma')
    else:
        v=u-d*.38; X=mix(700,1080,rg(v,0,1.3)); cam(c,1.36+.05*p,X*.6+960*.4,560,rot=.012*tem(t,1)); flz(c,'calle',3); tinte(c,'#ffe0c0',.2); y=1130+6*abs(math.sin(t*16))
        for k in range(3): q=(t*2+k/3)%1; el(c,X-230-120*q,y-20-60*q,16+34*q,14+28*q); c.set_source_rgba(1,1,1,.6*(1-q)); c.fill()
        persona(c,X,y-120,1.12,TU,sentado=True,piernas=False,eye='tired',look=(.7,0),mo='flat',hl=(60,120),cl_=(-50,90),hr=(70,96),cr=(90,60),rot=.03*math.sin(t*9))
        for q in(-1,1): tubo(c,[(X+q*40,y-150),(X+q*170,y-250),(X+q*190,y-30)],58,TU['pant']); el(c,X+q*206,y-16,54,26); fs(c,'#ffffff',10)
        carrito(c,X,y,1.18,t); 
    vin(c,a=.45); barra(c,8); sello(c,rg(u,d*.70,d*.70+.18),y=500)
# 9-10. todos te hacen caso
def p9(c,t,u,p):
    cam(c,1.42+.10*ss(p),960,470); flz(c,'calle',5); luz(c,960,400,800,'#8f5cff',.35,'suma'); persona(c,960,1150,1.30,TU,eye='open',look=(0,0),mo='smile',cejas='alza',hl=(-60,130),hr=(80,-170),cr=(120,-40)); caja(c,1190,470,200,130,30,'#ffffff',12) if False else None
    c.save(); c.translate(960+178*1.30,1150-(385+170)*1.30-40); line(c,[(0,34),(6,-40)],34); line(c,[(0,34),(6,-40)],20,TU['piel']); c.restore(); vin(c,a=.5); barra(c,8,1-rg(u,0,.4)); deseo(c,['QUE TODOS ME','HAGAN CASO'],rg(u,.35,.6),y=480,sz=86)
FILA=[(i,x,y,s) for i,(x,y,s) in enumerate(((560,930,.70),(790,910,.68),(1130,910,.68),(1370,930,.70),(500,1150,.92),(1430,1150,.92)))]
def p10(c,t,u,p):
    d=F['e2']-I['e2']; m=ss(rg(u,d*.16,d*.30)); g=ss(rg(u,d*.50,d*.60)); cam(c,mix(1.62,1.16,ss(rg(u,d*.40,d*.62))),960,mix(330,520,ss(rg(u,d*.40,d*.62)))); flz(c,'calle',2); tinte(c,'#ffe0c0',.15)
    ra=8*math.sin(t*26)
    for i,x,y,s in FILA: persona(c,x,y,s,gente(i),eye='open',look=((960-x)/700,.1),mo='flat',hl=(-40,140),hr=(mix(40,-60+ra,g),mix(140,-116,g)),cr=(mix(40,74,g),mix(70,-20,g)))
    persona(c,960,1190,1.12,TU,eye='open' if g<.6 else 'wide',look=(0 if g<.6 else .9*math.copysign(1,math.sin(u*7)),0),mo='flat' if g<.6 else 'dientes',cejas='pena' if g>.6 else None,hl=(-40,140),hr=(mix(40,-60+ra,m),mix(140,-116,m)),cr=(mix(40,74,m),mix(70,-20,m)))
    # paloma y perrito tambien
    c.save(); c.translate(1190,1330); el(c,0,-60,90,62); fs(c,'#c98a4a',12); el(c,70,-130,60,54); fs(c,'#c98a4a',12); el(c,116,-120,16,12); fs(c,INK,0); el(c,86,-146,8,9); fs(c,INK,0); c.move_to(34,-170); c.curve_to(10,-150,14,-100,34,-96); c.close_path(); fs(c,'#8a5426',10)
    for q in(-50,-16,40): line(c,[(q,-20),(q,10)],26); line(c,[(q,-20),(q,10)],14,'#c98a4a')
    px,py=mix(66,112+ra*.5,g),mix(4,-100,g); line(c,[(60,-40),(120,-50 if g>.3 else -20),(px,py)],28); line(c,[(60,-40),(120,-50 if g>.3 else -20),(px,py)],15,'#c98a4a'); c.move_to(-86,-80); c.curve_to(-130,-110,-120,-150,-104,-160); c.set_line_width(26); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(13); c.set_source_rgba(*rgb('#c98a4a')); c.stroke(); c.restore()
    vin(c,a=.45); barra(c,7); sello(c,rg(u,d*.72,d*.72+.18),y=430)
# 11-12. mas tiempo
def p11(c,t,u,p):
    cam(c,1.36+.08*ss(p),960,470); flz(c,'cuarto',5); luz(c,960,500,800,'#5fd0ff',.3,'suma'); persona(c,960,1160,1.28,TU,eye='happy',mo='smile',hl=(150,-30),cl_=(10,40),hr=(-150,-30),cr=(-10,40)); reloj(c,960,770,150,t*.8,t*.2,1); vin(c,a=.5); barra(c,7,1-rg(u,0,.4)); deseo(c,['TENER MÁS','TIEMPO'],rg(u,.35,.6),y=490,sz=98)
def p12(c,t,u,p):
    d=F['f2']-I['f2']; cam(c,1.20+.04*p,960,480); flz(c,'cuarto',9); tinte(c,'#6a5aa8',.4)
    for k,(z,col,y) in enumerate((('LUNES','#3f7be0',26),('LUNES','#3f7be0',214),('LUNES','#3f7be0',402))):
        b=back(rg(u,d*(.30+.17*k),d*(.30+.17*k)+.18))
        if b>0: c.save(); c.translate(960+8*tem(t,.3)*(b<1),y); c.rotate((-.05,.04,-.03)[k]); c.scale(max(.01,mix(1.6,.92,min(1,b))),max(.01,mix(1.6,.92,min(1,b)))); caja(c,-300,-96,600,192,26,'#fffdf6',14); c.save(); rr(c,-300,-96,600,192,26); c.clip(); c.rectangle(-310,-100,150,210); fs(c,col,0); c.restore(); rr(c,-300,-96,600,192,26); fs(c,None,14); text(c,str(k+1),-232,48,130,'#ffffff'); text(c,z,68,42,118,INK); c.restore()
    persona(c,960,1420,1.18,TU,eye='tired',look=(0,-.5),mo='flat',cejas='pena',hl=(-60,130),hr=(90,-30),cr=(110,50),rot=.02*math.sin(t*1.5)); c.save(); c.translate(960+(98+90)*1.18,1420-(385+30)*1.18+30); taza(c,0,0,.72,'#e0488f',1,t); c.restore()
    vin(c,a=.6); barra(c,6); sello(c,rg(u,d*.90,d*.90+.18),y=1290) if False else None
# 13-14. todo diferente
def p13(c,t,u,p):
    n=6-int(5*rg(u,.15,1.1)); r=ss(rg(p,.62,1)); cam(c,1.95-.1*p+.5*r,960,520,rot=math.pi*r*1.0); flz(c,'sala',8); g=1+.10*math.sin(t*22); 
    persona(c,960,1390,1.62,TU,eye='apretados',mo='o',mop=.7,hl=(-10,-60),cl_=(-110,40),hr=(10,-60),cr=(110,40),rot=.02*tem(t,1)); y=1390-537*1.62
    for q in(-1,1): p_=lambda: el(c,960+q*118,y+88,74*g,66*g); p_(); fs(c,TU['piel'],0); vol(c,p_,960+q*118,y+88,74,.35,.3,'#5a1c10'); p_(); fs(c,None,15)
    for i in range(5): q=rg(u,.1+i*.18,.32+i*.18); 
    for i in range(5):
        q=rg(u,.1+i*.18,.34+i*.18)
        if 0<q<1: uva(c,mix(960+(320 if i%2 else -320),960,q),mix(y+420,y+120,q)-160*4*q*(1-q)*.6,40)
    vin(c,a=.5); barra(c,max(1,n)); flash(c,rg(p,.90,1),'#ffffff')
def pez(c,x,y,k=1,t=0):
    c.save(); c.translate(x,y); c.scale(k,k)
    for q in(-1,1): l=max(0,math.sin(t*9)*q)*40; line(c,[(q*50,-120),(q*54,-60-l*.5),(q*56,-14-l)],30); line(c,[(q*50,-120),(q*54,-60-l*.5),(q*56,-14-l)],15,'#ff9a3c'); el(c,q*56+18,-12-l,46,20); fs(c,'#3f7be0',10)
    c.save(); c.translate(-180,-300); c.rotate(.18*math.sin(t*9)); c.move_to(20,0); c.curve_to(-60,-150,-170,-150,-150,-60); c.curve_to(-120,0,-120,0,-150,70); c.curve_to(-170,150,-60,150,20,0); c.close_path(); fs(c,'#ff7a2f',14); c.restore()
    b=lambda:(c.move_to(-210,-290),c.curve_to(-120,-500,140,-500,230,-290),c.curve_to(140,-80,-120,-80,-210,-290),c.close_path()); b(); fs(c,'#ff9a3c',0); c.save(); b(); c.clip(); [ (c.move_to(-120+i*110,-520),c.curve_to(-60+i*110,-380,-60+i*110,-200,-120+i*110,-60),c.set_line_width(36),c.set_source_rgba(1,1,1,.75),c.stroke()) for i in range(3)]; c.restore(); vol(c,b,0,-290,230,.4,.4,'#7a2a00'); b(); fs(c,None,14)
    el(c,140,-330,46,50); fs(c,'#ffffff',11); el(c,154,-326,18,19); fs(c,INK,0); c.move_to(196,-250); c.curve_to(170,-226,150,-224,128,-234); c.set_line_width(12); c.set_source_rgba(*rgb(INK)); c.stroke()
    c.save(); c.translate(30,-452); c.rotate(-.06); el(c,0,0,150,30); fs(c,'#e3bd6a',12); caja(c,-78,-92,156,92,30,'#e3bd6a',12); line(c,[(-74,-14),(74,-14)],20,'#c0243f'); c.restore()
    line(c,[(30,-240),(110,-190),(-40,-170)],34); line(c,[(30,-240),(110,-190),(-40,-170)],18,'#ff7a2f'); c.restore()
def p14(c,t,u,p):
    X=mix(1040,1180,p); cam(c,1.16+.03*p,960,500); flz(c,'calle',2); tinte(c,'#ffd9e8',.25)
    # todo al reves: nube en el piso y gato volando con paraguas
    for x,y,s in((560,1330,1),(1330,1420,.9)): 
        for dx,dy,r in((-70,0,54),(0,-26,74),(74,0,56)): el(c,x+dx*s,y+dy*s,r*s,r*.8*s); c.set_source_rgba(1,1,1,.85); c.fill()
    persona(c,X-470,1230,1.02,TU,eye='wide',look=(.8,-.1),mo='smile' if (t%1.4)<1 else 'o',cejas='alza',hl=(-60,100+20*math.sin(t*9)),hr=(60,100-20*math.sin(t*9)),step=math.sin(t*9),rot=.05)
    nx,ny=X-470,1230-(185+236)*1.02; caja(c,nx-66,ny-6,132,34,14,'#e0243f',10); el(c,nx,ny+40,20,20); fs(c,'#ffc93c',8); hx,hy=X-50,1230-170*1.12; line(c,[(nx+60,ny+14),((nx+hx)/2,ny+190+16*math.sin(t*9)),(hx,hy)],18); line(c,[(nx+60,ny+14),((nx+hx)/2,ny+190+16*math.sin(t*9)),(hx,hy)],9,'#3f7be0'); pez(c,X,1230,1.12,t)
    vin(c,a=.4); barra(c,1); sello(c,rg(u,1.25,1.43),y=470); flash(c,1-rg(u,0,.25))
# 15-16. la ultima uva
def p15(c,t,u,p):
    cam(c,1.32+.14*ss(p),960,470); c.set_source_rgba(*rgb('#0a0718')); c.paint(); flz(c,'vacio'); luz(c,960,620,760,'#b8ff6a',.40,'suma'); persona(c,960,1170,1.30,TU,eye='wide',ojos=1.1,look=(0,.75),mo='flat',cejas='pena',hl=(74,-20),cl_=(-30,60),hr=(-74,-20),cr=(30,60)); 
    luz(c,960,760,240,'#d8ff9a',.7,'suma'); uva(c,960,744+8*math.sin(t*3),62*(1+.04*math.sin(t*6))); polvo(c,t,40,'#d8ff9a',.7); vin(c,a=.75); barra(c,1,.5+.5*math.sin(t*6))
def p16(c,t,u,p):
    cam(c,1.25+.12*ss(p),960,540); flz(c,'vacio'); luz(c,960,560,1500,'#6ad03a',.25,'suma'); c.save(); c.translate(960,560); c.rotate(t*.25)
    for i in range(16): c.rotate(math.pi/8); c.move_to(0,0); c.line_to(-110,1900); c.line_to(110,1900); c.close_path(); c.set_source_rgba(.72,1,.42,.10); c.fill()
    c.restore(); luz(c,960,600,820,'#b8ff6a',.55,'suma'); b=back(rg(u,0,.25)); uva(c,960,620+10*math.sin(t*3),255*max(.05,b)); text(c,'?',960,735,300,'#ffffff','#1d4a10',34); vin(c,a=.6); ident(c)
    k=back(rg(u,.05,.3)); c.save(); c.translate(540,400); c.scale(max(.01,k),max(.01,k)); text(c,'¿QUÉ PEDIRÍAS?',0,40,134,'#ffd23c','#12060f',40); c.restore(); k=back(rg(u,.45,.7)); c.save(); c.translate(540,1450); c.scale(max(.01,k),max(.01,k)); text(c,'Escríbelo abajo',0,30,88,'#ffffff','#12060f',28); c.restore()
PL=[(0,p1,''),(I['a2']-.08,p2,'w'),(I['b1']-.08,p3,'w'),(I['b2']-.05,p4,''),(I['c1']-.10,p5,'w'),(I['c2']-.06,p6,''),(I['d1']-.10,p7,'w'),(I['d2']-.06,p8,''),(I['e1']-.10,p9,'w'),(I['e2']-.08,p10,''),(I['f1']-.10,p11,'w'),(I['f2']-.08,p12,''),(I['g1']-.10,p13,'w'),(I['g2']-.08,p14,''),(I['h1']-.10,p15,''),(I['h2']-.06,p16,'')]
def audio(wav):
    from sonido import Mezcla,colchon,box,mar,tuba,kick,noise,sl,bell,brass,conga,guiro
    M=Mezcla(FIN); P={f.__name__:round(a*30)/30 for a,f,_ in PL}
    for i,*_ in G: M.habla(I[i],V[i],1.0)
    M.cumbia(0,int(P['p13']),[45,(50,'m'),52,45],.55)
    def tum(x): M.golpe(x,.75); M.e(x,noise(.10,[500,3000],'band',22),.5)      # sello
    def pide(x): M.cristal(x+.30,(79,83,86,91),.07)
    M.e(0,sl(300,900,.7),.05); tum(P['p1']+1.92); [M.e(P['p2']+.05+i*.06,box(76+i,.3),.07) for i in range(12)]; M.woosh(P['p2'])
    for k in('p3','p5','p7','p9','p11'): M.woosh(P[k]); pide(P[k])
    x=P['p4']; r=np.random.default_rng(4)
    while x<P['p5']-.1: M.e(x,box(r.integers(96,110),.25),.07); M.e(x,noise(.04,[3000,9000],'band',60),.18); x+=.055
    tum(P['p4']+.28); [M.e(P['p5']+.95+k*.314,noise(.09,[150,900],'band',30),.9) for k in range(int((P['p6']-P['p5']-1)/.314)+1)]
    M.e(P['p6'],noise(.3,[200,2500],'band',9),.7); M.metales(P['p6'],(57,61,64,69),.7,.06); tum(P['p6']+.46)
    d=F['d2']-I['d2']; M.e(P['p8'],noise(.35,[500,5000],'band',5),.4); M.e(P['p8']+d*.38+.05,brass(76,.12),.12); M.e(P['p8']+d*.38+.22,brass(76,.14),.12); tum(P['p8']+d*.70+.16)
    d=F['e2']-I['e2']; x=P['p10']+d*.2
    while x<P['p11']-.1: M.e(x,noise(.05,[1500,6000],'band',30),.20 if x<P['p10']+d*.5 else .42); x+=.12
    tum(P['p10']+d*.72+.16); d=F['f2']-I['f2']; [M.golpe(P['p12']+d*(.30+.17*k)+.12,.7) for k in range(3)]; M.risa(P['p12']+d*.88) if d*.88+1.5<P['p13']-P['p12']+.4 else None
    [M.e(P['p13']+.30+i*.18,sl(300+60*i,160,.09),.16) for i in range(5)]; M.e(P['p13'],sl(200,1400,P['p14']-P['p13'],'saw'),.03); M.golpe(P['p14'],.9); M.cumbia(P['p14'],max(1,int(P['p15']-P['p14'])),[57,52],.55); tum(P['p14']+1.41)
    M.golpe(P['p15'],.8); [M.m(P['p15'],colchon(m,FIN-P['p15']),.09) for m in(45,52,57,64)]; [M.e(P['p15']+.1+k*.5,mar(98 if k%2==0 else 93,.09),.22) for k in range(int((FIN-P['p15'])/.5))]; M.cristal(P['p16'],(76,81,88,93),.10); M.guarda(wav)
if __name__=='__main__': correr(sys.argv,PL,FIN,SUB,audio,'/tmp/dd.wav')
