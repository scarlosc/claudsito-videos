"python3 episodios/qps-dormir-corto/video.py salida.mp4 | hoja out.png .5 | audio x   (vertical)"
import sys,os,pickle,importlib.util; os.environ['LARGO_VERT']='1'; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
from largo import *
def _mod(n,p,q):
    for k in('guion',): sys.modules.pop(k,None)
    sys.path.insert(0,q); s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); sys.modules[n]=m; s.loader.exec_module(m); sys.path.remove(q); return m
Z=_mod('dz',A+'/../largo-dormir-un-ano/video.py',A+'/../largo-dormir-un-ano'); from dz import *
A=os.path.dirname(os.path.abspath(__file__)); G=_mod('gc',A+'/guion.py',A).G; V=dict(Z.V)
if os.path.exists('/tmp/voz_dcorto.pkl'): V.update(pickle.load(open('/tmp/voz_dcorto.pkl','rb')))
I={}; F={}; t_=.12
for i,q,x,p in G: I[i]=t_; F[i]=t_+(len(V[i])/44100 if i in V else len(x)/17.5); t_=F[i]+p
FIN=math.ceil(t_*30)/30; SUB=[z for z in trozos(G,I,F,21) if z[0]<I['n6']-.01]; D=lambda i:F[i]-I[i]; PL=[]
def P_(i,f,modo='',off=-.07): PL.append((max(0,I[i]+off),f,modo))
CORTE=Z.CORTE; T20=Z.T20
def v1(c,t,u,p):
    cam(c,1.05+.05*p,960,560,rot=.02*math.sin(t)); flz(c,'cuarto',4); luz(c,1300,250,900,'#ffb070',.35,'suma'); persona(c,1180+8*math.sin(t*2),1290,1.75,HG,eye='open',look=(-.7,.5),mo='smile',hl=(-60,150),hr=(60,150),rot=-.05); cama(c,380,1330,1.4); persona(c,760,1090,1.30,T20,sentado=True,piernas=False,eye='wide',ojos=1.12,look=(.7,-.6),mo='flat' if u<.7 else 'o',cejas='pena',hl=(-30,110),hr=(40,110),rot=-.04); cobija(c,380,1330,1.4); vin(c,a=.5)
def v2(c,t,u,p):
    z=back(rg(u,.30,.55)); cam(c,1.2+.95*z+.08*p,mix(1180,1180,z),mix(560,400,z),rot=.05*z); flz(c,'cuarto',10); luz(c,1180,380,700,'#ffd070',.5,'suma'); [ (c.save(),c.translate(1180,390),c.rotate(i*math.pi/8+t*.3),c.move_to(0,0),c.line_to(-60,1700),c.line_to(60,1700),c.close_path(),c.set_source_rgba(1,.85,.3,.24*z),c.fill(),c.restore()) for i in range(16)]; persona(c,1180,1240,1.55,HG,eye='happy' if u>.95 else 'open',mo='smile',hl=(-60,150),hr=(60,150)); vin(c,a=.5)
P_('a1',v1,off=-.2); P_('a2',v2,off=-.02)
P_('a7',E('bano',[],bl=2,antes=lambda c,t,u,p: espejo(c,t,dict(CORTE),dict(eye='wide',ojos=1.12,mo='o' if p<.55 else 'dientes',cejas='pena',look=(.3*math.sin(u*5),0),hl=(-40,150),hr=(60,-150) if p>.5 else (40,150),cr=(120,-30) if p>.5 else None),k=1.45,y=1290),z=(1.08,1.42),f=((960,560),(960,470))),'w')
P_('a9',E('cocina',[(1220,1340,1.22,MAMA,dict(eye=PARP,look=(-.6,-.3),mo='open',mop=hab,hl=(-120,-120),hr=(60,130))),(680,1340,1.22,CORTE,dict(eye='wide',look=(.4,-.6),mo='flat',hl=(-40,150),hr=(40,150)))],antes=lambda c,t,u,p:calendario(c,950,190,1.30,29,'DIC','¿?'),z=(1.02,1.10),f=(960,600)),'w')
def v5(c,t,u,p): r=back(rg(u,.45,.7)); cam(c,1.35+.5*ss(rg(u,0,.7)),960,500,rot=.02*tem(t,1)*(u>.45)*(u<.95)); flz(c,'cocina',12); luz(c,960,480,700,'#ff8a5a',.5*r,'suma'); calendario(c,960,440,1.45,29,'DIC','2026' if u<.45 else '2027',cl(r)); vin(c,a=.55); flash(c,.5*(1-rg(u,.45,.7))*(u>.45),'#ffd23c')
P_('a9b',v5)
def v6(c,t,u,p):
    cam(c,1.0+.05*p,960,540); flz(c,'noche',4); luz(c,960,520,900,'#7a5aff',.5,'suma'); r=random.Random(4); reloj(c,960,560,300,u*22,u*7,u*2,'#fffaf0','#5a3fd0')
    for i in range(40): q=(u*.9+i/40)%1; a=r.uniform(0,6.28); L=300+q*900; hojita(c,960+L*.75*math.cos(a),560+L*1.1*math.sin(a),.4+.9*q,r.uniform(-1,1)+u*3,int((i*7+u*20)%12),1+i%28,al=min(1,q*6),volteo=math.cos(u*6+i))
    vin(c,a=.55); tit(c,'1 NOCHE',540,330,190,'#ffffff',back(rg(u,.1,.35))); tit(c,'= 1 AÑO',540,530,210,'#ffd23c',back(rg(u,D('n1')*.55,D('n1')*.7)))
P_('n1',v6,'w')
P_('b3',E('sala',[(690,1050,.98,MAMA,dict(eye=PARP,mo='smile',hl=(-20,140),hr=(20,140))),(1240,1050,1.05,HG,dict(eye='open',look=(-.3,.4),mo='flat',hl=(-20,140),hr=(20,140))),(960,1420,1.35,Z.D3,dict(eye='wide',look=lambda t,u,p:(math.sin(t*2.5),0),mo='flat',cejas='pena',hl=(-110,-40),hr=(110,-40)))],z=(1.02,1.12),f=(960,600)),'w')
def v8(c,t,u,p): cam(c,1.02+.08*p,960,560); boda(c,t); baile(t,dict(MAMA,ropa='#ff8bd0',ropa2='#c04a90'),640,980,.88,c,1); baile(t,dict(HG,ropa='#2b2b3a',ropa2='#17131c',capucha=False),1290,980,.92,c,2); baile(t,dict(Z.D3,ropa='#2b2b3a',ropa2='#17131c',capucha=False),960,1300,1.35,c); vin(c,a=.4); (flash(c,1-rg(u%1.7,0,.2)) if u>1 else None)
def v9(c,t,u,p):
    cam(c,1.10+.06*p,960,560); flz(c,'cuarto',10); tinte(c,'#8a7fd0',.35); persona(c,960,1560,1.5,Z.D3,eye='tired',look=(0,-.7),mo='flat',cejas='pena',hl=(-40,150),hr=(40,150)); polaroid(c,960,350,1.55,-.07,lambda q:(q.set_source_rgba(*rgb('#c04a90')),q.paint(),q.save(),q.scale(.42,.42),baile(.9,dict(Z.D3,ropa='#2b2b3a',ropa2='#17131c',capucha=False),0,420,1.35,q),q.restore()),'¡Qué ritmo!'); vin(c,a=.5)
P_('b5',v8,'w'); P_('b5b',v9)
def v10(c,t,u,p):
    k=rg(u,.5,.9); cam(c,1.05+.14*p,960,560); flz(c,'vacio'); polvo(c,t,50,'#9fd0ff',.6); luz(c,960,330,700,'#5fb0ff',.55*k,'suma'); persona(c,960,980,1.35,OTRO(22),eye='open',look=(0,0),mo='smile',hl=(-40,150),hr=(40,150)); [ (el(c,960+q*54*1.35,980-(352+185-6)*1.35,33,37),c.set_source_rgba(.6,.9,1,.6*k),c.fill()) for q in(-1,1)]; persona(c,960,1720,1.6,Z.D3,eye='open',look=(0,-.8),mo='flat',cejas='pena',hl=(-40,150),hr=(40,150)); vin(c,a=.6)
P_('n2',v10)
def v11(c,t,u,p): cam(c,1.08+.08*p,960,540); flz(c,'bano',3); espejo(c,t,tu(23,estilo='partido'),dict(eye='open',look=(-.2,-.5),mo='flat',cejas='enojo',hl=(-40,150),hr=(40,150)),k=1.2,y=1270); nota(c,960,180,1.0*back(rg(u,.15,.4))+.01,-.04,['¿Quién eres?'],rg(u,D('n3')*.62,D('n3')),sz=104); persona(c,960,1700,1.75,tu(23,estilo='partido'),espalda=True,hl=(-40,150),hr=(60,-260),cr=(110,-80)); vin(c,a=.5)
P_('n3',v11,'w')
def oj(P): 
    def f(c,t,u,p): a=ss(rg(u,.10,.38)); cam(c,1.45-.1*p,960,540); flz(c,'cuarto2',9); persona(c,960,1360,1.6,P,eye='wide' if a>.3 else 'sleep',ojos=.9+.2*a,mo='flat',hl=(-40,150),hr=(40,150)); vin(c,a=.5); c.save(); ident(c); c.set_source_rgba(*rgb('#07050f')); h=980*(1-a); c.rectangle(0,0,1080,h); c.fill(); c.rectangle(0,1920-h,1080,h); c.fill(); c.restore()
    return f
def dv(c,t,u,p): cam(c,1.25+.05*p,800,650); flz(c,'cuarto',3); tinte(c,'#4a3f9a',.55); cama_c(c,t,tu(23,estilo='partido'),dict(eye='sleep',mo='o' if math.sin(t*2)>0 else 'flat',mop=.5)); zzz(c,760,470,t); vin(c,a=.6)
P_('n4',S((0,dv),(.15,oj(tu(24,estilo='copete'))),(.42,E('bano',[],bl=2,antes=lambda c,t,u,p:espejo(c,t,tu(24,estilo='copete'),dict(eye='wide',ojos=1.1,look=(0,-.7),mo='o',cejas='alza',hl=(-40,150),hr=(40,150)),lambda c:(nota(c,960,20,.62,-.05,['¿Quién eres?'],1,sz=84),nota(c,960,250,.80*back(rg(p,.30,.42))+.01,.03,['~~~~~~~~~~~~','~~~~~~~~~'],1,'#bfe6ff',84,'#7a1f3a')),k=1.35,y=1390),z=(1.08,1.45),f=((960,560),(960,330))))))
def v13(c,t,u,p):
    d=D('n5')
    if u<d+.12: cam(c,1.05+.08*p,960,540); flz(c,'bano',12); luz(c,960,450,900,'#fff6d8',.3,'suma'); nota(c,960,430,1.0,.03+.01*math.sin(t),['Yo te iba a','preguntar','lo mismo.'],rg(u,d*.05,d*.95),'#bfe6ff',132,'#7a1f3a'); vin(c,a=.5)
    else: v=u-d-.12; cam(c,1.16+.10*v,960,480); flz(c,'bano',3); tinte(c,'#8fa8e8',.35); espejo(c,t,OTRO(24),dict(eye='open',look=(0,0),mo='smile',hl=(-40,150),hr=(100,-150+34*math.sin(v*13)),cr=(120,-20),cab=.10*ss(rg(v,0,.4))),k=1.5,y=1340,x=1040); persona(c,650,1800,1.55,tu(24,estilo='copete'),espalda=True,hl=(-40,150),hr=(40,150)); vin(c,a=.6)
P_('n5',v13)
_im={}
def v14(c,t,u,p):
    if 'm' not in _im:
        m=cv2.imread(A+'/../../Miniatura_dormir.png'); m=cv2.cvtColor(m,cv2.COLOR_BGR2BGRA); m=np.ascontiguousarray(m); _im['m']=C.ImageSurface.create_for_data(bytearray(m.tobytes()),C.FORMAT_RGB24,m.shape[1],m.shape[0],m.shape[1]*4)
    cam(c,1,960,540); rafaga(c,960,540,'#2a1f6b','#3a2f8a',t,18,.2); vin(c,a=.6); ident(c); k=back(rg(u,.02,.25)); c.save(); c.translate(540,900); c.scale(max(.01,k),max(.01,k)); c.rotate(-.02+.01*math.sin(t*2)); rr(c,-490,-285,980,570,34); fs(c,'#ffffff',14); c.save(); rr(c,-476,-268,952,536,24); c.clip(); s=952/1280; c.scale(s,s); c.set_source_surface(_im['m'],-640,-360); c.paint(); c.restore(); q=1+.06*math.sin(t*7); c.scale(q,q); el(c,0,0,92,92); c.set_source_rgba(.88,.12,.2,.95); c.fill(); c.move_to(-28,-42); c.line_to(48,0); c.line_to(-28,42); c.close_path(); fs(c,'#ffffff',0); c.restore()
    tit(c,'¿QUIÉN VIVE',540,360,150,'#ffffff',back(rg(u,.1,.35))); tit(c,'TU VIDA?',540,510,170,'#ffd23c',back(rg(u,.2,.45))); tit(c,'Historia completa',540,1330,104,'#ffffff',back(rg(u,.4,.65))); tit(c,'en YouTube',540,1450,124,'#ffd23c',back(rg(u,.5,.75)))
P_('n6',v14,'w')
def audio(wav):
    from sonido import Mezcla,colchon,box,mar,tuba,kick,noise,sl,bell,brass
    M=Mezcla(FIN); [M.habla(I[i],V[i],1.0) for i,*_ in G if i in V]; X=lambda i:max(0,I[i]-.07); LAm=((57,60,64,69),(53,57,60,65),(48,55,60,64),(55,59,62,67))
    def pad(a,b,ac,g=.055,comp=4.0):
        x=a; j=0
        while x<b-.05: L=min(comp,b-x); [M.m(x,colchon(m,L+.9),g) for m in ac[j%len(ac)]]; x+=comp; j+=1
    def arp(a,b,ac,g=.075,paso=.25,ins=mar,dur=.3):
        x=a; j=0
        while x<b-.08: A_=ac[int((x-a)/4)%len(ac)]; M.m(x,ins(A_[(j*2+j//4)%4]+12,dur),g); (M.m(x,tuba(A_[0]-12,.35),g*2.2) if j%8==0 else None); x+=paso; j+=1
    M.golpe(I['a2']+.37,1.0); M.metales(I['a2']+.37,(57,61,64),.5,.06); arp(X('a7'),X('a9b'),LAm); pad(0,X('a9b'),LAm,.035); M.golpe(I['a9b']+.40,1.0); M.metales(I['a9b']+.40,(45,51,57),.8,.07)
    pad(X('n1'),X('b5'),LAm,.06); arp(X('n1'),X('b5'),LAm,.07,.2); M.golpe(I['n1']+D('n1')*.6,.9); M.cumbia(X('b5'),max(1,int(X('b5b')-X('b5'))),[57,(50,'m'),52],1.0); M.e(I['b5b'],box(60,.8),.10); pad(X('n2'),X('n5'),((40,47,52,56),(41,48,53,56)),.08); M.e(I['n2']+.5,sl(120,700,.5),.08)
    [M.e(I['n3']+D('n3')*.62+k*.11,noise(.06,[2500,7000],'band',30),.16) for k in range(8)]; M.e(I['n4']+D('n4')*.60,noise(.4,[500,4000],'band',6),.3); [M.m(I['n4']+D('n4')*.45+k*.36,box(m,1.4),.13) for k,m in enumerate((69,68,65,64))]
    M.golpe(X('n5'),.9); [M.m(X('n5'),colchon(m,X('n6')-X('n5')+.4),.09) for m in(38,45,51,56)]; a=I['n5']+D('n5')+.12; M.golpe(a,1.1); M.cristal(a+.05,(75,80,84,87),.12); pad(X('n6'),FIN,((48,55,60,64),),.08); arp(X('n6'),FIN-.2,((60,64,67,72),),.10,.2,box,1.0); [M.woosh(a_,.18) for a_,f_,m_ in PL if m_=='w']; M.guarda(wav)
if __name__=='__main__': correr(sys.argv,PL,FIN,SUB,audio,'/tmp/dcorto.wav')
