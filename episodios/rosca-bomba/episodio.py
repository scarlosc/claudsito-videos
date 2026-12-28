"La rosca bomba: la tia Concha parte la rosca como si fuera una bomba. Casi sin palabras."
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from familia import *
import sonido as s
from guion import G
V,I,F=voces_en(G,'/tmp/voz_rb.pkl',{'a1':.12,'v1':3.95,'v2':9.0,'v3':13.15}); FIN=14.3; SUB=trozos_sub(G,I,F)
def habla(t,i): return .35+.65*abs(math.sin(t*15)) if I[i]<=t<F[i] else 0
def tia(c,x,y,k,visor=None,**a):
    "tia Concha; visor: 0 abajo, 1 arriba"
    c.save(); c.translate(x,y); c.scale(k,k); r=a.pop('rot',0); c.rotate(r); concha(c,0,0,**a)
    if visor is not None:
        c.translate(0,-188-190*visor); c.scale(1,1-.35*visor); p=lambda:(c.move_to(-138,-92),c.curve_to(-60,-124,60,-124,138,-92),c.line_to(126,70),c.curve_to(80,122,-80,122,-126,70),c.close_path()); p(); fs(c,'#39405a',0); vol(c,p,0,-10,150,.4,.35); p(); fs(c,None,12); caja(c,-88,-52,176,78,16,'#1fae74',10,.5,.2); c.move_to(-62,16); c.line_to(-22,-42); c.line_to(4,-42); c.line_to(-36,16); c.close_path(); c.set_source_rgba(1,1,1,.55); c.fill()
    c.restore()
def bip(t,per): return max(0,1-((t%per)/per)*2.4)
def noche(c,al): tinte(c,'#4a4fa8',.75); luz(c,540,1130,760,'#ff3a1e',.10+.38*al,'suma')
def mantel(c,y=1290): c.rectangle(-300,y,1700,900); fs(c,'#c81e3c',12); [(c.rectangle(-300+i*170,y+6,70,900),c.set_source_rgba(1,1,1,.10),c.fill()) for i in range(10)]; c.rectangle(-300,y,1700,26); fs(c,'#ffffff',10)
def p1(c,t,u,p): # la rosca con luz roja; la tia con careta de soldar
    al=bip(t,.62); cam(c,1.0+.16*ss(p),540,1080); fondo(c,'comedor',5); noche(c,al); tia(c,540,1300,1.62,0,hl=(-40,60),hr=(62,-170),mo='flat'); cuchillo(c,920,800,.12+.04*math.sin(t*6),1.05); mantel(c); rosca(c,540,1360,1.12,cereza=al); luz(c,540,1240,420,'#ff2a1e',.25*al,'suma'); vineta(c,'#06081c',.75,540,1130,380,1000)
def trinchera(c,t,ojos,claud,mira=0,temb=3):
    q=[(150,1470,'t'),(420,1490,'c'),(690,1480,'p'),(945,1500,'a')]
    for i,(x,y,k) in enumerate(q):
        x+=tem(t+i,temb)
        if k=='t': jarrito(c,x,y,eye=ojos,look=(.4,mira),mo='onda',hl=(20,-20),hr=(-20,-20)); coladera(c,x,y-372,.98,-.05)
        if k=='c': tamal(c,x,y,legs=0,h=430,w=315,eye=claud,ojos=1.15,look=(.2,mira),mo='dientes',cejas='pena',hl=(10,-20),hr=(-10,-20)); coladera(c,x,y-308,1.0,.03)
        if k=='p': primazo(c,x,y,.95,eye=ojos,ojos=1.1,look=(-.2,mira),mo='o',cejas='pena',hl=(10,-20),hr=(-10,-20)); coladera(c,x,y-300,1.08,-.03)
        if k=='a': abuela(c,x,y,.74,ojo='open' if ojos!='apretados' else 'sleep',look=(-.5,mira),mo='flat',hl=(0,0),hr=(0,0))
    caja(c,-160,1330,1400,900,20,'#a5652e',13); [line(c,[(-160,1430+i*120),(1240,1430+i*120)],8,'#7a4417') for i in range(5)]
    for x in(150,420,690,945):
        for d in(-46,46): el(c,x+d+tem(t+x,temb),1332,30,24); fs(c,{150:'#cf5f2b',945:'#9b98a8'}.get(x,'#fdeccb'),10)
def p2(c,t,u,p): # la familia atrincherada con coladeras
    al=bip(t,.5); cam(c,1.02+.08*p,540,1150); fondo(c,'comedor',7); noche(c,al); trinchera(c,t,'wide','wide',-.1); vineta(c,'#06081c',.6); c.identity_matrix(); letrero(c,'POR SI SALE',540,520,118,u,-.04,'#ffffff',.05); letrero(c,'EL MUÑECO',540,660,158,u,-.04,'#ffd23c',.2)
def p3(c,t,u,p): # primerisimo de la tia: ¿rojo o verde?
    al=bip(t,.42); m=habla(t,'v1'); cam(c,1.12+.14*p,540,1110,.012*tem(t,1)); fondo(c,'comedor',11); noche(c,al); tia(c,540,1560,2.35,ss(rg(u,.02,.22)),look=(.8*math.sin(t*7),.5),mo='open' if m else 'dientes',mop=1.1*m+.1,cejas='alza',hl=(0,60),hr=(0,60)); 
    for q in range(4): z=(t*1.1+q*.27)%1; gota(c,(290,800,350,735)[q],1010+260*z,1.5)
    luz(c,540,1640,620,'#ff2a1e',.35*al,'suma'); vineta(c,'#06081c',.6,540,1130,330,960)
def tira(c,x,y,r,col): c.save(); c.translate(x,y); c.rotate(r); p=lambda:rr(c,-105,-330,210,660,104); p(); fs(c,col,0); vol(c,p,0,-60,330,.45,.35); p(); fs(c,None,16); c.move_to(-58,-190); c.line_to(-58,60); c.set_line_width(24); c.set_source_rgba(1,1,1,.5); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke(); c.restore()
def crono(c,x,y,n,al): caja(c,x-152,y-76,304,152,26,'#1b1626',14); text(c,f'00:0{n}',x,y+36,106,'#ff3a2e' if al>.25 else '#7a1a1c')
def p4(c,t,u,p): # macro: el cuchillo duda entre la fruta roja y la verde
    per=max(.14,.42-.3*p); al=bip(t,per); cam(c,1.0+.12*p,540,1080,.02*math.sin(t*3),tem(t,3+5*p),0); c.rectangle(-300,-600,1700,3200); fs(c,'#dd9142',0); luz(c,540,800,1000,'#ffd79a',.45); r=random.Random(5)
    for i in range(90): el(c,-200+r.random()*1500,-200+r.random()*2300,r.uniform(5,12),r.uniform(4,9)); fs(c,r.choice(('#fffaf0','#b8702c','#fffaf0')),0)
    for i in range(6): c.move_to(-300,250+i*300); c.curve_to(200,180+i*300,800,330+i*300,1400,230+i*300); c.set_line_width(10); c.set_source_rgba(.42,.2,.04,.20); c.stroke()
    tira(c,235,1120,-.10,'#e0243f'); tira(c,845,1120,.10,'#2f9d4e'); q=math.sin(u*4.6)*(1-.6*p); cuchillo(c,540+190*q,420+20*math.sin(t*9),.28*q,1.75); crono(c,540,1350,3-min(2,int(p*3)),al); vineta(c,'#2a0a02',.7,540,1040,380,1050)
def p5(c,t,u,p): # zas
    c.rectangle(0,0,1080,1920); c.set_source_rgba(1,1,1,1); c.fill(); c.move_to(1080*(1-p)-300,-50); c.line_to(1180,-50); c.line_to(0+1080*p,1980); c.line_to(-220,1980); c.close_path(); fs(c,ROJO,0); letrero(c,'¡ZAS!',540,960,330,u+.12,-.08,'#ffd23c')
def p6(c,t,u,p): # silencio: todos con los ojos cerrados; Claudsito abre uno
    cam(c,1.06+.22*ss(p),500,1130); fondo(c,'comedor',7); tinte(c,'#7a80c8',.5); trinchera(c,t,'apretados','apretados' if u<.62 else 'one',0,1.2); vineta(c,'#06081c',.55)
def p7(c,t,u,p): # rebanada transparente: salio limpia
    m=habla(t,'v2'); q=back(rg(u,0,.24)); cam(c,1.05+.1*p,540,1090); fondo(c,'comedor',5); luz(c,540,900,900,'#ffe9a8',.55,'suma'); halo(c,540,980,t); tia(c,500,1500,1.9,None,look=(.8,-.6),mo='open',mop=.5+.8*m,hl=(-30,-40),hr=(30,-250)); 
    c.save(); c.translate(850,800+60*(1-q)); c.scale(1.15,1.15); c.rotate(.10+.04*math.sin(t*7)); g=lambda:(c.move_to(-50,150),c.line_to(-128,-120),c.curve_to(-60,-185,60,-185,128,-120),c.line_to(50,150),c.close_path()); g(); c.set_source_rgba(1,.86,.55,.38); c.fill(); g(); c.set_line_width(11); c.set_source_rgba(*rgb(INK)); c.stroke(); rr(c,-50,-120,100,34,17); c.set_source_rgba(.88,.14,.25,.5); c.fill_preserve(); c.set_line_width(7); c.set_source_rgba(*rgb(INK)); c.stroke(); line(c,[(-60,40),(-20,-60)],10,'#ffffff'); c.restore(); mantel(c,1480); confeti(c,t); vineta(c,'#3a1a05',.35)
def halo(c,x,y,t,a=.25,n=12):
    c.save(); c.translate(x,y); c.rotate(t*.3)
    for i in range(n): c.rotate(2*math.pi/n); c.move_to(0,0); c.line_to(-110,1100); c.line_to(110,1100); c.close_path(); c.set_source_rgba(1,.95,.65,a); c.fill()
    c.restore()
def p8(c,t,u,p): # fiesta
    b=lambda d:-95*abs(math.sin(t*8+d)); cam(c,1.02+.06*p,540,1130,.02*math.sin(t*8)); fondo(c,'comedor',4); luz(c,540,800,1000,'#ffe9a8',.5,'suma'); 
    jarrito(c,170,1560+b(0),eye='happy',mo='open',hl=(-30,-170),hr=(30,-170)); abuela(c,900,1590+b(1.4),.8,ojo='happy' if 0 else 'open',look=(0,-.5),mo='open',mop=1,hl=(-30,-150),hr=(30,-150)); primazo(c,640,1580+b(2.2),.98,legs=46,eye='happy',mo='open',hl=(-40,-190),hr=(40,-190)); tamal(c,400,1590+b(.8),h=430,w=315,legs=56,eye='happy',mo='open',mop=1.2,hl=(-50,-190),hr=(50,-190))
    for i,x in enumerate((150,420,690)): z=u*1.0; coladera(c,x+60*math.sin(i*2)*z*2,930-420*z+520*z*z-i*40,.8,t*5*(1 if i%2 else -1))
    confeti(c,t); vineta(c,'#3a1a05',.3)
def p9(c,t,u,p): # el muñeco estaba en su cabeza
    q=ss(rg(u,.1,.75)); f=u>.55; al=bip(t,.3) if f else 0; cam(c,1.0+.55*q,540,mix(1130,920,q)); fondo(c,'comedor',5); tinte(c,'#7a80c8',.45*q+.001); luz(c,540,800,700,'#ff2a1e',.4*al,'suma'); tia(c,540,1500,1.75,None,look=(0,-1) if f else (.6,-.3),mo='smile' if not f else 'dientes',cejas=None if not f else 'alza',hl=(-40,-90) if not f else (-20,60),hr=(40,-90) if not f else (20,60)); muneco(c,540,985,1.15,.06*math.sin(t*5),br=1.1+.25*math.sin(t*10)); mantel(c,1480); vineta(c,'#06081c',.6*q+.05,540,960,300,900)
def p10(c,t,u,p): # Claudsito se va de puntitas
    m=habla(t,'v3'); st=math.sin(t*13); x=mix(330,560,ss(p)); cam(c,1.05+.1*p,540,1130); fondo(c,'entrada',2); luz(c,820,900,700,'#ffe0a0',.35,'suma'); piso(c,x,1590,190)
    ln=[(x+95,1290-8*abs(st)),(x-250,1000)]; line(c,ln,30); line(c,ln,15,'#8a5a2b'); b=lambda:el(c,x-268,1040,118,108); b(); fs(c,ROJO,0); vol(c,b,0,0,1); b(); fs(c,ROJO,12); [(el(c,x-268+dx,1040+dy,15,15),fs(c,'#ffffff',0)) for dx,dy in((-50,-30),(20,-50),(60,10),(-10,30),(-65,40))]
    tamal(c,x,1590-10*abs(st),h=450,w=330,legs=58,step=st,rot=.05+.03*st,eye='wide',ojos=1.15,look=(-.8 if u<.35 else 0,-.1),mo='open' if m else 'onda',mop=1.0*m+.1,cejas='alza',hl=(-30,50),hr=(-40,-60)); vineta(c,'#1b0a05',.45)
PL=[(0,p1,''),(2.25,p2,'w'),(3.75,p3,''),(5.0,p4,''),(6.75,p5,''),(7.1,p6,''),(8.65,p7,'w'),(10.05,p8,'w'),(11.2,p9,''),(12.95,p10,'w')]
CT,frame=montar(PL,FIN,SUB)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.15) for i in I]; [m.woosh(CT[k]) for k,x in enumerate(PL) if x[2]=='w']
    def pip(a,g=.15): m.e(a,s.sl(1850,1850,.07),g)
    x=0
    while x<CT[1]-.05: pip(x); x+=.62
    x=CT[1]
    while x<CT[3]: pip(x,.12); x+=.46
    x=CT[3]
    while x<CT[4]-.06: pip(x,.17); x+=max(.09,.36-.26*(x-CT[3])/(CT[4]-CT[3]))
    for n,g in((33,.13),(45,.06)): m.m(0,s.colchon(n,CT[4]),g)
    m.latido(CT[1],CT[4],.42); m.golpe(.02,1.1); m.golpe(CT[2],.9); m.e(CT[3],s.sl(180,760,CT[4]-CT[3],'saw'),.035)
    m.e(CT[4],s.noise(.2,[2500,9000],'band',14),.8); m.golpe(CT[4]+.02,1.7)
    for a in(CT[5]+.5,CT[5]+.95): m.e(a,s.sl(3900,4100,.05),.035); m.e(a+.09,s.sl(3900,4100,.05),.03)
    m.e(CT[5]+.62,s.mar(88,.2),.12); m.cristal(CT[6]+.04,(72,76,79,84,88,91),.12); m.metales(CT[6]+.05,(60,64,67,72),.5,.06)
    m.cumbia(CT[6]+.1,int(CT[8]-CT[6]+1),(48,53,55),.9); i=int(CT[8]*s.S); m.mus[i:]=0; m.mus[i-1500:i]*=np.linspace(1,0,1500)
    m.e(CT[8]+.5,s.noise(.28,[700,4500],'band',6)*np.sin(2*np.pi*22*s.T(.28)),.55); x=CT[8]+.85
    while x<CT[9]-.05: pip(x,.17); x+=.17
    m.pizz(CT[9],FIN-.35,(48,51,48,55),.13,.2); m.golpe(CT[9],.7); m.e(FIN-.35,s.noise(.18,900,'low',12),.9); m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/rb.wav')
