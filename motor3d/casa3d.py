"El comedor de la abuela, la rosca y los muñecos"
from personajes3d import *
F_MANO=None
def _madera(c0,c1,c2,k=1):
    def f(nt,b):
        tc=nodo(nt,'ShaderNodeTexCoord').outputs['Object']; mp=nodo(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9*k,9*k,1.1*k); nt.links.new(tc,mp.inputs[0]); n=ruido(nt,mp.outputs[0],2.2,7,.8); nt.links.new(rampa(nt,n,((.3,c0),(.5,c1),(.72,c2))),b.inputs['Base Color']); bumpn(nt,b,n,.35,.01)
    return f
def _duela(nt,b):
    tc=nodo(nt,'ShaderNodeTexCoord').outputs['Object']; mp=nodo(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(5,.7,1); nt.links.new(tc,mp.inputs[0]); n=ruido(nt,mp.outputs[0],3,7,.6); nt.links.new(rampa(nt,n,((.3,'#2c140b'),(.5,'#57301a'),(.72,'#7d4a28'))),b.inputs['Base Color']); bumpn(nt,b,n,.3,.01)
def _mantel(nt,b):
    tc=nodo(nt,'ShaderNodeTexCoord').outputs['Object']; sx=nodo(nt,'ShaderNodeSeparateXYZ'); nt.links.new(tc,sx.inputs[0]); ab=nodo(nt,'ShaderNodeMath',operation='ABSOLUTE'); nt.links.new(sx.outputs[0],ab.inputs[0]); r=rampa(nt,ab.outputs[0],((0,'#f3e6cf'),(.43,'#c51a63'),(.455,'#f3e6cf'),(.48,'#f2a62c'),(.505,'#f3e6cf'),(.53,'#1c8f8a'),(.555,'#f3e6cf'))); r.node.color_ramp.interpolation='CONSTANT'; nt.links.new(r,b.inputs['Base Color']); bumpn(nt,b,ruido(nt,tc,90,2),.35,.006)
def _pared(nt,b):
    tc=nodo(nt,'ShaderNodeTexCoord').outputs['Object']; n=ruido(nt,tc,1.6,7); nt.links.new(rampa(nt,n,((.3,'#0f3f47'),(.55,'#18606a'),(.75,'#24808a'))),b.inputs['Base Color']); bumpn(nt,b,ruido(nt,tc,9,8),.45,.02)
E=lambda n:{'madera':lambda:mat('madera',rug=.45,f=_madera('#3a1c0e','#6f3d1f','#94592f')),'puerta':lambda:mat('puerta',rug=.5,f=_madera('#4a1f10','#8a4522','#b0652f')),'marco':lambda:mat('marco',rug=.55,f=_madera('#b9925c','#d9b67c','#ecd3a0',.8)),'piso':lambda:mat('piso',rug=.35,f=_duela),'pared':lambda:mat('pared',rug=.85,f=_pared),'mantel':lambda:mat('mantel',rug=.85,f=_mantel),'loza':lambda:mat('loza','#f6f1e6',.18,coat=.7),'azul':lambda:mat('azul','#1e4aa8',.25,coat=.6),'cera':lambda:mat('cera','#f4e3c0',.4,sss=.3),'flama':lambda:mat('flama','#ffb347',.4,emi=26),'foco':lambda:mat('foco','#ffd08a',.4,emi=14),'cafe':lambda:mat('cafe','#3b1a0d',.25),'carton':lambda:mat('carton','#c08a50',.8,(30,.25)),'liston':lambda:mat('liston','#c4142c',.35,(40,.1)),'tinta':lambda:mat('tinta','#1a1012',.7),'papel':lambda:mat('papel','#fdf6e6',.8,(40,.1)),'hierro':lambda:mat('hierro','#1b1b20',.35,metal=1),'sombra':lambda:mat('sombra','#020203',.9),'calle':lambda:mat('calle','#3b3a44',.6,(5,.6)),'muro':lambda:mat('muro','#a8432e',.85,(7,.5)),'maceta':lambda:mat('maceta','#b7562f',.7,(20,.3)),'fuera':lambda:mat('fuera','#16305e',.5,emi=1.6)}[n]()
FNT=None
# ---------------- pan de rosca
def rosca(p,loc=(0,0,0),rot=0,a0=0,a1=2*pi,s=1,R=.42,r=.125,seed=1,oval=1.18,mm=None):
    g=grupo(p,loc,(0,0,rot),s); full=abs(a1-a0-2*pi)<.01; n=max(8,int((a1-a0)/(2*pi)*120)); k=30; rnd=random.Random(seed); V=[];Fc=[]
    C=lambda a,t,e=1:((R+r*1.12*math.cos(t)*e)*math.cos(a)*oval,(R+r*1.12*math.cos(t)*e)*math.sin(a),r*.93*max(-.62,math.sin(t))*e+r*.58)
    bu=lambda a,t:1+.045*math.sin(a*7+1.3*math.sin(t))+.02*math.sin(a*17+t*3)
    for i in range(n+(0 if full else 1)):
        a=a0+(a1-a0)*i/n
        for j in range(k): t=2*pi*j/k; V.append(C(a,t,bu(a,t)))
    m=n if full else n+1
    for i in range(n):
        for j in range(k): Fc.append((i*k+j,i*k+(j+1)%k,((i+1)%m)*k+(j+1)%k,((i+1)%m)*k+j))
    obj('rosca',malla(V,Fc),g,mm or P('pan'))
    if not full:
        for i,q in((0,1),(n,-1)): plano(g,[V[i*k+j] for j in range(k)][::q],P('miga'),0); 
        for i,q in((0,-1),(n,1)): # borde de corteza
            tubo(g,[V[i*k+j] for j in range(0,k,2)],.006,mm or P('pan'),True)
    A=[2*pi*q/16+.13 for q in range(16)]
    for q,a in enumerate(A):
        if not(full or a0+.05<a%(2*pi)<a1-.05 or a0+.05<a%(2*pi)+2*pi<a1-.05): continue
        c=('rojo','azucar','verde','naranja')[q%4]; m=mat('naranja','#f08a1c',.25,coat=.5) if c=='naranja' else mat('ate','#b8102a',.18,coat=.7,sss=.1) if c=='rojo' else P(c); w=.05 if c!='azucar' else .085
        VV=[];FF=[]; e=1.05 if c!='azucar' else 1.03; T=[.35+(pi-.7)*i/16 for i in range(17)]
        for i,t in enumerate(T):
            for z in range(7): aa=a+(z/6-.5)*w/R*1.6; u=abs(z/6-.5)*2; VV.append(C(aa,t,bu(aa,t)*(e+.05*(1-u**4)*(1-(abs(i/8-1))**6))-0))
        for i in range(16):
            for z in range(6): FF.append((i*7+z,i*7+z+1,(i+1)*7+z+1,(i+1)*7+z))
        obj('ate',malla(VV,FF),g,m)
    return g
def rebanada(p,loc,rot=0,s=1,ang=.36,seed=3):
    g=grupo(p,loc,(0,0,rot),s); rosca(g,(0,.42,0),0,1.5*pi-ang,1.5*pi+ang,1,seed=seed); return g
def haca(loc,rot,s,pt): "punto del mundo a coordenadas del personaje"; v=Matrix.Rotation(-rot,3,'Z')@(Vector(pt)-Vector(loc)); return tuple(v/s)
def muneco(quien,loc,rot=0,s=.2,inc=0,lad=0,padre=None,**k): return {'c':tamal,'ab':abuela,'jo':abuelo,'co':conchita,'bo':bolillo}[quien](loc,rot,s,yeso=True,inc=inc,lad=lad,padre=padre,**k)
# ---------------- muebles
def silla(loc,rot,col='#d3472a',s=1):
    g=grupo(None,loc,(0,0,rot),s); m=mat('silla'+col,col,.45,(12,.25)); pj=mat('tule','#d8b26a',.8,(70,.7))
    for x in(-.24,.24): bloque(g,(x,-.22,.22),(.055,.055,.44),m); bloque(g,(x,.24,.66),(.055,.055,1.32),m); bola(g,(x,.24,1.35),.045,m)
    bloque(g,(0,.0,.45),(.56,.54,.06),pj,.02)
    for z,h in((1.18,.13),(.95,.08),(.75,.08)): bloque(g,(0,.24,z),(.46,.03,h),m)
    for q,c in((-.12,'#f2c230'),(0,'#ffffff'),(.12,'#f2c230')): bola(g,(q,.222,1.18),.035,mat('fl'+c,c,.5),(1,.25,1))
    for z in(.14,.28): bloque(g,(0,-.22,z),(.46,.03,.03),m)
    return g
def plato(loc,s=1):
    g=grupo(None,loc,(0,0,0),s); obj('plato',torno([(.001,.008),(.1,.008),(.125,.014),(.19,.032),(.2,.036),(.198,.042),(.125,.024),(.1,.018),(.001,.018)],64),g,E('loza')); obj('fil',torno([(.176,.0335),(.186,.0365),(.186,.039),(.174,.036)],64),g,E('azul')); return g
def taza(loc,rot=0):
    g=grupo(None,loc,(0,0,rot)); obj('t',torno([(.001,.004),(.055,.004),(.07,.03),(.075,.13),(.069,.13),(.064,.03),(.001,.012)],48),g,P('rojo') if 0 else mat('barro','#a4431f',.35,coat=.3)); obj('ch',torno([(.001,.112),(.068,.112)],40),g,E('cafe')); tubo(g,[(.07,0,.105),(.118,0,.09),(.115,0,.045),(.068,0,.035)],.012,mat('barro','#a4431f',.35)); return g
def vela(loc,h=.2,luz_=7): bola(None,(loc[0],loc[1],loc[2]+h+.045),.016,E('flama'),(1,1,2.1)); obj('v',torno([(.001,0),(.035,0),(.035,h),(.028,h+.004),(.001,h-.004)],32),None,E('cera'),loc); obj('cv',torno([(.001,0),(.075,0),(.08,.012),(.03,.02),(.001,.02)],40),None,P('oro'),loc); luz_ and luz('POINT',(loc[0],loc[1],loc[2]+h+.09),'#ffa14a',luz_,.03)
def cuchillo(p,loc,rot): g=grupo(p,loc,rot); obj('h',malla([(0,0,-.022),(.30,0,-.022),(.36,0,.012),(.30,0,.022),(0,0,.022)],[(0,1,2,3,4)],False),g,mat('acero','#dfe4ea',.15,metal=1)).modifiers.new('s','SOLIDIFY').thickness=.006; bloque(g,(-.09,0,0),(.19,.028,.045),E('madera'),.012); return g
def picado(y,z,x0,x1,n=9):
    cols=('#e0246a','#f2a62c','#1fae8e','#7a3fc0','#e8432e'); tubo(None,[(x0+(x1-x0)*i/12,y,z-.16*math.sin(pi*i/12)) for i in range(13)],.006,E('tinta'))
    for k in range(n):
        u=(k+.5)/n; x=x0+(x1-x0)*u; zz=z-.16*math.sin(pi*u); w=(x1-x0)/n*.44; c=cols[k%5]; m=mat('pic'+c,c,.7,emi=.05); V=[(x-w,y,zz),(x+w,y,zz),(x+w,y,zz-.27)]+[(x+w-2*w*i/6,y,zz-.27-(.05 if i%2 else 0)) for i in range(1,6)]+[(x-w,y,zz-.27)]; plano(None,V,m)
        for a,b in((-.45,.09),(0,.09),(.45,.09),(-.22,.18),(.22,.18)): bola(None,(x+a*w,y-.002,zz-b),.022,mat('hueco','#0a2a30',.9),(1,.12,1.2),seg=16)
def focos(y,z,x0,x1,n=13):
    P_=[(x0+(x1-x0)*i/24,y,z-.10*abs(math.sin(3*pi*i/24))) for i in range(25)]; tubo(None,P_,.007,E('tinta'))
    for k in range(n): u=(k+.5)/n; x=x0+(x1-x0)*u; c=('#ff5a4a','#ffd23c','#4fd08a','#5aa8ff')[k%4]; bola(None,(x,y-.01,z-.10*abs(math.sin(3*pi*u))-.045),.026,mat('fc'+c,c,.4,emi=9),(1,1,1.35),seg=18)
def raya(x,z,txt,ed,tach=False,alto=True):
    "marca de estatura en el marco"
    y=3.268; tubo(None,[(x-.06,y,z),(x+.06,y,z+.003)],.0026,E('tinta')); texto(None,txt,(x,y,z+.024),.030,E('tinta'),(pi/2,0,0),FNT,.0008)
    if tach:
        rnd=random.Random(3)
        for k in range(2): tubo(None,[(x-.054+.108*i/15,y-.0015-.0006*k,z+.024+(-1 if (i+k)%2 else 1)*rnd.uniform(.007,.014)) for i in range(16)],.0013,E('tinta'))
DX=1.72
def puerta(x=DX,y=3.36,abre=0,marcas=True,tacha=True):
    g=grupo(None,(x-.47,y,0),(0,0,-abre)); bloque(g,(.47,0,1.08),(.93,.07,2.14),E('puerta'),.012)
    for z,h in((.52,.7),(1.52,.92)):
        for q in(-1,1): bloque(g,(.47+q*.205,-.035,z),(.31,.03,h),E('puerta'),.014)
    bola(g,(.84,-.085,1.0),.042,P('oro')); tubo(g,[(.84,-.03,1.0),(.84,-.08,1.0)],.018,P('oro')); bloque(g,(.84,-.038,1.0),(.07,.012,.2),P('oro'),.004)
    for q in(-1,1): bloque(None,(x+q*.555,y-.02,1.11),(.16,.14,2.24),E('marco'),.01)
    bloque(None,(x,y-.02,2.30),(1.29,.15,.16),E('marco'),.01)
    if marcas:
        xm=x-.555
        for z,t in((.52,'Claudsito 2'),(.68,'Claudsito 4'),(.83,'Claudsito 6'),(.97,'Claudsito 8')): raya(xm,z,t.split()[0],t.split()[1])
        if tacha: raya(xm,1.13,'Ramiro','',True)
def cuarto(ab=0,marcas=True,tacha=True,techo=True):
    X=2.95; Y=3.42
    # pared del fondo con hueco para puerta
    for a,b,z0,z1 in((-X,DX-.52,0,3.3),(DX+.52,X,0,3.3),(DX-.52,DX+.52,2.2,3.3)): bloque(None,((a+b)/2,Y+.05,(z0+z1)/2),(b-a,.12,z1-z0),E('pared'),0)
    for q in(-1,1): bloque(None,(q*(X+.05),-.6,1.65),(.12,8.2,3.3),E('pared'),0)
    bloque(None,(0,-.6,-.04),(6.2,8.2,.08),E('piso'),0)
    if techo:
        bloque(None,(0,-.6,3.32),(6.2,8.2,.08),mat('techo','#3a2417',.8),0)
        for y in(2.6,1.2,-.2,-1.6): bloque(None,(0,y,3.18),(6.0,.18,.2),E('madera'),.02)
    bloque(None,((-X+DX-.64)/2,Y-.03,.09),(DX-.64+X,.05,.18),E('madera'),.01); puerta(abre=ab,marcas=marcas,tacha=tacha)
    # ventana
    x,z=-1.55,1.75; bloque(None,(x,Y-.02,z),(1.1,.03,1.2),E('fuera'),0); bola(None,(x+.25,Y-.05,z+.3),.12,mat('luna','#eaf2ff',.5,emi=9),(1,.2,1))
    for a,b,w,h in((0,0,.05,1.2),(0,0,1.1,.05),(-.56,0,.09,1.36),(.56,0,.09,1.36),(0,.64,1.22,.09),(0,-.64,1.3,.11)): bloque(None,(x+a,Y-.06,z+b),(w,.07,h),E('marco'),.01)
    picado(2.9,2.92,-2.7,2.7,11); focos(3.3,2.62,-2.8,2.8,17)
    # cuadritos y repisa
    bloque(None,(.25,Y-.04,1.62),(.95,.16,.05),E('madera'),.01)
    for k,(dx,c) in enumerate(((-.32,'#e0246a'),(-.1,'#f2a62c'),(.14,'#1c8f8a'),(.34,'#c9461f'))): obj('jar',torno([(.001,0),(.05,0),(.075,.06),(.07,.12),(.04,.16),(.045,.2),(.035,.2),(.001,.19)],32),None,mat('jar'+c,c,.3,coat=.5),(.25+dx,Y-.06,1.645),s=.9+.15*(k%2))
SEAT={'c':((0,2.02,.55),0),'ab':((-1.22,.72,.55),1.05),'jo':((1.22,.72,.50),-1.05),'co':((-1.2,-.52,.70),1.15),'bo':((1.2,-.52,.56),-1.15)}
def mesa(rosc='toda',platos=True,velas=True,sillas=6,vacia=0):
    bloque(None,(0,0,.735),(1.42,3.0,.05),E('madera'),.02); bloque(None,(0,0,.768),(1.50,3.08,.022),E('mantel'),.008)
    for q in(-1,1): bloque(None,(q*.752,0,.64),(.014,3.08,.27),E('mantel'),.004); bloque(None,(0,q*1.543,.64),(1.50,.014,.27),E('mantel'),.004)
    for x in(-.6,.6):
        for y in(-1.35,1.35): bloque(None,(x,y,.36),(.1,.1,.72),E('madera'),.02)
    cs=('#d3472a','#1c8f8a','#1c8f8a','#e0a02c','#e0a02c')
    for (k,(l,r)),c in zip(SEAT.items(),cs): silla((l[0]*1.02,l[1]*1.02+(.04 if k=='c' else 0),0),r if k!='c' else 0,c)
    if sillas==6: silla((0,-2.02+vacia,0),pi,'#5a2b8a')
    if platos:
        for x,y in((0,1.2),(-.52,.62),(.52,.62),(-.52,-.5),(.52,-.5)): plato((x,y,.78)); 
        for x,y in((.27,1.2),(-.52,.27),(.52,.98),(-.52,-.86),(.52,-.15)): taza((x,y,.78),x*3)
    if velas: vela((-.22,-1.0,.78),.2); vela((.24,.92,.78),.15,5); vela((.2,-.98,.78),.11,5)
    bloque(None,(0,.12,.79),(1.02,.92,.025),E('madera'),.012) if rosc else None
    if rosc=='toda': rosca(None,(0,.12,.80),.2,s=.92)
    elif rosc=='ultima': rebanada(None,(-.02,.05,.80),.62,.92)
def lampara(e=190,col='#ffb968',z=2.15):
    tubo(None,[(0,.15,3.3),(0,.15,z+.28)],.008,E('tinta')); obj('pant',torno([(.36,0),(.30,.12),(.18,.24),(.05,.30),(.045,.29),(.17,.225),(.285,.11),(.345,0)],64),None,mat('mimbre','#d79a48',.7,(60,.8)),(0,.15,z)); bola(None,(0,.15,z+.07),.075,E('foco')); luz('SPOT',(0,.15,z+.02),col,e,.12,(0,.15,0),2.5,.5); luz('POINT',(0,.15,z-.05),col,e*.10,.12)
def luces(cal=190,luna=60,fr=.05,contra=0):
    ambiente('#3a4c8a',fr); lampara(cal); luna and luz('AREA',(-1.55,3.2,1.8),'#6fa4ff',luna,1.0,(-.4,0,.6)); contra and luz('AREA',(2.6,-2.2,2.4),'#ff6a3a',contra,.8,(0,0,.9)); 
def familia(quienes='c ab jo co bo',**k):
    "k: por personaje dict de gestos"
    f={'c':(tamal,.98),'ab':(abuela,.88),'jo':(abuelo,.90),'co':(conchita,.95),'bo':(bolillo,.95)}; r={}
    for q in quienes.split(): l,ro=SEAT[q]; a=dict(k.get(q,{})); r[q]=f[q][0](a.pop('loc',l),a.pop('rot',ro),f[q][1],**a)
    return r
