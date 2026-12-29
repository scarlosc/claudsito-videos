"python3 episodios/memo-chambelan/video.py salida.mp4 | hoja out.png .5 | audio x   (vertical)"
import sys,os,pickle; os.environ['LARGO_VERT']='1'; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
from largo import *
from guion import G
V=pickle.load(open('/tmp/voz_memo_v.pkl','rb')) if os.path.exists('/tmp/voz_memo_v.pkl') else {}
I={}; F={}; t_=.08
for i,q,x,p in G: I[i]=t_; F[i]=t_+(len(V[i])/44100 if i in V else len(x)/19.5); t_=F[i]+p
FIN=math.ceil(t_*30)/30; D=lambda i:F[i]-I[i]; AZ=random.Random(5)
CU=[(AZ.uniform(0,6.28),AZ.uniform(.45,1),AZ.choice(['#ffd23c','#ff4f7a','#5fd0ff','#ffffff','#7be05a'])) for _ in range(130)]
def ident(c): c.identity_matrix()
def flash(c,a,col='#ffffff'):
    if a>0: c.save(); ident(c); c.set_source_rgba(*rgb(col,min(1,a))); c.paint(); c.restore()
# subtitulos palabra por palabra
def _kar():
    o=[]
    for i,q,x,_ in G:
        W_=x.split(); L=[len(w)+1.5+(3 if w[-1] in '.…!?:' else 1.5 if w[-1]==',' else 0) for w in W_]; a=I[i]; T=[]
        for w,l in zip(W_,L): b=a+D(i)*l/sum(L); T.append((a,b,w)); a=b
        cur=[]
        for k,z in enumerate(T):
            cur.append(z); n=sum(len(w[2])+1 for w in cur); sig=len(T[k+1][2]) if k+1<len(T) else 99
            if z[2][-1] in '.…!?:,' or n+sig>17: o.append(cur); cur=[]
        if cur: o.append(cur)
    return o
KAR=_kar()
def kar(c,t):
    for j,ch in enumerate(KAR):
        fin=min(ch[-1][1]+.25,KAR[j+1][0][0] if j+1<len(KAR) else 1e9)
        if ch[0][0]<=t<fin:
            c.save(); ident(c); c.select_font_face('Lilita One'); s=112; c.set_font_size(s); Z=[w.upper() for *_,w in ch]; E_=[c.text_extents(z)[4] for z in Z]; esp=30; tot=sum(E_)+esp*(len(Z)-1); s*=min(1,960/tot); k=s/112; x=540-tot*k/2; y=1400; pop=.86+.14*back(rg(t,ch[0][0],ch[0][0]+.10)); c.translate(540,y); c.scale(pop,pop); c.translate(-540,-y)
            for (a,b,_),z,w in zip(ch,Z,E_): act=a<=t<b; q=1.10 if act else 1; c.save(); c.translate(x+w*k/2,y); c.scale(q,q); text(c,z,0,s*.35,s,'#ffd23c' if act else '#ffffff','#12060f',30); c.restore(); x+=(w+esp)*k
            c.restore(); return
def tit(c,z,y,s,col='#ffd23c',k=1,rot=0,x=540):
    if k<=0: return
    c.save(); ident(c); c.translate(x,y); c.rotate(rot); c.scale(max(.01,k),max(.01,k)); c.select_font_face('Lilita One'); c.set_font_size(s); w=c.text_extents(z)[2]; s*=min(1,960/w); text(c,z,0,s*.35,s,col,'#12060f',s*.3); c.restore()
def placa(c,x,y,n,likes,k=1):
    c.save(); c.translate(x,y); c.scale(k,k); caja(c,-150,-78,300,156,30,'#1b1533',12,.12,.2); text(c,n,0,-6,74,'#ffffff'); c.move_to(-78,52); c.curve_to(-120,20,-98,-4,-78,18); c.curve_to(-58,-4,-36,20,-78,52); fs(c,'#ff4f6a',0); text(c,likes,24,48,48,'#ff8a9a'); c.move_to(-20,78); c.line_to(0,104); c.line_to(20,78); fs(c,'#1b1533',0); c.restore()
def barra(c,v,t):
    "barra de likes con tres premios; v 0..3 (0 vacia, 1=100, 2=1,000, 3=10,000)"
    c.save(); ident(c); caja(c,70,250,940,150,46,'#1b1533',12,.1,.2); c.move_to(140,350); c.curve_to(86,306,114,270,140,300); c.curve_to(166,270,194,306,140,350); fs(c,'#ff4f6a',7); n=int([0,100,1000,10000][int(v)]+(v-int(v))*([100,1000,10000,10000][int(v)]-[0,100,1000,10000][int(v)])); text(c,f'{n:,} LIKES',210,322,56,'#ffffff',al=0); rr(c,210,342,760,26,13); c.set_source_rgba(1,1,1,.2); c.fill(); rr(c,210,342,max(26,760*v/3),26,13); fs(c,'#ffc93c',0)
    for j in(1,2,3): x=210+760*j/3-(24 if j==3 else 0); on=v>=j-.01; el(c,x,355,30+4*on*math.sin(t*9),30+4*on*math.sin(t*9)); fs(c,'#ffc93c' if on else '#4a4270',8); text(c,('100','1K','10K')[j-1],x,364,25,INK if on else '#b9b0e0')
    c.restore()
# ---------- reparto
VIEJO=dict(piel='#c98a5e',pelo='#2a1712',estilo='rizado',ropa='#b9904a',ropa2='#8a6426',pant='#b9904a',zap='#6b4a2a',traje='#5f8f4a'); NUEVO=dict(VIEJO,ropa='#25366e',ropa2='#16214a',pant='#25366e',zap='#17131c',traje='#ffc93c')
QN=dict(piel='#efc09a',pelo='#4a2a1c',estilo='chongo',ropa='#ff7ab8',ropa2='#e0488f',pant='#ff7ab8',zap='#ffffff',aretes='#ffc93c'); ELLA=dict(piel='#d99c70',pelo='#1d1220',estilo='largo',ropa='#a77bff',ropa2='#6a3fd0',pant='#6a3fd0',zap='#ffffff',aretes='#ffc93c'); TIA_=dict(TIA,estilo='chongo'); MAE=dict(piel='#dfa883',pelo='#17131c',estilo='copete',ropa='#2b2b3a',ropa2='#17131c',pant='#17131c',zap='#ffffff',bigote=True,traje='#e0243f')
PA=[('#e3aa80','#120c14','gorra','#5fb0ff','#2f6fe0'),('#d99c70','#7a2f1c','largo','#ff8a5a','#c04a20'),('#c98a5e','#2a1a22','copete','#ffc93c','#c98a10'),('#efc09a','#c9762a','chongo','#a77bff','#6a3fd0'),('#b87a50','#17131c','partido','#7be05a','#3f9a35'),('#e8b088','#4a2a5a','mechon','#5fd0c5','#2f8f83')]
def inv(i): a=PA[i%6]; return dict(piel=a[0],pelo=a[1],estilo=a[2],ropa=a[3],ropa2=a[4],gorra=a[4],pant='#3a3f55',zap='#ffffff')
hab=lambda t:.35+.65*abs(math.sin(t*15))
def publico(c,t,y=900,k=.62,n=9,x0=390,dx=142,est=None,seed=0):
    for i in range(n): persona(c,x0+i*dx,y+(6*math.sin(t*5+i) if not est else 0),k,inv(i+seed),**(est(i) if est else dict(eye='open',look=((960-(x0+i*dx))/600,.4),mo='flat',hl=(-20,130),hr=(20,130))))
def aro(c,x,y,t): 
    for q in(0,1): r=150+22*math.sin(t*5)*q; el(c,x,y,r+q*26,(r+q*26)*.26); c.set_line_width(12-4*q); c.set_source_rgba(1,.82,.24,.95-.5*q); c.stroke()
def quince(c,x,y,k=1,t=0,**kw):
    c.save(); c.translate(x,y); c.scale(k,k); persona(c,0,-150+185,1,QN,piernas=False,**{**dict(eye='open',mo='smile',hl=(-70,70),hr=(70,70)),**kw})
    s=10*math.sin(t*3); g=lambda:(c.move_to(-92,-176),c.curve_to(-190,-120,-270+s,-30,-280+s,0),c.curve_to(-140,34,140,34,280+s,0),c.curve_to(270+s,-30,190,-120,92,-176),c.close_path()); g(); fs(c,'#ff7ab8',0); vol(c,g,0,-90,270,.35,.3); c.save(); g(); c.clip(); [ (c.move_to(-300,-130+j*52),[c.curve_to(-300+i*75+20,-96+j*52,-300+i*75+55,-96+j*52,-300+(i+1)*75,-130+j*52) for i in range(8)],c.set_line_width(12),c.set_source_rgba(*rgb('#ffffff',.85)),c.stroke()) for j in range(3)]; c.restore(); g(); fs(c,None,12)
    c.save(); c.translate(0,-150-352-128+34); [c.line_to(a,b) for a,b in((-66,26),(-78,-34),(-36,2),(0,-58),(36,2),(78,-34),(66,26))]; c.close_path(); fs(c,'#ffc93c',10); el(c,0,2,10,10); fs(c,'#e0243f',5); c.restore(); c.restore()
def caballo(c,x,y,k=1,t=0,P=None):
    b=math.sin(t*9); c.save(); c.translate(x,y-26*abs(b)); c.scale(k,k); c.rotate(-.06+.05*b); K1,K2='#8a4a26','#5a2c14'
    c.move_to(-250,-330); c.curve_to(-360,-340,-380+20*b,-180,-340+30*b,-80); c.set_line_width(64); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(42); c.set_source_rgba(*rgb('#2a1712')); c.stroke()
    for q,(x0,f) in enumerate(((-190,0),(150,1.6),(-130,3.1),(200,4.7))): a=max(0,math.sin(t*9+f)); tubo(c,[(x0,-230),(x0+44*a+10,-130-40*a),(x0+4-30*a,-20-90*a)],52,K1 if q>1 else '#744022',b=9); caja(c,x0-34-30*a,-34-90*a,68,38,10,'#2a1712',9)
    if P: persona(c,-10,-420,.98,P,piernas=False,eye='happy',mo='open',mop=1.1,hl=(-60,90),hr=(120+10*b,-150+20*b),cr=(120,-30),rot=.04*b); 
    bo=lambda: el(c,0,-300,270,140); bo(); fs(c,K1,0); vol(c,bo,0,-300,270,.35,.45); bo(); fs(c,None,13)
    if P: tubo(c,[(-20,-400),(40,-330),(30,-220)],54,P['pant']); el(c,44,-206,50,26); fs(c,P['zap'],10); rr(c,-120,-452,220,96,40); fs(c,'#e0243f',12); line(c,[(-110,-372),(90,-372)],14,'#ffc93c')
    cu=lambda:(c.move_to(150,-390),c.curve_to(200,-520,250,-590,300,-640),c.line_to(390,-560),c.curve_to(350,-480,320,-380,250,-270),c.close_path()); cu(); fs(c,K1,0); vol(c,cu,270,-450,190,.3,.35); cu(); fs(c,None,13)
    c.save(); c.translate(330,-610); c.rotate(.35+.06*b); h=lambda:(c.move_to(-70,-60),c.curve_to(-20,-100,60,-80,120,-20),c.curve_to(170,10,180,70,130,84),c.curve_to(60,90,-10,80,-60,50),c.close_path()); h(); fs(c,K1,0); vol(c,h,30,0,130,.35,.35); h(); fs(c,None,13); el(c,128,48,40,36); fs(c,'#c98a5e',10); el(c,140,40,7,9); fs(c,INK,0); el(c,20,-20,24,28); fs(c,'#ffffff',9); el(c,26,-16,11,13); fs(c,INK,0); c.move_to(100,74); c.curve_to(116,84,136,82,150,70); c.set_line_width(9); c.set_source_rgba(*rgb(INK)); c.stroke(); c.move_to(-50,-60); c.line_to(-46,-130); c.line_to(-4,-84); c.close_path(); fs(c,K1,11); line(c,[(-20,-74),(110,16)],12,'#e0243f'); c.restore()
    for i in range(6): u=i/5; X,Y=mix(160,300,u),mix(-400,-650,u); el(c,X-22,Y,34,32); fs(c,K2,10)
    c.restore()
def confeti(c,t,n=70):
    for a,r_,col in CU[:n]: conf(c,960+(a-3.14)*230,(a*517*r_+t*520)%2100-520,t*5+a*3,col,28)
def rayos(c,x,y,t,a=.22,col='#fff3b0'):
    c.save(); c.translate(x,y); c.rotate(t*.4)
    for i in range(16): c.rotate(math.pi/8); c.move_to(0,0); c.line_to(-90,2000); c.line_to(90,2000); c.close_path(); c.set_source_rgba(*rgb(col,a)); c.fill()
    c.restore()
# ================= planos
PL=[]
def P_(i,f,modo='',off=-.05): PL.append((max(0,I[i]+off),f,modo))
def a1(c,t,u,p):
    d=D('a1'); 
    if u<d*.52:
        cam(c,1.42-.30*ss(u/(d*.52)),960,mix(420,560,ss(u/(d*.52)))); flz(c,'salon',1.5); publico(c,t); luz(c,960,760,520,'#fff6c8',.5,'suma'); aro(c,960,1230,t); persona(c,960,1230,1.32,VIEJO,eye='wide',ojos=1.1,look=(math.sin(t*9),0),mo='dientes',cejas='pena',hl=(-26,150),hr=(26,150),rot=.012*tem(t,1)); [gota(c,960+q*190,470+((t*220+j*80)%170),1.2) for q in(-1,1) for j in(0,1)]
    else:
        v=u-d*.52; cam(c,1.0+.10*v,960,560); flz(c,'salon',1.5); [publico(c,t,560+j*170,.50+j*.09,9,330+(j%2)*70,142,None,j*2) for j in range(5)]; persona(c,960,1560,1.05,VIEJO,espalda=True,hl=(-26,150),hr=(26,150)); tit(c,'300 INVITADOS',430,190,'#ffd23c',back(rg(v,.1,.32)),-.04)
    vin(c,a=.3); placa_(c,t,u) if u<d*.52 else None
def placa_(c,t,u,x=1215,y=300,l='0 LIKES'): placa(c,x,y+8*math.sin(t*4),'MEMO',l,back(rg(u,.05,.3))*.95+.01)
P_('a1',a1,off=-.2)
def a2(c,t,u,p):
    b=u*13; cam(c,1.18+.06*p,960,600,rot=.03*math.sin(b)); flz(c,'salon',5); publico(c,t,880,.6,9,390,142,lambda i:dict(eye='wide',mo='o',look=(0,.3),hl=(-20,-90),hr=(20,-90),cl_=(-90,0),cr=(90,0))); f=rg(u,.75,1.0); persona(c,960+70*math.sin(b),1290-60*f,1.4,VIEJO,eye='apretados' if f>0 else 'wide',mo='open',mop=1.3,cejas='pena',hl=(-150+90*math.sin(b*1.3),-100+120*math.cos(b)),hr=(150+90*math.cos(b*1.1),-60+120*math.sin(b)),rot=.30*math.sin(b)*(1-f)+1.35*f,step=math.sin(b*1.4)); vin(c,a=.35); tit(c,'¡NO SABE!',380,230,'#ff4f5e',back(rg(u,.1,.3)),-.05)
P_('a2',a2,off=-.02)
def base(c,t,z=(1.12,1.2),p=0,y=580,bl=4): cam(c,mix(*z,ss(p)),960,y); flz(c,'salon',bl)
def b1(c,t,u,p): base(c,t,(1.35,1.5),p,480); luz(c,960,480,700,'#fff6c8',.4,'suma'); aro(c,960,1240,t); persona(c,960,1240,1.45,VIEJO,eye='open',mo='smile',cejas='pena',hl=(-40,150),hr=(100,-150+36*math.sin(t*13)),cr=(120,-20)); vin(c,a=.35); placa_(c,t,u+.1,1180,150)
P_('b1',b1)
def b2(c,t,u,p):
    d=D('b2'); base(c,t,(1.0,1.05),p,560,10); persona(c,960,1690,1.45,VIEJO,eye='open',look=(0,-.9),mo='flat',cejas='pena',hl=(-120,40),hr=(120,40))
    for i in range(12):
        k=back(rg(u,.02+i*.035,.2+i*.035)); x,y=640+(i%4)*214,110+(i//4)*230; m=u>d*.55+i*.03
        if k>0: c.save(); c.translate(x,y); c.scale(k,k); caja(c,-92,-98,184,196,22,('#35b56a' if i in(0,5) else '#e0243f') if m else '#fffdf6',12); text(c,'ENSAYO',0,-46,38,'#ffffff' if m else '#b9a8b0'); (text(c,'SÍ' if i in(0,5) else 'NO',0,56,100,'#ffffff') if m else text(c,str(i+1),0,60,110,INK)); c.restore()
    vin(c,a=.3)
P_('b2',b2,'w')
def huella(c,x,y,r,col,k=1): c.save(); c.translate(x,y); c.rotate(r); c.scale(k,k); el(c,0,-26,34,48); fs(c,col,8); el(c,0,48,26,28); fs(c,col,8); c.restore()
def b3(c,t,u,p):
    d=D('b3'); al=u>d*.55; base(c,t,(1.08,1.15),p,600,5); [huella(c,700+i*170,1330+(i%2)*70,.2*(-1)**i,'#ffc93c' if i==0 else '#ffffff') for i in range(4)]; X=mix(1000,700,rg(u,0,d*.5)) if not al else mix(700,1240,rg(u,d*.55,d)); persona(c,X,1270,1.35,VIEJO if not al else VIEJO,espalda=al,eye='open',look=(-.6,.8),mo='flat',cejas='enojo',hl=(-90,40+30*math.sin(t*14)),hr=(90,40-30*math.sin(t*14)),step=math.sin(t*14),rot=(-.06 if not al else .10)); vin(c,a=.3); tit(c,'PASOS QUE SE SABE: 1',330,120,'#ffffff',back(rg(u,.05,.25))); tit(c,'¡AL REVÉS!',520,190,'#ff4f5e',back(rg(u,d*.6,d*.75)),-.05)
P_('b3',b3)
def b4(c,t,u,p):
    base(c,t,(1.12,1.42),p,470,6); rayos(c,960,470,t,.25,'#ffffff'); publico(c,t,980,.72,7,480,160,None,1); persona(c,960,1250,1.42,ELLA,eye='happy' if (u%1.6)>1.2 else 'open',look=(0,0),mo='smile',hl=(-40,150),hr=(-20,-60) ,cr=(100,20)); 
    for i in range(7): q=(t*.6+i/7)%1; x=960+(1 if i%2 else -1)*(330+60*math.sin(i*2.4)); y=900-900*q; s=1.0*math.sin(q*math.pi); c.save(); c.translate(x,y); c.scale(max(.01,s),max(.01,s)); c.move_to(0,40); c.curve_to(-76,-18,-34,-66,0,-22); c.curve_to(34,-66,76,-18,0,40); fs(c,'#ff4f7a',10); c.restore()
    vin(c,a=.3); tit(c,'PRIMERA FILA',330,150,'#ffffff',back(rg(u,.15,.35)))
P_('b4',b4,'w')
def b5(c,t,u,p):
    d=D('b5'); base(c,t,(1.10,1.2),p,560,7); caja(c,610,-120,700,430,24,'#1f5d4a',16); text(c,'APUESTAS',960,-30,96,'#fff6d8'); text(c,'SE CAE',800,90,72,'#ffd23c'); text(c,'NO',1170,90,72,'#fff6d8'); n=int(37*rg(u,.1,d*.8)); text(c,str(n),800,250,140,'#ffd23c'); text(c,'0',1170,250,140,'#fff6d8'); persona(c,900,1270,1.42,TIA_,eye='open',look=(.4,-.2),mo='open',mop=hab(t),hl=(-60,130),hr=(130,-110),cr=(130,0)); c.save(); c.translate(900+228*1.42-20,1270-495*1.42); c.rotate(.12+.05*math.sin(t*9)); caja(c,-150,-70,300,140,12,'#e0607a',12); text(c,'$100',0,28,84,'#ffffff'); c.restore(); vin(c,a=.3)
P_('b5',b5)
def flecha(c,x0,y0,x1,y1,z,k): 
    if k<=0: return
    a=math.atan2(y1-y0,x1-x0); X,Y=mix(x0,x1,k),mix(y0,y1,k); line(c,[(x0,y0),(X,Y)],24); line(c,[(x0,y0),(X,Y)],12,'#ff4f5e'); c.save(); c.translate(X,Y); c.rotate(a); c.move_to(34,0); c.line_to(-16,-28); c.line_to(-16,28); c.close_path(); fs(c,'#ff4f5e',9); c.restore(); text(c,z,x0,y0-22,62,'#ffffff','#12060f',18)
def c1(c,t,u,p): base(c,t,(1.10,1.16),p,600,4); aro(c,960,1290,t); persona(c,960,1290,1.50,VIEJO,eye='open',look=(0,.8),mo='sad',cejas='pena',hl=(-60,130),hr=(60,130)); flecha(c,640,560,850,690,'del tío',back(rg(u,.15,.35))); flecha(c,1290,980,1130,1010,'le queda',back(rg(u,.3,.5))); flecha(c,630,1120,840,1250,'rotos',back(rg(u,.45,.65))); vin(c,a=.3); barra(c,0,t)
P_('c1',c1,'w')
def brillo(c,x,y,q):
    if 0<q<1: rayos(c,x,y,q*3,.5*(1-q),'#ffffff'); [ (c.save(),c.translate(x+(120+460*q)*math.cos(a),y+(120+520*q)*math.sin(a)),c.rotate(q*4),[c.line_to((44 if i%2==0 else 17)*(1-q)*math.cos(i*math.pi/5),(44 if i%2==0 else 17)*(1-q)*math.sin(i*math.pi/5)) for i in range(10)],c.close_path(),fs(c,'#ffd23c',7),c.restore()) for a in [k*math.pi/6 for k in range(12)]]
def c2(c,t,u,p):
    d=D('c2'); k=d*.45; n=u>k; base(c,t,(1.16,1.24),p,580,4); aro(c,960,1290,t); persona(c,960,1290-50*math.sin(math.pi*rg(u,k,k+.35)),1.50,NUEVO if n else VIEJO,eye='brillo' if n else 'open',look=(0,.3),mo='open' if n else 'flat',hl=(-130,-20) if n else (-60,130),hr=(130,-20) if n else (60,130)); brillo(c,960,800,rg(u,k,k+.6)); flash(c,.7*(1-rg(u,k,k+.2))*n); vin(c,a=.3); barra(c,rg(u,.05,k),t); (tit(c,'TRAJE NUEVO',540,150,'#ffd23c',back(rg(u,k+.05,k+.25)),-.03))
P_('c2',c2)
def c3(c,t,u,p):
    d=D('c3'); b=math.sin(t*8); base(c,t,(1.06,1.12),p,600,4); persona(c,690,1290,1.36,MAE,eye='happy',mo='open',mop=hab(t),hl=(-110,-60+60*b),hr=(110,-60-60*b),step=b,rot=.08*b); persona(c,1230,1290,1.36,NUEVO,eye='open',look=(-.9,0),mo='smile',hl=(-110,-60+60*b),hr=(110,-60-60*b),step=b,rot=.08*b); vin(c,a=.3); barra(c,1+rg(u,.05,d*.5),t); tit(c,'¡UNO, DOS, TRES!',540,140,'#ffd23c',back(rg(u,d*.45,d*.6)),-.03)
P_('c3',c3)
def c4(c,t,u,p):
    d=D('c4'); k=d*.40; base(c,t,(1.02,.98),p,560,4)
    if u<k: publico(c,t,960,.74,7,480,160,lambda i:dict(eye='brillo',look=(0,-.2),mo='o',hl=(-20,130),hr=(20,130))); luz(c,960,500,900,'#ffd070',.5,'suma')
    else: rayos(c,960,560,t,.3); publico(c,t,900,.62,9,390,142,lambda i:dict(eye='brillo',mo='open',hl=(-60,-120+20*math.sin(t*12+i)),hr=(60,-120-20*math.sin(t*12+i)))); caballo(c,mix(300,930,back(rg(u,k,k+.45))),1330,1.18,t,NUEVO); confeti(c,t)
    vin(c,a=.25); barra(c,2+rg(u,.05,k),t); (tit(c,'¡CABALLO BAILARÍN!',540,150,'#ffd23c',back(rg(u,k+.1,k+.35)),-.03) if u>k else None)
P_('c4',c4)
def etiq(c,x,y,z,k,col='#1b1533'):
    if k>0: c.save(); c.translate(x,y); c.scale(max(.01,k),max(.01,k)); c.select_font_face('Lilita One'); c.set_font_size(64); w=c.text_extents(z)[2]+60; caja(c,-w/2,-50,w,100,28,col,11); text(c,z,0,22,64,'#ffd23c'); c.move_to(-18,50); c.line_to(0,76); c.line_to(18,50); fs(c,col,0); c.restore()
def d1(c,t,u,p):
    d=D('d1'); b=math.sin(t*7.5); base(c,t,(1.0,1.06),p,600,3); confeti(c,t,30); L=((560,1040,.95,0),(1360,1040,.95,3),(700,1180,1.12,5),(1230,1180,1.12,2)); [persona(c,x+20*b,y,k,dict(inv(i),ropa='#25366e',ropa2='#16214a',pant='#25366e',traje='#ffc93c'),eye='happy',mo='open',hl=(-90,-20+40*b),hr=(90,-20-40*b),step=b,rot=.05*b) for x,y,k,i in L]; persona(c,960+20*b,1320,1.36,NUEVO,eye='happy',mo='open',hl=(-110,-30+50*b),hr=(110,-30-50*b),step=b,rot=.06*b); etiq(c,700+20*b,1180-725*1.12,'TÚ',back(rg(u,.2,.4)),'#e0243f'); etiq(c,1230+20*b,1180-725*1.12,'TU COMPA',back(rg(u,.4,.6)),'#2f6fe0'); vin(c,a=.25)
P_('d1',d1,'w')
COM=[('la lagartija','#5fb0ff'),('robot sin pilas','#7be05a'),('el gusano','#ff8a5a')]
def globoc(c,x,y,z,col,k,top=False):
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(max(.01,k),max(.01,k)); caja(c,-400,-86,800,172,44,'#ffffff' if not top else '#fff3b0',12,0,.05); el(c,-318,0,50,50); fs(c,col,9); el(c,-318,-12,17,17); fs(c,'#ffffff',0); c.new_sub_path(); c.arc(-318,36,30,math.pi,0); c.close_path(); fs(c,'#ffffff',0); text(c,z,-240,24,70,INK,font='Fredoka SemiBold',al=0); c.translate(330,4); s=1+(.18*abs(math.sin(k*3)) if top else 0); c.scale(s,s); c.move_to(0,32); c.curve_to(-62,-14,-28,-54,0,-18); c.curve_to(28,-54,62,-14,0,32); fs(c,'#ff4f6a',9); c.restore()
def e1(c,t,u,p):
    d=D('e1'); w=u>d*.55; base(c,t,(1.0,1.04),p,560,8); persona(c,960,1620,1.45,NUEVO,eye='open',look=(0,-.9),mo='o',hl=(-40,150),hr=(-20,-60),cr=(100,20))
    for i,(z,col) in enumerate(COM): k=back(rg(u,.08+i*.16,.3+i*.16)); y=70+i*205; top=w and i==1; globoc(c,960+(10*math.sin(t*20) if top else 0),y,z,col,k*(1.10 if top else (.92 if w else 1)),top)
    vin(c,a=.3); (tit(c,'EL MÁS VOTADO GANA',250,120,'#ffd23c',back(rg(u,d*.55,d*.7)),-.03) if w else None)
P_('e1',e1)
def e2(c,t,u,p):
    q=math.floor(u*7)/7; r=[(-120,-120,90,130),(-150,0,150,0),(-90,130,120,-120),(-150,-60,40,-150)][int(u*7)%4]; base(c,t,(1.18,1.26),p,600,4); luz(c,960,600,800,'#7be05a',.35,'suma'); publico(c,t,900,.62,9,390,142,lambda i:dict(eye='brillo',mo='open',hl=(-30,-90),hr=(30,-90),cl_=(-100,0),cr=(100,0))); persona(c,960,1290,1.42,NUEVO,eye='open',look=((-1)**int(u*7)*.7,0),mo='flat',hl=r[:2],hr=r[2:],cl_=(r[0]*.9,r[1]*.1),cr=(r[2]*.9,r[3]*.1),rot=.10*(-1)**int(u*7),cab=-.18*(-1)**int(u*7)); vin(c,a=.3); tit(c,'«robot sin pilas»',360,130,'#ffffff',1,-.03)
P_('e2',e2)
def f1(c,t,u,p): base(c,t,(1.05,1.2),p,520,10); luz(c,960,480,700,'#fff6c8',.5,'suma'); k=back(rg(u,.02,.25)); c.save(); c.translate(960,440); c.scale(1.7*max(.01,k),1.7*max(.01,k)); c.rotate(-.04+.03*math.sin(t*5)); caja(c,-200,-220,400,440,30,'#fffdf6',16,0,.08); c.save(); rr(c,-200,-220,400,440,30); c.clip(); c.rectangle(-210,-230,420,130); fs(c,'#e0243f',0); c.restore(); rr(c,-200,-220,400,440,30); fs(c,None,16); text(c,'FALTAN',0,-132,78,'#ffffff'); text(c,'7',0,110,270,'#e0243f'); text(c,'DÍAS',0,190,74,INK); c.restore(); vin(c,a=.35)
P_('f1',f1,'w')
def f2(c,t,u,p): base(c,t,(1.12,1.24),p,540,5); luz(c,960,640,620,'#fff6c8',.55,'suma'); aro(c,960,1290,t); persona(c,960,1330,1.42,VIEJO,eye='brillo',look=(0,-.2),mo='smile',cejas='pena',hl=(-100,30),hr=(100,30)); k=back(rg(u,.05,.25)); c.save(); c.translate(960,150); c.scale(max(.01,k),max(.01,k)); caja(c,-330,-130,660,250,60,'#ffffff',15,0,.05); c.move_to(-40,112); c.line_to(0,190); c.line_to(40,112); c.close_path(); fs(c,'#ffffff',0); text(c,'¿'+'.'*(1+int(t*4)%3)+'?',0,44,170,'#e0243f'); c.restore(); vin(c,a=.3); tit(c,'COMENTA SU PASO',250,130,'#ffd23c',back(rg(u,.35,.6)))
P_('f2',f2)
def audio(wav):
    from sonido import Mezcla,colchon,box,mar,tuba,kick,noise,sl,bell,brass,snare
    M=Mezcla(FIN); [M.habla(I[i],V[i],1.0) for i,*_ in G if i in V]; X=lambda i:max(0,I[i]-.05)
    # vals rapido en tres tiempos, con acordeon
    q=.225; ac=((48,(64,67,72)),(43,(62,67,71)),(45,(64,69,72)),(41,(65,69,72)),(48,(64,67,72)),(43,(62,65,71)),(48,(64,67,72)),(43,(62,67,71))); mel=(76,0,79,79,0,74,76,0,72,69,0,72,72,76,79,77,0,74,72,0,67,71,72,74); x=0; j=0
    from sonido import acord
    while x<X('f2'):
        b=j//3; r,ch=ac[b%8]; 
        if j%3==0: M.m(x,tuba(r,.22),.42); M.m(x,kick(),.34)
        else: [M.m(x,acord(n,.10),.05) for n in ch]; M.m(x,bell(),.09)
        m=mel[j%24]; (M.m(x,mar(m,.3),.12) if m else None); x+=q; j+=1
    pop=lambda x,g=.8:(M.golpe(x,g),M.e(x,noise(.1,[500,4000],'band',20),.4))
    pop(X('a1')+D('a1')*.52+.1,.7); pop(I['a2']+.1); M.e(I['a2']+.78,sl(900,200,.25),.10); pop(I['a2']+1.0,1.0); M.cristal(I['b1'],(79,84,88),.08); [M.e(I['b2']+.02+k*.035,mar(80+k,.08),.09) for k in range(12)]; M.e(I['b2']+D('b2')*.55,sl(320,110,.5,'saw'),.05); pop(I['b3']+D('b3')*.62,.8); M.cristal(I['b4']+.1,(76,81,85,88),.09); [M.e(I['b5']+k*.09,box(88,.2),.08) for k in range(12)]
    M.e(X('c1'),sl(420,140,.5,'saw'),.06)
    for i,k in(('c2',.45),('c3',.5),('c4',.40)): a=I[i]; e=a+D(i)*k; M.e(a+.05,sl(300,1300,max(.2,D(i)*k-.05)),.07); pop(e,.9); M.cristal(e,(76,81,84,88),.11); M.metales(e,(60,64,67,72),.5,.05)
    e=I['c4']+D('c4')*.4; [M.e(e+.05+k*.17,noise(.05,[400,1800],'band',40),.55) for k in range(9)]; pop(I['e1']+D('e1')*.55,.7); [M.e(I['e2']+k/7,box(60+(k%3)*4,.08),.16) for k in range(int(D('e2')*7)+1)]; pop(X('f1')+.1,.9)
    [M.m(X('f2'),colchon(m,FIN-X('f2')),.09) for m in(48,55,60,64)]; [M.e(X('f2')+.1+k*.25,mar(96 if k%2==0 else 91,.08),.2) for k in range(int((FIN-X('f2'))/.25))]; [M.woosh(a_,.2) for a_,f_,m_ in PL if m_=='w']; M.guarda(wav)
def todo():
    CT=[round(a*30)/30 for a,_,_ in PL]+[FIN]; K.POST=barrido([CT[k] for k,x in enumerate(PL) if x[2]=='w'])
    def frame(c,t): k=max(i for i in range(len(PL)) if CT[i]<=t+1e-4); u=t-CT[k]; c.save(); PL[k][1](c,t,u,u/(CT[k+1]-CT[k])); c.restore(); kar(c,t)
    return CT,frame
if __name__=='__main__':
    CT,frame=todo(); print('dur',FIN,[round(x,2) for x in CT]); a=sys.argv
    if a[1]=='hoja': hoja(frame,[CT[k]+(CT[k+1]-CT[k])*float(a[3]) for k in range(len(PL))] if len(a)==4 else [float(x) for x in a[3:]],a[2])
    elif a[1]=='audio': audio('/tmp/memo.wav')
    else: audio('/tmp/memo.wav'); K.video(frame,CT,'/tmp/memo.wav',a[1])
