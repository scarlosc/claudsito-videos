import sys,math,os,random
sys.path[:0]=['/home/claude/claudsito-videos/motor3d']
from personajes3d import *
FPS=12
def ss(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def clay(n,c,r=.55): return mat(n,c,r,(9,.55,5),sss=.05)
def memo(loc,look=(0,0),mo='onda',ce='pena',hl=(-.5,-.15,.45),hr=(.5,-.15,.45),rot=(0,0,0),s=1,ojo=1,sudor=None):
    g=grupo(None,loc,rot,s); piel=clay('piel','#b9774c'); traje=clay('traje','#a8823f'); pelo=clay('pelo','#2a1410',.65)
    for q in(-1,1):
        tubo(g,[(q*.11,0,.40),(q*.13,0,.08)],.075,traje,suave=False); bola(g,(q*.14,-.06,.06),.09,clay('zapato','#4a2c1a',.3),(1,1.5,.65))
    obj('saco',torno([(.001,.36),(.22,.37),(.24,.5),(.21,.68),(.13,.78),(.001,.8)],48),g,traje)
    plano(g,[(-.09,-.238,.72),(.09,-.238,.72),(0,-.252,.50)],clay('camisa','#fdf8f0'))
    for q in(-1,1): bola(g,(q*.055,-.245,.735),.045,clay('mono','#4f7d3a'),(1.25,.5,.8),(0,q*.4,0))
    for z in(.5,.43): bola(g,(0,-.26,z),.016,clay('boton','#3a2415'))
    bola(g,(0,0,1.08),.33,piel,(1,.94,1.02))
    for q in(-1,1): bola(g,(q*.325,0,1.06),.07,piel,(.6,.8,1))
    bola(g,(0,.05,1.13),.33,pelo,(1,.96,1))
    rnd=random.Random(3)
    for i in range(150):
        u=rnd.uniform(-1,1); a=rnd.uniform(0,2*pi); x=math.sqrt(1-u*u)*math.cos(a); y=math.sqrt(1-u*u)*math.sin(a); z=u
        if z>.25 and not(y<-.55 and z<.72) or (y>.3 and z>-.35): bola(g,(x*.35,y*.34,1.09+z*.35),rnd.uniform(.07,.095),pelo,seg=14)
    fy=lambda x,z:-.94*math.sqrt(max(.002,.1089-x*x-((z-1.08)/1.02)**2))-.004
    for q in(-1,1):
        lente(g,(q*.115,-.255,1.12),.092*ojo,look,1,P('blanco'),parp=piel)
        bola(g,(q*.21,fy(q*.21,.99)+.012,.99),.042,clay('chapa','#d9654f'),(1.2,.3,.7),(0,0,q*.6))
    bola(g,(0,fy(0,1.02),1.02),.028,piel); boca(g,fy,.94,mo,.11); cejas(g,fy,.115,1.245,ce,.065,m=pelo,gr=.014)
    for q,h in((-1,hl),(1,hr)): brazo(g,(q*.19,-.02,.68),h,r=.048,rm=.066,mb=traje,mm=piel,codo=.08)
    if sudor is not None:
        for k,q in enumerate((-1,1,1)):
            f=(sudor*1.3+k*.37)%1; bola(g,(q*(.33+.16*f)+(k==2)*.04,-.18,1.27-.3*f+(k==2)*.1),.035*(1-f*.5),mat('agua','#7fd4ff',.05,coat=1,emi=.25),(.8,.8,1.35))
    return g
def salon():
    for i in range(-6,7):
        for j in range(-4,16): bloque(None,(i*.6,j*.6,-.05),(.6,.6,.1),clay('l1','#f7e3ea',.3) if (i+j)%2 else clay('l2','#e77fa6',.3),0)
    bloque(None,(0,9.6,3),(16,.2,8),clay('muro','#f6b9cd',.8),0)
    for k in range(-5,6):
        bola(None,(k*1.0,9.3,3.7),.62,clay('cortina','#e23a7a'),(1,.35,1.5)); bola(None,(k*1.0+.5,9.1,3.05),.12,mat('foco','#ffd76a',.4,emi=5))
    for k,(x,y,z) in enumerate(((-2.4,6,2.1),(-2.05,6.2,2.4),(2.3,6,2.2),(2.65,6.3,1.9))):
        bola(None,(x,y,z),.24,mat('g%d'%(k%2),('#b98be8','#ffd76a')[k%2],.15,coat=1),(1,1,1.2)); tubo(None,[(x,y,z-.28),(x+.05,y,z-1.2)],.006,clay('hilo','#ffffff'),suave=False)
def gente(t,sorpresa):
    ropa=['#f28a3a','#f4c430','#8b6cf0','#53c27a','#45b7d8','#ef5d5d','#3f6fd1']; piel=['#c98b5e','#a86b42','#e2ab7e','#8f5a38']; pelo=['#2a1410','#5a2d14','#111016']
    rnd=random.Random(9); cuerpo=torno([(.001,0),(.2,.02),(.22,.3),(.14,.55),(.001,.6)],20); cab=esfera(.2,20,14)
    ms={}
    def me(base,m):
        k=(base.name,m.name)
        if k not in ms: d=base.copy(); d.materials.clear(); d.materials.append(m); ms[k]=d
        return ms[k]
    for fila in range(8):
        for i in range(10):
            x=(i-4.5)*.56+(fila%2)*.28+rnd.uniform(-.07,.07); y=1.5+fila*.62; z=fila*.13+.05*abs(math.sin(t*7+i*1.7+fila))
            c=rnd.randrange(7); p=rnd.randrange(4); h=rnd.randrange(3)
            obj('c',me(cuerpo,clay('r%d'%c,ropa[c])),None,None,(x,y,z)); obj('h',me(cab,clay('p%d'%p,piel[p])),None,None,(x,y,z+.75))
            obj('pl',me(cab,clay('h%d'%h,pelo[h])),None,None,(x,y+.04,z+.84),(0,0,0),(1.05,1,.85))
            if fila<5:
                for q in(-1,1):
                    bola(None,(x+q*.075,y-.18,z+.78),.052,P('blanco'),seg=12); bola(None,(x+q*.075,y-.228,z+.78),.025,P('negro'),seg=10)
                if sorpresa: bola(None,(x,y-.19,z+.66),.04,P('boca'),(1,.4,1.3),seg=10)
def escena(t):
    limpia(); salon(); ambiente('#ffd9e6',.45)
    luz('AREA',(-2.4,-2.8,3.4),'#fff0dc',170,1.6,(0,0,.8)); luz('AREA',(2.6,1,2.6),'#c9a6ff',110,.9,(0,0,1)); luz('AREA',(0,5,5),'#ffb3d0',300,4,(0,4,0))
    j=math.sin(t*40)
    if t<2.25:                 # gancho: Memo temblando, la gente ya lo mira
        gente(t,False)
        memo((.012*j,0,0),(math.sin(t*9)*.9,0),'onda','pena',(-.17,-.34,.6+.03*j),(.17,-.34,.6-.03*j),(0,0,0),1,1.12,t)
        u=ss(t/.5); d=2.2+1.3*(1-u)-.12*t; a=-.3+.25*t/2.25*2
        camara((d*math.sin(a),-d*math.cos(a),1.15),(0,0,.86),46,(0,-.25,1.1),1.4,.035*math.sin(t*2.5))
    elif t<3.5:                # trescientos invitados
        v=t-2.25; gente(t,False)
        memo((0,.15,0),(0,0),'flat','pena',rot=(0,0,math.pi),s=.95)
        k=ss(v/1.25); camara((.5-.7*k,-2.6-.7*k,1.9+1.2*k),(0,2.4,.9),34,(0,2.2,1),2.6,.01)
    elif t<4.55:               # no sabe bailar: se tropieza
        v=t-3.5; f=ss(v/.7); gente(t,True)
        memo((.35*f,0,.22*math.sin(f*pi)),(.4,.6),'open','alza',(-.6,-.2,1.25),(.6,-.3,.8+.3*math.sin(v*14)),(0,.85*f,.5*f),1,1.3,t)
        sh=.06*math.exp(-max(0,v-.6)*7)*math.sin(v*55) if v>.6 else 0
        camara((-.9+.5*v+sh,-3.7+.4*v,1.35+sh),(.25,0,.8),40,(.2,-.2,.9),1.8,-.09+.05*v)
    else:                      # se llama Memo
        v=t-4.55; gente(t,False)
        memo((0,0,.04*abs(math.sin(v*9))),(0,.1),'smile','alza',(-.34,-.2,.4),(.5,-.3,1.15+.12*math.sin(v*16)),(0,.04*math.sin(v*8),0),1,1.08)
        d=2.9-.45*ss(v); a=.35-.4*ss(v)
        camara((d*math.sin(a),-d*math.cos(a),1.1),(0,0,.86),46,(0,-.25,1.1),1.4)
if __name__=='__main__':
    os.makedirs('f',exist_ok=True)
    for n in [int(x) for x in sys.argv[1:]]:
        escena(n/FPS); render(os.path.abspath('f/%03d.png'%n),432,768,10)
