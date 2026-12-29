"GUION 1 COMPLETO, para YouTube el 31 dic 2026.  python3 episodios/largo-otra-vez-enero/completo.py salida.mp4 | hoja out.png .5 | hoja out.png t1 t2 | audio x"
import sys,os,pickle,importlib.util as _u; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
def _carga(n,ruta): sys.modules.pop('guion',None); s=_u.spec_from_file_location(n,ruta); m=_u.module_from_spec(s); sys.modules[n]=m; s.loader.exec_module(m); return m
_d=_carga('dorm_v',A+'/../largo-dormir-un-ano/video.py'); _o=_carga('oe_v',A+'/video.py'); sys.modules.pop('guion',None)
from largo import *
from dorm_v import E,S,Y,HUD,hud,tit,flash,gris,nota,polaroid,en_foto,coche,silla,refri,calendario,espejo,multitud,fuegos,hab,PARP,ident,CU,MAMA,VECINA,HN,uva,zzz,cama_c
from oe_v import familia,globo,muro,fecha,p12,p13,p19
from guion_completo import G,G0
V=pickle.load(open('/tmp/voz_l1.pkl','rb'))
for k in(0,1):
    if os.path.exists(f'/tmp/voz_oel_{k}.pkl'): V.update(pickle.load(open(f'/tmp/voz_oel_{k}.pkl','rb')))
EXTRA=dict(e4=2.6,f6=1.6,g13=.4,h9=.8,h13=.8,i13=.5,i15=.4,i19=1.0,j8=.4,j10=.8,j15=.5,j16=.8,j18=.6,k6=.5,k9=.7,k12=.8,k13=.8,k16=.8,k17=.8)
I={}; F={}; t_=.12
for i,q,x,p in G: I[i]=t_; F[i]=t_+(len(V[i])/44100 if i in V else len(x)/17.2); t_=F[i]+p*(1 if i[0] in 'abcde' else 1.05)+EXTRA.get(i,0)
FIN=math.ceil(t_*30)/30; SUB=trozos(G,I,F); D=lambda i:F[i]-I[i]; AZ=random.Random(23)
_L=sys.modules['largo']
# ---------- reparto
TIO=dict(piel='#c98a5e',pelo='#2a1a22',estilo='partido',ropa='#ffd23c',ropa2='#2f9a45',pant='#2f5fb8',zap='#ffffff',bigote=True); VEC=dict(piel='#dba07a',pelo='#7a4a2a',estilo='calvo',ropa='#8fc7f0',ropa2='#4a86c0',pant='#5a4a3a',zap='#4a2f1c',bigote=True)
CUN=dict(piel='#c98a5e',pelo='#17131c',estilo='copete',ropa='#7be05a',ropa2='#3f9a35',pant='#2c3350',zap='#ffffff'); TAQ=dict(piel='#c98a5e',pelo='#2a1a22',estilo='gorra',gorra='#ffffff',visera=False,ropa='#ffffff',ropa2='#e0243f',pant='#33467e',zap='#4a2f1c',bigote=True)
LOR=dict(piel='#e8c0a0',pelo='#8a7f78',estilo='partido',ropa='#d8d0c0',ropa2='#a89c88',pant='#4a4238',zap='#2a2018',lentes=True); MX=dict(TU,ropa='#1f9a55',ropa2='#0e6a38'); AMI2=dict(AMIGO); MAMAA=dict(MAMA,ropa='#ffc93c',ropa2='#c98a10',pelo='#2a1a22')
# ---------- utileria
def serv(c,x,y,k,rot,al,t=0,resalta=None,pr=1):
    "servilleta con once renglones; al = visibilidad de cada uno"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); W_,H_=620,800
    def b():
        c.move_to(-W_/2,-H_/2)
        for i in range(10): X=-W_/2+i*W_/10; c.curve_to(X+16,-H_/2-20,X+46,-H_/2-20,X+W_/10,-H_/2)
        for i in range(13): Y_=-H_/2+i*H_/13; c.curve_to(W_/2+20,Y_+16,W_/2+20,Y_+46,W_/2,Y_+H_/13)
        for i in range(10): X=W_/2-i*W_/10; c.curve_to(X-16,H_/2+20,X-46,H_/2+20,X-W_/10,H_/2)
        for i in range(13): Y_=H_/2-i*H_/13; c.curve_to(-W_/2-20,Y_-16,-W_/2-20,Y_-46,-W_/2,Y_-H_/13)
        c.close_path()
    c.save(); c.translate(14,20); b(); c.set_source_rgba(0,0,0,.28); c.fill(); c.restore(); b(); fs(c,'#fffdf6',10); rr(c,-W_/2+26,-H_/2+26,W_-52,H_-52,20); c.set_line_width(5); c.set_source_rgba(*rgb('#e0607a',.45)); c.stroke()
    for i,z in enumerate(REN):
        y0=-H_/2+92+i*62; a=al[i]; n=int(len(z)*cl(pr*11-i))
        if resalta==i: rr(c,-W_/2+40,y0-46,W_-80,58,14); c.set_source_rgba(1,.82,.24,.35+.2*math.sin(t*7)); c.fill()
        if a<1: line(c,[(-230,y0-4),(-230+len(z)*21,y0-4)],2,mezcla('#fffdf6','#d9cfc2',1-a))
        if a>0 and n>0:
            c.save(); c.select_font_face('Fredoka SemiBold'); c.set_font_size(48); c.move_to(-236,y0+8); c.set_source_rgba(*rgb('#2b3f9a',a)); c.show_text(z[:n]); c.restore()
            if a<1: [ (el(c,-230+((j*53)%(len(z)*22))+(1-a)*60*math.sin(j),y0-8-(1-a)*70*((j*7)%5)/5,5*(1-a)+2,5*(1-a)+2),c.set_source_rgba(*rgb('#2b3f9a',a*.8)),c.fill()) for j in range(12)]
    c.restore()
REN=['El Mundial','Cumple de mamá','El celular','Toño','9 de octubre','La graduación','La playa','El apagón','El paraguas','La boda','Año Nuevo']
QUITA=[3,9,8,7,6,5,2,0,1,10,4]                     # orden en que se borran; Toño es el primero
def vis(n,q=1): "quedan n renglones; q = que tanto se ha borrado el ultimo"; g=QUITA[:11-n]; return [(0 if (i in g and i!=(g[-1] if g else -1)) else (1-q) if (g and i==g[-1]) else 1) for i in range(11)]
def perro(c,x,y,k=1,t=0,mojado=0,look=(0,0),mo='smile',eye='open',cola=1,fl=1):
    c.save(); c.translate(x,y); c.scale(k*fl,k); T1,T2='#d9a05a','#a86f33'; tr=3*math.sin(t*40)*mojado
    c.translate(tr,0); a=.5*math.sin(t*13)*cola; tubo(c,[(120,-70),(190,-90),(200+40*a,-170-20*a)],30,T1,b=9)
    for q in(-1,1): tubo(c,[(q*52+20,-70),(q*56+20,-10)],38,T1,b=9); el(c,q*56+12,-6,32,18); fs(c,'#fff3df',8)
    b=lambda: el(c,30,-108,122,84); b(); fs(c,T1,0); vol(c,b,30,-108,130,.35,.38); b(); fs(c,None,11); el(c,-4,-84,54,48); fs(c,'#fff3df',0)
    c.translate(-30,-232); c.rotate(.05*math.sin(t*3))
    h=lambda: el(c,0,0,112,98); h(); fs(c,T1,0); vol(c,h,0,0,118,.35,.35); h(); fs(c,None,11); el(c,44,-26,46,42); fs(c,T2,0)
    for q in(-1,1): c.save(); c.translate(q*88,-54); c.rotate(q*(.25+.08*math.sin(t*5))); el(c,q*10,44,34,66); fs(c,T2,10); c.restore()
    eyes(c,0,-8,44,eye,look,.92); el(c,0,42,54,36); fs(c,'#fff3df',8); el(c,0,26,20,14); fs(c,INK,0); mouth(c,0,52,mo,.55)
    if mojado: [gota(c,-90+i*60,-70+((t*160+i*50)%190),.8) for i in range(4)]
    c.restore()
def puesto(c,x,y,k=1,t=0,P=None,kw={}):
    c.save(); c.translate(x,y); c.scale(k,k); [line(c,[(q*330,-620),(q*330,0)],26) for q in(-1,1)]; [line(c,[(q*330,-620),(q*330,0)],12,'#d9d3e4') for q in(-1,1)]
    if P: persona(c,0,30,.98,P,piernas=False,**kw)
    caja(c,-360,-240,720,240,16,'#e0243f',14); caja(c,-390,-270,780,48,12,'#fff0d0',13); text(c,'TACOS',70,-72,112,'#ffd23c',INK,18); el(c,220,-292,64,34); fs(c,'#8a4a26',10); el(c,-220,-290,90,20); fs(c,'#39343f',10)
    for i in range(9): c.move_to(-400+i*800/9,-640); c.line_to(-400+(i+1)*800/9,-640); c.line_to(-430+(i+1)*860/9,-520); c.curve_to(-430+(i+.8)*860/9,-480,-430+(i+.2)*860/9,-480,-430+i*860/9,-520); c.close_path(); fs(c,('#e0243f','#ffffff')[i%2],10)
    c.restore()
def marcador(c,x,y,k,L,sub='',col='#1b1533'):
    c.save(); c.translate(x,y); c.scale(max(.01,k),max(.01,k)); caja(c,-560,-130,1120,250 if sub else 200,40,col,15,.12,.2); (a,n1),(b,n2)=L; [ (c.select_font_face('Lilita One'),c.set_font_size(72),text(c,z,q*318,2,72*min(1,400/c.text_extents(z)[2]),'#ffffff')) for z,q in((a,-1),(b,1))]; caja(c,-88,-86,176,118,20,'#ffc93c',10); text(c,f'{n1}–{n2}',0,2,92,INK)
    if sub: text(c,sub,0,86,56,'#ffd23c')
    c.restore()
def tele(c,x,y,k,t,f=None): c.save(); c.translate(x,y); c.scale(k,k); caja(c,-330,-210,660,420,30,'#26242f',14); rr(c,-296,-178,592,356,16); c.save(); c.clip(); (f or cancha)(c,t); c.restore(); rr(c,-296,-178,592,356,16); fs(c,None,9); line(c,[(-120,214),(-160,262)],16); line(c,[(120,214),(160,262)],16); c.restore()
def cancha(c,t):
    c.set_source_rgba(*rgb('#35a04a')); c.paint(); [ (c.rectangle(-300+i*100,-180,50,360),c.set_source_rgba(1,1,1,.10),c.fill()) for i in range(6)]; line(c,[(0,-180),(0,180)],6,'#ffffff'); el(c,0,0,66,66); c.set_line_width(6); c.set_source_rgba(1,1,1,1); c.stroke()
    for i in range(8): X,Y_=220*math.sin(t*(.7+i*.13)+i*2),120*math.cos(t*(.8+i*.1)+i); el(c,X,Y_,15,20); fs(c,('#1f9a55','#ffffff')[i%2],6)
    balon(c,150*math.sin(t*1.9),80*math.cos(t*2.3),14,t*8)
def globos_q(c,t,xs,z='?',y=250): [bubble(c,[z],x,y+8*math.sin(t*4+i),1,(x,y+170),84) for i,x in enumerate(xs)]
def mano(c,x,y,q=1,P=TU,L=700): tubo(c,[(x+q*L,y+420),(x+q*L*.5,y+300),(x+q*60,y+70)],110,P['ropa'],b=13); el(c,x+q*26,y+30,72,64); fs(c,P['piel'],14)
def cel_mano(c,t,f,k=1.1,y=590,bg='sala',bl=14,tn=None,z=1.0): cam(c,z,960,540); flz(c,bg,bl); (tinte(c,*tn) if tn else None); luz(c,960,540,760,'#c08aff',.35,'suma'); celular(c,960,y+8*math.sin(t*2),k,.03*math.sin(t*1.7),f); [ (el(c,960+q*232,y+170,64,58),fs(c,TU['piel'],14),[(el(c,960+q*214,y+60+i*58,36,27),fs(c,TU['piel'],12)) for i in range(1,4)]) for q in(-1,1)]
def aura(c,x,y,r,t,col='#ffd23c'): luz(c,x,y,r*1.4,col,.55,'suma'); [ (c.save(),c.translate(x,y),c.rotate(i*math.pi/6+t*.8),c.move_to(-14,-r),c.line_to(0,-r-60-26*math.sin(t*8+i)),c.line_to(14,-r),c.close_path(),fs(c,col,7),c.restore()) for i in range(12)]
def digital(c,x,y,k,z): c.save(); c.translate(x,y); c.scale(k,k); caja(c,-330,-150,660,300,40,'#26242f',16); rr(c,-290,-112,580,224,20); fs(c,'#0d1a14',8); c.select_font_face('Lilita One'); c.set_font_size(220); text(c,z,0,76,220*min(1,520/c.text_extents(z)[2]),'#7be05a'); c.restore()
def sol(c,t,x=1500,y=180): luz(c,x,y,700,'#fff0a0',.7,'suma'); [ (c.save(),c.translate(x,y),c.rotate(i*math.pi/7+t*.3),c.move_to(-26,-150),c.line_to(0,-230),c.line_to(26,-150),c.close_path(),fs(c,'#ffc93c',9),c.restore()) for i in range(14)]; el(c,x,y,126,126); fs(c,'#ffd84a',13)
def _dia(q):
    _L.FL['calle'](q); q.save(); q.set_operator(C.OPERATOR_SCREEN); q.rectangle(LX,LY,LW,LH); q.set_source_rgba(*rgb('#7fb8e8',.62)); q.fill(); q.restore(); luz(q,1400,100,1200,'#fff0b0',.45,'suma')
_L.FL['dia']=_dia
def _parque(q):
    degr(q,((0,'#7fd0ff',1),(.45,'#d8f2ff',1),(1,'#d8f2ff',1)))
    for i in range(9): x=LX+i*330; tubo(q,[(x+90,760),(x+90,520)],46,'#7a4a2a',b=10); [ (el(q,x+90+a,430+b,r,r*.92),fs(q,'#4fb35a',12)) for a,b,r in((-90,40,110),(90,40,110),(0,-50,130))]; el(q,x+90,420,120,110); fs(q,'#4fb35a',0)
    q.rectangle(LX,740,LW,1400); fs(q,'#7bcf6a',14); q.move_to(700,760); q.curve_to(840,900,500,1000,300,1500); q.line_to(1600,1500); q.curve_to(1300,1000,1200,900,1160,760); q.close_path(); fs(q,'#f0d9a8',11)
_L.FL['parque']=_parque
def _cine(q):
    degr(q,((0,'#1a0f33',1),(1,'#0c0719',1))); caja(q,300,-60,1320,680,16,'#f4f0ff',18); [ (q.rectangle(LX if s<0 else 1660,LY,680,LH),fs(q,'#7a1533',14)) for s in(-1,1)]
    for j in range(2):
        for i in range(-1,11): caja(q,-80+i*210+(j%2)*105,900+j*120,180,400,50,('#a8234a','#8a1a3c')[j%2],13)
_L.FL['cine']=_cine
def _camion(q):
    degr(q,((0,'#d8dfe8',1),(1,'#9fb0c4',1))); q.rectangle(LX,120,LW,430); fs(q,'#8fd0f0',14)
    for i in range(8): x=LX+i*380; caja(q,x,90,60,500,0,'#e8edf4',12); 
    line(q,[(LX,60),(LX+LW,60)],30); line(q,[(LX,60),(LX+LW,60)],14,'#ffc93c'); q.rectangle(LX,900,LW,900); fs(q,'#5a6a80',14); [caja(q,LX+90+i*420,640,300,300,30,'#2f8f83',13) for i in range(7)]
_L.FL['camion']=_camion
def _lab(q):
    degr(q,((0,'#cdbb98',1),(1,'#a8946e',1))); q.rectangle(LX,880,LW,900); fs(q,'#7a6648',14); caja(q,1080,60,760,830,20,'#8a8f80',16); [ (el(q,1160+i*84,150+j*74,20,20),fs(q,('#e0483f','#ffd23c','#7be05a','#e8e0d0')[(i*3+j*5)%4],8)) for i in range(8) for j in range(4)]
    for s in(-1,1): el(q,1460+s*190,600,120,120); fs(q,'#d8d0bc',13); el(q,1460+s*190,600,40,40); fs(q,'#4a4238',10)
    caja(q,1100,760,720,60,10,'#4a4238',12); caja(q,120,80,420,300,8,'#f0e6cc',13); text(q,'1961',330,280,150,'#6a4a2a')
_L.FL['lab']=_lab
SEP=('#c99a5a',.45)
# ================= planos
PL=[(a,f,m) for a,f,m in _o.PL]
def P_(i,f,modo='',off=-.07): PL.append((max(0,I[i]+off),f,modo))
def titulo(c,t,u,p):
    cam(c,1,960,540); _o.tunel(c,t,.5); tinte(c,'#120a2e',.45); k=back(rg(u,.05,.3)); tit(c,'¿Qué pasaría si despertaras',960,330,110,'#ffffff',k); tit(c,'OTRA VEZ',960,520,250,'#ffd23c',back(rg(u,.25,.5)),-.03); tit(c,'el 1 de enero?',960,730,150,'#ffffff',back(rg(u,.5,.75))); vin(c,a=.6)
PL.append((F['e4']+.55,titulo,'w'))
N=lambda *a:None
P_('f1',E('cuarto',[(960,1130,1.35,TU,dict(eye=PARP,look=lambda t,u,p:(.6*math.sin(t*2),-.3),mo='smile',hl=(-40,150),hr=(-30,-50),cr=(90,30)))],tin=('#ffd9a0',.4),desp=lambda c,t,u,p:tit(c,'+1 AÑO DE VENTAJA',960,130,130,'#ffd23c',back(rg(u,.9,1.2)),-.02)),'w')
def f2(c,t,u,p):
    cam(c,1.05+.1*p,960,560); flz(c,'cocina',4); persona(c,960,1230,1.55,TU,piernas=False,eye='apretados' if u>1.5 else 'open',look=(.3,.6),mo='dientes' if u>1.5 else 'smile',cejas='enojo' if u>1.5 else None,hl=(-150,40),hr=(120,60),rot=.02*tem(t,1)*(u>1.5)); caja(c,LX,900,LW,500,0,'#a5532f',16); c.save(); c.translate(960,985); c.scale(1,.42); serv(c,0,0,.62,-.05,[0]*11); c.restore(); mano(c,1130,850,1,TU,560); line(c,[(1090,890),(1180,760)],24); line(c,[(1090,890),(1180,760)],12,'#ffc93c')
    for i in range(6): b=back(rg(u,1.6+i*.12,1.9+i*.12)); (el(c,460+i*200,170+26*math.sin(t*4+i),78*b,78*b),fs(c,('#ffd23c','#ff7a4d','#7be05a','#5fd0ff','#ff8bd0','#a77bff')[i],11),text(c,'?',460+i*200,200+26*math.sin(t*4+i),100*b,'#ffffff',INK,16)) if b>.05 else None
    vin(c,a=.5)
P_('f2',f2)
enc=lambda x,P,des=0: (x,1110,1.15,P,dict(eye=PARP,look=(0,-.4),mo='flat',cejas='pena',hl=(-150,-30),cl_=(-80,60),hr=(150,-30),cr=(80,60),rot=lambda t,u,p:.03*math.sin(t*5+des)))
P_('f3',S((0,E('cuarto',[(960,1120,1.3,TU,dict(eye='wide',mo='flat',look=(0,0),hl=(-40,150),hr=(40,150)))],desp=lambda c,t,u,p:tit(c,'. . .',960,150,220,'#ffffff',back(rg(u,.05,.25))))),(.2,E('dia',[enc(420,TIO),enc(960,PRIMA,1),enc(1500,VEC,2)],bl=4)),(.62,E('noche',[(960,1130,1.3,dict(VEC,ropa='#ffc93c',ropa2='#c98a10'),dict(eye='wide',mo='o',look=lambda t,u,p:(math.sin(t*4),0),hl=(-150,-30),cl_=(-80,60),hr=(150,-30),cr=(80,60)))],bl=5,antes=lambda c,t,u,p:[conf(c,960+(a-3.14)*320,(a*517*r+t*320)%1300-100,t*4+a*3,'#7be05a',44) for a,r,cc in CU[:70]],desp=lambda c,t,u,p:tit(c,'GANADOR',960,120,130,'#ffd23c')))))
def f4(c,t,u,p): cam(c,mix(1.5,.92,ss(rg(p,0,.7))),960,540); flz(c,'vacio'); luz(c,960,520,1100,'#ffb0d0',.28,'suma'); muro(c,t,0); vin(c,a=.6); tit(c,'365 DÍAS',960,540,300,'#ffffff',back(rg(u,1.5,1.8)),-.03)
P_('f4',f4)
P_('f5',E('vacio',[(700,1230,1.7,TU,dict(eye='open',look=(0,0),mo='open',mop=hab,hl=(-60,140),hr=(150,-20),cr=(90,60)))],bl=0,lz=(960,540,900,'#8f5cff',.4),desp=lambda c,t,u,p:(calendario(c,1430,470,1.35*max(.01,back(rg(u,1.6,1.9))),14,'MAR','2026',0,.05) if u>1.6 else None,tit(c,'¿TÚ?',1430,440,300,'#ffd23c',back(rg(u,.2,.45))*(u<1.55),.05)),z=(1.0,1.06)))
def f6(c,t,u,p):
    cam(c,1.0+.10*p,960,540); flz(c,'vacio'); luz(c,960,480,900,'#5fd0ff',.4,'suma'); calendario(c,960,470,1.7,14,'MAR','SÁB',0,-.02+.02*math.sin(t*2)); q=rg(u,1.2,max(1.3,p and u/p-.15)); 
    c.new_sub_path(); c.arc(960,470,500,-math.pi/2,-math.pi/2+2*math.pi*(1-q)); c.set_line_width(40); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(20); c.set_source_rgba(*rgb('#ffd23c')); c.stroke(); vin(c,a=.6)
P_('f6',f6)
def f7(c,t,u,p): d=D('f7'); cam(c,1.0-.08*p,960,540); flz(c,'vacio'); muro(c,t,rg(u,d*.3,d*1.05),foco=(20,2)); vin(c,a=.6); tit(c,'¿NADA?',960,540,300,'#ffffff',back(rg(u,.02,.2))*(u<d*.26),-.03)
P_('f7',f7)
def mesa(n=None,rs=None,pr=lambda t,u,p:1,z=(1.0,1.12),tn=None,manos_=True,al=None,extra=None):
    def f(c,t,u,p):
        cam(c,mix(z[0],z[1],ss(p)),960,540,rot=.01*math.sin(t)); flz(c,'cocina',12); caja(c,LX,LY,LW,LH,0,'#a5532f',0,.12,.2); [line(c,[(LX,y),(LX+LW,y+10*math.sin(y))],6,'#8a4223') for y in range(-200,1300,150)]; (tinte(c,*tn) if tn else None); luz(c,960,480,900,'#fff0c8',.4,'suma'); serv(c,960,530,1.16,-.04,al(t,u,p) if al else vis(n),t,rs,pr(t,u,p)); 
        if manos_: mano(c,1450,700,1,TU,520); line(c,[(1392,740),(1500,560)],26); line(c,[(1392,740),(1500,560)],13,'#ffc93c')
        vin(c,a=.55); (extra(c,t,u,p) if extra else None)
    return f
P_('f8',mesa(11,pr=lambda t,u,p:rg(u,.8,9)*.55,extra=lambda c,t,u,p:tit(c,'LO QUE SÍ ME ACUERDO',960,90,96,'#ffd23c',back(rg(u,.2,.45)))))
def f9(c,t,u,p):
    k=0 if p<.24 else 1 if p<.62 else 2; cam(c,1.05,960,540); flz(c,('noche','sala','calle')[k],8); v=u*2; [ (c.save(),c.translate(960,520),c.rotate(i*math.pi/8+t*.4),c.move_to(0,0),c.line_to(-80,1500),c.line_to(80,1500),c.close_path(),c.set_source_rgba(1,.85,.35,.16),c.fill(),c.restore()) for i in range(16)]
    if k==0: balon(c,960,520+30*math.sin(t*5),260,t*2)
    elif k==1:
        persona(c,620,1130,1.25,MAMA,eye='happy',mo='open',hl=(-90,-60),hr=(90,-60)); caja(c,1050,640,460,190,24,'#ff8bd0',14); caja(c,1130,480,300,170,24,'#fff0f7',14); [ (caja(c,1186+i*76,390,22,92,8,('#ffd23c','#5fd0ff','#7be05a')[i],8),luz(c,1197+i*76,370,70,'#ffb040',.8,'suma'),el(c,1197+i*76,372+3*math.sin(t*20+i),12,20),fs(c,'#ff9a2e',5)) for i in range(3)]; caja(c,1000,820,560,40,14,'#ffffff',12)
    else: celular(c,960,480+60*math.sin(t*3),.8,t*2.6,pant_fecha('14 FEB','2026','5:31'))
    vin(c,a=.5)
P_('f9',f9)
def bajo(c,t,llu=True,per=True,yo=None,P=TAQ,kw={},hora='calle'):
    flz(c,hora,2); puesto(c,1240,1010,1.05,t,P,kw); 
    if per: perro(c,915,1090,.78,t,1 if llu else 0,(-.5,-.2),'sad','open',.3)
    if yo: persona(c,*yo[:4],**yo[4])
    if llu: lluvia(c,t,150,.5); tinte(c,'#5a6fd0',.25)
P_('f10',lambda c,t,u,p:(cam(c,1.05+.35*ss(p),mix(960,900,ss(p)),mix(560,740,ss(p))),bajo(c,t,yo=(420,1090,1.05,TU,dict(eye='brillo',look=(.7,.5),mo='smile',hl=(-40,150),hr=(170,30),cr=(90,80)))),luz(c,915,930,360,'#ffe08a',.5,'suma'),vin(c,a=.6),tit(c,'TOÑO',500,170,170,'#ffd23c',back(rg(u,1.2,1.5)),-.04)),'w')
P_('f11',p19)
P_('f12',mesa(11,manos_=False,extra=lambda c,t,u,p:tit(c,str(int(11*rg(u,.1,D('f12')*.75))),1600,520,420,'#ffd23c',1+.1*max(0,math.sin(u*20))*(u<D('f12')*.75))))
def f13(c,t,u,p):
    d=D('f13'); cam(c,mix(1.0,1.25,ss(p)),960,540); flz(c,'vacio'); muro(c,t,1); r=random.Random(8)
    for i in range(11): x,y=960+(r.randrange(22)-10.5)*112,520+(r.randrange(8)-4.5)*112; luz(c,x,y,150,'#ffd070',.6,'suma'); rr(c,x-48,y-48,96,96,16); fs(c,CM[i],8)
    persona(c,960,1240,1.0,TU,espalda=True,hl=(-40,150),hr=(40,150)); vin(c,a=.65); tit(c,'11 DE 365',960,300,230,'#ffffff',back(rg(u,.8,1.1))*(u<d*.55),-.02); tit(c,'A CIEGAS',960,300,230,'#ffd23c',back(rg(u,d*.58,d*.68)),-.02)
P_('f13',f13)
# --- el adivino
P_('g1',Y(E('dia',[(lambda t,u,p:300+560*p,1080,1.25,TU,dict(eye='tired',mo='smile',step=lambda t,u,p:math.sin(t*9),hl=lambda t,u,p:(-60+40*math.sin(t*9),130),hr=lambda t,u,p:(60+40*math.sin(t*9),130)))],bl=2),lambda c,t,u,p:(calendario(c,1560,330,.95,14,'FEB','5:31',0,.05),None)),'w')
def g2(c,t,u,p): p12(c,t,u*1.0,cl(p*1.0))
P_('g2',g2)
P_('g3',E('dia',[(560,1120,1.35,TU,dict(eye='tired',look=(-.9,0),mo='smile',hl=(-40,150),hr=(120,-90),cr=(120,0))),(1360,1100,1.2,VECINA,dict(eye='wide',look=(-.8,-.2),mo='o',hl=(-40,130),hr=lambda t,u,p:[(-60,-150),(-60,10),(-130,-50),(20,-50)][int(u*3.2)%4],cr=(60,20)))],bl=3,desp=lambda c,t,u,p:(celular(c,560+120*1.35,1120-430*1.35-150,.34,.05,pant_fecha('14 FEB','2026','5:31')),bubble(c,['¡Ave María!'],1360,170,rg(u,1.2,1.4),(1360,330),70))))
P_('g4',S((0,E('dia',[(520,1090,1.2,TU,dict(eye='open',look=(.8,0),mo='open',mop=hab,hl=(-40,150),hr=(60,130))),(1360,1090,1.2,PRIMA,dict(eye='happy',mo='open',hl=(-30,60),hr=(40,60),rot=lambda t,u,p:.05*math.sin(t*9)))],bl=2,desp=lambda c,t,u,p:(paraguas(c,900,640,.95,.1),bubble(c,['¡Ja, ja, ja!'],1360,130,rg(u,1.7,1.9),(1360,300),70)))),(.74,E('calle',[(1160,1110,1.3,PRIMA,dict(eye='tired',mo='flat',hl=(-40,150),hr=(40,150))),(560,1110,1.2,TU,dict(eye='happy',mo='smile',hl=(-40,150),hr=(60,-110),cr=(120,-10)))],bl=2,desp=lambda c,t,u,p:(paraguas(c,560+80,520-60,1.25,0),lluvia(c,t,260,.7))))))
P_('g5',S((0,E('dia',[(480,1090,1.15,TU,dict(eye='open',look=(.8,0),mo='open',mop=hab,hl=(-40,150),hr=(150,-40))),(1360,1090,1.15,VEC,dict(eye='happy',mo='open',hl=(-40,60),hr=(40,60),rot=lambda t,u,p:.05*math.sin(t*9)))],bl=2)),(.55,E('dia',[(700,1090,1.15,VEC,dict(eye='open',look=(.8,0),mo='smile',hl=(-40,150),hr=(230,-10))),(1290,1090,1.15,CUN,dict(eye='happy',mo='smile',hl=(-220,-10),hr=(40,150)))],bl=2,desp=lambda c,t,u,p:[ (c.save(),c.translate(990,625+i*10),c.rotate(.1*i-.1),caja(c,-90,-42,180,84,10,'#6fbf73',10),text(c,'$',0,26,72,'#ffffff'),c.restore()) for i in range(3)])),(.76,E('dia',[(960,1130,1.35,VEC,dict(eye='open',look=(0,.5),mo='sad',cejas='pena',hl=(-150,40),cl_=(-110,90),hr=(150,40),cr=(110,90)))],bl=3,tin=('#5a6fb0',.35),desp=lambda c,t,u,p:(hojita(c,1560,360,1.5,.05,11,31),tit(c,'YA NO',420,200,170,'#ff4f5e',back(rg(u,.1,.3)),-.05))))))
gente=lambda e: lambda c,t,u,p: multitud(c,t,8,940,.72,e)
P_('g6',E('parque',[(960,870,1.12,TU,dict(eye='open',mo='open',mop=hab,hl=lambda t,u,p:(-150,-60+30*math.sin(t*8)),hr=lambda t,u,p:(150,-60-30*math.sin(t*8))))],bl=2,antes=lambda c,t,u,p:caja(c,820,860,280,170,12,'#c98a4a',13),desp=lambda c,t,u,p:(multitud(c,t,3,1130,.85,lambda i,t:dict(eye='tired',look=(.6,-.5),mo='flat',hl=(-40,150),hr=(-30,-40),cr=(80,30)),170,250),multitud(c,t,3,1130,.85,lambda i,t:dict(eye='tired',look=(-.6,-.5),mo='flat',hl=(-40,150),hr=(-30,-40),cr=(80,30)),1260,250,5),bubble(c,['¡Van a farmear aura!'],960,110,rg(u,.8,1.0),(960,250),72),globos_q(c,t,(420,1510),'¿?',430) if u>D('g6')*.6 else None)),'w')
P_('g7',E('parque',[],bl=1,antes=lambda c,t,u,p:[ (aura(c,250+i*285,650+60*(i%2),230,t+i,('#ffd23c','#7be05a','#5fd0ff','#ff8bd0')[i%4]),multitud(c,t,1,1000+60*(i%2),.95,lambda k,t:dict(eye='tired',mo='flat',hl=(-120,-40),cl_=(-110,40),hr=(120,-130),cr=(120,-20),rot=.05*math.sin(t*2)),250+i*285,1,i)) for i in range(6)],z=(1.12,1.0)))
P_('g8',S((0,E('sala',[(1200,1060,1.2,TIA,dict(eye='open',look=(-.8,0),mo='open',mop=hab,hl=(-20,170),hr=(60,130),rot=-.06)),(520,1060,1.2,TU,dict(eye='open',look=(.8,.3),mo='smile',hl=(-40,150),hr=(40,150)))],bl=2,desp=lambda c,t,u,p:(luz(c,1160,930,120,'#ff4f5e',.7,'suma'),bubble(c,['¿Y mi rodilla?'],1300,130,rg(u,.7,.9),(1240,300),70)))),(.42,E('calle',[],bl=2,antes=lambda c,t,u,p:([multitud(c,t,16,600+j*0+60*0+240,.55,lambda i,t:dict(eye='open',look=(-.8,0),mo='flat',hl=(-30,140),hr=(30,140)),-60,150,2) for j in(0,)],multitud(c,t,12,1110,.95,lambda i,t:dict(eye='open',look=(-.8,0),mo='smile',hl=(-30,140),hr=(30,140)),180-u*50,250)),z=(1.0,1.05)))))
def puesto_ad(c,t,yo,u=9):
    [line(c,[(x,60),(x,800)],24) for x in(560,1360)]; caja(c,520,30,880,230,20,'#6a3fd0',15); text(c,'ADIVINO',960,140,120,'#ffd23c',INK,18); text(c,'Hoy no se fía. Mañana, ya sé que tampoco.',960,218,42,'#ffffff'); persona(c,960,1010,.92,yo[0],piernas=False,**yo[1]); caja(c,600,800,720,300,16,'#a8234a',15); caja(c,570,770,780,56,14,'#ffc93c',13); caja(c,700,680,30,92,8,'#fff3df',9); luz(c,715,650,110,'#ffb040',.9,'suma'); el(c,715,656+3*math.sin(t*19),13,22); fs(c,'#ff9a2e',6)
P_('g9',lambda c,t,u,p:(cam(c,1.0+.10*ss(p),960,520),flz(c,'calle',4),luz(c,960,400,800,'#a77bff',.35,'suma'),puesto_ad(c,t,(TU,dict(eye=PARP(t,u,p),look=(0,0),mo='smile',hl=(-120,60),hr=(120,60)))),vin(c,a=.55)))
P_('g10',lambda c,t,u,p:(cam(c,1.05,960,540),flz(c,'calle',5),luz(c,960,420,800,'#ffd070',.5,'suma'),puesto_ad(c,t,(TU,dict(eye='happy',look=(0,0),mo='smile',hl=(-150,-40),hr=(150,-40),rot=.03*math.sin(t*3)))),multitud(c,t,3,1210,.95,lambda i,t:dict(eye='brillo',look=(.6,-.6),mo='open',hl=(-60,-60),hr=(60,-60)),120,210),multitud(c,t,3,1210,.95,lambda i,t:dict(eye='brillo',look=(-.6,-.6),mo='open',hl=(-60,-60),hr=(60,-60)),1390,210,5),vin(c,a=.5)))
P_('g11',E('cuarto',[(960,1130,1.4,TU,dict(eye='open',look=(0,.7),mo='flat',cejas='pena',hl=(-120,20),cl_=(-110,90),hr=(120,20),cr=(110,90)))],tin=('#4a3f9a',.5),desp=lambda c,t,u,p:serv(c,960,850,.42,.03*math.sin(t*2),vis(11)),z=(1.0,1.18),f=((960,560),(960,640))),'w')
P_('g12',mesa(al=lambda t,u,p:vis(10,rg(u,D('g12')*.5,D('g12')*.95)),manos_=False,tn=('#4a3f9a',.25),z=(1.0,1.35),extra=lambda c,t,u,p:tit(c,'11' if u<D('g12')*.72 else '10',1620,520,360,'#ffffff' if u<D('g12')*.72 else '#ff4f5e',1)))
P_('g13',E('cuarto',[(1300,1170,1.45,TU,dict(eye='wide',look=lambda t,u,p:(-.8,.1),mo='flat',cejas='pena',hl=(-40,150),hr=(80,-150),cr=(150,-40),rot=lambda t,u,p:.03*math.sin(t*3)))],tin=('#4a3f9a',.5),desp=lambda c,t,u,p:(serv(c,560,540,.95,-.05,vis(10),t,3),tit(c,'¿?',600,372,110,'#e0243f',back(rg(u,1.2,1.5)))),z=(1.0,1.08)))
# --- el mundial
def quin(c,x,y,k,n=4):
    c.save(); c.translate(x,y); c.scale(k,k); caja(c,-330,-270,660,540,18,'#fffdf6',14,0,.06); text(c,'QUINIELA  $20',0,-186,80,'#e0243f'); 
    for i,(a,b) in enumerate((('Tío','Brasil'),('Prima','los de rayas'),('Abuelo','¡México!'),('Tú','España 1–0'))[:n]): text(c,a,-290,-84+i*96,58,'#2b3f9a',font='Fredoka SemiBold',al=0); text(c,b,-70,-84+i*96,58,INK,font='Fredoka SemiBold',al=0)
    c.restore()
P_('h1',E('sala',[(470,1080,1.15,TIA,dict(eye='happy',mo='open',hl=(-60,120),hr=(120,-80),cr=(120,0))),(1500,1080,1.1,ABUELO,dict(eye='happy',mo='open',hl=(-110,-60),hr=(60,130)))],bl=2,antes=lambda c,t,u,p:quin(c,980,400,1.15*back(rg(u,.2,.5))+.01,0 if u<2 else 1),desp=lambda c,t,u,p:tit(c,'JUNIO',960,900,170,'#ffd23c',back(rg(u,.05,.3))*(u<1.9))),'w')
P_('h2',S((0,E('sala',[(1360,1130,1.35,TIO,dict(eye='happy',mo='open',hl=(-90,-60),hr=(90,-60),rot=lambda t,u,p:.04*math.sin(t*8)))],bl=4,antes=lambda c,t,u,p:quin(c,600,470,1.2,1))),(.4,E('sala',[(1360,1130,1.35,PRIMA,dict(eye='brillo',mo='smile',hl=(-60,10),hr=(-20,-60),cr=(100,20)))],bl=4,antes=lambda c,t,u,p:quin(c,600,470,1.2,2)))))
P_('h3',E('sala',[(1370,1150,1.4,TU,dict(eye='tired',mo='smile',look=(-.6,0),hl=(-170,-20),hr=(40,150)))],bl=5,antes=lambda c,t,u,p:quin(c,640,470,1.3,3 if u<.4 else 4),desp=lambda c,t,u,p:tit(c,'(tiempo extra)',640,860,84,'#ffd23c',back(rg(u,D('h3')*.75,D('h3')*.85)))))
P_('h4',lambda c,t,u,p:(cam(c,1.12,900,560),flz(c,'sala',1.5),familia(c,t,dict(eye='apretados' if u>1.4 else 'happy',mo='o' if u>1.4 else 'open',hl=(-40,-60) if u>1.4 else (-90,-60),hr=(40,-60) if u>1.4 else (90,-60),cl_=(-110,20),cr=(110,20),rot=.05*tem(t,1)*(u>1.4)),dict(eye='tired',mo='flat',look=(.8,0),hl=(-40,150),hr=(40,150)),dict(rot=.06*math.sin(t*11)),dict(rot=.06*math.sin(t*10+2))),[ (c.save(),c.translate(720+260*rg(u,1.6,2.2),420-300*math.sin(math.pi*rg(u,1.6,2.2))),c.rotate(t*8),c.move_to(0,-34),c.line_to(34,28),c.line_to(-34,28),c.close_path(),fs(c,'#ffb52e',9),c.restore()) for _ in(0,) if 1.6<u<2.2],vin(c,a=.5)))
def h5(c,t,u,p):
    d=D('h5'); cam(c,1.0+.05*p,960,540); flz(c,'noche',5); fuegos(c,t,((400,260,260),(1540,240,280),(960,160,220))); 
    for i,a in enumerate((.05,.28,.46)):
        k=back(rg(u,d*a,d*a+.25)); X=500+i*460
        if k>0: c.save(); c.translate(X,520); c.scale(k,k); caja(c,-190,-230,380,460,36,'#1f9a55',15); text(c,f'PARTIDO {i+1}',0,-140,64,'#ffffff'); line(c,[(-90,20),(-20,100),(110,-70)],56); line(c,[(-90,20),(-20,100),(110,-70)],34,'#ffffff'); c.restore()
    vin(c,a=.45); tit(c,'GOLES EN CONTRA: 0',960,860,120,'#ffd23c',back(rg(u,d*.72,d*.84)))
P_('h5',h5,'w')
P_('h6',lambda c,t,u,p:(cam(c,1.08+.06*p,960,560),flz(c,'sala',1.5),sofa(c,960,960,1.1,an=1000),persona(c,960,930-150*abs(math.sin(t*6)),1.02,ABUELO,eye='happy',mo='open',mop=1.2,hl=(-120,-140),hr=(120,-140),rot=.06*math.sin(t*6)),persona(c,360,1080,1.1,PRIMA,eye='happy',mo='open',hl=(-90,-110),hr=(90,-110)),persona(c,1560,1080,1.1,TIO,eye='happy',mo='open',hl=(-90,-110),hr=(90,-110)),[conf(c,960+(a-3.14)*340,(a*517*r+t*320)%1300-100,t*4+a*3,cc,26) for a,r,cc in CU[:60]],vin(c,a=.45)))
P_('h7',lambda c,t,u,p:(cam(c,1.0+.08*p,960,560),flz(c,'calle',2),luz(c,960,400,1000,'#ffd070',.35,'suma'),multitud(c,t,8,900,.8,lambda i,t:dict(eye='happy',mo='open',hl=(-90,-120+20*math.sin(t*9+i)),hr=(90,-120)),120,250),[ (persona(c,x-70,1110,1.05,P1,eye='happy',mo='open',hl=(-40,130),hr=(150,-10),rot=.07),persona(c,x+90,1110,1.05,P2,eye='happy',mo='open',hl=(-150,-10),hr=(40,130),rot=-.07)) for x,P1,P2 in((400,VEC,CUN),(1500,VECINA,TAQ))],[conf(c,960+(a-3.14)*340,(a*517*r+t*320)%1300-100,t*4+a*3,('#1f9a55','#ffffff','#e0243f')[int(a*9)%3],28) for a,r,cc in CU],marcador(c,960,230,1.1*back(rg(u,.5,.8)),(('MÉXICO',2),('ECUADOR',0))),vin(c,a=.45)))
def h8(c,t,u,p): s=ss(rg(p,.1,.5)); cam(c,1.0+.35*ss(p),mix(960,960,p),mix(540,470,p)); flz(c,'sala',2); sofa(c,960,960,1.05,an=1000); [persona(c,x,1060,1.1,P,eye='happy',mo='open',hl=(-100,-130+30*math.sin(t*9+x)),hr=(100,-130),rot=.05*math.sin(t*9)) for x,P in((330,TIO),(1590,PRIMA))]; gris(c,.85*s); tinte(c,'#3a3a78',.6*s); luz(c,960,500,460,'#ffe08a',.4*s,'suma'); persona(c,960,880,1.02,TU,sentado=True,eye='open',look=(.3*math.sin(t),.2),mo='smile' if p<.6 else 'flat',cejas='pena',hl=(-20,140),hr=(20,140)); vin(c,a=.6)
P_('h8',h8)
P_('h9',lambda c,t,u,p:(cam(c,1.0+.12*ss(p),960,540),flz(c,'vacio'),luz(c,960,480,900,'#ff4f5e',.35,'suma'),marcador(c,960,470,1.35*back(rg(u,.05,.3)),(('MÉXICO','2' if u>D('h9')*.62 else '?'),('INGLATERRA','3' if u>D('h9')*.62 else '?')),'OCTAVOS DE FINAL'),vin(c,a=.7),flash(c,.4*(1-rg(u,D('h9')*.62,D('h9')*.62+.3))*(u>D('h9')*.62))))
P_('h10',E('sala',[(640,1130,1.35,TU,dict(eye='open',look=(.7,-.2),mo='flat',hl=(-40,150),hr=(40,150))),(1180,1130,1.35,ABUELO,dict(eye='open',look=(-.7,0),mo='smile',hl=(-300,-10),cl_=(-150,20),hr=(60,130)))],bl=4,z=(1.05,1.15)))
P_('h11',E('sala',[(960,1230,1.7,ABUELO,dict(eye='open',look=(-.4,0),mo='open',mop=hab,hl=(-120,-60),hr=lambda t,u,p:(120,-120+30*math.sin(t*10))))],bl=9,lz=(960,420,800,'#ffd070',.35)))
P_('h12',E('sala',[(960,1230,1.7,TU,dict(eye='open',look=lambda t,u,p:(.6*math.sin(t*2),-.2),mo='flat',cejas='pena',hl=(-40,150),hr=(40,150)))],bl=9,tin=('#4a4478',.4),z=(1.0,1.12),desp=lambda c,t,u,p:(bubble(c,['2–3'],1460,200,rg(u,.2,.4)*(u<D('h12')*.45),(1230,330),110),tit(c,"90' DE FELICIDAD",960,110,120,'#ffd23c',back(rg(u,D('h12')*.55,D('h12')*.7))))))
def h13(c,t,u,p):
    g=u>.35; b=.03*tem(t,1)*(u<1.6)*g; cam(c,1.02,960,560,rot=b*.6); flz(c,'sala',1.5); luz(c,960,400,900,'#ffd070',.4,'suma'); d=D('h13'); [persona(c,x,1080-90*abs(math.sin(t*8+x)),1.05,P,eye='happy',mo='open',mop=1.3,hl=(-110,-140),hr=(110,-140)) for x,P in((260,PRIMA),(1660,TIO),(960,ABUELO))]
    if u>d*.35: r=random.Random(3); [ (el(c,X,Y_,20,18),fs(c,'#fff3c8',7)) for X,Y_ in[(200+i*36,1100-((u-d*.35)*900*r.uniform(.6,1.2))%1300) for i in range(44)]]
    v=rg(u,d*.52,d*.95); (perro(c,mix(-200,2100,v),520-300*math.sin(math.pi*v),.7,t,0,(.5,0),'open','wide') if 0<v<1 else None)
    v=rg(u,d*.76,d*1.15); (persona(c,mix(1900,300,v),900-420*math.sin(math.pi*v),1.0,TIA,eye='wide',mo='open',mop=1.4,hl=(-150,-60),hr=(150,-60),rot=-1.1+v*.5) if v>0 else None)
    vin(c,a=.4); tit(c,'¡GOOOL!',960,190,260,'#ffd23c',back(rg(u,.3,.5))*(u<d*.72),-.04); flash(c,.6*(1-rg(u,.3,.55))*(u>.3))
P_('h13',h13)
P_('h14',E('sala',[(960,1200,1.55,TU,dict(eye='tired',mo='flat',look=(0,0),hl=lambda t,u,p:(20-26*abs(math.sin(t*5)),40),cl_=(-90,80),hr=lambda t,u,p:(-20+26*abs(math.sin(t*5)),40),cr=(90,80)))],bl=6,tin=('#3a3a78',.45),desp=lambda c,t,u,p:tit(c,'clap',1420,380,90,'#ffffff',abs(math.sin(t*5)),.1)))
P_('h15',lambda c,t,u,p:(cam(c,1.0+.06*p,960,540),flz(c,'noche',6),fuegos(c,t,((330,300,280),(1590,280,280))),marcador(c,960,430,1.4*back(rg(u,.9,1.2)),(('ESPAÑA',1),('ARGENTINA',0)),'TIEMPO EXTRA' if u>2.4 else ' '),vin(c,a=.5),hud(c,'JULIO',u)),'w')
P_('h16',E('sala',[(1440,1100,1.25,TIO,dict(eye='tired',look=(.9,.2),mo='flat',cejas='enojo',hl=(-220,-40),cl_=(-110,40),hr=(-20,60),cr=(80,60))),(460,1100,1.25,TU,dict(eye='open',look=(.6,0),mo='flat',hl=(-60,60),hr=(110,40)))],bl=2,desp=lambda c,t,u,p:[ (c.save(),c.translate(mix(1120,620,rg(u,.4+i*.12,1.0+i*.12)),720-260*math.sin(math.pi*rg(u,.4+i*.12,1.0+i*.12))+(120 if rg(u,.4+i*.12,1.0+i*.12)>=1 else 0)*0+i*6),c.rotate(u*4*(1-rg(u,.4+i*.12,1.0+i*.12))+i*.1),caja(c,-84,-40,168,80,10,('#5fb0ff','#6fbf73')[i%2],10),text(c,'$20',0,20,56,'#ffffff'),c.restore()) for i in range(7) if u>.4+i*.12]))
P_('h17',E('sala',[(960,1200,1.5,TU,dict(eye='tired',mo='flat',look=(0,.3),hl=(-90,10),cl_=(-120,80),hr=(90,10),cr=(120,80)))],bl=6,tin=('#3a3a78',.4),desp=lambda c,t,u,p:(tit(c,'+$140',960,150,190,'#7be05a',back(rg(u,.1,.35))),[ (c.save(),c.translate(960+(i-3)*46,760-abs(i-3)*-8),c.rotate((i-3)*.14),caja(c,-46,-92,92,170,10,('#5fb0ff','#6fbf73')[i%2],10),text(c,'$',0,10,70,'#ffffff'),c.restore()) for i in range(7)])))
def h18(c,t,u,p):
    d=D('h18'); cam(c,1.02+.06*p,960,540); flz(c,'cine'); f=.92+.08*math.sin(t*31); luz(c,960,300,900,'#e8e0ff',.35*f,'suma'); c.save(); c.rectangle(309,-51,1302,662); c.clip(); c.set_source_rgba(*rgb('#1a1030')); c.paint()
    if u<d*.5: text(c,'¡Ya comienza!',960,300,130,'#ffffff')
    else: text(c,'FIN',960,360,330,'#ffd23c')
    c.restore(); persona(c,960,1200,1.05,TU,espalda=True,piernas=False,hl=(-40,150),hr=(40,150)); caja(c,820,1010,280,300,50,'#c02a56',13); vin(c,a=.6); tit(c,'SABER EL FINAL TE QUITA LA PELÍCULA',960,110,88,'#ffffff',back(rg(u,d*.62,d*.75)))
P_('h18',h18,'w')
# --- punto 506
P_('i1',mesa(al=lambda t,u,p:[max(0,a-.25*abs(math.sin(t*6+i))) for i,a in enumerate(vis(10))],manos_=False,tn=('#4a3f9a',.35),z=(1.15,1.3)),'w')
P_('i2',S((0,E('calle',[(960,1120,1.3,TU,dict(eye='tired',mo='smile',step=lambda t,u,p:math.sin(t*8),hl=(-40,150),hr=(60,-110),cr=(120,-10)))],bl=3,desp=lambda c,t,u,p:(paraguas(c,960+80*1.3,1120-540*1.3+40,1.35,0),lluvia(c,t,240,.6),gris(c,.6),hud(c,'EL MARTES QUE RECUERDAS',u)))),(.62,E('dia',[(960,1120,1.3,TU,dict(eye='wide',look=(.6,-.7),mo='flat',hl=(-40,150),hr=(60,-110),cr=(120,-10))),(380,1090,1.0,VECINA,dict(eye='open',look=(.8,0),mo='o',hl=(-30,-90),hr=(30,130)))],bl=2,antes=lambda c,t,u,p:sol(c,t),desp=lambda c,t,u,p:(paraguas(c,960+80*1.3,1120-540*1.3+40,1.35,0),[gota(c,850+i*70,470+((t*160+i*40)%130),1.2) for i in range(4)],[ (el(c,300+i*440,1010+30*(i%2),150+14*math.sin(t*3+i),24),c.set_source_rgba(*rgb('#ffffff',.35)),c.fill()) for i in range(4)])))))
P_('i3',lambda c,t,u,p:(cam(c,1.08,820,560),flz(c,'sala',1.5),familia(c,t,dict(eye='tired',look=(-.8,0),mo='flat',hl=(-40,130),hr=(40,130)),dict(eye='open' if u<2 else 'wide',look=(.6,0),mo='open' if u<2 else 'flat',mop=hab(t,u,p),hl=(-40,150),hr=(120,-40) if u<2 else (40,150),cejas=None if u<2 else 'pena'),dict(eye='tired',look=(-.8,0),mo='flat'),dict(eye='tired',look=(-.8,0),mo='flat')),bubble(c,['«¡…que pase el otro!»'],560,150,rg(u,.3,.5)*(u<2.2),(360,420),62,'#fff3b0'),(globos_q(c,t,(730,1010,1290),'¿?',260) if u>2.1 else None),vin(c,a=.5)))
lab=lambda gente,**k: E('lab',gente,tin=SEP,**k)
P_('i4',lab([(640,1080,1.25,LOR,dict(eye=PARP,look=(.6,0),mo='smile',hl=(-40,150),hr=(170,-10),cr=(100,60)))],bl=1,desp=lambda c,t,u,p:([ (el(c,1160+i*84,150+j*74,13,13),c.set_source_rgba(1,1,.8,.9*(math.sin(t*9+i*3+j*5)>.3)),c.fill()) for i in range(8) for j in range(4)],bubble(c,['nublado…'],1460,430,rg(u,3.2,3.4),(1460,560),58)),z=(1.0,1.10)),'w')
def i5(c,t,u,p):
    d=D('i5'); cam(c,1.0,960,540); flz(c,'lab',12); tinte(c,*SEP); caja(c,240,250,1440,560,26,'#f4ead0',16,0,.1); z='0.506127'; c.select_font_face('Lilita One'); q=rg(u,d*.72,d*.85); r=rg(u,d*.2,d*.45); c.set_font_size(280); w=c.text_extents('0.506')[4]; W_=c.text_extents(z)[4]; x0=960-W_/2; n=int(8*rg(u,.4,d*.4)+.5); text(c,z[:min(5,n)],x0,620,280,INK,al=0)
    if n>5: c.save(); c.push_group(); text(c,z[5:n],x0+w,620+260*q,280,'#d8483a' if u>d*.55 else INK,al=0); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(1-q); c.restore()
    if u>d*.55: k=rg(u,d*.55,d*.68); line(c,[(x0+w,520),(x0+w+(W_-w)*k,520)],30*(1-q)+.1,'#d8483a')
    vin(c,a=.6); tit(c,'¿qué tanto es tantito?',960,900,84,'#ffffff',back(rg(u,d*.88,d*.97)))
P_('i5',i5)
def i6(c,t,u,p):
    d=D('i6'); cam(c,1.0+.05*p,960,540); 
    if u<d*.28: flz(c,'lab',3); persona(c,900+500*rg(u,0,d*.28),1090,1.25,LOR,eye='happy',mo='smile',step=math.sin(t*9),hl=(-60,130),hr=(110,20)); taza(c,900+500*rg(u,0,d*.28)+160,860,.7,'#e8e0d0',1,t); tinte(c,*SEP)
    else:
        flz(c,'lab',14); tinte(c,*SEP); caja(c,160,170,1600,640,20,'#f4ead0',16,0,.08); q=rg(u,d*.30,d*.95); N_=220; f=lambda x,s: 60*math.sin(x*9)+90*math.sin(x*14.3+1)+50*math.sin(x*23+2)+(s*max(0,x-.35)**1.6*900*math.sin(x*17+.6))
        for s,cc in((0,'#2f6fd0'),(1,'#d8483a')): line(c,[(200+1520*i/N_,490+cl(f(i/N_,s),-280,280)) for i in range(max(2,int(N_*q)))],13,cc)
        text(c,'0.506127',330,270,64,'#2f6fd0'); text(c,'0.506',290,770,64,'#d8483a')
    vin(c,a=.6); tit(c,'COMPLETAMENTE OTRO',960,920,120,'#ffd23c',back(rg(u,d*.84,d*.94)))
P_('i6',i6)
def mariposa(c,x,y,k,t):
    a=.35+.65*abs(math.sin(t*9)); c.save(); c.translate(x,y); c.rotate(.15*math.sin(t*2)); c.scale(k,k)
    for q in(-1,1): c.save(); c.scale(q*a,1); c.move_to(8,0); c.curve_to(60,-150,210,-150,190,-30); c.curve_to(180,30,80,30,8,10); c.close_path(); fs(c,'#ff9a2e',12); c.move_to(8,10); c.curve_to(80,30,150,60,120,120); c.curve_to(90,160,30,100,8,30); c.close_path(); fs(c,'#ffc93c',12); el(c,130,-70,26,24); fs(c,'#ffffff',6); c.restore()
    caja(c,-12,-60,24,130,12,'#3a2416',8); [line(c,[(0,-58),(q*36,-110)],7) for q in(-1,1)]; c.restore()
P_('i7',lambda c,t,u,p:(cam(c,1.0+.05*p,960,540),(flz(c,'parque',3),mariposa(c,960,520+40*math.sin(t*3),1.5,t)) if p<.45 else (flz(c,'calle',4),tinte(c,'#2a2a5a',.6),[ (c.save(),c.translate(960+30*math.sin(t*4+i),160+i*70),c.scale(1,.24),c.rotate(t*6+i),el(c,0,0,520-i*42,520-i*42),c.restore(),c.set_line_width(22),c.set_source_rgba(.75,.8,.95,.55),c.stroke()) for i in range(11)],[ (c.save(),c.translate(960+(420-j*40)*math.cos(t*3+j*2),300+j*70),c.rotate(t*3+j),caja(c,-50,-34,100,68,8,('#e0243f','#ffc93c','#5fb0ff')[j%3],9),c.restore()) for j in range(7)],lluvia(c,t,160,.5,.5)),vin(c,a=.55),tit(c,'EFECTO MARIPOSA',960,130,140,'#ffd23c',back(rg(u,.4,.7)))),'w')
P_('i8',S((0,E('dia',[(960,1120,1.3,TU,dict(eye='tired',mo='flat',look=(0,.3),hl=(-40,150),hr=(40,150)))],bl=4,desp=lambda c,t,u,p:mariposa(c,1400,420,.6,t))),(.3,lambda c,t,u,p:p12(c,t,u,.75+.25*p)),(.52,lambda c,t,u,p:p13(c,t,u,.62+.38*p)),(.72,PL[-1][1] if False else (lambda c,t,u,p:(cam(c,1.05,960,540),flz(c,'calle',5),puesto_ad(c,t,(TU,dict(eye='happy',mo='open',mop=hab(t,u,p),hl=(-150,-40),hr=(150,-40)))),vin(c,a=.5))))))
def cae(n0,n1,num):
    def f(c,t,u,p):
        q=rg(u,.0,.5); a=vis(n0); b=vis(n1); al=[mix(x,y,q) for x,y in zip(a,b)]; mesa(al=lambda *_:al,manos_=False,tn=('#5a2a6a',.35),z=(1.05,1.12))(c,t,u,p); tit(c,num,1640,520,460,'#ff4f5e',back(rg(u,.05,.25)))
    return f
P_('i9',cae(10,7,'7')); P_('i10',cae(7,5,'5')); P_('i11',cae(5,3,'3'))
P_('i12',E('cuarto',[(1330,1180,1.5,TU,dict(eye='wide',ojos=1.15,look=(-.8,-.1),mo='o',cejas='pena',hl=(-40,-110),cl_=(-120,-10),hr=(40,-110),cr=(120,-10)))],tin=('#4a3f9a',.55),desp=lambda c,t,u,p:serv(c,560,540,.98,-.05,vis(3),t,3),z=(1.0,1.15)))
P_('i13',lambda c,t,u,p:(cam(c,1.05+.12*ss(p),960,560),flz(c,'vacio'),luz(c,960,520,700,'#ffd070',.6,'suma'),perro(c,960,960,1.9,t,0,(0,0),'smile','open'),vin(c,a=.6),tit(c,'TOÑO',960,130,200,'#ffd23c',back(rg(u,.02,.25)))))
P_('i14',lambda c,t,u,p:(cam(c,1.05+.15*ss(p),960,620),bajo(c,t,yo=(420,1090,1.05,TU,dict(eye='brillo',look=(.7,.5),mo='smile',hl=(-40,150),hr=(170,30),cr=(90,80)))),luz(c,915,930,360,'#ffe08a',.5,'suma'),tinte(c,'#ffd9a0',.25),vin(c,a=.6),hud(c,'ABRIL, LA OTRA VEZ',u)))
P_('i15',lambda c,t,u,p:(cam(c,1.05+.15*ss(p),960,620),bajo(c,t,False,False,None,TAQ,dict(eye='tired',mo='flat',hl=(-60,60),hr=(60,60)),'dia'),[c.set_dash([22,18],t*30),el(c,915,960,150,140),c.set_line_width(9),c.set_source_rgba(1,1,1,.8),c.stroke(),c.set_dash([])] if p>.4 else None,vin(c,a=.5),hud(c,'AGOSTO, ESTA VEZ',u,'#ff8a7a')))
P_('i16',E('dia',[(lambda t,u,p:mix(200,1300,p),1100,1.25,TU,dict(eye='wide',look=(.8,0),mo='open',cejas='pena',hl=lambda t,u,p:(-60+80*math.sin(t*15),50),hr=lambda t,u,p:(60+80*math.sin(t*15),50),step=lambda t,u,p:math.sin(t*15),rot=.13,viento=-30))],bl=4,desp=lambda c,t,u,p:[line(c,[(mix(200,1300,p)-260-k*60,560+k*110),(mix(200,1300,p)-480-k*60,560+k*110)],12,'#ffffff') for k in range(4)]),'w')
P_('i17',lambda c,t,u,p:(cam(c,1.25+.08*ss(p),1140,560),flz(c,'dia',3),puesto(c,1240,1010,1.05,t,TAQ,dict(eye=PARP(t,u,p),look=(-.6,.1),mo='open',mop=hab(t,u,p),hl=(-60,60),hr=(110,-60),cab=.06*math.sin(t*5))),persona(c,640,1090,1.1,TU,espalda=True,hl=(-40,150),hr=(40,150)),vin(c,a=.5)))
def i18(c,t,u,p):
    b=u>D('i18')*.5; cam(c,1,960,540); flz(c,'vacio'); luz(c,560,520,500,'#5fd0ff',.4,'suma'); luz(c,1360,520,500,'#ffd070',.4,'suma'); celular(c,560,500,.72,-.06,pant_fecha('AGO','2026','4:10')); tit(c,'✓' if False else 'SALVADO',560,910,100,'#7be05a',back(rg(u,.1,.35))); c.save(); a=1-ss(rg(u,D('i18')*.55,D('i18')*1.0)) if b else 1; c.push_group(); perro(c,1360,800,1.35,t,0,(-.5,0),'smile' if not b else 'sad','open'); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(max(.12,a)); c.restore(); vin(c,a=.6); tit(c,'PERDIDO',1360,910,100,'#ff4f5e',back(rg(u,D('i18')*.55,D('i18')*.7)))
P_('i18',i18)
P_('i19',lambda c,t,u,p:(cam(c,1.15-.12*ss(p),960,640),flz(c,'calle',2),tinte(c,'#3a3a8a',.4),luz(c,1050,860,420,'#ffd070',.5,'suma'),perro(c,1020,1030,.95,t,0,(.7 if (t%4)<2 else -.7,-.2),'flat','open',.15),vin(c,a=.75)))
# --- 9 de octubre
P_('j1',mesa(2,manos_=False,rs=4,tn=('#4a3f9a',.3),z=(1.05,1.3)),'w')
P_('j2',S((0,E('bano',[],bl=2,antes=lambda c,t,u,p:espejo(c,t,TU,dict(eye='open',mo='open',mop=hab(t,u,p),look=(0,0),hl=(-120,-20),hr=(120,-20)),k=1.45,y=1290))),(.5,E('camion',[(960,1130,1.25,TU,dict(eye='open',look=(.4,0),mo='open',mop=hab,hl=(-120,-10),hr=(60,-170),cr=(120,-40),rot=lambda t,u,p:.03*math.sin(t*6)))],bl=1,desp=lambda c,t,u,p:multitud(c,t,2,1130,1.05,lambda i,t:dict(eye='tired',look=(.7 if i==0 else -.7,0),mo='flat',hl=(-40,150),hr=(40,150)),380,1160))),(.76,E('bano',[(960,1300,1.6,dict(TU,ropa='#e8b088',ropa2='#e8b088',capucha=False),dict(piernas=False,eye='happy',mo='open',mop=hab,hl=(-60,-130),hr=(-20,-60),cl_=(-130,-20),cr=(100,20)))],bl=3,desp=lambda c,t,u,p:([ (el(c,840+i*48,330-20*math.sin(t*3+i)-(30 if i in(2,3) else 0),46,42),fs(c,'#ffffff',9)) for i in range(6)],lluvia(c,t,120,.6,0),caja(c,560,780,800,600,30,'#bfe6f0',15))))))
P_('j3',E('calle',[(780,960,1.15,TU,dict(sentado=True,eye='open',look=(.8,0),mo='smile',hl=(-20,140),hr=(20,140)))],bl=2,antes=lambda c,t,u,p:(caja(c,460,950,820,40,12,'#a5632f',13),[caja(c,x,985,30,120,6,'#5a3418',10) for x in(540,1170)]),desp=lambda c,t,u,p:(reloj(c,1540,300,170,t*2,0,math.pi*2*(5.67-1)/12),tit(c,'1 HORA ANTES',700,140,120,'#ffd23c',back(rg(u,D('j3')*.55,D('j3')*.7))))))
P_('j4',E('calle',[(780,960,1.15,TU,dict(sentado=True,eye='happy',mo='open',hl=lambda t,u,p:(10-50*abs(math.sin(t*7)),20),cl_=(-100,70),hr=lambda t,u,p:(-10+50*abs(math.sin(t*7)),20),cr=(100,70)))],bl=2,antes=lambda c,t,u,p:(caja(c,460,950,820,40,12,'#a5632f',13),[caja(c,x,985,30,120,6,'#5a3418',10) for x in(540,1170)]),desp=lambda c,t,u,p:nota(c,1480,420,.95,.04,['1. Llegar temprano','2. No burlarse','3. Aplaudir'],rg(u,.2,2.2)),z=(1.05,1.1)))
def banca(c): caja(c,360,950,1200,40,12,'#a5632f',13); [caja(c,x,985,30,120,6,'#5a3418',10) for x in(470,1420)]
def dos(k1,k2,**kk): return E('calle',[(700,960,1.15,TU,dict(dict(sentado=True,look=(.7,0),hl=(-20,140),hr=(20,140)),**k1)),(1230,960,1.15,AMI2,dict(dict(sentado=True,look=(-.7,0),hl=(-20,140),hr=(20,140)),**k2))],bl=2,antes=lambda c,t,u,p:banca(c),**kk)
RIE=dict(eye='happy',mo='open',mop=1.1,rot=lambda t,u,p:.05*math.sin(t*9),hl=(-60,60),hr=(110,-20))
P_('j5',dos(dict(eye=PARP,mo='open',mop=hab,hr=(120,20)),RIE,lz=(960,500,900,'#ffd070',.35)),'w')
P_('j6',lambda c,t,u,p:(cam(c,1.0+.12*ss(p),960,540),flz(c,'calle',10),luz(c,960,500,800,'#ff8a5a',.4,'suma'),digital(c,960,500,1.35,'6:40'),vin(c,a=.65)))
P_('j7',lambda c,t,u,p:(cam(c,1.0+.10*ss(p),960,540),flz(c,'calle',10),luz(c,960,500,800,'#ff8a5a' if p<.72 else '#7be05a',.45,'suma'),digital(c,960,500,1.35,'6:41' if p<.36 else '6:42'),vin(c,a=.65),tit(c,'NADA',960,860,150,'#ffffff',back(rg(p,.74,.82)))))
P_('j8',lambda c,t,u,p:(cam(c,1.0+.05*p,960,540),flz(c,'vacio'),[ (c.save(),c.translate(960,520),c.rotate(i*math.pi/8+t*.4),c.move_to(0,0),c.line_to(-90,1500),c.line_to(90,1500),c.close_path(),c.set_source_rgba(1,.85,.35,.2),c.fill(),c.restore()) for i in range(16)],persona(c,960,1160,1.4,TU,eye='happy',mo='open',mop=1.2,hl=(-130,-150),hr=(130,-150),rot=.04*math.sin(t*7)),[conf(c,960+(a-3.14)*340,(a*517*r+t*320)%1300-100,t*4+a*3,cc,26) for a,r,cc in CU[:80]],vin(c,a=.45),tit(c,'¡LO LOGRÉ!',960,150,170,'#ffd23c',back(rg(u,.05,.3)),-.03)))
P_('j9',dos(dict(eye='happy',mo='smile'),dict(eye='open',mo='flat',look=(0,.5)),z=(1.05,1.3),f=((960,540),(1200,480))))
P_('j10',E('calle',[(960,1270,1.75,AMI2,dict(eye='open',look=(-.4,0),mo='open',mop=lambda t,u,p:hab(t,u,p) if .2<u<D('j10') else .15,cejas='pena',hl=(-40,150),hr=(40,150)))],bl=9,tin=('#4a4478',.35),z=(1.0,1.18)))
P_('j11',dos(dict(eye='wide',mo='flat',cejas='pena'),dict(eye='open',mo='open',mop=hab,look=(-.3,.4)),tin=('#4a4478',.35)))
def pant_llam(t,u,p):
    def f(c):
        lin(c,0,-376,0,376,((0,'#1b2a4b',1),(1,'#2b1a4b',1))); c.paint(); text(c,'Llamadas',0,-280,56,'#ffffff')
        for i in range(12): 
            y=-200+i*98-u*46; k=rg(u,.1+i*.1,.3+i*.1)
            if y>-250 and k>0: rr(c,-160,y,320,82,20); c.set_source_rgba(1,1,1,.16*k); c.fill(); el(c,-120,y+41,28,28); fs(c,'#f2b632',5); text(c,'Él te marcó',-80,y+36,34,'#ffffff',font='Fredoka SemiBold',al=0); text(c,MES[i%12].lower(),-80,y+68,26,'#b9b0e0',font='Fredoka SemiBold',al=0)
        c.rectangle(-180,-376,360,130); lin(c,0,-376,0,-240,((0,'#1b2a4b',1),(1,'#1b2a4b',.9))); c.fill(); text(c,'Llamadas',0,-270,56,'#ffffff')
    return f
P_('j12',lambda c,t,u,p:(cel_mano(c,t,pant_llam(t,u,p),bg='calle'),vin(c,a=.6)))
def pant_chat(t,u,p,d):
    def f(c):
        c.set_source_rgba(*rgb('#efe6da')); c.paint(); c.rectangle(-180,-376,360,110); fs(c,'#2f8f83',0); text(c,'Mejor amigo',10,-296,44,'#ffffff',font='Fredoka SemiBold'); el(c,-140,-312,24,24); fs(c,'#f2b632',5); h=470*ss(rg(u,.2,d*.55)); rr(c,-160,-240,270,h+20,22); c.set_source_rgba(1,1,1,1); c.fill(); r=random.Random(2)
        for i in range(int(h/34)): rr(c,-142,-222+i*34,r.uniform(150,232),14,7); c.set_source_rgba(*rgb('#8a8090')); c.fill()
        k=back(rg(u,d*.72,d*.86))
        if k>0: c.save(); c.translate(96,306); c.scale(k,k); rr(c,-64,-50,128,100,24); c.set_source_rgba(*rgb('#d6f5c8')); c.fill(); caja(c,-34,-4,20,36,5,'#ffc93c',6); caja(c,-12,-6,44,40,12,'#ffc93c',6); tubo(c,[(-4,-4),(4,-34)],16,'#ffc93c',b=5); c.restore()
    return f
P_('j13',lambda c,t,u,p:(cel_mano(c,t,pant_chat(t,u,p,D('j13')),k=1.22,y=570,bg='cuarto',z=1.0+.12*ss(p)),vin(c,a=.6),hud(c,'MARZO',u)))
P_('j14',E('cocina',[(560,1100,1.2,MAMAA,dict(eye='happy',look=(.8,0),mo='open',mop=hab,hl=(-60,130),hr=(210,-60),cr=(120,30))),(1330,1100,1.2,AMI2,dict(eye='open',look=(-.6,.1),mo='flat',cejas='pena',hl=(-40,150),hr=(40,150)))],bl=2,desp=lambda c,t,u,p:celular(c,880,560,.62,.05,lambda c:(c.set_source_rgba(*rgb('#6a3fd0')),c.paint(),text(c,'ADIVINO',0,-250,74,'#ffd23c'),persona(c,0,330,.9,TU,eye='happy',mo='open',hl=(-90,-60),hr=(90,-60)),text(c,'¡Mira, tu amigo!',0,330,40,'#ffffff')))))
def j15(c,t,u,p):
    d=D('j15'); cam(c,1.0+.10*ss(p),960,540); flz(c,'calle',9); tinte(c,'#3a3a78',.5); persona(c,960,1270,1.75,TU,eye='open' if t%3>.12 else 'happy',look=(0,.35),mo='flat' if p<.7 else 'sad',cejas='pena',hl=(-40,150),hr=(40,150)); vin(c,a=.65)
    tit(c,'9 OCT',960,130,150,'#ffffff',back(rg(u,d*.72,d*.8))); [ (line(c,[(420+i*100,250),(400+i*100,330)],14,'#ffffff')) for i in range(0)]
P_('j15',j15)
P_('j16',lambda c,t,u,p:(p19(c,t,u,p)),'w')
P_('j17',mesa(al=lambda t,u,p:[0,0,0,0,0,0,0,0,0,0,1-.0*p],manos_=False,tn=('#3a3a8a',.45),z=(1.05,1.25),rs=10))
P_('j18',mesa(al=lambda t,u,p:[0]*10+[1-rg(u,.2,1.4)],manos_=False,tn=('#3a3a8a',.45),z=(1.25,1.0),extra=lambda c,t,u,p:tit(c,'EN BLANCO',960,520,220,'#ffffff',back(rg(u,1.4,1.7)),-.04)))
# --- 11:59
P_('k1',lambda c,t,u,p:(cam(c,1.0+.08*p,960,540),flz(c,'noche',3),luz(c,960,500,800,'#8f5cff',.35,'suma'),digital(c,960,500,1.4,'11:59' if u>1.9 else '31 DIC'),vin(c,a=.6)),'w')
P_('k2',lambda c,t,u,p:(cam(c,1.06+.06*p,860,560),flz(c,'sala',1.5),familia(c,t,dict(eye='open',mo='open',mop=hab(t,u,p),hl=(-120,-60),hr=(120,-90+26*math.sin(t*7))),dict(eye=PARP(t,u,p),look=(.7,0),mo='smile',hl=(-40,150),hr=(40,150)),dict(eye='open',look=(-.6,0),mo='smile'),dict(eye='open',look=(-.6,0),mo='smile')),caja(c,470,1010,1100,300,20,'#8f3b3f',14),[ (el(c,x,1000,120,28),fs(c,'#ffffff',10),[uva(c,x-60+j*30,980-(j%2)*22,17) for j in range(5)]) for x in(650,1010,1370)],vin(c,a=.5)))
P_('k3',E('sala',[(960,1200,1.55,TU,dict(eye='happy',mo='open',mop=1.35,hl=(20,60),cl_=(-90,60),hr=(-20,60),cr=(90,60),rot=lambda t,u,p:.07*math.sin(t*10)))],bl=5,lz=(960,450,900,'#ffd070',.45),desp=lambda c,t,u,p:[tit(c,'JA',(330,1600,1690)[i],(210,160,420)[i],130,'#ffd23c',.8+.25*math.sin(t*10+i),(-.12,.0,.12)[i]) for i in range(3)]))
P_('k4',E('sala',[(700,1200,1.5,TU,dict(eye='wide',look=(.8,-.4),mo='flat',cejas='pena',hl=(-40,150),hr=(40,150)))],bl=7,tin=('#3a3a78',.5),desp=lambda c,t,u,p:(reloj(c,1420,470,300,u*math.pi/30*8,-math.pi/30,-math.pi/360),None),z=(1.0,1.12)))
def pant_amigo(t,z='Marcar',col='#35b56a',sub='última llamada: hace 83 días'):
    def f(c): lin(c,0,-376,0,376,((0,'#2b1a6b',1),(1,'#5a2a6a',1))); c.paint(); luz(c,0,-120,200,'#ffd070',.4); el(c,0,-130,110,110); fs(c,'#ffb070',9); c.save(); el(c,0,-130,110,110); c.clip(); persona(c,0,250,.72,AMI2,eye='happy',mo='smile'); c.restore(); text(c,'Mejor amigo',0,60,54,'#ffffff'); text(c,sub,0,108,25,'#d9c8ff',font='Fredoka SemiBold'); k=1+.08*math.sin(t*9); c.save(); c.translate(0,240); c.scale(k,k); el(c,0,0,66,66); fs(c,col,9); c.save(); c.rotate(-.6); c.new_sub_path(); c.arc(0,22,40,math.pi*1.15,math.pi*1.85); c.set_line_width(20); c.set_source_rgba(1,1,1,1); c.stroke(); c.restore(); c.restore()
    return f
P_('k5',lambda c,t,u,p:(cel_mano(c,t,pant_amigo(t),bg='sala',z=1.0+.14*ss(p)),vin(c,a=.6),flash(c,.4*(1-rg(u,D('k5')*.92,D('k5')))*(u>D('k5')*.92),'#7be05a')))
P_('k6',lambda c,t,u,p:(cel_mano(c,t+0,pant_amigo(t,sub='llamando…',col='#e0243f'),bg='sala',z=1.1),[ (el(c,960,590,420+160*((t*1.1+i/3)%1),420+160*((t*1.1+i/3)%1)),c.set_line_width(12),c.set_source_rgba(1,1,1,.5*(1-((t*1.1+i/3)%1))),c.stroke()) for i in range(3)],vin(c,a=.65)))
def tel(c,x,y): c.save(); c.translate(x,y); caja(c,-28,-66,56,132,14,'#1b1826',9); c.restore()
def llam(k1,k2,extra=None,tn=.0):
    def f(c,t,u,p):
        cam(c,1.0+.04*p,960,540)
        for s,(bg,P,kw,xx) in enumerate((('sala',TU,k1,520),('cuarto',AMI2,k2,1400))):
            c.save(); c.rectangle(LX if s==0 else 966,LY,954-LX if s==0 else 1600,LH); c.clip(); flz(c,bg,5); luz(c,xx,420,560,('#ffd070','#8fb0ff')[s],.3,'suma'); K_=dict(dict(eye=PARP,mo='flat',look=((.5,0),(-.5,0))[s]),**kw); K_={a:(b(t,u,p) if callable(b) else b) for a,b in K_.items()}
            if s==0: persona(c,xx,1160,1.4,P,hl=(-40,150),hr=(60,-110),cr=(140,-10),**K_); tel(c,xx+215,560)
            else: persona(c,xx,1160,1.4,P,hr=(40,150),hl=(-60,-110),cl_=(-140,-10),**K_); tel(c,xx-215,560)
            c.restore()
        line(c,[(960,LY),(960,1500)],26); line(c,[(960,LY),(960,1500)],12,'#ffffff'); vin(c,a=.5); (extra(c,t,u,p) if extra else None)
    return f
P_('k7',llam(dict(eye='wide',cejas='pena'),dict(mo='open',mop=hab,eye='open')))
P_('k8',llam(dict(cejas='pena',look=(0,.4)),dict(mo='flat')))
P_('k9',llam(dict(cejas='pena',mo='open',mop=lambda t,u,p:hab(t,u,p) if u<D('k9') else .12),dict(eye='wide',mo='flat')))
CN=[('10',0),('9',.10),('8',.20),('7',.44),('6',.53),('5',.74),('4',.83)]
def cuenta(c,t,u,p): d=D('k10'); q=u/d; z=[a for a in CN if a[1]<=q][-1]; tit(c,z[0],960,200,300,'#ffd23c',back(rg(u,z[1]*d,z[1]*d+.18)))
P_('k10',llam(dict(eye='wide',cejas='pena'),dict(mo=lambda t,u,p:'smile' if u>D('k10')*.6 else 'flat',eye=lambda t,u,p:'happy' if u>D('k10')*.62 else 'open'),cuenta))
P_('k11',llam(dict(eye='brillo',mo='smile'),dict(eye='happy',mo='open',mop=hab)))
def k12(c,t,u,p):
    d=D('k12'); n='3' if u<d*.2 else '2' if u<d*.4 else '1'; a=ss(rg(u,d*.8,d*1.1)); cam(c,1.0+.3*p,960,430); flz(c,'sala',9); luz(c,960,420,800,'#ffd070',.4,'suma'); persona(c,960,1230,1.7,TU,eye='brillo' if a<.5 else 'sleep',mo='smile',look=(0,0),hl=(-40,150),hr=(60,-110),cr=(140,-10)); vin(c,a=.5); (tit(c,n,960,190,320,'#ffd23c',back(rg(u,{'3':0,'2':d*.2,'1':d*.4}[n],{'3':0,'2':d*.2,'1':d*.4}[n]+.18))) if u<d*.72 else None); c.save(); ident(c); c.set_source_rgba(*rgb('#07050f')); h=560*a; c.rectangle(0,0,1920,h); c.rectangle(0,1080-h,1920,h); c.fill(); c.restore()
P_('k12',k12)
def k13(c,t,u,p):
    d=D('k13'); r=rg(u,d*.72,d*.9); c.set_source_rgba(*rgb('#07050f')); c.paint(); cam(c,1.0+.10*p,960,540); luz(c,960,480,700,'#ffd070',.2+.5*r,'suma'); calendario(c,960,470,1.7,1,'ENE','20…' if r<=0 else '2027',cl(back(r))); vin(c,a=.5); flash(c,.7*(1-rg(u,d*.74,d*.74+.4))*(u>d*.74),'#ffd23c')
P_('k13',k13)
P_('k14',S((0,lambda c,t,u,p:(cam(c,1.05,960,500),flz(c,'noche',1),fuegos(c,t,((420,300,300),(1500,260,320),(960,200,360),(250,520,200))),vin(c,a=.45))),(.62,E('sala',[(520,1080,1.2,TU,dict(eye='open',look=(.9,.4),mo='o',hl=(-40,150),hr=(40,150)))],bl=2,antes=lambda c,t,u,p:(caja(c,1180,120,440,840,20,'#a5632f',16),el(c,1250,560,26,26),fs(c,'#ffc93c',9),[tit(c,'ras',1240+i*110,800+30*i,84,'#ffffff',abs(math.sin(t*9+i)),.1*i) for i in range(3)])))),'w')
def puerta(c,t,bg='noche'): caja(c,900,60,560,900,20,'#5a3418',18); c.save(); c.rectangle(930,90,500,880); c.clip(); flz(c,bg,4); lluvia(c,t,60,.4); c.restore(); c.save(); c.move_to(1440,90); c.line_to(1700,30); c.line_to(1700,1060); c.line_to(1440,960); c.close_path(); fs(c,'#a5632f',15); c.restore()
P_('k15',E('sala',[(480,1080,1.2,TU,dict(eye='wide',look=(.8,.6),mo='o',hl=(-40,150),hr=(40,150)))],bl=2,antes=lambda c,t,u,p:(puerta(c,t),perro(c,1180,985,.95,t,1,(-.6,-.4),'sad','open',.2)),z=(1.05,1.35),f=((960,560),(1050,700))))
P_('k16',S((0,E('sala',[(700,1080,1.3,TU,dict(eye='open',look=(.4,.9),mo='smile',hl=(-40,150),hr=(40,150)))],bl=2,antes=lambda c,t,u,p:puerta(c,t),desp=lambda c,t,u,p:perro(c,mix(1180,1010,ss(rg(p,0,.4))),1085,.8,t,.5,(-.8,.7),'flat','open',.6),z=(1.25,1.4),f=(860,820))),(.5,E('sala',[(760,1080,1.2,TU,dict(eye='happy',mo='open',look=(-.4,.7),hl=(-40,150),hr=(40,150)))],bl=2,antes=lambda c,t,u,p:puerta(c,t),desp=lambda c,t,u,p:perro(c,mix(700,240,ss(p)),1090-14*abs(math.sin(t*10)),.85,t,0,(-.5,0),'open','happy',1.3)))))
P_('k17',lambda c,t,u,p:(cam(c,1.12-.12*ss(p),960,560),flz(c,'azotea',1),fuegos(c,t*.7,((420,240,240),(1500,220,260))),persona(c,840,1010,1.15,TU,espalda=True,hl=(-40,150),hr=(150,60),cr=(110,110)),perro(c,1150,1010,.9,t,0,(-.4,-.6),'smile','open',1,-1),vin(c,a=.6)),'w')
P_('l1',lambda c,t,u,p:(cam(c,1.0+.04*p,960,540),flz(c,'vacio'),luz(c,960,500,900,'#ffb070',.4,'suma'),polvo(c,t,50,'#ffe9b8',.7),calendario(c,560,470,1.45,'?','MI DÍA','2026',0,-.03+.02*math.sin(t*2)),persona(c,1380,1200,1.55,TU,eye=PARP(t,u,p),look=(0,0),mo='open',mop=hab(t,u,p),hl=(-150,-20),cl_=(-90,60),hr=(60,140)),vin(c,a=.55),tit(c,'ESCRÍBELO ABAJO',960,900,110,'#ffd23c',back(rg(u,D('l1')*.8,D('l1')*.88)))),'w')
P_('l2',lambda c,t,u,p:(cel_mano(c,t,pant_amigo(t,sub='está a un botón'),bg='azotea',z=1.0+.08*ss(p)),vin(c,a=.55)))
P_('l3',lambda c,t,u,p:(cel_mano(c,t,pant_amigo(t,sub='está a un botón'),bg='azotea',z=1.08+.2*ss(p)),tinte(c,'#07050f',.35),vin(c,a=.6),tit(c,'MÁRCALE',960,210,280,'#ffd23c',back(rg(u,.02,.25)),-.03),tit(c,'¿Qué pasaría si…?',960,960,84,'#ffffff',back(rg(u,1.0,1.3)))))
PL.sort(key=lambda z:z[0])
def audio(wav):
    from sonido import Mezcla,colchon,box,mar,tuba,kick,noise,sl,bell,brass,snare,acord
    M=Mezcla(FIN); [M.habla(I[i],V[i],1.0) for i,*_ in G if i in V]; X=lambda i:max(0,I[i]-.07)
    _o.audio(None,M); J=random.Random(6)
    def cama(a,b,ac,v=.055):
        x=a; j=0
        while x<b-.2: L=min(4.4,b-x+.5); [M.m(x,colchon(m,L),v) for m in ac[j%len(ac)]]; x+=4; j+=1
    def ritmo(a,b,ac,q=.27,v=1):
        x=a; j=0
        while x<b-.1:
            r=ac[(j//8)%len(ac)]; M.m(x,mar(r[j%len(r)]+12,.28),.085*v)
            if j%4==0: M.m(x,tuba(r[0]-24,.24),.26*v); M.m(x,kick(),.26*v)
            elif j%4==2: M.m(x,bell(),.06*v)
            x+=q; j+=1
    def piano(a,b,mel,paso=.62,v=.10):
        x=a; j=0
        while x<b-.3: 
            m=mel[j%len(mel)]; (M.m(x,box(m,1.8),v) if m else None); x+=paso; j+=1
    ALE=((60,64,67,72),(57,60,64,69),(65,69,72,77),(67,71,74,79)); MIS=((57,60,64),(53,57,60),(55,59,62),(52,56,59)); TRI=((45,57,60,64),(41,53,57,60),(43,55,59,62),(40,52,56,59)); CAL=((48,55,60,64),(45,52,57,60),(41,53,57,60),(43,50,55,59))
    M.golpe(F['e4']+.6,.9); M.cristal(F['e4']+.9,(76,81,85,88),.1); M.metales(F['e4']+.6,(48,55,60,64),1.4,.05)
    ritmo(X('f1'),X('f5'),MIS,.30,.8); cama(X('f5'),X('f8'),TRI,.05); q=X('f6')+1.3
    while q<X('f7')-.1: M.e(q,mar(96,.08),.30); q+=.5
    M.golpe(X('f7'),.6); ritmo(X('f8'),X('f13'),CAL,.30,.7); cama(X('f13'),X('g1'),TRI); [M.e(I['f12']+.1+k*D('f12')*.68/11,mar(76+k,.1),.12) for k in range(11)]
    ritmo(X('g1'),X('g11'),ALE,.25,1.0); M.cristal(I['g2']+D('g2')*.64,(84,91),.1); M.golpe(I['g5']+D('g5')*.77,.6); M.e(I['g5']+D('g5')*.77,sl(420,140,.6,'saw'),.05); M.cristal(X('g7')+.1); cama(X('g11'),X('h1'),TRI); M.e(I['g12']+D('g12')*.5,sl(900,160,1.0),.08); M.golpe(I['g12']+D('g12')*.72,.8)
    ritmo(X('h1'),X('h8'),ALE,.235,1.05); [M.golpe(I['h5']+D('h5')*a,.8) for a in(.05,.28,.46)]; M.metales(I['h5']+D('h5')*.72,(60,64,67,72),1.0,.06); M.metales(I['h7']+.5,(60,65,69,72),1.2,.06)
    cama(X('h8'),X('h13'),TRI,.06); M.golpe(X('h9')+.1,.9); M.golpe(X('h9')+D('h9')*.62+.05,1.0); ritmo(X('h13'),X('h14'),ALE,.2,1.2); M.golpe(I['h13']+.3,1.2); M.metales(I['h13']+.3,(60,64,67,72,76),1.4,.07); zz=noise(D('h13')+.6,[400,3000],'band',.6); M.e(I['h13']+.3,zz,.22)
    [M.e(I['h14']+k*.63,noise(.05,[900,5000],'band',40),.4) for k in range(4)]; M.metales(X('h15')+1.0,(57,60,64),.8,.05); ritmo(X('h15')+1.1,X('h17'),MIS,.30,.6); piano(X('h17'),X('i1'),(69,0,64,0,60,0,64,0),.55,.11); cama(X('h18'),X('i1'),CAL)
    cama(X('i1'),X('i4'),TRI,.06); M.golpe(I['i2']+D('i2')*.62,.6); M.golpe(X('i3')+2.1,.5); ritmo(X('i4'),X('i7'),MIS,.30,.75); [M.e(I['i5']+.4+k*D('i5')*.05,mar(88+J.randrange(6),.06),.16) for k in range(8)]; M.e(I['i5']+D('i5')*.55,noise(.4,[900,3200],'band',2),.4); M.golpe(I['i6']+D('i6')*.85,.8)
    ritmo(X('i7'),X('i9'),MIS,.26,.9); z=noise(D('i7')*.6,[150,1400],'band',0); M.e(I['i7']+D('i7')*.45,z*np.hanning(len(z)),.35); [ (M.golpe(X(k)+.1,1.0),M.e(X(k)+.05,sl(700,120,.6),.09)) for k in('i9','i10','i11')]
    cama(X('i9'),X('j1'),TRI,.07); piano(X('i13'),X('i16'),(76,72,67,0,74,71,67,0,72,69,64,0),.55,.13); ll=noise(D('i14')+.5,[700,6500],'band',0); M.e(X('i14'),ll*np.minimum(1,np.linspace(0,8,len(ll))),.06); ritmo(X('i16'),X('i17'),MIS,.17,1.0); piano(X('i18'),X('j1'),(72,0,69,0,65,0,64,0,60,0),.6,.14)
    ritmo(X('j1'),X('j6'),CAL,.29,.8); x=X('j6')
    while x<X('j8')-.1: M.e(x,mar(98,.09),.35); M.e(x+.25,mar(93,.07),.18); x+=.5
    cama(X('j6'),X('j8'),TRI,.05); ritmo(X('j8'),X('j9'),ALE,.2,1.2); M.metales(X('j8')+.1,(60,64,67,72),1.0,.07); M.cristal(X('j8')+.2)
    cama(X('j9'),X('k1'),TRI,.06); piano(X('j11'),X('j17'),(69,0,67,0,64,0,60,62,64,0,57,0),.62,.12); M.golpe(X('j16'),.4); ll=noise(D('j16')+.5,[700,6500],'band',0); M.e(X('j16'),ll*np.minimum(1,np.linspace(0,8,len(ll))),.07); M.e(I['j18']+.3,sl(800,200,1.1),.05); [M.e(I['j13']+D('j13')*.74,box(m,.4),.14) for m in(88,)]
    cama(X('k1'),X('k3'),CAL,.05); ritmo(X('k2'),X('k4'),CAL,.28,.8); cama(X('k4'),X('k7'),TRI,.055); x=X('k4')
    while x<X('k5')-.1: M.e(x,mar(98,.09),.3); x+=.5
    [ [M.e(I['k6']+.1+k*D('k6')*.5+j*.05,mar(84+(j%2)*5,.05),.22) for j in range(9)] for k in(0,1)]; cama(X('k7'),X('k13'),CAL,.055); piano(X('k9'),X('k12'),(64,67,72,0,69,72,76,0,65,69,72,0,67,71,74,0),.5,.11)
    [M.golpe(I['k10']+a*D('k10'),.35) for _,a in CN]; [M.golpe(I['k12']+D('k12')*a,.6) for a in(0,.2,.4)]; M.golpe(I['k13']+D('k13')*.74,1.1); M.metales(I['k13']+D('k13')*.74,(60,64,67,72,76),1.8,.07); M.cristal(I['k13']+D('k13')*.78,(76,81,85,88,93),.1)
    x=X('k14')
    while x<X('k15'): M.e(x,noise(.6,[120,2200],'band',7),J.uniform(.12,.3)); x+=J.uniform(.25,.6)
    [M.e(I['k14']+D('k14')*.66+k*.17,noise(.09,[1500,6000],'band',12),.25) for k in range(8)]; piano(X('k15'),X('l2'),(72,76,79,0,77,76,72,0,74,77,81,0,79,76,72,0),.5,.12); cama(X('k14'),FIN,CAL,.06); M.golpe(X('l3')+.1,.9); M.cristal(X('l3')+.15,(76,81,84,88),.1)
    [M.woosh(a,.2) for a,f,m in PL if m=='w' and a>F['e4']]; M.guarda(wav)
if __name__=='__main__': correr(sys.argv,PL,FIN,SUB,audio,'/tmp/oel.wav')
