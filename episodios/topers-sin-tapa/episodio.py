"47 topers, 0 tapas. Casi sin palabras; el culpable aparece al final."
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from familia import *
import sonido as s
from guion import G
V,I,F=voces_en(G,'/tmp/voz_st.pkl',{'a1':.25,'v1':8.55,'v2':12.45}); FIN=14.6; SUB=trozos_sub([g for g in G if g[0]!='a1'],I,F,14)
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
COL=['#ff4f33','#3c8bff','#7ad63c','#a06bff','#ff8ad0','#ffb52e','#28c3b8']
def topo(c,x,y,w,h,col,rot=0):
    "toper sin tapa visto de tres cuartos; x,y = centro de la base"
    c.save(); c.translate(x,y); c.rotate(rot); p=lambda:(c.move_to(-w/2,-h),c.line_to(-w*.40,-14),c.curve_to(-w*.38,4,w*.38,4,w*.40,-14),c.line_to(w/2,-h),c.close_path()); p(); fs(c,col,0); vol(c,p,0,-h/2,w*.5,.42,.30); p(); fs(c,None,12); el(c,0,-h,w/2,w*.13); fs(c,'#fff8ec',11); el(c,0,-h+4,w/2-20,w*.13-11); fs(c,col,0); el(c,0,-h+4,w/2-20,w*.13-11); c.set_source_rgba(.1,.03,.08,.38); c.fill(); c.restore()
def tapa(c,x,y,w,h,col='#fff8ec',rot=0,r=34,forma='r'):
    "tapa vista de frente; forma r = rectangular, o = redonda"
    c.save(); c.translate(x,y); c.rotate(rot)
    for d,k in((0,1),(20,.8)):
        p=(lambda:rr(c,-w/2+d,-h/2+d,w-2*d,h-2*d,max(6,r-d*.6))) if forma=='r' else (lambda:el(c,0,0,w/2-d,h/2-d)); p(); fs(c,col,0) if d==0 else None
        if d==0: vol(c,p,0,0,max(w,h)/2,.45,.22); p(); fs(c,None,12)
        else: p(); c.set_line_width(7); c.set_source_rgba(*rgb(INK,.35)); c.stroke()
    caja(c,w/2-12,-20,34,40,12,col,10) if forma=='r' else None; c.restore()
R=random.Random(9); CAE=[(R.uniform(120,960),R.uniform(170,260),R.uniform(95,135),R.choice(COL),R.uniform(-1.6,1.6),R.uniform(0,1.0),R.uniform(1190,1560)) for _ in range(24)]
def alacena(c,t,q,tem_=0):
    x=540+tem(t,tem_); caja(c,x-400,180,800,620,26,'#7a4a24',14); caja(c,x-366,214,732,552,12,'#2a140c',10); r=random.Random(4)
    if q<1:
        for j in range(4):
            for i in range(5): topo(c,x-292+i*146,350+j*134,160,92,COL[(i*2+j*3)%7],r.uniform(-.12,.12))
def s1(c,t,u,p): # se abre la alacena y cae la avalancha
    q=ss(rg(u,.55,.8)); f=rg(u,.6,1.75); cam(c,1.0+.05*p,540,960,0,tem(t,12*(u>.6)),tem(t+3,12*(u>.6))); fondo(c,'cocina',4); alacena(c,t,1 if u>.72 else 0,7*(1-q)*rg(u,0,.5)+2); tamal(c,540,1620,h=470,w=345,eye='wide',ojos=1.2,look=(0,-1),mo='o' if u<.6 else 'open',mop=1.4,cejas='alza',hl=(-40,-120-60*q),hr=(40,-120-60*q))
    for q_ in(-1,1):
        c.save(); c.translate(540+q_*400,0); c.scale(max(.05,1-1.45*q) if q<.65 else -.25,1); caja(c,-q_*400 if q_>0 else 0,180,400,620,22,'#a5652e',14); caja(c,(-q_*400 if q_>0 else 0)+52,240,296,500,16,'#b9763a',9); el(c,-q_*346,500,20,20); fs(c,'#ffd23c',10); c.restore()
    if q<.5:
        for x,g,col in((300,.5,'#ff4f33'),(520,-.35,'#7ad63c'),(770,-.6,'#3c8bff')): topo(c,x+tem(t+x,5),845,170,96,col,g)
    for x,w,h,col,g,d,y1 in CAE:
        v=rg(u,.6+d*.45,1.15+d*.6)
        if 0<v: topo(c,mix(540+(x-540)*.6,x,v),mix(620,y1,v*v),w,h,col,g*(1-v)+g*.25)
    vineta(c,'#1b0a10',.35)
    if u<.62: c.identity_matrix(); letrero(c,'NO LA ABRAS',540,1010,142,u+.35,-.04,'#ffd23c',0)
def pila(c,t,y=1560,n=26,sem=2):
    r=random.Random(sem)
    for j in range(4):
        for i in range(6): topo(c,60+i*196+r.uniform(-40,40)+(j%2)*70,y+j*105+r.uniform(-20,20),r.uniform(190,240),r.uniform(105,135),r.choice(COL),r.uniform(-.35,.35))
def s2(c,t,u,p): # sale entre los topers
    q=back(rg(u,.02,.3)); cam(c,1.03+.08*p,540,1120); fondo(c,'cocina',6); tamal(c,540,1640+330*(1-q),h=520,w=380,legs=0,eye='tired' if u>.75 else 'wide',look=(0,.2),mo='flat',cejas='pena',hl=(-30,40),hr=(30,40)); topo(c,540,1185+330*(1-q),250,120,'#28c3b8',.10); pila(c,t); vineta(c,'#1b0a10',.35); c.identity_matrix(); letrero(c,'47 TÓPERS',540,440,170,u,-.04,'#ffffff',.05); letrero(c,'0 TAPAS',540,640,210,u,-.04,'#ffd23c',.75)
def prueba(c,t,u,k): # macro: las tapas no quedan
    rafaga(c,540,1250,('#ff7a2f','#3c8bff','#a06bff','#28c3b8')[k],('#ff9a4a','#5aa2ff','#b88cff','#4ad6cb')[k],t,16,.3); q=back(rg(u,.0,.22)); y=mix(380,985,q)
    topo(c,540,1420,560,330,'#ff4f33'); 
    if k==0: tapa(c,540,y-10,860,300,'#7ad63c',.07*math.sin(t*20)*(u<.4))
    if k==1: tapa(c,540,mix(380,1100,q),190,110,'#3c8bff' if 0 else '#ffd23c',.25)
    if k==2: tapa(c,540,y-30,430,430,'#ff8ad0',.12*math.sin(t*18)*(u<.4),forma='o')
    if k==3: 
        c.save(); c.translate(540,y+40); c.scale(1,.42); b=lambda:el(c,0,0,330,330); b(); fs(c,'#f0d9a0',0); vol(c,b,0,0,330,.4,.25,'#8a5a1a'); b(); fs(c,None,16); r=random.Random(3); [(el(c,r.uniform(-220,220),r.uniform(-200,200),r.uniform(14,34),r.uniform(12,26)),fs(c,'#b9803a',0)) for _ in range(12)]; c.restore(); steam(c,540,900,t*1.5,3)
    if u>.2: letrero(c,('NO','NO','NO','CASI…')[k],540,560,(250,250,250,210)[k],u-.2,(-.08,.07,-.05,.04)[k],'#ffffff' if k<3 else '#ffd23c',0)
def s3(c,t,u,p):
    k=min(3,int(u/.68)); prueba(c,t,u-k*.68,k); vineta(c,'#1b0a10',.4)
def rayos(c,x,y,t,a=.28,n=14):
    c.save(); c.translate(x,y); c.rotate(t*.35)
    for i in range(n): c.rotate(2*math.pi/n); c.move_to(0,0); c.line_to(-95,1500); c.line_to(95,1500); c.close_path(); c.set_source_rgba(1,.95,.65,a); c.fill()
    c.restore()
def s4(c,t,u,p): # quedo
    q=back(rg(u,.1,.3)); cam(c,1.02+.12*p,540,1080); fondo(c,'cocina',8); luz(c,540,820,1000,'#ffe9a8',.8,'suma'); rayos(c,540,840,t); tamal(c,540,1640,h=560,w=410,eye='brillo',look=(0,-.9),mo='open',mop=1.3,hl=(20,-300),hr=(-20,-300)); toper(c,540,940,340,190,'#ff4f33') if u>.16 else (topo(c,540,940,340,190,'#ff4f33'),caja(c,361,mix(420,735,rg(u,0,.16)),358,28,12,'#fff8ec',9)); confeti(c,t); vineta(c,'#3a1a05',.3)
    if u>.16: c.identity_matrix(); letrero(c,'¡CLIC!',540,480,200,u-.16,-.05,'#ffd23c',0)
def tia(c,x,y,k,**a): c.save(); c.translate(x,y); c.scale(k,k); c.rotate(a.pop('rot',0)); concha(c,0,0,**a); c.restore()
def s5(c,t,u,p): # la tia aparece atras
    m=habla(t,'v1'); q=ss(rg(u,0,.35)); cam(c,1.04+.10*p,540,1110); fondo(c,'cocina',8); tinte(c,'#5a4a88',.55*q+.01); tia(c,560,mix(1980,1560,q),2.0,look=(-.3,.9),mo='open' if m else 'flat',mop=.3+1.1*m,cejas='enojo',hl=(-10,60),hr=(10,60)); vineta(c,'#0a0414',.55); tamal(c,235,1880,h=540,w=395,legs=0,eye='wide',ojos=1.15,look=(.7,-.9),mo='dientes',cejas='pena',hl=(40,30),hr=(-40,30)); toper(c,235,1800,250,140,'#ff4f33')
def s6(c,t,u,p): # se lo lleva; manos vacias
    q=ss(rg(u,.05,.45)); cam(c,1.03+.1*p,540,1120); fondo(c,'cocina',5); 
    x=mix(640,1500,q); st=math.sin(t*22); tia(c,x,1600-10*abs(st),1.45,look=(1,-.3),mo='smile',step=st,hl=(-10,60),hr=(60,-110)); toper(c,x+300,1220,230,130,'#ff4f33')
    tamal(c,360,1620,h=470,w=345,eye='wide' if u<.7 else 'tired',ojos=1.1,look=(.7,0) if u<.7 else (0,0),mo='o' if u<.7 else 'flat',cejas='pena',hl=(30,-70),hr=(-10,-70)); vineta(c,'#1b0a10',.4)
def s7(c,t,u,p): # oye algo
    cam(c,1.35+.25*ss(p),540,1080); fondo(c,'cocina',9); tinte(c,'#ffcf7a',.35); luz(c,1050,1100,700,'#ffd23c',.55,'suma'); tamal(c,540,1640,h=640,w=465,legs=0,eye='open',ojos=1.1,look=(mix(0,1,ss(rg(u,.15,.35))),0),mo='flat',cejas='alza',hl=(0,60),hr=(0,60)); vineta(c,'#1b0a05',.5,540,1080,300,800)
LID=[(R.uniform(-1,1),R.random(),R.uniform(150,250),R.uniform(90,150),R.choice(COL+['#fff8ec']*3),R.uniform(-.6,.6),R.choice('rro')) for _ in range(90)]
def s8(c,t,u,p): # Bolillo, dragon de las tapas
    m=habla(t,'v2'); cam(c,1.16-.14*ss(rg(u,0,.7)),540,1060); fondo(c,'cocina',9); tinte(c,'#7a4a10',.55); luz(c,540,760,900,'#ffd23c',.75,'suma'); rayos(c,540,860,t,.16)
    c.save(); c.translate(540,2000); c.move_to(-900,200); c.curve_to(-600,-100,-330,-640,-150,-740); c.line_to(150,-740); c.curve_to(330,-640,600,-100,900,200); c.close_path(); fs(c,'#5a2c14',0); [(tapa(c,a*(1-b*.72)*660,-b*760-40,w,w if f=='o' else h,col,g,30,f)) for a,b,w,h,col,g,f in sorted(LID,key=lambda l:-l[1])]; c.restore()
    bolillo(c,540,1330,1.12,eye='open' if u>.4 else 'happy' if 0 else 'open',look=(-.7*ss(rg(u,.7,.95)),.6*ss(rg(u,.7,.95))),mo='lengua',cola=.4*math.sin(t*15)); tapa(c,540,770,210,70,'#ffd23c',.05*math.sin(t*6),24)
    for i in range(7): z=(t*.8+i*.37)%1; chispa(c,170+((i*283)%740),700+((i*197)%560),26*math.sin(math.pi*z))
    if u>.55: q=back(rg(u,.55,.8)); tamal(c,170,2010+280*(1-q),h=540,w=395,legs=0,eye='wide',ojos=1.15,look=(.8,-.9),mo='open' if m else 'o',mop=.6+.8*m,cejas='alza',hl=(0,60),hr=(0,60))
    vineta(c,'#1b0a05',.45)
def chispa(c,x,y,r):
    if r<2: return
    c.move_to(x,y-r); c.curve_to(x+r*.15,y-r*.15,x+r*.15,y-r*.15,x+r,y); c.curve_to(x+r*.15,y+r*.15,x+r*.15,y+r*.15,x,y+r); c.curve_to(x-r*.15,y+r*.15,x-r*.15,y+r*.15,x-r,y); c.curve_to(x-r*.15,y-r*.15,x-r*.15,y-r*.15,x,y-r); c.close_path(); c.set_source_rgba(1,1,1,.95); c.fill()
PL=[(0,s1,''),(1.85,s2,''),(3.55,s3,'w'),(6.27,s4,''),(7.75,s5,''),(9.45,s6,'w'),(10.5,s7,''),(11.4,s8,'')]
CT,frame=montar(PL,FIN,SUB)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.15) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']; r=np.random.default_rng(2)
    def clac(a,g=.4): m.e(a,s.noise(.045,[1200,5200],'band',45),g); m.m(a,s.mar(int(r.integers(74,92)),.09),.10)
    for j in range(5): clac(.05+j*.11,.12)
    m.golpe(.62,1.0)
    for j in range(26): clac(.72+j*.043+r.uniform(-.01,.01),r.uniform(.2,.5))
    m.golpe(CT[1],.8); m.golpe(2.6,1.3); m.pizz(CT[1]+.1,CT[2],(50,53,57,53),.09,.24)
    for k in range(4):
        a=CT[2]+k*.68; clac(a+.14,.9); m.pizz(a,a+.6,(55+k,59+k,62+k),.10,.17)
        if k<3: m.e(a+.22,s.sl(170,120,.24,'saw')*(np.sign(np.sin(2*np.pi*60*s.T(.24)))*.3+.7),.13)
        else: m.m(a+.22,s.mar(72,.3),.2); m.m(a+.36,s.mar(71,.4),.2)
    clac(CT[3]+.15,1.1); m.m(CT[3]+.16,s.mar(96,.5),.25)
    for n in(60,64,67,72,76): m.m(CT[3]+.18,s.colchon(n,CT[4]-CT[3]-.15),.085)
    m.cristal(CT[3]+.2,(72,76,79,84,88,91,96),.12); m.golpe(CT[4],1.4); m.metales(CT[4],(38,44,50),.7,.09); m.m(CT[4],s.colchon(38,CT[5]-CT[4]),.10)
    m.pizz(CT[5]+.05,CT[5]+.55,(62,60,58,55),.08,.16); m.m(CT[5]+.72,s.tuba(43,.35),.3)
    for a in(CT[6]+.12,CT[6]+.30,CT[6]+.62): clac(a,.35)
    for n in(53,57,60,65,69): m.m(CT[7],s.colchon(n,FIN-CT[7]),.085)
    m.metales(CT[7],(53,57,60,65),.9,.08); m.cristal(CT[7]+.1,(77,81,84,89),.10); m.golpe(CT[7],1.2)
    for j in range(8): m.e(CT[7]+.25+j*.21,s.noise(.05,[300,1400],'band',30),.16)
    m.e(F['v2']+.25,s.sl(620,980,.09),.16); m.e(F['v2']+.4,s.sl(700,1080,.09),.16); m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/st.wav')
