"Claudsito y su familia en 3D"
from base3d import *
# ---------------- materiales
def _hoja(nt,b):
    v=comb(nt,attr(nt,'ang'),attr(nt,'alt'),7,.7); n=ruido(nt,v,4.5,6,.3); c=rampa(nt,n,((.25,'#a98a45'),(.45,'#d8bd77'),(.6,'#ecd9a0'),(.8,'#c9a95d'))); nt.links.new(c,b.inputs['Base Color']); v2=comb(nt,attr(nt,'ang'),attr(nt,'alt'),22,.9); bumpn(nt,b,ruido(nt,v2,5,3),.55,.012)
def _piedra(c0,c1,c2):
    def f(nt,b):
        tc=nodo(nt,'ShaderNodeTexCoord').outputs['Object']; n=ruido(nt,tc,16,8); nt.links.new(rampa(nt,n,((.32,c0),(.5,c1),(.68,c2))),b.inputs['Base Color']); vo=nodo(nt,'ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=22; nt.links.new(tc,vo.inputs['Vector']); bumpn(nt,b,vo.outputs['Distance'],.7,.018)
    return f
def _pan(c0='#a4551c',c1='#d98f3f',c2='#f0bd6c'):
    def f(nt,b):
        tc=nodo(nt,'ShaderNodeTexCoord').outputs['Object']; n=ruido(nt,tc,5,6); nt.links.new(rampa(nt,n,((.3,c0),(.52,c1),(.75,c2))),b.inputs['Base Color']); bumpn(nt,b,ruido(nt,tc,30,5),.35,.012)
    return f
def _franjas(cols,k):
    def f(nt,b):
        a=attr(nt,'alt'); m=nodo(nt,'ShaderNodeMath',operation='MULTIPLY'); m.inputs[1].default_value=k; nt.links.new(a,m.inputs[0]); fr=nodo(nt,'ShaderNodeMath',operation='FRACT'); nt.links.new(m.outputs[0],fr.inputs[0]); r=rampa(nt,fr.outputs[0],[(i/len(cols),c) for i,c in enumerate(cols)]); r.node.color_ramp.interpolation='CONSTANT'; nt.links.new(r,b.inputs['Base Color']); tc=nodo(nt,'ShaderNodeTexCoord').outputs['Object']; bumpn(nt,b,ruido(nt,tc,60,2),.4,.008)
    return f
P=lambda n:{'hoja':lambda:mat('hoja',rug=.62,f=_hoja),'hojita':lambda:mat('hojita','#8fae3c',.55,(14,.3)),'hojita2':lambda:mat('hojita2','#d8cf72',.55,(14,.3)),'masa':lambda:mat('masa','#f7dfb0',.5,(26,.10),sss=.12),'rojo':lambda:mat('rojo','#d3172c',.42,(50,.12)),'blanco':lambda:mat('blanco','#fbf8f2',.18,coat=.6),'negro':lambda:mat('negro','#0b0708',.12,coat=.8),'brillo':lambda:mat('brillo','#ffffff',.3,emi=2.2),'boca':lambda:mat('boca','#3a0f16',.45),'lengua':lambda:mat('lengua','#e2566a',.4,sss=.1),'ceja':lambda:mat('ceja','#3a2212',.6),'brazo':lambda:mat('brazo','#c7a661',.6,(30,.3)),'rosa':lambda:mat('rosa','#f08a86',.6,sss=.1),'piedra':lambda:mat('piedra',rug=.82,f=_piedra('#3f3d47','#7b7784','#aca7b3')),'piedra2':lambda:mat('piedra2',rug=.82,f=_piedra('#3a3640','#6b6673','#97919f')),'cana':lambda:mat('cana','#efeaf0',.6,(20,.5)),'oro':lambda:mat('oro','#e0a02c',.22,metal=1),'faja':lambda:mat('faja',rug=.8,f=_franjas(('#c51a63','#c51a63','#f2b632','#c51a63','#7a1a8a','#f06aa2'),9)),'paja':lambda:mat('paja','#d9ab58',.75,(60,.6)),'concha':lambda:mat('concha','#ef8fb6',.75,(40,.35),sss=.08),'pan':lambda:mat('pan',rug=.5,f=_pan()),'panperro':lambda:mat('panperro',rug=.55,f=_pan('#b7681f','#d99544','#efbd72')),'miga':lambda:mat('miga','#f8e3b4',.75,(18,.6)),'pelo':lambda:mat('pelo','#4b2413',.6,(24,.6)),'morado':lambda:mat('morado','#6f2fb0',.35,coat=.4),'verde':lambda:mat('verde','#1d9a4e',.3,coat=.5),'yeso':lambda:mat('yeso','#f4efe6',.26,(8,.05),sss=.15,coat=.5),'azucar':lambda:mat('azucar','#fffaf0',.8,(70,.7))}[n]()
def lente(p,c,r,look,lid,m,iris=None,abajo=0,pup=.58,parp='masa'):
    "ojo con parpados: lid 1 abierto, 0 cerrado"
    g=grupo(p,c); lx,lz=look; el=max(-1,min(1,lz))*.55; az=max(-1,min(1,lx))*.6; e=grupo(g,(0,0,0),(-el,0,az)); bola(g,(0,0,0),r,m or P('blanco'))
    if iris: bola(e,(0,-r*.52,0),r*pup*1.18,P(iris),(1,.86,1))
    bola(e,(0,-r*.56,0),r*pup*(.92 if iris else 1),P('negro'),(1,.86,1)); lid>.7 and bola(e,(-r*.22,-r*1.02,r*.26),r*.15,P('brillo'),(1,.45,1)); lid>.3 and bola(e,(r*.2,-r*1.03,-r*.16),r*.07,P('brillo'),(1,.45,1))
    if lid<.98:
        pf=[(max(1e-4,r*1.12*math.sin(pi/2*i/12)),r*1.12*math.cos(pi/2*i/12)) for i in range(13)]; mm=P(parp) if isinstance(parp,str) else parp
        a=(1-lid)*pi/2-.02; obj('p',torno(pf,36),g,mm,(0,0,0),(a,0,0)); obj('p',torno(pf,36),g,mm,(0,0,0),(pi-a*.55 if lid>.02 else pi-pi/2+.02,0,0)) if (lid<.5) else None
    return g
def curva_cara(fy,x0,z0,pts,sal=.012): return [(x0+x,fy(x0+x,z0+z)-sal,z0+z) for x,z in pts]
def boca(p,fy,z,tipo,w=.09,m=None):
    B=m or P('boca')
    if tipo=='flat': tubo(p,curva_cara(fy,0,z,[(-w*.6,0),(0,.004),(w*.6,0)],.004),.0085,B)
    elif tipo=='triste': tubo(p,curva_cara(fy,0,z,[(-w*.75,-.028),(0,.012),(w*.75,-.028)],.004),.0095,B)
    elif tipo=='smile': tubo(p,curva_cara(fy,0,z,[(-w*.8,.03),(0,-.015),(w*.8,.03)],.004),.0095,B)
    elif tipo=='onda': tubo(p,curva_cara(fy,0,z,[(-w*.8,-.01),(-w*.4,.014),(0,-.008),(w*.4,.014),(w*.8,-.01)],.004),.0085,B)
    else:
        a,b={'o':(.36,.5),'O':(.5,.78),'habla':(.6,.4),'open':(.85,.6)}[tipo]; n=28; Q=[]
        for i in range(n): t=2*pi*i/n; zz=b*w*math.sin(t); zz=min(zz,b*w*.35) if tipo=='open' else zz; Q.append((a*w*math.cos(t),zz))
        plano(p,curva_cara(fy,0,z,Q,.006),B); tubo(p,curva_cara(fy,0,z,Q,.007),.006,B,True)
        if tipo in('open','habla'): bola(p,(0,fy(0,z-b*w*.55)+.004,z-b*w*.55),w*a*.55,P('lengua'),(1,.3,.55))
def cejas(p,fy,x,z,tipo,w=.055,m=None,gr=.011):
    if not tipo: return
    d={'enojo':(.028,-.02),'pena':(-.022,.026),'alza':(.03,.034),'recta':(0,0)}[tipo]
    for q in(-1,1): tubo(p,curva_cara(fy,q*x,z,[(q*w,d[0]),(q*w*.1,(d[0]+d[1])/2+.012),(-q*w*.9,d[1])],.018),gr,m or P('ceja'),radios=(.6,1,.8))
def brazo(p,h,mano,r=.02,rm=.052,mb=None,mm=None,codo=.05):
    h=Vector(h); k=Vector(mano); c=(h+k)/2+Vector((math.copysign(codo,h.x),0,-codo)); tubo(p,[h,c,k],r,mb or P('brazo')); bola(p,k,rm,mm or P('masa'))
def _liso(m):
    "todo del mismo material (muñeco de rosca)"
    return m
# ---------------- Claudsito
def rh(z,H=1.0,R=.37): t=max(1e-4,min(.9999,z/H)); return R*math.sin(pi*t**.80)**.60
def tamal(loc=(0,0,0),rot=0,s=1,look=(0,0),lid=1,mo='flat',ce=None,hl=(-.50,-.12,.34),hr=(.50,-.12,.34),pies=True,yeso=False,inc=0,lad=0,ojo=1,padre=None):
    g=grupo(padre,loc,(inc,lad,rot),s); Y=P('yeso') if yeso else None; M=lambda n:Y or P(n); H=1.0
    pf=[(rh(z),z) for z in [H*(.5-.5*math.cos(pi*i/46)) for i in range(1,46)]]; obj('cuerpo',torno(pf,132,lambda a,u:1+.016*(abs(math.cos(a*11))**.6-.5)*(1-abs(2*u-1)**4)),g,M('hoja'))
    zc,wx,wz=.53,.262,.225
    def fy(x,z): r=rh(z)*1.012; q=max(0,1-((x/wx)**2+((z-zc)/wz)**2)); return -math.sqrt(max(1e-6,r*r-x*x))-.034*math.sqrt(q)
    V=[(0,fy(0,zc),zc)];F=[];n=56;R_=14
    for i in range(1,R_+1):
        for j in range(n): a=2*pi*j/n; u=i/R_; x=wx*u*math.cos(a); z=zc+wz*u*math.sin(a); V.append((x,fy(x,z)+(.012 if i==R_ else 0),z))
    F=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+(i-1)*n+j,1+i*n+j,1+i*n+(j+1)%n,1+(i-1)*n+(j+1)%n) for i in range(1,R_) for j in range(n)]; obj('cara',malla(V,F),g,M('masa'))
    B=[]
    for j in range(40): a=2*pi*j/40; x=wx*1.02*math.cos(a); z=zc+wz*1.02*math.sin(a); B.append((x,-math.sqrt(max(1e-6,(rh(z)*1.01)**2-x*x))-.004,z))
    tubo(g,B,.017,M('hoja'),True)
    # hoja cruzada por delante
    V=[];F=[];A=[];HH=[]; ns=70; nz=16; a0,a1=-1.75,1.55
    for i in range(ns+1):
        a=a0+(a1-a0)*i/ns; top=.27+.05*a+(.10*max(0,abs(a)-.7)); 
        for j in range(nz+1): z=.03+(top-.03)*j/nz; r=rh(z)*1.045+.004; V.append((r*math.sin(a),-r*math.cos(a),z)); A.append(a*1.3+3); HH.append(z+a*.25)
    F=[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1) for i in range(ns) for j in range(nz)]; o=obj('envoltura',malla(V,F,True,{'ang':A,'alt':HH}),g,M('hoja')); d=o.modifiers.new('s','SOLIDIFY'); d.thickness=.014
    # amarre y hojas de arriba
    obj('m',torno([(.118+.030*math.sin(t),.945+.03*math.cos(t)) for t in [2*pi*i/16 for i in range(17)]],48),g,M('rojo')); 
    for q in(-1,1): bola(g,(q*.05,-.155,.945),.04,M('rojo'),(1.1,.6,.8),(0,q*.5,0))
    bola(g,(0,-.165,.945),.022,M('rojo'))
    for k,(a,L,inc_) in enumerate(((0,.27,.05),(1.15,.24,.55),(-1.15,.24,.55),(2.3,.22,.5),(-2.3,.22,.5),(pi,.25,.35),(.55,.19,.75),(-.55,.19,.75))):
        V=[];F=[]; m_=12
        for i in range(m_+1):
            u=i/m_; w=.068*math.sin(pi*min(1,(u*.9+.12)))**.8*(1-u**5); rr=.05+inc_*L*u**1.5; zz=.95+L*u*(1-.25*inc_*u)
            for q in(-1,0,1): V.append((q*w,-(rr-(.018 if q==0 else 0)),zz))
        for i in range(m_):
            for q in(0,1): F.append((i*3+q,i*3+q+1,(i+1)*3+q+1,(i+1)*3+q))
        o=obj('hojita',malla(V,F),g,M('hojita' if k%2 else 'hojita2'),(0,0,0),(0,0,a)); d=o.modifiers.new('s','SOLIDIFY'); d.thickness=.012; o.modifiers.new('ss','SUBSURF').render_levels=2
    r=.093*ojo; lx=.108
    for q in(-1,1): lente(g,(q*lx,fy(q*lx,zc+.045)+.030,zc+.045),r,look,lid,Y or P('blanco'),parp=Y or 'masa')
    if not yeso:
        for q in(-1,1): bola(g,(q*.185,fy(q*.185,zc-.075)+.008,zc-.075),.038,P('rosa'),(1.15,.35,.7),(0,0,q*.55))
    boca(g,fy,zc-.115,mo); cejas(g,fy,lx,zc+.185,ce,.06)
    if not yeso or True:
        brazo(g,(-.33,-.03,.42),hl,mb=Y,mm=Y); brazo(g,(.33,-.03,.42),hr,mb=Y,mm=Y)
    if pies:
        for q in(-1,1): bola(g,(q*.13,-.06,0),.085,M('rojo'),(1,1.35,.62))
    return g
# ---------------- abuela molcajete
def abuela(loc=(0,0,0),rot=0,s=1,look=(0,0),lid=1,mo='flat',ce=None,hl=(-.60,-.2,.40),hr=(.60,-.2,.40),yeso=False,inc=0,lad=0,lagr=0,padre=None):
    g=grupo(padre,loc,(inc,lad,rot),s); Y=P('yeso') if yeso else None; M=lambda n:Y or P(n)
    pr=[(.001,.13),(.18,.135),(.27,.17),(.345,.26),(.395,.42),(.425,.6),(.44,.76),(.43,.82),(.36,.84),(.001,.84)]
    def R(z):
        for (a,b),(c,d) in zip(pr[2:7],pr[3:8]):
            if b<=z<=d: u=(z-b)/(d-b); return a+(c-a)*u
        return .27
    V=[]
    zs=[.17+(.80-.17)*i/30 for i in range(31)]; pf=pr[:2]+[(R(z),z) for z in zs]+pr[7:]
    obj('m',torno(pf,96),g,M('piedra'))
    for k in range(3): a=2*pi*k/3+pi/3*0+.52; obj('p',torno([(.001,-.0),(.05,.0),(.062,.05),(.085,.16),(.09,.2)],24),g,M('piedra'),(.2*math.sin(a),-.2*math.cos(a),0))
    fy=lambda x,z:-math.sqrt(max(1e-6,R(z)**2-x*x))
    obj('faja',torno([(R(z)*1.03+.008,z) for z in [.19+.16*i/14 for i in range(15)]],96),g,M('faja'))
    # pelo
    pf=[(R(.74)*1.05+.012*math.sin(0),.72)]+[(.47*math.cos(t)**.55 if t<pi/2-.01 else .001,.76+.21*math.sin(t)) for t in [pi/2*i/16 for i in range(17)]]
    obj('pelo',torno(pf,96,lambda a,u:1+.012*math.cos(a*22)*(1-u)),g,M('cana')); 
    for q in(-1,1): tubo(g,[(q*.02,-.445,.90),(q*.17,-.445,.83),(q*.33,-.36,.74),(q*.425,-.2,.66)],.052,M('cana'),radios=(.8,1.1,1,.5))
    obj('chongo',torno([(max(.001,.155*math.sin(pi*i/20)),-.135*math.cos(pi*i/20)) for i in range(21)],64,lambda a,u:1+.03*math.cos(a*9+u*7)),g,M('cana'),(0,.03,1.06))
    for k in range(5): a=2*pi*k/5; bola(g,(.33+.045*math.cos(a),-.385+.0,.84+.045*math.sin(a)),.034,Y or mat('flor','#f0357e',.5,sss=.1),(1,.5,1))
    bola(g,(.33,-.405,.84),.024,M('oro'))
    ze,lx,r=.60,.135,.092
    for q in(-1,1):
        lente(g,(q*lx,fy(q*lx,ze)+.030,ze),r,look,lid,Y or P('blanco'),parp=Y or 'piedra'); y=fy(q*lx,ze)-.075; tubo(g,[(q*lx+.118*math.cos(t),y+.02*abs(math.cos(t)),ze+.112*math.sin(t)) for t in [2*pi*i/20 for i in range(20)]],.0085,M('oro'),True); tubo(g,[(q*(lx+.118),y+.02,ze),(q*.36,-.28,ze+.03)],.007,M('oro'))
        if not yeso: bola(g,(q*.25,fy(q*.25,.475)+.006,.475),.042,P('rosa'),(1.15,.35,.7),(0,0,q*.6))
        if lagr: bola(g,(q*(lx+.03),fy(q*(lx+.03),.462)-.008,.462),.030,mat('lagrima','#a9dcff',.05,coat=1,emi=.25),(.85,.6,1.45))
    tubo(g,[(-.02,fy(0,ze)-.085,ze+.01),(0,fy(0,ze)-.09,ze+.02),(.02,fy(0,ze)-.085,ze+.01)],.0085,M('oro')); boca(g,fy,.43,mo); cejas(g,fy,lx,ze+.165,ce,.065,Y or P('cana'),.013)
    brazo(g,(-.40,-.05,.48),hl,.022,.058,Y or P('piedra'),Y or P('piedra')); brazo(g,(.40,-.05,.48),hr,.022,.058,Y or P('piedra'),Y or P('piedra')); return g
# ---------------- abuelo tejolote
def abuelo(loc=(0,0,0),rot=0,s=1,look=(0,0),lid=1,mo=None,ce='recta',hl=(-.50,-.2,.40),hr=(.50,-.2,.40),yeso=False,inc=0,lad=0,padre=None):
    g=grupo(padre,loc,(inc,lad,rot),s); Y=P('yeso') if yeso else None; M=lambda n:Y or P(n); R=lambda z:.345-.115*max(0,min(1,(z-.12)/.83))**1.25 if z>.12 else .345*math.sqrt(max(0,1-((.12-z)/.12)**2))
    zs=[.95*i/40 for i in range(41)]; obj('m',torno([(max(.001,R(z)),z) for z in zs]+[(.17,1.0),(.001,1.02)],96),g,M('piedra2')); fy=lambda x,z:-math.sqrt(max(1e-6,R(z)**2-x*x))
    ze,lx,r=.68,.105,.080
    for q in(-1,1): lente(g,(q*lx,fy(q*lx,ze)+.026,ze),r,look,lid,Y or P('blanco'),parp=Y or 'piedra2')
    cejas(g,fy,lx,ze+.115,ce,.07,Y or P('cana'),.024); bola(g,(0,fy(0,.585)-.02,.585),.048,Y or P('piedra'),(1.1,.9,.9))
    for q in(-1,1): tubo(g,[(q*.012,fy(0,.52)-.04,.535),(q*.09,fy(.09,.52)-.035,.515),(q*.17,fy(.17,.5)-.02,.50),(q*.23,fy(.22,.5)-.01,.535)],.04,Y or P('cana'),radios=(.8,1.1,.8,.2))
    if mo: boca(g,fy,.44,mo,.075)
    for q in(-1,1): obj('mono',malla([(0,-.02,.0),(q*.11,-.02,.055),(q*.11,-.02,-.055),(0,.02,0),(q*.11,.03,.055),(q*.11,.03,-.055)],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)]),g,M('rojo'),(0,fy(0,.33)-.02,.33)).modifiers.new('b','BEVEL').width=.012
    bola(g,(0,fy(0,.33)-.035,.33),.03,M('rojo'))
    obj('ala',torno([(.18,.0),(.3,-.012),(.42,.0),(.50,.045),(.515,.065),(.50,.06),(.42,.018),(.3,.006),(.18,.02)],96),g,M('paja'),(0,0,.93)); obj('copa',torno([(.235,0),(.225,.08),(.19,.2),(.15,.25),(.09,.262),(.001,.25)],64),g,M('paja'),(0,0,.93)); obj('cinta',torno([(.24,.01),(.243,.03),(.235,.065),(.228,.07)],64),g,M('rojo'),(0,0,.93))
    brazo(g,(-.30,-.04,.44),hl,.022,.055,Y or P('piedra2'),Y or P('piedra2')); brazo(g,(.30,-.04,.44),hr,.022,.055,Y or P('piedra2'),Y or P('piedra2'))
    for q in(-1,1): bola(g,(q*.13,-.06,0),.08,Y or P('pelo'),(1,1.35,.62))
    return g
# ---------------- Conchita
def conchita(loc=(0,0,0),rot=0,s=1,look=(0,0),lid=1,mo='flat',ce=None,hl=(-.52,-.16,.24),hr=(.52,-.16,.24),yeso=False,inc=0,lad=0,padre=None):
    g=grupo(padre,loc,(inc,lad,rot),s); Y=P('yeso') if yeso else None; M=lambda n:Y or P(n)
    obj('base',torno([(.001,.02),(.3,.02),(.39,.06),(.42,.13),(.41,.2),(.38,.24)],80),g,M('pan'))
    R=lambda z:.425*math.sqrt(max(0,1-((z-.14)/.50)**2.4)) if z>.14 else .425
    n=60; pf=[(max(.001,R(z)),z) for z in [.14+.50*math.sin(pi/2*i/n) for i in range(n+1)]]
    V=[];F=[];A=[];HH=[];seg=160
    for i,(r,z) in enumerate(pf):
        for j in range(seg):
            a=2*pi*j/seg; x=r*math.sin(a); y=-r*math.cos(a); d=min(abs(((math.atan2(x+(.0),z+.25)*6/pi*2.2)+.5)%1-.5),1); d2=abs(((math.hypot(x,z+.2)*7.5)%1)-.5); e=min(d*1.7,.5-d2 if d2<.5 else 0); k=1+.035*min(1,max(0,e)*5)
            V.append((x*k,y*k,.14+(z-.14)*k)); A.append(a); HH.append(z)
    F=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(n) for j in range(seg)]; obj('azucar',malla(V,F,True,{'ang':A,'alt':HH}),g,M('concha'))
    fy=lambda x,z:-math.sqrt(max(1e-6,(R(z)*1.034)**2-x*x)); ze,lx,r=.36,.125,.098
    for q in(-1,1): lente(g,(q*lx,fy(q*lx,ze)+.030,ze),r,look,lid,Y or P('blanco'),None if yeso else 'morado',parp=Y or 'concha')
    boca(g,fy,.215,mo,.08); cejas(g,fy,lx,ze+.14,ce,.055)
    for x,y,z,r in((-.13,-.05,.63,.1),(.0,-.08,.67,.115),(.13,-.05,.63,.1),(-.2,.05,.57,.08),(.2,.05,.57,.08),(0,.08,.66,.12)): bola(g,(x,y,z),r,M('pelo'))
    brazo(g,(-.38,-.05,.26),hl,.018,.046,Y or P('concha'),Y or P('concha')); brazo(g,(.38,-.05,.26),hr,.018,.046,Y or P('concha'),Y or P('concha'))
    for q in(-1,1): bola(g,(q*.13,-.08,0),.07,M('morado'),(1,1.35,.62))
    return g
# ---------------- Bolillo
def bolillo(loc=(0,0,0),rot=0,s=1,look=(0,0),lid=1,mo='flat',ce=None,grun=False,yeso=False,inc=0,lad=0,cab=(0,0,0),cola=0,padre=None):
    g=grupo(padre,loc,(inc,lad,rot),s); Y=P('yeso') if yeso else None; M=lambda n:Y or P(n); C=M('panperro'); K=M('miga')
    bola(g,(0,.06,.27),.24,C,(.95,1.0,1.15)); bola(g,(0,-.10,.26),.17,K,(.9,.7,1.15)); 
    for q in(-1,1): bola(g,(q*.12,-.16,.09),.075,C,(.85,1,1.4)); bola(g,(q*.12,-.20,.02),.07,K,(.95,1.3,.6)); bola(g,(q*.2,.05,.09),.11,C,(.8,1.2,1))
    tubo(g,[(0,.26,.22),(cola*.12,.38,.32),(cola*.24,.40,.50-.06*abs(cola))],.05,C,radios=(1,.85,.35))
    h=grupo(g,(0,-.07,.62),cab); obj('cab',esfera(1,64,40),h,C,(0,0,0),(0,0,0),(.27,.245,.225)); 
    for k in(-1,0,1): obj('greña',torno([(.001,0),(.05,.004),(.06,.012),(.001,.03)],24),h,K,(k*.105,-.03,.212-.035*abs(k)),(-.15,k*.4,.5),(.75,1.9,1))
    for q in(-1,1): bola(h,(q*.255,.0,-.01),.13,M('pan'),(.42,.75,1.25),(0,q*-.28,0)); lente(h,(q*.095,-.195,.045),.068,look,lid,Y or P('blanco'),parp=Y or 'panperro')
    bola(h,(0,-.215,-.07),.105,K,(1.05,.85,.75)); bola(h,(0,-.30,-.035),.036,M('negro'),(1.25,.8,.85)); f=lambda x,z:-.215-math.sqrt(max(1e-6,.09**2-x*x*.6-(z+.07)**2))
    if grun:
        plano(h,curva_cara(f,0,-.105,[(-.07,.014),(0,.022),(.07,.014),(.06,-.022),(0,-.028),(-.06,-.022)],.012),P('boca'))
        for x in(-.05,-.025,0,.025,.05): plano(h,curva_cara(f,x,-.103,[(-.011,.016),(.011,.016),(0,-.012)],.017),P('blanco'))
    else: boca(h,f,-.105,mo,.05)
    cejas(h,lambda x,z:-math.sqrt(max(1e-6,.0600-x*x*.8-z*z)),.095,.135,ce,.045)
    bola(g,(0,-.02,.45),.10,M('rojo'),(1.6,1.5,.35)); return g

OJOS={'c':(0,-.36,.575),'ab':(0,-.42,.60),'jo':(0,-.26,.68),'co':(0,-.42,.36),'bo':(0,-.27,.665)}
def ojos(q,loc,rot=0,s=1,rx=.26,rz=.135,dz=0): "zona de los ojos para repintar solo eso"; v=Matrix.Rotation(rot,3,'Z')@Vector(OJOS[q]); return (tuple(Vector(loc)+(v+Vector((0,0,dz)))*s),rx*s,rz*s)
