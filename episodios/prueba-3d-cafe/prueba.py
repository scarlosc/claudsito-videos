import sys,math,os
R='/home/claude/claudsito-videos'; sys.path[:0]=[R+'/motor3d']
from personajes3d import *
FPS=12; W,H=432,768
def ss(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def clay(n,c,r=.55): return mat(n,c,r,(9,.55,5),sss=.05)   # plastilina con huellas
def silla(x,y,rot=(0,0,0),s=1):
    g=grupo(None,(x,y,0),rot,s); m=clay('silla','#e83b4c')
    for a in(-1,1):
        for b in(-1,1): tubo(g,[(a*.17,b*.15,.30),(a*.2,b*.18,0)],.028,m,suave=False)
    bloque(g,(0,0,.31),(.46,.42,.07),m,.03); bloque(g,(0,.19,.60),(.46,.07,.46),m,.03); return g
def gorro(g,z):
    m=clay('gorro','#ffcb2e'); obj('g',torno([(.2,0),(.19,.07),(.13,.17),(.07,.24),(.01,.27)],40),g,m,(0,0,z),(0,.35,0)); bola(g,(.1,0,z+.27),.055,clay('pom','#fff6e8')); tubo(g,[(.2*math.sin(a),-.2*math.cos(a),z) for a in[2*pi*i/20 for i in range(20)]],.035,clay('pom','#fff6e8'),True)
def sueno(loc,lid=.35,mo='flat',rot=(0,0,0),s=1,br=0,look=(0,0)):
    g=grupo(None,loc,rot,s); az=clay('sueno','#6f97f5')
    bola(g,(0,0,.3),.28,az,(1,.85,1.08))
    for q in(-1,1):
        lente(g,(q*.095,-.21,.36),.078,look,lid,P('blanco'),parp=az)
        bola(g,(q*.13,-.03,.03),.075,clay('pie','#3f5fc9'),(1,1.3,.6))
        brazo(g,(q*.25,-.02,.27),(q*(.42),-.08,.16+.42*br),mb=az,mm=az)
    boca(g,lambda x,z:-math.sqrt(max(.001,.0567-x*x-(z-.3)**2*.73))-.006,.22,mo,.09); gorro(g,.55); return g
def grano(loc,rot=(0,0,0),s=1,br=(0,0)):
    g=grupo(None,loc,rot,s); m=clay('grano','#7a3f1d',.4); neg=mat('lentes','#0c0b0f',.08,coat=1)
    bola(g,(0,0,.36),.3,m,(.95,.8,1.12)); tubo(g,[(.01,-.235,.66),(-.07,-.26,.5),(.06,-.262,.22),(-.02,-.21,.06)],.018,clay('raya','#3d1d0b'))
    for q in(-1,1):
        bloque(g,(q*.11,-.275,.47),(.19,.05,.11),neg,.035); bola(g,(q*.14,-.04,.03),.07,P('blanco'),(1,1.4,.6)); brazo(g,(q*.27,-.02,.33),(q*.45,-.15,.2+br[(q+1)//2]),mb=m,mm=m)
    bloque(g,(0,-.29,.5),(.06,.02,.02),neg,.005); boca(g,lambda x,z:-.262,.29,'open',.11); return g
def taza(loc,s=1,t=0):
    g=grupo(None,loc,(0,0,0),s); m=clay('taza','#e0243f',.3)
    obj('t',torno([(.001,0),(.17,0),(.2,.03),(.235,.40),(.215,.41),(.19,.38)],56),g,m); plano(g,[(.2*math.cos(a),.2*math.sin(a),.37) for a in[2*pi*i/32 for i in range(32)]],mat('liquido','#2c1208',.12,coat=1))
    tubo(g,[(.2,0,.32),(.36,0,.27),(.34,0,.12),(.19,0,.08)],.042,m)
    for j in range(3):
        q=(t*.7+j/3)%1; bola(g,(-.1+.1*j+.05*math.sin(q*7+j),0,.45+.4*q),.045*(1-q)+.012,mat('vapor','#ffffff',.9,emi=.5))
def cuarto(c1,c2):
    piso=clay('piso'+c2,c2); pared=clay('pared'+c1,c1,.8)
    bloque(None,(0,0,-.1),(14,14,.2),piso,0); bloque(None,(0,3.6,3),(14,.2,8),pared,0)
def fondo_cocina():
    cuarto('#f29a3a','#a8522a'); m=clay('repisa','#8a4524')
    for z in(1.1,2.2): bloque(None,(0,3.4,z),(5,.35,.09),m,.02)
    for i,(x,z,c) in enumerate(((-1.6,1.15,'#2aa89a'),(-.9,1.15,'#f6e3b4'),(.9,1.15,'#d83a68'),(1.7,1.15,'#3f6fd1'),(-1.2,2.25,'#d83a68'),(.1,2.25,'#2aa89a'),(1.3,2.25,'#ffcb2e'))):
        obj('o',torno([(.001,0),(.2,0),(.27,.2),(.2,.42),(.13,.5),(.15,.55)],32),None,clay('j%d'%i,c),(x,3.35,z))
def luces(cal='#ffe2b8',rim='#7ab8ff',amb=('#ffd9b0',.35)):
    ambiente(*amb); luz('AREA',(-2.2,-2.4,3.2),cal,150,1.6,(0,0,.6)); luz('AREA',(2.4,1.2,2.4),rim,110,.8,(0,0,.7)); luz('AREA',(2,-2.5,1),'#ffffff',30,2,(0,0,.5))
def escena(t):
    s=limpia()
    if t<1.7:                      # gancho: ya esta temblando con su tazota
        u=t/1.7; fondo_cocina(); luces()
        j=.012*math.sin(t*41); tamal((j,0,.05+.03*abs(math.sin(t*19))),0,1.05,(math.sin(t*17)*.5,math.cos(t*13)*.4),1,'O' if int(t*6)%2 else 'onda','alza',(-.46,-.3,.30+.05*math.sin(t*33)),(.5,-.2,.62+.08*math.sin(t*29)),ojo=1.25+.12*abs(math.sin(t*11)),lad=.04*math.sin(t*23))
        taza((-.44,-.72,.02+.02*math.sin(t*31)),.95,t)
        d=2.35+1.25*(1-ss(u*3)) - .25*u; a=-.25+.4*u
        camara((d*math.sin(a),-d*math.cos(a),.95),(0,0,.68),48,(0,-.15,.75),1.6,.03*math.sin(t*3))
    elif t<3.1:                    # PUM: le jalan la silla
        v=t-1.7; fondo_cocina() if False else cuarto('#9b45c4','#5c2a7d'); luces('#ffd6ee','#57e0ff',('#e3b8ff',.35))
        q=ss((v-.35)/.3); f=max(0,min(1,(v-.45)/.5))
        silla(.3*q,.15,(0,0,.5*q),1.15)
        sueno((-.34*q,-.15*f,.42+.18*math.sin(f*pi)-.30*f*f),.3 if v<.4 else 1,'smile' if v<.4 else 'O',(.5*f,-.55*f,0),1.15,f)
        grano((1.5-1.0*ss(v/.35)+.04*q,-.3,0),(0,0,-.35),1.15,(.15+.3*q,.1))
        for k,(x,y) in enumerate(((-1.5,1.6),(1.4,2.1),(-.9,2.8))): bola(None,(x,y,1.4+.4*k+.08*math.sin(t*5+k)),.09,mat('chispa','#ffd23c',.4,emi=2))
        sh=.05*math.exp(-max(0,v-.62)*6)*math.sin(v*60) if v>.62 else 0
        d=4.3-.6*ss(v/1.8); a=.18-.3*ss(v/1.8)
        camara((d*math.sin(a)+sh,-d*math.cos(a),1.15+sh),(0,0,.55),40,(0,-.1,.5),2.0,.02*math.sin(t*4))
    else:                          # tres sillas en el cerebro, llegan los sueños
        v=t-3.1; cuarto('#c2539a','#7c2f6e'); luces('#fff0f6','#8a7bff',('#ffc7e6',.4))
        for k,x in enumerate((-1.6,-.8,0,.8,1.6)):
            tubo(None,[(x-.6,3.3,2.6+.2*(k%2)),(x,3.2,3.1),(x+.6,3.3,2.5),(x+.2,3.3,1.9),(x+.7,3.3,1.4)],.11,clay('pliegue','#ff86b8'))
        for j,x in enumerate((-.66,0,.66)):
            silla(x,.25,(0,0,0),.95); q=ss((v-.25-.75*j)/1.0); X=-2.4+(x+2.4)*q; hop=.14*abs(math.sin(v*9))*(q<1)
            k=max(0,min(1,(t-6.3-.22*j)/.45)); k>0 and grano((x,.12,1.7*(1-k*k)+.36),(0,0,0),.9,(.3,.3))
            sueno((X+k*(-.34 if j<2 else .34),.2-.1*k,.34*ss((q-.8)/.2)*(1-k)+hop),.85,'smile' if q>=1 else 'flat',(0,.1*math.sin(v*9)*(q<1),0),.95,0,(.8 if q<1 else 0,0))
        tamal((-.36,-1.3,0),.2,.72,(.5,.9),.85,'o' if v<2 else 'smile','recta')
        u=v/5.0; d=4.6-1.1*ss(u); a=-.35+.6*ss(u)
        camara((d*math.sin(a),-d*math.cos(a),1.75-.4*u),(0,0,.62),38,(0,.2,.6),2.2,.015*math.sin(t*2))
ini,fin=int(sys.argv[1]),int(sys.argv[2]); paso=int(sys.argv[3]) if len(sys.argv)>3 else 1
os.makedirs('f',exist_ok=True)
for n in range(ini,fin,paso):
    escena(n/FPS); render(os.path.abspath('f/%03d.png'%n),W,H,10)
