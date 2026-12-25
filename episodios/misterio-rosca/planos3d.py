"Planos 3D de La silla seis, parte 1. uso: python planos3d.py [chico|final] S01 S02 ..."
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../../motor3d')
import casa3d; from casa3d import *
casa3d.FNT='/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf'; EXPO[0]=.45
S={}; 
def plano_(f): S[f.__name__]=f; return f
def dolls(l,**k): [muneco(*q) for q in l]
# cada plano: f(v) construye la escena y devuelve (recortes) {variante:(punto,radio)}; v = variante actual
@plano_
def S01(v): # el muñeco en la miga
    ambiente('#3a4c8a',.12); bloque(None,(0,0,-.05),(6,6,.1),E('mantel'),0); bloque(None,(0,.35,.012),(1.5,1.2,.03),E('madera'),.01); bloque(None,(0,3,1.5),(9,.1,5),E('pared'),0)
    rosca(None,(0,.10,.03),0,0,pi,1.0); muneco('c',(-.497,.068,.062),.16,.165,-.16,.05,look=(.15,.05),mo='flat')
    for k in range(22): r=random.Random(k); bola(None,(r.uniform(-.75,-.15),r.uniform(-.35,.04),.03),r.uniform(.004,.013),P('miga' if k%3 else 'pan'),seg=10)
    cuchillo(None,(-.24,-.16,.05),(pi/2,0,.5)); vela((.02,.72,0),.22,5); vela((-1.0,.75,0),.16,5)
    luz('SPOT',(-1.1,-.9,1.7),'#ffc98a',58,.12,(-.45,.05,.12),.7); luz('AREA',(.7,-.6,.8),'#7fb0ff',7,.5,(-.4,.1,.1)); camara((-.38,-1.22,.40),(-.455,.10,.125),74,(-.49,.0,.14),2.4); return {}
def claud_solo(v,**k):
    cuarto(marcas=False); luces(120,60,.06); silla((0,2.06,0),0,'#d3472a'); luz('AREA',(-1.0,.2,2.0),'#ffbe80',34,.7,(0,2.0,1.0)); luz('AREA',(1.6,1.1,1.6),'#5f93ff',26,.6,(0,2,1.1))
@plano_
def S02(v): # Claudsito con el muñeco junto a la cara
    claud_solo(v); L={'':(0,0),'der':(.95,-.15),'c1':(0,0),'c2':(0,0)}[v]; lid={'c1':.45,'c2':0}.get(v,1); tamal((-.06,2.02,.50),.05,1,look=L if v in('der',) else (.05,.05),lid=lid,mo='o',ce='alza',hr=(.40,-.42,.50),hl=(-.42,-.30,.30)); muneco('c',(.44,1.62,.90),-.1,.30,look=(-.1,0),mo='flat'); mesa(None,True,False,5)
    camara((.16,-.75,1.20),(.15,2.0,1.08),52,(-.05,1.72,1.05),2.4); return {k:ojos('c',(-.06,2.02,.50),.05,1) for k in('der','c1','c2')}
def calle(ab):
    ambiente('#2a3f7a',.16); bloque(None,(0,-1.2,-.06),(9,6,.12),E('calle'),0); bloque(None,(0,.6,.05),(1.7,.9,.12),mat('escalon','#8d8a86',.7,(9,.5)),.02)
    for a,b,z0,z1 in((-4,-.52,0,4),(.52,4,0,4),(-.52,.52,2.32,4)): bloque(None,((a+b)/2,1.1,(z0+z1)/2),(b-a,.2,z1-z0),E('muro'),0)
    g=grupo(None,(-.47,1.1,.11),(0,0,ab)); bloque(g,(.47,0,1.08),(.93,.07,2.14),E('puerta'),.012)
    for z,h in((.52,.7),(1.52,.92)):
        for q in(-1,1): bloque(g,(.47+q*.205,-.035,z),(.31,.03,h),E('puerta'),.014)
    bola(g,(.84,-.085,1.0),.042,P('oro'))
    for q in(-1,1): bloque(None,(q*.555,1.0,1.18),(.15,.16,2.3),E('marco'),.01)
    bloque(None,(0,1.0,2.38),(1.29,.17,.16),E('marco'),.01)
    for q in(-1,1): obj('mac',torno([(.001,0),(.13,0),(.19,.3),(.2,.34),(.17,.34),(.15,.28),(.001,.28)],40),None,E('maceta'),(q*1.05,.72,0)); r=random.Random(5+q); [bola(None,(q*1.05+r.uniform(-.16,.16),.72+r.uniform(-.12,.12),.42+r.uniform(-.05,.22)),r.uniform(.05,.09),mat('nochebuena','#c8102e',.5) if k%3 else P('hojita'),(1,1,.4),(r.uniform(-1,1),r.uniform(-1,1),0),seg=12) for k in range(18)]
    bola(None,(.0,.88,2.62),.07,E('foco')); luz('POINT',(0,.6,2.55),'#ffb45e',26,.1); luz('AREA',(-3,-3,3.4),'#5b8cff',70,1.2,(0,.4,.4))
def caja_reg(loc,rot=0,s=1,tag=True):
    g=grupo(None,loc,(0,0,rot),s); bloque(g,(0,0,.13),(.80,.62,.26),E('carton'),.012); bloque(g,(0,0,.275),(.84,.66,.05),E('carton'),.012); bloque(g,(0,0,.155),(.09,.675,.30),E('liston'),.004); bloque(g,(0,0,.155),(.855,.09,.30),E('liston'),.004)
    for q in(-1,1): tubo(g,[(0,0,.31),(q*.10,-.02,.40),(q*.21,-.03,.37),(q*.15,-.03,.31),(0,0,.31)],.018,E('liston'))
    if tag: t=grupo(g,(.20,-.345,.19),(0,.10,0)); bloque(t,(0,0,0),(.30,.008,.17),E('papel'),.004); tubo(t,[(-.13,-.005,.06),(-.17,-.0,.13),(-.2,.02,.16)],.003,E('liston')); texto(t,'PARA',(0,-.006,.035),.062,E('tinta'),ruta=casa3d.FNT,ext=.001); texto(t,'LOS SEIS',(0,-.006,-.035),.062,E('tinta'),ruta=casa3d.FNT,ext=.001)
    return g
@plano_
def S03(v): # la caja en la puerta, de noche
    calle(0); caja_reg((.05,.30,.11),.18); luz('SPOT',(-.7,-1.6,2.8),'#ffd6a0',95,.12,(.05,.2,.3),.62,.7); camara((-.42,-3.0,.80),(.02,.6,1.02),36,(.05,.1,.3),3.2); return {}
@plano_
def S04(v): # Claudsito abre y la mira
    calle(1.25); bloque(None,(0,3.6,1.6),(3,.1,3.2),mat('dentro','#ffb765',.8,emi=1.3),0); luz('AREA',(0,2.6,1.7),'#ffb056',110,.9,(0,.2,.4)); lid={'c2':0}.get(v,1); tamal((.05,1.0,.12),.0,1.0,look=(0,-.85),lid=lid,mo='flat',ce='alza',hl=(-.47,-.1,.62),hr=(.47,-.1,.30)); caja_reg((.05,-.02,.0),.1,.72); luz('SPOT',(-.7,-1.5,2.4),'#ffd6a0',52,.15,(.05,.8,.7),.7,.7); camara((.26,-2.9,.98),(.05,.7,.90),38,(.05,.7,.65),3.4); return {'c2':ojos('c',(.05,1.0,.12))}
@plano_
def S05(v): # etiqueta
    calle(0); caja_reg((.05,.30,.11),.10); luz('SPOT',(-.6,-.9,1.1),'#ffd6a0',40,.1,(.24,-.04,.3),.8); camara((.16,-1.36,.40),(.225,-.04,.31),60,(.235,-.05,.3),2.2); return {}
def todos(**k):
    b=dict(c=dict(look=(0,-.35),mo='flat'),ab=dict(look=(.5,-.3)),jo=dict(look=(-.5,-.3)),co=dict(look=(.4,0)),bo=dict(look=(-.5,0)))
    for q,d in k.items(): b[q].update(d)
    return b
@plano_
def S06(v): # los cinco a la mesa
    cuarto(); mesa('toda',sillas=5); luces(215,60,.07); cl=v=='c2'; familia(**todos(c=dict(lid=0 if cl else 1),ab=dict())); camara((0,-4.5,2.15),(0,.45,1.02),30,(0,.6,1),5.6); return {'c2':ojos('c',SEAT['c'][0],0,.98)}
def medio(q,v,cam,mira,lente=52,**g):
    cuarto(); mesa('ultima',sillas=5); luces(170,55,.07); l,_=SEAT[q]; familia(**todos(**{q:g}))
@plano_
def S07(v):
    lid={'c1':.45,'c2':0}.get(v,1); medio('ab',v,0,0,rot=.62,look=(.25,-.75),mo='o',ce='alza',lid=lid,hl=(-.42,-.42,.46),hr=(.20,-.60,.40)); muneco('ab',(-.62,.50,.965),.35,.30,look=(0,0)); luz('AREA',(-.1,-.9,1.7),'#ffc78a',22,.5,(-1.15,.7,1.1)); camara((-.02,-1.75,1.32),(-.90,.70,1.10),48,(-.95,.45,1.08),2.6); return {k:ojos('ab',SEAT['ab'][0],.62,.88,.29,.15) for k in('c1','c2')}
@plano_
def S08(v):
    lid={'c1':.45,'c2':0}.get(v,1); medio('jo',v,0,0,rot=-.62,look=(-.25,-.75),ce='alza',lid=lid,hr=(.42,-.42,.46),hl=(-.20,-.58,.42)); muneco('jo',(.64,.50,.955),-.35,.30,look=(0,0)); luz('AREA',(.1,-.9,1.7),'#ffc78a',22,.5,(1.15,.7,1.1)); camara((.02,-1.75,1.30),(.90,.70,1.12),48,(.95,.45,1.08),2.6); return {k:ojos('jo',SEAT['jo'][0],-.62,.90,.24,.13) for k in('c1','c2')}
@plano_
def S09(v):
    lid={'c2':0}.get(v,1); medio('co',v,0,0,rot=.62,look=(.2,-.8),mo='o',ce='alza',lid=lid,hl=(-.40,-.40,.30),hr=(.18,-.52,.26)); muneco('co',(-.62,-.76,.905),.35,.33,look=(0,0)); luz('AREA',(-.1,-2.0,1.7),'#ffc78a',20,.5,(-1.15,-.6,1.1)); camara((-.14,-2.80,1.30),(-.93,-.56,1.04),50,(-1.0,-.85,1.03),2.6); return {'c2':ojos('co',SEAT['co'][0],.62,.95,.29,.15)}
@plano_
def S10(v):
    lid={'c2':0}.get(v,1); medio('bo',v,0,0,rot=-.62,look=(-.1,-.75),mo='flat',ce='alza',lid=lid,cab=(.18,0,0)); muneco('bo',(.62,-.78,.80),-.30,.33,look=(0,0)); luz('AREA',(.1,-2.0,1.7),'#ffc78a',20,.5,(1.15,-.6,1.1)); camara((.14,-2.70,1.34),(.92,-.62,1.06),50,(1.0,-.80,1.1),2.6); return {'c2':ojos('bo',SEAT['bo'][0],-.62,.95,.23,.13)}
@plano_
def S11(v): # cinco muñecos en fila
    cuarto(); mesa(None,False,False,5); luces(60,60,.05); 
    for k,(q,x) in enumerate((('ab',-.46),('jo',-.23),('c',.0),('co',.24),('bo',.46))): muneco(q,(x,-.55+.05*abs(k-2),.78),-x*.5,.26 if q in('co','bo') else .235,look=(0,.15))
    vela((-.62,-.05,.78),.2,3); vela((.62,.0,.78),.15,3); luz('SPOT',(0,-1.0,2.3),'#ffd09a',95,.08,(0,-.5,.8),.75,.6); camara((0,-2.95,1.16),(0,-.50,.87),43,(0,-.6,.9),2.6); return {}
@plano_
def S12(v): # sobra una, y todos la miran
    cuarto(); mesa('ultima',sillas=5); luces(175,55,.05); cl=v=='c2'; familia(**todos(c=dict(look=(0,-.9),lid=0 if cl else 1,ce='alza'),ab=dict(look=(.7,-.8),ce='pena'),jo=dict(look=(-.7,-.8)),co=dict(look=(.8,-.2)),bo=dict(look=(-.8,-.2)))); luz('SPOT',(0,-.7,2.2),'#ffe0b0',30,.05,(-.0,-.25,.82),.35,.6); camara((0,-2.0,1.50),(0,.35,1.0),32,(0,-.25,.85),2.2); return {'c2':ojos('c',SEAT['c'][0],0,.98)}
@plano_
def S13(v): # Bolillo gruñe
    cuarto(); mesa('ultima',sillas=6); luces(70,70,.05); L={'der':(-.1,.1)}.get(v,(-.9,-.05)); f=todos(); familia('ab jo co c',**{k:f[k] for k in('ab','jo','co','c')}); bolillo((1.12,-.55,.56),-.35,.95,look=(-.75,0),ce='enojo',grun=True,cab=(.10,0,.03 if v=='t' else 0)); luz('AREA',(.1,-1.9,1.0),'#ff7a4a',20,.4,(1.1,-.7,1.1)); luz('AREA',(1.9,-1.2,1.7),'#5f93ff',22,.5,(1.1,-.6,1.1)); camara((.50,-2.0,1.12),(1.06,-.62,1.11),50,(1.05,-.82,1.13),2.4); return {}
@plano_
def S14(v): # la silla vacia
    cuarto(marcas=False); mesa(None,False,False,5) ; ambiente('#22326a',.10); silla((0,-2.35,0),.0,'#5a2b8a'); [bpy.data.objects.remove(o) for o in ()]; luz('SPOT',(0,-2.6,3.0),'#9dbdff',420,.1,(0,-2.35,.4),.70,.5); luz('AREA',(-1.6,-4.2,2.0),'#ff9a5a',22,.6,(0,-2.4,.7)); luz('AREA',(-1.55,3.2,1.8),'#ffb060',30,1.0,(0,-2,.6)); camara((.55,-5.3,1.15),(0,-2.2,.82),40,(0,-2.4,.8),2.6); return {}
@plano_
def S15(v): # seis sillas, desde arriba
    cuarto(techo=False); mesa('ultima',sillas=6,vacia=-.10); luces(200,60,.07); lid=0 if v=='c2' else 1; f=todos(c=dict(look=(0,.3)),ab=dict(look=(.2,-.2)),jo=dict(look=(-.2,-.2)),co=dict(look=(-.3,-.4)),bo=dict(look=(.4,-.5),ce='enojo')); familia(**f); luz('SPOT',(0,-2.3,3.1),'#8fb4ff',330,.1,(0,-2.1,.4),.62,.5); camara((0,-4.7,3.3),(0,-.25,.72),30,(0,-1.4,.8),5.6); return {}
@plano_
def S16(v): # el marco con las rayas
    cuarto(tacha=False); luces(70,50,.09); luz('SPOT',(.0,1.0,2.1),'#ffcb8a',150,.1,(DX-.62,3.2,.85),.75,.6); lid=0 if v=='c2' else 1; tamal((DX-1.02,2.85,0),.55,.98,look=(.75,.15),lid=lid,mo='flat',hr=(.48,-.05,.62)); camara((.70,.35,1.02),(DX-.80,3.2,.84),44,(DX-.62,3.2,.8),4); return {'c2':ojos('c',(DX-1.02,2.85,0),.55,.98)}
@plano_
def S17(v): # la otra raya, tachada
    cuarto(tacha=True); luces(20,40,.08); luz('SPOT',(.5,1.6,2.0),'#ffd29a',110,.06,(DX-.55,3.3,1.05),.36,.5); camara((DX-.62,2.36,1.04),(DX-.56,3.28,1.055),62,(DX-.56,3.27,1.08),2.8); return {}
def ab_cerca(v,**g):
    cuarto(marcas=False); mesa('ultima',sillas=5); luces(80,60,.05); f=todos(); familia('jo c',jo=f['jo'],c=f['c']); abuela((-1.12,.72,.55),.50,.92,ce='pena',lagr=1,hl=(-.34,-.44,.22),hr=(.34,-.44,.22),**g); luz('AREA',(-.35,-.8,1.9),'#ffc78a',24,.45,(-1.1,.6,1.1)); luz('AREA',(-2.2,-.2,1.7),'#5f93ff',26,.5,(-1.1,.6,1.1)); camara((-.34,-1.35,1.24),(-1.03,.70,1.13),58,(-1.0,.42,1.1),2.2)
@plano_
def S18(v): ab_cerca(v,look=(.1,-.95),mo='onda',lid={'c1':.5,'c2':0}.get(v,.86)); return {k:ojos('ab',(-1.12,.72,.55),.50,.92,.29,.15) for k in('c1','c2')}
@plano_
def S19(v): ab_cerca(v,look=(.15,.1),mo={'h1':'habla','h2':'o','h3':'smile'}.get(v,'flat'),lid=0 if v=='c2' else 1); return {k:ojos('ab',(-1.12,.72,.55),.50,.92,.17,.10,-.17) for k in('h1','h2','h3')}
@plano_
def S20(v): # la puerta
    cuarto(tacha=True); ambiente('#22326a',.06); luz('AREA',(DX,3.62,.03),'#ffd9a0',18,.5,(DX,2.2,.0)); luz('SPOT',(-.4,-.6,2.6),'#ffb060',170,.2,(DX-.1,3.3,1.0),.60,.8); bloque(None,(DX-.10,3.50,.02),(.09,.1,.10),E('sombra'),0); bloque(None,(DX+.10,3.50,.02),(.09,.1,.10),E('sombra'),0); luz('AREA',(-1.55,3.2,1.8),'#6fa4ff',36,1.0,(.6,1,.4)); camara((DX-.75,-.35,1.05),(DX-.06,3.3,1.12),40,(DX,3.3,1.1),4); return {}
@plano_
def S21(v): # algo se mueve adentro
    cuarto(marcas=False); mesa(None,True,True,6); luces(60,60,.05); q={'':0,'m1':1,'m2':2,'m3':3}[v]; bloque(None,(0,.12,.79),(1.02,.92,.025),E('madera'),.012); g=rebanada(None,(-.02,-.05+.0,.80+(0,.004,.012,.006)[q]),.62+(0,.05,-.04,.07)[q],1.0); g.rotation_euler[1]=(0,.05,-.07,.04)[q]
    if q: # una manita empuja desde adentro
        h=(0,.215,.250,.275)[q]; a=(0,-.02,.0,.035)[q]; bola(g,(-.02+a,-.02,h),.036,P('yeso')); tubo(g,[(-.03,-.0,.13),(-.03+a*.4,-.01,.19),(-.02+a,-.02,h)],.016,P('yeso')); [bola(g,(-.03+.055*math.cos(b),-.012+.045*math.sin(b),.199-.006*abs(math.cos(b))),.013+.004*(k%3),P('pan'),(1.2,1,.7),(b,.4,b),seg=12) for k,b in enumerate([.3+i_*.9 for i_ in range(7)])]; q>1 and [bola(g,(.10+.03*k,-.10+.04*k,.17),.009,P('miga'),seg=10) for k in range(2)]
    f=todos(c=dict(look=(0,-.9),mo='O',ce='alza')); familia('c',c=f['c']); luz('SPOT',(-.3,-1.0,2.0),'#ffdba6',34,.06,(0,-.3,.85),.40,.5); camara((.10,-1.75,1.28),(.0,.05,.98),48,(0,-.10,.9),2.0); return {k:((0,-.05,.935),.28,.21) for k in('m1','m2','m3')}
@plano_
def S22(v): # Bolillo mueve la cola
    cuarto(tacha=True); luces(110,50,.07); g=bolillo((DX-.35,1.55,0),2.45,1.15,look=(.2,.5),mo='smile',ce='alza',cab=(-.12,0,-.75),cola={'i':-1,'d':1,'i2':-.5,'d2':.5}.get(v,0)); luz('AREA',(.2,.2,1.6),'#ffc78a',62,.5,(DX-.3,1.5,.5)); luz('AREA',(DX,3.62,.03),'#ffd9a0',14,.5,(DX,2.2,.0)); camara((.45,-.75,.62),(DX-.42,1.8,.66),40,(DX-.4,1.5,.6),3); return {k:((DX-.35-.42*math.sin(2.45)*1.15,1.55+.42*math.cos(2.45)*1.15*1.0,.42),.24,.33) for k in('i','d','i2','d2')}
@plano_
def S23(v): # que haces
    claud_solo(v); L={'':(-.9,0),'der':(.9,-.45),'fr':(0,0),'c2':(0,0)}[v]; tamal((0,2.02,.50),0,1,look=L,lid=0 if v=='c2' else 1,mo='triste',ce='pena',hl=(-.30,-.42,.26),hr=(.30,-.42,.26)); mesa(None,True,False,5); camara((0,-.45,1.12),(0,2.0,1.07),62,(0,1.70,1.05),2.2); return {k:ojos('c',(0,2.02,.50)) for k in('der','fr','c2')}
@plano_
def S24(v): # A: abrir la puerta
    ab=.42; cuarto(ab=ab,tacha=True); luces(70,45,.06); luz('AREA',(DX+.25,4.1,1.3),'#fff0c8',150,1.0,(DX+.2,2.4,.8)); bloque(None,(DX,4.6,1.4),(3,.1,3),mat('luzf','#fff0c8',.8,emi=2.2),0)
    k=(DX-.47+.84*math.cos(ab)-.085*math.sin(ab),3.36-.84*math.sin(ab)-.085*math.cos(ab),1.0); L=(DX-.42,2.12,0); ro=pi-.62; tamal(L,ro,1.0,look=(.1,.3),mo='flat',ce='pena',hr=(.44,-.10,.30),hl=haca(L,ro,1.0,k)); luz('AREA',(.2,.4,1.7),'#ffbe80',34,.5,(DX,2.6,.7)); camara((DX+.80,-.62,1.12),(DX-.27,2.9,.98),40,(DX-.3,2.2,.8),3.6); return {}
@plano_
def S25(v): # B: partir la ultima
    cuarto(marcas=False); mesa(None,False,True,6); luces(80,55,.06); bloque(None,(0,.12,.79),(1.02,.92,.025),E('madera'),.012); rebanada(None,(-.10,-.02,.80),.62,.80); L=(0,1.22,.50); tamal(L,0,1.0,look=(-.1,-.95),mo='onda',ce='pena',hr=(.34,-.72,.62),hl=(-.38,-.50,.36)); cuchillo(None,(.30,.42,1.10),(.2,.85,-2.1)); luz('SPOT',(-.3,-1.2,2.1),'#ffdba6',55,.06,(0,.2,.95),.7,.5); camara((0,-2.05,1.42),(0,.65,1.05),44,(0,.45,.98),2.8); return {}
@plano_
def S26(v): # el sexto ya llego
    cuarto(); mesa('ultima',sillas=6,vacia=-.17); ambiente('#22326a',.06); lampara(130); luz('AREA',(-1.55,3.2,1.8),'#7fb0ff',260,1.1,(0,-1.4,.9)); luz('AREA',(-2.6,-2.6,2.4),'#8fb4ff',26,.3,(0,-2,.9)); m=grupo(None,(-.56,-2.25,0),(0,0,-.2)); bloque(m,(0,0,.24),(.22,.62,.44),mat('cuero','#6b3a1c',.5,(18,.5)),.03); [bloque(m,(0,q,.24),(.235,.05,.455),mat('correa','#2c160b',.5),.006) for q in(-.17,.17)]; tubo(m,[(0,-.1,.46),(0,-.08,.53),(0,.08,.53),(0,.1,.46)],.014,mat('correa','#2c160b',.5)); luz('AREA',(0,1.9,2.2),'#ffb060',40,1.2,(0,-1.9,1.1)); f=todos(c=dict(look=(0,.0),mo='O',ce='alza'),ab=dict(look=(-.9,.0),mo='smile',ce='pena'),jo=dict(look=(.9,0)),co=dict(look=(-.8,.1),mo='o'),bo=dict(look=(.8,.1),mo='smile')); familia(**f); g=tamal((0,-1.86,.55),pi,1.16,look=(0,0),hl=(-.42,-.2,.3),hr=(.42,-.2,.3)); 
    camara((-1.05,-4.75,1.85),(-.12,-.3,1.12),33,(0,-1.7,1.1),4); return {}
@plano_
def S27(v): # el muñeco, mas cerca
    S01(v); camara((-.44,-.86,.24),(-.488,.03,.142),80,(-.49,-.03,.15),4); return {}
if __name__=='__main__':
    modo=sys.argv[1]; out=os.environ.get('SAL','/tmp/s3d'); os.makedirs(out,exist_ok=True); W,H=(297,528) if modo=='chico' else (1188,2112); spp=6 if modo=='chico' else int(os.environ.get('SPP','10'))
    def pon(): r_=bpy.context.scene.render; r_.resolution_x=W; r_.resolution_y=H; bpy.context.view_layer.update()
    for n in sys.argv[2:]:
        if modo=='final' and os.path.exists(f'{out}/{n}.json'): continue
        limpia(); rec=S[n](''); pon()
        if modo=='chico' or not os.path.exists(f'{out}/{n}.npy'):
            render(f'{out}/{n}.png',W,H,spp)
            if modo=='final': np.save(f'{out}/{n}.npy',profundidad(149,264))
        J={}
        for v,(p,rx,rz) in rec.items():
            limpia(); S[n](v); pon(); x,y,z=pantalla(p,W,H); k=bpy.context.scene.camera.data.lens/36*H/z; b=[max(0,int(x-rx*k)),max(0,int(y-rz*k)),min(W,int(x+rx*k)),min(H,int(y+rz*k))]; render(f'{out}/{n}_{v}.png',W,H,spp,b); J[v]=b
        json.dump(J,open(f'{out}/{n}.json','w'))
