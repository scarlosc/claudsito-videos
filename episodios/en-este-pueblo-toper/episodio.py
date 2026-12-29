"En este pueblo todos devuelven el toper... menos yo.  python3 episodio.py salida.mp4 | hoja out.png .5 | hoja out.png t1 t2"
import sys,os,math,pickle; D_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D_+'/../../motor',D_]
from familia import *
import claudsito as K, cine
from guion import G
V={}
for k in(0,1):
    if os.path.exists(f'/tmp/voz_pue_{k}.pkl'): V.update(pickle.load(open(f'/tmp/voz_pue_{k}.pkl','rb')))
if V:
    from viva import viva
    V={k:(viva(v,1.28,1.08) if next(g[1] for g in G if g[0]==k)=='yo' else np.asarray(v,float)) for k,v in V.items()}
    from estira import estira
    for k in('b2','c2','c6'): V[k]=estira(V[k],1.32)
    V['f3']=estira(V['f3'],1.45); V['d2']=estira(V['d2'],1.35,.75)
I={};F={};t_=.06
for i,q,x,p in G: I[i]=t_; F[i]=t_+(len(V[i])/44100 if i in V else len(x)/17.5); t_=F[i]+p
FIN=math.ceil(t_*30)/30; D=lambda i:F[i]-I[i]; AZ=random.Random(8); ROJ='#ff4f33'
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
# ---------- subtitulos palabra por palabra
def _kar():
    o=[]
    for i,q,x,_ in G:
        W_=x.split(); L=[len(w)+1.5+(3 if w[-1] in '.…!?:' else 1.5 if w[-1]==',' else 0) for w in W_]; a=I[i]; T=[]
        for w,l in zip(W_,L): b=a+D(i)*l/sum(L); T.append((a,b,w)); a=b
        cur=[]
        for k,z in enumerate(T):
            cur.append(z); n=sum(len(w[2])+1 for w in cur); sig=len(T[k+1][2]) if k+1<len(T) else 99
            if z[2][-1] in '.…!?:,' or n+sig>17: o.append((q,cur)); cur=[]
        if cur: o.append((q,cur))
    return o
KAR=_kar()
def kar(c,t):
    for j,(q,ch) in enumerate(KAR):
        fin=min(ch[-1][1]+.25,KAR[j+1][1][0][0] if j+1<len(KAR) else 1e9)
        if ch[0][0]<=t<fin:
            c.save(); c.identity_matrix(); c.select_font_face('Lilita One'); s=112; c.set_font_size(s); Z=[w.upper() for *_,w in ch]; E_=[c.text_extents(z)[4] for z in Z]; esp=30; tot=sum(E_)+esp*(len(Z)-1); s*=min(1,960/tot); k=s/112; x=540-tot*k/2; y=1450; pop=.86+.14*back(rg(t,ch[0][0],ch[0][0]+.10)); c.translate(540,y); c.scale(pop,pop); c.translate(-540,-y)
            for (a,b,_),z,w in zip(ch,Z,E_): act=a<=t<b; g=1.10 if act else 1; c.save(); c.translate(x+w*k/2,y); c.scale(g,g); text(c,z,0,s*.35,s,('#ffd23c' if act else '#ffffff') if q=='yo' else ('#ff8fc0' if q=='tia' else '#ffb52e'),'#12060f',30); c.restore(); x+=(w+esp)*k
            c.restore(); return
# ---------- reparto y utileria
PAL=[('#ff8fc0','#d65594'),('#fff0c8','#d8b878'),('#8a5a3c','#54301c'),('#ffd84a','#d09a1a'),('#a8e0b0','#4fa86a'),('#c9a8ff','#8a5be0')]; _rgb=K.rgb
def tia(c,x,y,k=1,p=0,rot=0,**a):
    a1,a2=PAL[p%6]; K.rgb=lambda h,al=1:_rgb({'#ff8fc0':a1,'#d65594':a2}.get(h,h),al)
    try: c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); concha(c,0,0,**a); c.restore()
    finally: K.rgb=_rgb
def yo(c,x,y,k=1,**a): c.save(); c.translate(x,y); c.scale(k,k); tamal(c,0,0,**{**dict(h=470,w=345),**a}); c.restore()
def mitoper(c,x,y,k=1,rot=0): toper_tia(c,x,y,k,rot,False); 
def letr(c,z,x,y,s,u,rot=-.04,col='#ffd23c',d=0): c.save(); c.identity_matrix(); letrero(c,z,x,y,s,u,rot,col,d); c.restore()
def gorro_chef(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); [(el(c,a,b,r,r),fs(c,'#ffffff',11)) for a,b,r in((-62,-96,56),(62,-96,56),(0,-128,66))]; el(c,0,-90,80,50); fs(c,'#ffffff',0); caja(c,-78,-66,156,66,12,'#ffffff',11); c.restore()
def banda(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); [ (line(c,[(-120,-150),(110,30)],54),line(c,[(-120,-150),(110,30)],34,col)) for col in('#ffffff',)]; line(c,[(-124,-162),(106,18)],11,'#1f9a55'); line(c,[(-114,-138),(114,42)],11,'#e0243f'); c.restore()
def antifaz(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); c.move_to(-104,-30); c.curve_to(-50,-50,50,-50,104,-30); c.curve_to(112,20,60,40,0,14); c.curve_to(-60,40,-112,20,-104,-30); c.close_path(); fs(c,'#241a2a',9); c.restore()
def tele(c,x,y,k,f): c.save(); c.translate(x,y); c.scale(k,k); [line(c,[(q*40,-200),(q*130,-330)],16) for q in(-1,1)]; caja(c,-260,-210,520,400,44,'#8a4a24',14); rr(c,-222,-174,360,328,30); c.save(); c.clip(); f(c); c.restore(); rr(c,-222,-174,360,328,30); fs(c,None,12); [ (el(c,200,-110+i*90,26,26),fs(c,'#ffc93c',9)) for i in(0,1)]; [caja(c,q*170-20,190,40,46,6,'#5a2c14',10) for q in(-1,1)]; c.restore()
def nube(c,x,y,k=1,t=0): c.save(); c.translate(x,y); c.scale(k,k); [line(c,[(-70+i*46,40+((t*160+i*40)%70)),(-80+i*46,70+((t*160+i*40)%70))],11,'#5fb0ff') for i in range(4)]; [(el(c,a,b,r,r*.85),fs(c,'#ffffff',11)) for a,b,r in((-70,0,52),(70,0,52),(0,-34,68))]; el(c,0,10,90,34); fs(c,'#ffffff',0); c.restore()
def gallo(c,x,y,k=1,t=0,mop=0):
    c.save(); c.translate(x,y); c.scale(k,k); [ (line(c,[(q*34,-60),(q*34,0)],16,'#ff9a2e'),line(c,[(q*34-26,0),(q*34+26,0)],14,'#ff9a2e')) for q in(-1,1)]
    for i,col in enumerate(('#2f8f83','#ffc93c','#e0243f','#2f6fe0')): c.save(); c.translate(-90,-150); c.rotate(-1.5+i*.38+.05*math.sin(t*6)); c.move_to(0,24); c.curve_to(-60,-60,-40,-190,40,-210); c.curve_to(70,-150,50,-50,24,24); c.close_path(); fs(c,col,11); c.restore()
    b=lambda: el(c,0,-150,128,108); b(); fs(c,'#c9562a',0); vol(c,b,0,-150,130,.35,.4); b(); fs(c,None,12); c.save(); c.translate(60,-250); c.rotate(-.25*mop)
    for a,r in((-34,30),(6,38),(44,28)): el(c,a+10,-128,r,r*1.15); fs(c,'#e0243f',11)
    h=lambda: el(c,10,-40,78,96); h(); fs(c,'#ffb52e',0); vol(c,h,10,-40,90,.4,.3); h(); fs(c,None,12); el(c,-8,-60,24,28); fs(c,'#ffffff',9); el(c,0,-58,11,13); fs(c,INK,0); el(c,44,-60,22,26); fs(c,'#ffffff',9); el(c,50,-58,10,12); fs(c,INK,0)
    c.move_to(66,-40); c.line_to(150,-34-46*mop); c.line_to(72,-14); c.close_path(); fs(c,'#ff9a2e',10); c.move_to(62,-16); c.line_to(132,10+26*mop); c.line_to(56,14); c.close_path(); fs(c,'#ff7a1f',10); el(c,50,34,20,30); fs(c,'#e0243f',10); c.restore(); c.restore()
def _plaza(q):
    lin(q,0,BY,0,1300,((0,'#2fb8d0',1),(.7,'#9fe8e0',1),(1,'#fff3c8',1))); q.paint(); luz(q,540,900,900,'#fff6c8',.5)
    for x,y,k in((120,330,1.1),(900,240,1.3),(620,480,.8)): [(el(q,x+a*k,y+b*k,r*k,r*k*.8),fs(q,'#ffffff',0)) for a,b,r in((-70,0,56),(70,0,56),(0,-34,74))]
    for i,col in enumerate(('#e0607e','#ffc93c','#6d6fd1','#ff8a4a','#3aa6a0','#d9584a')):
        x=BX+i*330; h=(430,560,480,520,450,540)[i]; caja(q,x,1270-h,325,h,6,col,13); [caja(q,x+50+a*140,1270-h+80,92,120,46,'#fff0b8',10) for a in(0,1)]; caja(q,x+115,1130,96,140,40,'#6b3a1d',11)
    caja(q,300,700,480,580,8,'#fff3df',15); [ (caja(q,a,440,150,840,8,'#ffe6c0',15),q.move_to(a-14,440),q.curve_to(a+10,320,a+140,320,a+164,440),q.close_path(),fs(q,'#e0607e',14),el(q,a+75,540,36,46),fs(q,'#6b3a1d',11),line(q,[(a+75,345),(a+75,270)],14),line(q,[(a+50,300),(a+100,300)],12)) for a in(270,660)]; q.move_to(440,1280); q.line_to(440,1090); q.curve_to(440,970,640,970,640,1090); q.line_to(640,1280); q.close_path(); fs(q,'#8a4a24',14); el(q,540,840,58,58); fs(q,'#5fd0ff',13); [line(q,[(540-58*math.cos(a),840-58*math.sin(a)),(540+58*math.cos(a),840+58*math.sin(a))],8) for a in(0,1.57)]
    q.rectangle(BX,1270,BW,BH); lin(q,0,1270,0,2200,((0,'#f0c98a',1),(1,'#c98a4a',1))); q.fill(); line(q,[(BX,1270),(BX+BW,1270)],14); r=random.Random(3)
    for j in range(7): y=1300+j*j*16+j*50; [ (el(q,BX+i*190+(j%2)*95,y,70+j*7,11+j*2),q.set_source_rgba(.45,.25,.1,.16),q.fill()) for i in range(12)]
FONDOS['plaza']=_plaza
CONF=[(AZ.uniform(0,1080),AZ.uniform(0,1),AZ.choice(['#ffd23c','#ff4f7a','#5fd0ff','#ffffff','#7be05a'])) for _ in range(60)]
def confe(c,t): [conf(c,x+30*math.sin(t*3+i),(s*1900+t*420)%2000-60,t*4+i,col,30) for i,(x,s,col) in enumerate(CONF)]
def mesa_t(c,x,y,w=520): caja(c,x-w/2,y-230,w,230,14,'#ff3d7f',14); caja(c,x-w/2-22,y-262,w+44,44,12,'#fff0d0',12)
def rayos(c,x,y,t,a=.25,col=(1,.95,.65),n=14):
    c.save(); c.translate(x,y); c.rotate(t*.35)
    for i in range(n): c.rotate(2*math.pi/n); c.move_to(0,0); c.line_to(-95,1700); c.line_to(95,1700); c.close_path(); c.set_source_rgba(*col,a); c.fill()
    c.restore()
# ================= planos
PL=[]
def P_(i,f,modo='',off=-.06): PL.append((max(0,I[i]+off),f,modo))
def S(*pt):
    def f(c,t,u,p):
        k=max(i for i,(a,_) in enumerate(pt) if a<=p+1e-6); a=pt[k][0]; b=pt[k+1][0] if k+1<len(pt) else 1; d=u/max(p,1e-6) if p>0 else 1; pt[k][1](c,t,u-a*d,(p-a)/(b-a))
    return f
def fila(c,t,u,p):
    cam(c,1.06+.05*p,560,1080); fondo(c,'plaza',2); picado(c,250,t); mesa_t(c,820,1560,420); tia(c,840,1360,1.05,0,look=(-.8,0),mo='smile',hl=(-90,-30),hr=(40,40)); [toper(c,690+i*88,1300-(i%2)*0,96,60,PT[i]) for i in range(4)]; mesa_t(c,820,1560,420); [toper(c,680+i*96,1300,100,64,PT[(i*2+1)%6]) for i in range(4)]
    for i in range(4): x=520-i*170-34*((t*1.4)%1); b=abs(math.sin(t*9+i)); (jarrito if i%2 else tamal)(c,x,1640-14*b,**({'eye':'happy','mo':'smile','hl':(-30,50),'hr':(96,-10)} if i%2 else {'h':380,'w':290,'eye':'happy','hl':(-30,50),'hr':(96,-20)})); toper(c,x+(265 if i%2 else 245),1500-14*b,110,70,PT[(i+2)%6])
    vineta(c,'#1b0a10',.25); letr(c,'EN ESTE PUEBLO',540,330,130,u+.5,-.03,'#ffffff')
def menosyo(c,t,u,p): cam(c,1.0+.25*back(rg(u,0,.25)),540,1080); fondo(c,'plaza',9); tinte(c,'#4a3f9a',.45); luz(c,540,1000,700,'#ffd23c',.35,'suma'); mitoper(c,760,1470,1.25,.12); yo(c,540,1720,1.45,eye='wide',ojos=1.15,look=(math.sin(t*9),0),mo='dientes',cejas='pena',hl=(-20,70),hr=(140,-40)); [gota(c,330+i*400,900+((t*200+i*70)%160),1.4) for i in(0,1)]; vineta(c,'#1b0a10',.5)
P_('a1',S((0,fila),(.70,menosyo)),off=-.2)
def pan(c,t,u,p): cam(c,1.04+.08*p,540,1080); fondo(c,'tienda',4); luz(c,540,900,900,'#ffd9a0',.35,'suma'); tia(c,800,1640,1.35,0,look=(-.8,-.1),mo='open',mop=1,hl=(-90,-70),hr=(40,40),cejas='alza'); yo(c,300,1640,1.0,eye='happy',mo='smile',hl=(-30,50),hr=(120,-40)); gorro_chef(c,300,1156,1.25); mitoper(c,520,1420,.95,-.05); [ (c.save(),c.translate(470+i*50,1300-abs(i-1)*-8),c.rotate(-.5+i*.4),el(c,0,-44,26,64),fs(c,'#e0a04a',9),[line(c,[(-12,-70+j*24),(12,-62+j*24)],5,'#a8661f') for j in range(3)],c.restore()) for i in range(3)]; vineta(c,'#1b0a10',.35); letr(c,'CON PAN',540,430,190,u,-.05,'#ffd23c',.25)
P_('a2',pan,'w')
def alcalde(c,t,u,p): cam(c,1.04+.08*p,540,1080); fondo(c,'plaza',4); picado(c,250,t); confe(c,t); c.save(); c.translate(540,1330); c.scale(1.35,1.35); jarrito(c,0,0,eye='happy',mo='open',mop=.4+.8*abs(math.sin(t*14)),hl=(-60,-90),hr=(90,-140)); banda(c,0,-60,.9); c.restore(); mitoper(c,900,1010,1.0,.08*math.sin(t*5)); caja(c,300,1290,480,420,18,'#8a4a24',15); caja(c,270,1250,540,64,14,'#c9782f',14); line(c,[(540,1250),(540,1130)],16); el(c,540,1110,30,40); fs(c,'#39343f',11); [ (tia(c,x,1960,1.0,i,look=(0,-.9),mo='smile',hl=(-20,-120),hr=(20,-120))) for i,x in enumerate((150,540,930))]; vineta(c,'#1b0a10',.3); letr(c,'CON DISCURSO',540,430,150,u,.04,'#ffd23c',.25)
P_('a3',alcalde,'w')
def ratero(c,t,u,p): 
    q=ss(rg(p,.42,.62)); cam(c,1.05+.15*q,mix(540,620,q),1120); fondo(c,'patio',2); caja(c,690,640,380,860,14,'#5a3418',18); caja(c,730,690,300,780,10,'#8a4a24',12); el(c,780,1090,20,20); fs(c,'#ffd23c',9); luz(c,880,560,420,'#ffd070',.6,'suma'); caja(c,640,1480,460,50,8,'#b9764a',12)
    x=mix(120,400,ss(rg(p,0,.4))); yo(c,x,1660,1.0,eye='open',look=(.8,.4*q),mo='flat' if q<.5 else 'smile',hl=(-60,-30),hr=(140,mix(-40,60,q)),step=math.sin(t*13)*(p<.4),shades=False); antifaz(c,x,1306,.98); eyes(c,x,1306-8,45,'open',(.8,.4*q)); tele(c,x-175,1440,.62,lambda c:(c.set_source_rgba(*rgb('#1b2a4b')),c.paint(),line(c,[(-160,-110),(-60,-10)],20,'#5f7fd0'))); mitoper(c,mix(x+300,850,q),mix(1420,1480,q),.9); vineta(c,'#0a0414',.5); letr(c,'HASTA EL RATERO',540,420,130,u,-.04,'#ffffff',.15)
P_('a4',ratero,'w')
def marzo(c,t,u,p): cam(c,1.05+.12*ss(p),540,1100); fondo(c,'cocina',4); luz(c,540,1000,700,'#ff8a5a',.3,'suma'); yo(c,540,1680,1.25,eye='open',look=(.2*math.sin(t*4),.7),mo='flat',cejas='pena',hl=(50,60),hr=(-50,60)); mitoper(c,540,1560,1.35,.03*math.sin(t*3)); vineta(c,'#1b0a10',.4); letr(c,'DESDE MARZO',540,430,165,u,-.04,'#ff6a5a',D('b1')*.45)
P_('b1',marzo)
def cara(bg,p_=0,t0='b2',tn=('#5a1a4a',.35),z=(1.0,1.18),extra=None):
    def f(c,t,u,p): m=habla(t,t0); cam(c,mix(*z,ss(p)),540,1080,0,tem(t,3)*(u<.25)); fondo(c,bg,10); tinte(c,*tn); luz(c,540,1000,800,'#ff8fc0',.35,'suma'); tia(c,540,1830,3.0,p_,look=(0,.1),mo='open' if m else 'flat',mop=.3+1.0*m,cejas='enojo',hl=(-20,60),hr=(20,60)); (extra(c,t,u,p) if extra else None); vineta(c,'#1b0510',.6)
    return f
P_('b2',cara('cocina'),off=-.03)
def esquina_(c,t,u,p): cam(c,1.0+.10*p,540,1100); fondo(c,'calle',1); q=back(rg(u,.5,.9)); tia(c,mix(1300,930,q),1560,1.25,0,rot=-.12,look=(-1,.1),mo='flat',cejas='enojo',hl=(-20,50),hr=(20,50)); caja(c,960,560,420,1000,6,'#3aa6a0',14); [caja(c,1010,640+i*230,110,150,8,'#fff0b8',11) for i in range(3)]; yo(c,mix(140,420,p),1720,1.05,eye='open' if u<.9 else 'wide',look=(.2 if u<.9 else 1,-.1),mo='smile' if u<.9 else 'dientes',cejas=None if u<.9 else 'pena',step=math.sin(t*10)*(u<.9),hl=(-20,60),hr=(10,60)); vineta(c,'#1b0a10',.4)
P_('c1',esquina_,'w')
P_('c2',cara('calle',0,'c2',z=(.85,1.05)),off=-.03)
def sofa_(c,t,u,p): cam(c,1.05+.05*p,540,1080); fondo(c,'sala',3); tele(c,730,1210,1.25,lambda c:(c.set_source_rgba(*rgb('#5fb0ff')),c.paint(),nube(c,-40,-20,1.0,t))); caja(c,520,1505,470,60,12,'#6b3a1d',13); caja(c,-60,1420,560,330,60,'#8a3fb0',15); yo(c,230,1640,1.05,legs=0,eye='open',look=(.9,-.1),mo='smile',hl=(-20,60),hr=(110,-20)); caja(c,378,1370,40,92,12,'#26242f',9); caja(c,-80,1590,640,190,50,'#a85fd0',15); vineta(c,'#1b0a10',.4)
P_('c3',sofa_,'w')
def clima(c,t,u,p):
    m=habla(t,'c4'); a=I['c4']+D('c4')*.52; b=t>a; cam(c,1.0+.05*p+.35*ss(rg(t,a,a+.3)),mix(540,700,ss(rg(t,a,a+.3))),1100); lin(c,0,0,0,1900,((0,'#2456b8',1),(1,'#5fb0ff',1))); c.paint(); c.move_to(120,520); [c.line_to(x,y) for x,y in((420,470),(560,640),(700,900),(900,1010),(980,960),(960,1100),(760,1120),(560,1000),(380,760),(260,700))]; c.close_path(); fs(c,'#7bcf6a',14); [nube(c,x,y,k,t+x) for x,y,k in((330,560,.9),(620,830,1.0),(850,1020,.8))]; caja(c,-40,1540,1200,420,0,'#e0243f',16); text(c,'EL CLIMA',300,1700,130,'#ffffff',INK,20)
    tia(c,720,1720,1.75,0,look=(-.4,-.3) if not b else (0,0),mo='open' if m else 'flat',mop=.3+m,hl=(-120,-140) if not b else (-20,60),hr=(40,40),cejas='alza' if not b else 'enojo'); 
    if b: tinte(c,'#5a1a4a',.22)
    for y in range(-20,1960,14): c.rectangle(-300,y,1700,4); c.set_source_rgba(0,0,0,.10); c.fill()
    vineta(c,'#050414',.6)
P_('c4',clima,off=-.03)
def enrefri(c,t,u,p): cam(c,1.02+.08*p,540,1100); fondo(c,'refri_in',0); [ (caja(c,-60,y,1200,26,8,'#e8f6fa',9),topers_fila(c,-40+(i%2)*60,1120,y,i+3)) for i,y in enumerate((520,860))]; yo(c,420,1700,1.25,eye='open',look=(.1,0),mo='flat',cejas='pena',hl=(70,-10),hr=(-70,-10),rot=.015*tem(t,1)); mitoper(c,415,1500,1.0); [ (el(c,360+i*70,1180-90*((t*.5+i*.3)%1),20+30*((t*.5+i*.3)%1),16+20*((t*.5+i*.3)%1)),c.set_source_rgba(1,1,1,.6*(1-((t*.5+i*.3)%1))),c.fill()) for i in range(3)]; tinte(c,'#7fc8f0',.18); vineta(c,'#0a2a4a',.5)
P_('c5',enrefri,'w')
def tiarefri(c,t,u,p): m=habla(t,'c6'); q=back(rg(u,0,.22)); enrefri(c,t,u,1); tia(c,mix(1400,830,q),1690,1.5,0,rot=-.10*q,look=(-1,-.1),mo='open' if m else 'flat',mop=.3+m,cejas='enojo',hl=(-20,40),hr=(20,40)); yo(c,420,1700,1.25,eye='wide',ojos=1.2,look=(1,-.1),mo='dientes',cejas='pena',hl=(70,-10),hr=(-70,-10)); mitoper(c,415,1500,1.0)
P_('c6',tiarefri,off=-.03)
def camita(c,t,u,p):
    cam(c,1.05+.06*p,540,1100); fondo(c,'cuarto',1); caja(c,130,1010,700,620,40,'#8a4a24',16); caja(c,170,1050,620,300,30,'#a5632f',12); caja(c,250,1190,460,210,60,'#fff3df',14); tamal(c,480,1660,h=470,w=345,legs=0,eye='wide',ojos=1.15,look=(math.sin(t*3)*.7,-.2) if u<D('d1')*.5 else (.9,-.6),mo='flat',cejas='pena',hl=(0,60),hr=(0,60)); caja(c,90,1450,780,330,50,'#3f7be0',16); [line(c,[(210+i*135,1466),(210+i*135,1764)],36,'#ffc93c') for i in range(5)]; caja(c,90,1430,780,64,30,'#fff8ec',13); [ (el(c,x,1440,30,26),fs(c,'#fff1cc',10)) for x in(330,630)]
    if u>D('d1')*.5: k=back(rg(u,D('d1')*.5,D('d1')*.5+.25)); gallo(c,850,mix(900,700,k),.62,t)
    caja(c,620,690,440,40,8,'#7a4a9a',11); vineta(c,'#050414',.55)
P_('d1',camita,'w')
def gallote(c,t,u,p): m=habla(t,'d2'); cam(c,1.0+.10*p,540,1060,0,tem(t,4)*m); fondo(c,'patio',5); luz(c,560,900,900,'#ffb070',.55,'suma'); rayos(c,560,900,t,.16); gallo(c,470,1560,2.1,t,m); vineta(c,'#1b0a10',.4)
P_('d2',gallote,off=-.03)
def camina(c,t,u,p): st=math.sin(t*9); cam(c,1.05,540,1100); fondo(c,'calle',2); tinte(c,'#ffb27a',.2); x=mix(200,760,p); yo(c,x,1700-8*abs(st),1.2,eye='tired',look=(.5,0),mo='flat',cejas='pena',step=st,hl=(60,-20),hr=(-60,-20)); caja(c,x-150,1420-8*abs(st),300,50,24,'#e0243f',11); mitoper(c,x,1420-8*abs(st),1.0); vineta(c,'#1b0a10',.4)
P_('e1',camina,'w')
FILAS=[(1330,.30,15),(1425,.38,12),(1540,.49,9),(1690,.64,7),(1880,.84,5)]
def tias(c,t,look=(0,0),mo='flat',cej='enojo',abre=0,hasta=5):
    j0=0
    for j,(y,k,n) in enumerate(FILAS[:hasta]):
        for i in range(n):
            x=540+(i-(n-1)/2)*(1240/n)+(j%2)*18; 
            if abre and abs(x-540)<abre*(.4+k): x+=math.copysign(abre*(.4+k)-abs(x-540),x-540 if x!=540 else 1)
            tia(c,x,y,k,(i*3+j*2)%6,look=look,mo=mo,cejas=cej,hl=(-10,50),hr=(10,50))
def plaza_t(c,t,u,p):
    d=D('e2'); z=ss(rg(p,.0,.75)); cam(c,mix(2.0,1.02,z),540,mix(1250,1080,z)); fondo(c,'plaza',1); tinte(c,'#4a3f9a',.28); tias(c,t,(0,.6)); yo(c,540,1920,1.0,eye='open',look=(0,-1),mo='flat',hl=(-10,60),hr=(10,60)) if 0 else None; vineta(c,'#1b0a20',.5); 
    if u>d*.42: letr(c,'112 TÍAS',540,400,220,u-d*.42,-.04,'#ff8fc0')
P_('e2',plaza_t)
def levanta(c,t,u,p): q=back(rg(u,.05,.35)); cam(c,1.05+.12*p,540,1000); fondo(c,'plaza',6); tinte(c,'#4a3f9a',.35); luz(c,540,640,800,'#ffe9a8',.9,'suma'); rayos(c,540,640,t,.22); [tia(c,x,1640,.8,i+1,look=(-.5*(x-540)/400,-1),mo='o',cejas='alza',hl=(-10,40),hr=(10,40)) for i,x in enumerate((110,970))]; yo(c,540,1760,1.35,eye='brillo',look=(0,-.9),mo='smile',hl=(50,-300*q),hr=(-50,-300*q)); mitoper(c,540,mix(1300,800,q),1.7); vineta(c,'#1b0a10',.45)
P_('f1',levanta)
def revisa(c,t,u,p):
    k=0 if p<.42 else 1 if p<.62 else 2 if p<.80 else 3; cam(c,1.05+.12*((p*4)%1)*.3,540,1100); fondo(c,'plaza',8); tinte(c,'#4a3f9a',.35); luz(c,540,900,800,'#ff8fc0',.3,'suma'); 
    if k<3: tia(c,540,1730,2.3,0,look=((0,.6),(0,-.3),(0,.1))[k],mo=('flat','flat','flat')[k],cejas='enojo',hl=(60,(60,-60,-10)[k]),hr=(-60,(60,-60,-10)[k])); c.save(); c.translate(540,(1650,1390,1500)[k]); c.rotate((0,math.pi*ss(rg(p,.42,.52)),.0)[k]); mitoper(c,0,(0,60,0)[k],(1.7,1.7,1.5)[k]); c.restore(); [line(c,[(470+i*70,1330-i%2*20),(480+i*66,1270-i%2*20)],10,'#ffffff') for i in range(3)] if k==2 else None
    else: tia(c,540,1830,3.0,0,look=(0,.1),mo='flat',cejas='alza',hl=(-20,60),hr=(20,60))
    vineta(c,'#1b0a10',.45)
P_('f2',revisa)
def latapa(c,t,u,p):
    m=habla(t,'f3'); z=1.0+.45*ss(rg(u,.0,.18))+.12*p; cam(c,z,540,1330,0,tem(t,7)*(u<.35)); lin(c,0,0,0,1900,((0,'#8a0f3a',1),(1,'#e0243f',1))); c.paint(); rayos(c,540,1300,t*2,.20,(1,.8,.3),18); tia(c,540,1880,3.1,0,look=(0,.1),mo='open' if m else 'flat',mop=.4+1.2*m,cejas='enojo',hl=(-20,60),hr=(20,60)); vineta(c,'#2a0010',.6); (letr(c,'¿¡Y LA TAPA!?',540,400,148,u,-.05,'#ffd23c',.02))
P_('f3',latapa,off=-.02)
LC=['#fff8ec','#ffc93c','#7be05a','#3cc8ff','#ff8bd0','#a77bff']
def final(c,t,u,p):
    d=D('g1'); b=u>d*.72
    if not b:
        cam(c,1.0+.05*p,540,1080); fondo(c,'plaza',3); picado(c,250,t); confe(c,t)
        for i,x in enumerate((130,410,690,960)): y=1640-26*abs(math.sin(t*8+i)); (tia(c,x,y,.95,i,look=(0,-.5),mo='smile',hl=(-10,-130),hr=(10,-130)) if i%2==0 else jarrito(c,x,y,eye='happy',mo='open',hl=(-10,-190),hr=(10,-190))); c.save(); c.translate(x,y-430+(0 if i%2==0 else -70)); c.rotate(.08*math.sin(t*8+i)); caja(c,-120,-28,240,56,20,LC[(i+1)%6],11); c.restore()
        vineta(c,'#1b0a10',.3)
    else:
        v=u-d*.72; cam(c,1.1+.12*back(rg(v,0,.2)),540,1100); fondo(c,'plaza',10); tinte(c,'#4a3f9a',.5); luz(c,540,1000,700,'#8fb0ff',.3,'suma'); yo(c,540,1720,1.5,eye='tired',look=(0,.2),mo='sad',cejas='pena',hl=(-60,-20),hr=(60,-20)); vineta(c,'#1b0a10',.55); letr(c,'¿DE QUIÉN ES EL TÓPER',540,360,92,v,-.03,'#ffffff',.35); letr(c,'QUE TIENES EN TU CASA?',540,480,92,v,-.03,'#ffd23c',.45)
P_('g1',final,'w')
def audio(wav):
    from sonido import Mezcla,colchon,box,mar,tuba,kick,noise,sl,bell,brass,guiro,conga
    M=Mezcla(FIN); [M.habla(I[i],V[i],1.0 if q=='yo' else 1.06) for i,q,*_ in G if i in V]; X=lambda i:max(0,I[i]-.06)
    def rit(a,b,ac,q=.21,v=1):
        x=a;j=0
        while x<b-.08:
            r=ac[(j//8)%len(ac)]; M.m(x,mar(r[(0,1,2,1,2,0,1,2)[j%8]]+12,.25),.10*v)
            if j%4==0: M.m(x,tuba(r[0]-24,.2),.34*v); M.m(x,kick(),.3*v)
            elif j%2==0: M.m(x,bell(),.08*v); M.e(x,conga(210),.10*v)
            if j%8==6: M.e(x,guiro(),.06*v)
            x+=q; j+=1
    FI=((60,64,67),(65,69,72),(67,71,74),(60,64,67)); SU=((57,60,64),(56,59,64),(53,57,60),(52,56,59))
    rit(0,I['a1']+D('a1')*.70,FI); M.golpe(I['a1']+D('a1')*.70,1.0); rit(X('a2'),X('b1'),FI); [M.golpe(X(i)+.28,.6) for i in('a2','a3')]
    rit(X('b1'),X('b2'),SU,.26,.7)
    for i in('b2','c2','c4','c6','d2'): a=X(i) if i!='c4' else I['c4']+D('c4')*.52; M.golpe(a,1.0); M.metales(a,(45,51,54),.55,.07); M.e(a,sl(900,300,.35),.05)
    rit(X('c1'),X('c2'),SU,.22,.8); rit(X('c3'),X('c4'),FI,.22,.7); M.cristal(X('c4'),(79,84,88),.08); rit(X('c5'),X('c6'),SU,.22,.7); rit(X('d1'),X('d2'),SU,.30,.6); M.e(I['d2'],sl(500,1100,.25,'saw'),.05); rit(X('e1'),X('e2'),SU,.27,.7)
    z=noise(max(.5,X('f1')-X('e2')),[200,900],'band',0); M.e(X('e2'),z,.06); M.golpe(X('e2'),.8); M.e(X('e2')+D('e2')*.42,sl(300,90,.6),.10); M.e(F['e2']+.12,noise(.10,[500,2000],'band',18),.18)
    [M.m(X('f1'),colchon(m,X('f2')-X('f1')+.2),.09) for m in(48,55,60,64,67)]; M.cristal(X('f1')+.2,(76,81,85,88,93),.12)
    d=D('f2'); [M.e(I['f2']+d*a,box(m,.4),.13) for a,m in((.02,60),(.42,63),(.62,66),(.80,69))]; M.e(I['f2']+d*.64,noise(.22,[1200,5000],'band',6),.3); M.e(I['f2']+d*.82,sl(200,520,d*.18+.4,'saw'),.035)
    M.golpe(X('f3'),1.4); M.metales(X('f3'),(40,46,52,58),1.0,.10); M.e(X('f3'),sl(1400,120,.5),.08)
    rit(X('g1'),I['g1']+D('g1')*.72,FI,.2,1.1); a=I['g1']+D('g1')*.72; M.golpe(a,.8); [M.m(a+.1+k*.28,tuba(m,.26),.4) for k,m in enumerate((48,47,46,45))]
    [M.woosh(a_,.22) for a_,f_,m_ in PL if m_=='w']; M.guarda(wav)
def todo():
    CT=[round(a*30)/30 for a,_,_ in PL]+[FIN]; K.POST=barrido([CT[k] for k,x in enumerate(PL) if x[2]=='w'])
    def frame(c,t): k=max(i for i in range(len(PL)) if CT[i]<=t+1e-4); u=t-CT[k]; c.save(); PL[k][1](c,t,u,u/(CT[k+1]-CT[k])); c.restore(); kar(c,t)
    return CT,frame
if __name__=='__main__':
    CT,frame=todo(); a=sys.argv; print('dur',FIN,[round(x,2) for x in CT])
    if a[1]=='hoja': hoja(frame,[CT[k]+(CT[k+1]-CT[k])*float(a[3]) for k in range(len(PL))] if len(a)==4 else [float(x) for x in a[3:]],a[2],7)
    elif a[1]=='audio': audio('/tmp/pue.wav')
    else: audio('/tmp/pue.wav'); K.video(frame,CT,'/tmp/pue.wav',a[1])
