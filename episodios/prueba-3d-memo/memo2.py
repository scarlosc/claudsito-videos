from memo import *
def persona(loc,ropa,pierna,piel='#b9774c',pelo='corto',pc='#2a1410',look=(0,0),mo='smile',ce=None,hl=(-.5,-.15,.45),hr=(.5,-.15,.45),rot=0,s=1,mono=None,camisa=False):
    g=grupo(None,loc,(0,0,rot),s); Pi=clay('pi'+piel,piel); R=clay('ro'+ropa,ropa); Pn=clay('pn'+pierna,pierna); H=clay('pe'+pc,pc,.65)
    for q in(-1,1):
        tubo(g,[(q*.11,0,.40),(q*.13,0,.08)],.075,Pn,suave=False); bola(g,(q*.14,-.06,.06),.09,clay('zap','#2d1c14',.3),(1,1.5,.65))
    obj('t',torno([(.001,.36),(.22,.37),(.24,.5),(.21,.68),(.13,.78),(.001,.8)],40),g,R)
    if pelo=='larga' or pelo=='chongo': obj('f',torno([(.001,.25),(.29,.26),(.22,.45),(.14,.55),(.001,.56)],40),g,R)
    if camisa: plano(g,[(-.09,-.238,.72),(.09,-.238,.72),(0,-.252,.50)],clay('camisa','#fdf8f0'))
    if mono:
        for q in(-1,1): bola(g,(q*.055,-.245,.735),.045,clay('mo'+mono,mono),(1.25,.5,.8),(0,q*.4,0))
    bola(g,(0,0,1.08),.33,Pi,(1,.94,1.02))
    for q in(-1,1): bola(g,(q*.325,0,1.06),.07,Pi,(.6,.8,1))
    bola(g,(0,.07,1.17),.34,H,(1.03,.98,.95)); bola(g,(0,-.1,1.33),.22,H,(1.35,.9,.55))
    if pelo=='larga':
        for q in(-1,1): tubo(g,[(q*.29,.05,1.2),(q*.36,0,.92),(q*.3,0,.66)],.09,H,radios=(1,1,.5)); bola(g,(q*.335,-.08,.98),.035,mat('oro','#ffc43c',.25,metal=1))
    if pelo=='chongo':
        bola(g,(0,.08,1.52),.15,H)
        for q in(-1,1): bola(g,(q*.335,-.08,.98),.035,mat('oro','#ffc43c',.25,metal=1))
    if pelo=='copete': tubo(g,[(-.18,-.12,1.36),(.02,-.2,1.5),(.22,-.1,1.4)],.11,H,radios=(.6,1.2,.6))
    fy=lambda x,z:-.94*math.sqrt(max(.002,.1089-x*x-((z-1.08)/1.02)**2))-.004
    for q in(-1,1):
        lente(g,(q*.115,-.255,1.12),.09,look,1,P('blanco'),parp=Pi); bola(g,(q*.21,fy(q*.21,.99)+.012,.99),.042,clay('chapa','#d9654f'),(1.2,.3,.7),(0,0,q*.6))
    bola(g,(0,fy(0,1.02),1.02),.028,Pi); boca(g,fy,.94,mo,.11); cejas(g,fy,.115,1.245,ce,.065,m=H,gr=.014)
    if pelo in('copete','bigote'):
        for q in(-1,1): tubo(g,curva_cara(fy,0,.985,[(0,.005),(q*.07,.0),(q*.13,.025)],.03),.018,H)
    for q,h in((-1,hl),(1,hr)): brazo(g,(q*.19,-.02,.68),h,r=.048,rm=.066,mb=R,mm=Pi,codo=.08)
    return g
AZUL=('#27407e','#223463')
def memoaz(loc,**a):
    d=dict(mo='open',ce='alza',mono='#ffcf3a',camisa=True); d.update(a); return persona(loc,AZUL[0],AZUL[1],pelo='rizo',**d) if False else _rizos(persona(loc,AZUL[0],AZUL[1],pelo='corto',**d))
def _rizos(g):
    rnd=random.Random(3); m=clay('pelo','#2a1410',.65)
    for i in range(150):
        u=rnd.uniform(-1,1); a=rnd.uniform(0,2*pi); x=math.sqrt(1-u*u)*math.cos(a); y=math.sqrt(1-u*u)*math.sin(a); z=u
        if z>.25 and not(y<-.55 and z<.72) or (y>.3 and z>-.35): bola(g,(x*.35,y*.34,1.09+z*.35),rnd.uniform(.07,.095),m,seg=14)
    return g
def base(t,sorpresa=False,g=True):
    limpia(); salon(); ambiente('#ffd9e6',.45)
    luz('AREA',(-2.4,-2.8,3.4),'#fff0dc',170,1.6,(0,0,.8)); luz('AREA',(2.6,1,2.6),'#c9a6ff',110,.9,(0,0,1)); luz('AREA',(0,5,5),'#ffb3d0',300,4,(0,4,0))
    if g: gente(t,sorpresa)
def cam_(d,a,h=1.15,mira=(0,0,.86),lente_=44,f=1.6,foco=(0,-.25,1.1),giro=0):
    camara((mira[0]+d*math.sin(a),-d*math.cos(a),h),mira,lente_,foco,f,giro)
def corazon(x,y,z,k):
    m=mat('cora','#ff3d6e',.3,emi=.4)
    for q in(-1,1): bola(None,(x+q*.035*k,y,z),.05*k,m)
    obj('c',torno([(.001,-.1*k),(.082*k,0),(.001,.01*k)],20),None,m,(x,y,z),(0,0,0),(1,.55,1))
def paso(x,y,m,r=0): bola(None,(x,y,.012),.12,m,(.65,1.1,.08),(0,0,r))
def caballo(loc,t):
    g=grupo(None,loc,(0,0,-1.25)); m=clay('caballo','#8a4a22'); cr=clay('crin','#3a1c0c',.7)
    bola(g,(0,0,.72),.38,m,(.8,1.5,.85))
    for i,(x,y) in enumerate(((-.2,-.35),(.2,-.35),(-.2,.38),(.2,.38))):
        a=.22*math.sin(t*11+(i%2)*pi+(i//2)*1.4); tubo(g,[(x,y,.65),(x,y-a*.6,.32),(x,y-a,.07+max(0,a)*.7)],.085,m); bola(g,(x,y-a,.07+max(0,a)*.7),.095,cr,(1,1.1,.7))
    tubo(g,[(0,-.45,.85),(0,-.68,1.25),(0,-.72,1.45)],.16,m,radios=(1.15,1,.85)); bola(g,(0,-.84,1.43),.17,m,(.85,1.5,.85))
    for q in(-1,1):
        bola(g,(q*.09,-.71,1.62),.05,m,(.8,.8,1.9)); bola(g,(q*.135,-.86,1.48),.05,P('blanco')); bola(g,(q*.175,-.87,1.48),.028,P('negro'))
    for i in range(7): bola(g,(0,-.38-i*.052,.98+i*.105),.095,cr,(.7,1,1.15))
    tubo(g,[(0,.52,.82),(0,.78,.75+.07*math.sin(t*9)),(0,.82,.4)],.08,cr,radios=(1,1.3,.4))
    bloque(g,(0,.02,1.02),(.5,.5,.08),clay('silla_m','#d81f45'),.04)
def confeti(t,n=90):
    r=random.Random(11)
    for i in range(n):
        x=r.uniform(-2,2); y=r.uniform(-1,1.5); z=(r.uniform(0,3)-t*r.uniform(.5,1))%3; bloque(None,(x,y,z),(.05,.008,.08),mat('cf%d'%(i%5),('#ffd23c','#ff3d6e','#4ad0ff','#7be36b','#ffffff')[i%5],.4,emi=.3),0,(r.random()*3+t*4,r.random()*3,r.random()*3))
def escena2(t):
    j=math.sin(t*40); s=math.sin
    if t<7.23:                    # ensayos
        v=t-5.5; base(t,g=False)
        memo((0,0,0),(s(t*3)*.4,.7),'onda','pena',(-.62,-.15,.62+.05*s(t*9)),(.62,-.15,.62-.05*s(t*9)),sudor=t)
        cam_(3.6-.35*ss(v/1.7),-.2+.25*ss(v/1.7),1.35,(0,0,1.12),40,2.4)
    elif t<9.9:                   # un paso, al reves
        v=t-7.23; base(t,g=False); r=pi*ss((t-8.55)/.25); hop=abs(s(v*7))
        oro=mat('oro_p','#ffc43c',.3,emi=.5); bl=mat('bl_p','#ffffff',.4)
        for i,x in enumerate((-.5,-.17,.17,.5)): paso(x,-.5-.12*(i%2),oro if i==0 else bl,(i-1.5)*.12)
        memo((.22*s(v*3.5),0,.12*hop),(-.4,-.6) if t<8.55 else (0,0),'flat','pena',(-.6,-.15,.7+.25*s(v*7)),(.6,-.15,.7-.25*s(v*7)),(0,.12*s(v*7),r))
        d=3.5-.5*ss(v/2.6); cam_(d,.35-.6*ss(v/2.6),1.7,(0,0,.72),40,2.4,(0,-.2,.9))
    elif t<12.47:                 # la muchacha
        v=t-9.9; base(t)
        persona((0,0,.03*abs(s(v*5))),'#9a6cf0','#5a34b0','#c98a5c','larga','#1c1014',(.2*s(v*2),0),'smile',None,(-.34,-.2,.45),(.14,-.36,.94))
        for i in range(12):
            r=random.Random(i); q=(v*.45+i/12)%1; corazon(r.uniform(-.85,.85),r.uniform(-.5,.2),.4+1.4*q,.5+.8*s(q*pi))
        cam_(3.0-.65*ss(v/2.5),.28-.4*ss(v/2.5),1.15,(0,0,.9))
    elif t<15.5:                  # la tia y la apuesta
        v=t-12.47; base(t,g=False)
        persona((0,0,.04*abs(s(v*8))),'#e0418f','#5c2566','#c98a5c','chongo','#5a1830',(.3,0),'open','alza',(-.45,-.18,.42),(.4,-.3,1.05+.1*s(t*13)))
        bloque(None,(.52,-.33,1.13+.1*s(t*13)),(.36,.025,.2),clay('billete','#f08aa0'),.012,(0,.15*s(t*13),0)); texto(None,'$100',(.52,-.352,1.13+.1*s(t*13)),.11,clay('tinta_b','#ffffff'))
        cam_(3.6-.4*ss(v/3),-.28+.4*ss(v/3),1.25,(0,0,1.12),40,2.2)
    elif t<17.43:                 # traje del tio
        v=t-15.5; base(t,g=False)
        memo((0,0,0),(0,-.5),'triste','pena',(-.4,-.15,.34),(.4,-.15,.34),(0,.03*s(t*3),0))
        cam_(3.5-.4*ss(v/2),.25-.35*ss(v/2),1.05,(0,0,.85),42,2.4)
    elif t<18.6:                  # traje nuevo
        v=t-17.43; base(t,g=False); giro_=2*pi*ss(v/.55)
        memoaz((0,0,.18*s(min(1,v/.55)*pi)),hl=(-.68,-.15,.9),hr=(.68,-.15,.9),rot=giro_)
        confeti(t,60); cam_(3.4-.5*ss(v),-.2+.25*ss(v),1.0,(0,0,.86),42,2.2)
    elif t<20.1:                  # maestro
        v=t-18.6; base(t); b=s(v*9)
        persona((-.48,.05,.08*max(0,b)),'#23202a','#16141b','#b9774c','copete','#14101a',(.6,0),'open',None,(-.55,-.15,1.05+.2*b),(.48,-.15,.72),camisa=True,mono='#d81f45')
        memoaz((.48,0,.08*max(0,b)),look=(-.6,0),mo='smile',hl=(-.48,-.15,.72),hr=(.55,-.15,1.0-.2*b))
        cam_(3.9-.4*ss(v/1.5),.25-.45*ss(v/1.5),1.15,(0,0,.82),42,2.4)
    elif t<20.83:                 # redoble
        v=t-20.1; base(t,True); cam_(3.2-1.0*ss(v/.7),.05*s(t*30),1.3,(0,2.5,.9),34,2.8,(0,2,1))
    elif t<22.5:                  # caballo
        v=t-20.83; base(t,True); x=-2.6+2.6*ss(v/.75); hop=.07*abs(s(t*11))
        caballo((x,0,hop),t); memoaz((x,.02,.66+hop),hl=(-.55,-.2,.8),hr=(.55,-.25,1.35+.12*s(t*12)),rot=.15)
        confeti(t); cam_(4.5-.5*ss(v/1.6),.35-.55*ss(v/1.6),1.35,(0,0,1.05),40,2.6,(0,-.3,1.2))
    elif t<24.93:                 # el vals
        v=t-22.5; base(t)
        for i,(x,y) in enumerate(((0,0),(-.72,.45),(.72,.45),(-1.35,.95),(1.35,.95))):
            b=s(v*6+i*.9); k=(x+.16*b,y,.07*abs(b))
            if i==0: memoaz(k,hl=(-.55,-.2,1.0+.2*b),hr=(.55,-.2,1.0-.2*b),rot=.15*b)
            else: persona(k,AZUL[0],AZUL[1],('#c98a5c','#a86b42','#e2ab7e','#8f5a38')[i-1],('corto','copete','corto','corto')[i-1],('#5a2d14','#111016','#2a1410','#7a3a1a')[i-1],mo='open',hl=(-.5,-.2,1.0+.2*b),hr=(.5,-.2,1.0-.2*b),rot=.15*b,camisa=True,mono='#ffcf3a')
        confeti(t,50); cam_(4.4-.8*ss(v/2.4),-.4+.75*ss(v/2.4),1.6,(0,.2,.8),40,2.8,(0,-.2,1))
    elif t<28.2:                  # comentarios
        v=t-24.93; base(t,g=False)
        memoaz((0,0,0),look=(s(t*2)*.3,.9),mo='flat',ce='alza',hl=(-.38,-.15,.4),hr=(.13,-.36,.86))
        cam_(3.9-.5*ss(v/3.2),.22-.4*ss(v/3.2),1.4,(0,0,1.2),40,2.4)
    elif t<29.7:                  # robot
        v=t-28.2; base(t,True); q=int(v*5)%4
        hl,hr=[((-.5,-.2,1.15),(.5,-.2,.45)),((-.5,-.2,.45),(.5,-.2,1.15)),((-.62,-.15,.7),(.2,-.3,1.2)),((-.2,-.3,1.2),(.62,-.15,.7))][q]
        memoaz(((-.12,.0,.12,.0)[q],0,(0,.06)[q%2]),mo='flat',ce='recta',hl=hl,hr=hr,rot=(-.35,0,.35,0)[q])
        cam_(3.0,(-.25,.05,.25,-.05)[q],1.1,(0,0,.86),42,2.2)
    elif t<31.13:                 # siete dias
        v=t-29.7; base(t,g=False); b=.04*s(t*6); k=1+.25*math.exp(-v*8)
        g=grupo(None,(0,0,1.05+b),(0,0,.25*s(t*2.5)),k); bloque(g,(0,0,0),(.9,.12,1.05),clay('hoja_c','#fdf8f0'),.05); bloque(g,(0,-.02,.4),(.92,.13,.27),clay('rojo_c','#d81f45'),.05)
        texto(g,'FALTAN',(0,-.095,.4),.17,clay('tc','#ffffff')); texto(g,'7',(0,-.07,-.02),.6,clay('rojo_c','#d81f45'),ext=.02); texto(g,'DÍAS',(0,-.07,-.38),.17,clay('negro_c','#2a1418'))
        cam_(3.2-.4*ss(v/1.4),.15-.3*ss(v/1.4),1.2,(0,0,1.0),42,2.2,(0,-.07,1.05))
    else:                         # que baila Memo
        v=t-31.13; base(t)
        memo((0,0,.05*abs(s(v*6))),(s(v*3)*.3,.1),'smile','alza',(-.62,-.2,.75+.08*s(v*6)),(.62,-.2,.75-.08*s(v*6)),(0,.06*s(v*3),0),1,1.1)
        cam_(3.9-.8*ss(v/1.8),-.25+.3*ss(v/1.8),1.2,(0,0,1.02),42,1.8)
if __name__=="__main__": os.makedirs('f',exist_ok=True)
for n in [int(x) for x in sys.argv[1:]]:
    escena2(n/FPS); render(os.path.abspath('f/%03d.png'%n),432,768,10)
