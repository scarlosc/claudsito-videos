"""Estilo 'dilema': fondos con textura y luz, camara en movimiento, cortes rapidos, A/B."""
from claudsito import *
import claudsito as K
BX,BY,BW,BH=-260,-560,1600,3100   # los fondos son mas grandes que el cuadro para poder mover la camara
_bg={}
def _tex(s,amt=5,seed=1):
    "grano de papel y manchas suaves"
    s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4); h,w=a.shape[:2]; r=np.random.default_rng(seed)
    n=cv2.resize(r.normal(0,1,(h//55,w//55)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*amt+r.normal(0,amt*.35,(h,w)).astype(np.float32)
    b=a[...,:3].astype(np.float32)+n[...,None]; o=a.copy(); o[...,:3]=np.clip(b,0,255); 
    return o
def _surf(o):
    o=np.ascontiguousarray(o); return C.ImageSurface.create_for_data(bytearray(o.tobytes()),C.FORMAT_RGB24,o.shape[1],o.shape[0],o.shape[1]*4)
def fondo(c,nombre,blur=0):
    k=(nombre,blur)
    if k not in _bg:
        s=C.ImageSurface(C.FORMAT_RGB24,BW,BH); q=C.Context(s); q.set_line_join(C.LINE_JOIN_ROUND); q.set_line_cap(C.LINE_CAP_ROUND); q.translate(-BX,-BY); FONDOS[nombre](q); o=_tex(s)
        if blur: o=cv2.GaussianBlur(o,(0,0),blur)
        _bg[k]=_surf(o)
    c.set_source_surface(_bg[k],BX,BY); c.paint()
def lin(c,x0,y0,x1,y1,st):
    g=C.LinearGradient(x0,y0,x1,y1); [g.add_color_stop_rgba(p,*rgb(h,a)) for p,h,a in st]; c.set_source(g)
def luz(c,x,y,r,col,a,modo='normal'):
    "charco de luz (o sombra) radial"
    g=C.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*rgb(col,a)); g.add_color_stop_rgba(1,*rgb(col,0)); c.save()
    if modo!='normal': c.set_operator({'suma':C.OPERATOR_ADD,'mult':C.OPERATOR_MULTIPLY}[modo])
    c.set_source(g); c.paint(); c.restore()
def vineta(c,col='#0b0416',a=.75,x=540,y=900,r0=420,r1=1250):
    g=C.RadialGradient(x,y,r0,x,y,r1); g.add_color_stop_rgba(0,*rgb(col,0)); g.add_color_stop_rgba(1,*rgb(col,a)); c.set_source(g); c.paint()
def tinte(c,col,a):
    c.save(); c.set_operator(C.OPERATOR_MULTIPLY); c.set_source_rgba(*rgb(col,a)); c.paint(); c.restore()
def piso(c,x,y,rx): 
    c.save(); c.translate(x,y); c.scale(1,.2); luz_=C.RadialGradient(0,0,0,0,0,rx); luz_.add_color_stop_rgba(0,.05,0,.08,.55); luz_.add_color_stop_rgba(.6,.05,0,.08,.35); luz_.add_color_stop_rgba(1,.05,0,.08,0); c.set_source(luz_); c.arc(0,0,rx,0,7); c.fill(); c.restore()
def cam(c,z=1,x=540,y=960,rot=0,dx=0,dy=0):
    "centra (x,y) en pantalla con zoom z"
    c.translate(540+dx,960+dy); c.rotate(rot); c.scale(z,z); c.translate(-x,-y)
def vol(c,path,x,y,r,claro=.35,oscuro=.42,col='#3a1405'):
    "volumen esferico recortado a una figura"
    c.save(); path(); c.clip(); g=C.RadialGradient(x-r*.35,y-r*.45,r*.05,x,y,r*1.15); g.add_color_stop_rgba(0,1,1,1,claro); g.add_color_stop_rgba(.5,1,1,1,0); g.add_color_stop_rgba(.62,*rgb(col,0)); g.add_color_stop_rgba(1,*rgb(col,oscuro)); c.set_source(g); c.paint(); c.restore()
def gota(c,x,y,k=1):
    c.move_to(x,y-26*k); c.curve_to(x+22*k,y,x+18*k,y+20*k,x,y+20*k); c.curve_to(x-18*k,y+20*k,x-22*k,y,x,y-26*k); c.close_path(); fs(c,'#8fe0ff',7)

# ---------------- personajes nuevos
def bolillo(c,x,y,k=1,eye='open',look=(0,0),mo='lengua',mop=.6,cola=0,cejas=None,rot=0,tiembla=0):
    "Bolillo, el perro-pan. x,y = patas"
    c.save(); c.translate(x+tiembla,y); c.scale(k,k); c.rotate(rot); P='#e6a552'; O='#b26a28'; M='#fbe3b2'
    c.save(); c.translate(105,-95); c.rotate(cola); c.move_to(0,0); c.curve_to(70,-10,110,-70,92,-140); c.set_line_width(58); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(36); c.set_source_rgba(*rgb(P)); c.stroke(); c.restore()
    cu=lambda: (c.move_to(0,-300),c.curve_to(150,-290,175,-10,95,0),c.line_to(-95,0),c.curve_to(-175,-10,-150,-290,0,-300),c.close_path())
    cu(); fs(c,P,0); vol(c,cu,0,-140,190); 
    c.save(); cu(); c.clip(); el(c,0,-110,72,110); fs(c,M,0); c.restore(); cu(); fs(c,None,12)
    for q in(-1,1): el(c,q*62,-14,48,28); fs(c,P,11); line(c,[(q*62-12,-4),(q*62-12,8)],6); line(c,[(q*62+12,-4),(q*62+12,8)],6)
    hy=-375
    ca=lambda: (c.move_to(-205,hy+10),c.curve_to(-150,hy-135,-70,hy-150,0,hy-150),c.curve_to(70,hy-150,150,hy-135,205,hy+10),c.curve_to(140,hy+120,70,hy+128,0,hy+128),c.curve_to(-70,hy+128,-140,hy+120,-205,hy+10),c.close_path())
    ca(); fs(c,P,0); vol(c,ca,0,hy,215)
    c.save(); ca(); c.clip(); c.move_to(-110,hy-88); c.curve_to(-50,hy-150,50,hy-150,110,hy-88); c.curve_to(50,hy-62,-50,hy-62,-110,hy-88); c.close_path(); fs(c,M,8,O)
    for q in(-50,0,50): line(c,[(q-14,hy-122),(q+10,hy-76)],7,O)
    c.restore(); ca(); fs(c,None,12)
    for q in(-1,1):
        c.move_to(q*150,hy-78); c.curve_to(q*235,hy-90,q*262,hy+30,q*225,hy+105); c.curve_to(q*190,hy+110,q*165,hy+40,q*150,hy-78); c.close_path(); fs(c,O,12)
    el(c,0,hy+62,74,52); fs(c,M,0); eyes(c,0,hy+4,68,eye,look,1.15)
    if cejas: cejas_(c,0,hy-56,68,cejas,1.1)
    el(c,0,hy+36,27,19); fs(c,INK,0); el(c,-8,hy+30,8,5); fs(c,'#ffffff',0)
    if mo=='lengua':
        c.move_to(-34,hy+66); c.curve_to(-20,hy+88,-6,hy+84,0,hy+64); c.curve_to(6,hy+84,20,hy+88,34,hy+66); c.set_line_width(9); c.set_source_rgba(*rgb(INK)); c.stroke()
        L=30+26*mop; c.move_to(-17,hy+80); c.curve_to(-20,hy+80+L,20,hy+80+L,17,hy+80); c.close_path(); fs(c,'#ff7f9c',8)
    else: mouth(c,0,hy+82,mo,mop)
    c.restore()
def abuela(c,x,y,k=1,look=(0,0),mo='flat',mop=1,cejas=None,ojo='open',hl=(-60,60),hr=(60,60),rot=0,velo=False,flor=True):
    "Abuela molcajete"
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(rot); G='#a19daa'
    for q in(-1,0,1): c.move_to(q*95-38,-95); c.line_to(q*108-20,0); c.line_to(q*108+20,0); c.line_to(q*95+38,-95); c.close_path(); fs(c,'#7d7988',12)
    b=lambda: (c.move_to(-205,-400),c.curve_to(-215,-190,-160,-70,-80,-70),c.line_to(80,-70),c.curve_to(160,-70,215,-190,205,-400),c.close_path())
    b(); fs(c,G,0); c.save(); b(); c.clip(); r=random.Random(5)
    for _ in range(90): el(c,r.uniform(-205,205),r.uniform(-400,-70),r.uniform(3,8),r.uniform(3,7)); c.set_source_rgba(*rgb(r.choice(['#6d6978','#c9c5d2']),.75)); c.fill()
    c.restore(); vol(c,b,0,-240,235,.3,.45,'#1d1430')
    c.save(); b(); c.clip(); c.move_to(-230,-215); c.curve_to(-120,-130,60,-110,230,-235); c.line_to(230,-40); c.line_to(-230,-40); c.close_path(); fs(c,'#c2185b',10)
    for i in range(3): c.move_to(-230,-185+i*34); c.curve_to(-120,-100+i*34,60,-80+i*34,230,-205+i*34); c.set_line_width(9); c.set_source_rgba(*rgb(('#ffc93c','#ff8bd0','#19b5a5')[i])); c.stroke()
    c.restore(); b(); fs(c,None,12)
    if velo: c.move_to(-120,-470); c.curve_to(-330,-420,-330,-120,-270,-20); c.line_to(270,-20); c.curve_to(330,-120,330,-420,120,-470); c.close_path(); c.set_source_rgba(1,1,1,.45); c.fill()
    hc='#f3f0f7' if not velo else '#4a2a1c'
    p=lambda: (c.move_to(-222,-345),c.curve_to(-235,-475,-90,-500,0,-500),c.curve_to(90,-500,235,-475,222,-345),c.curve_to(150,-420,60,-405,0,-425),c.curve_to(-60,-405,-150,-420,-222,-345),c.close_path())
    el(c,0,-545,78,68); fs(c,hc,12); p(); fs(c,hc,0); vol(c,p,0,-420,240,.2,.28,'#4b4468'); p(); fs(c,None,12)
    line(c,[(-60,-500),(-52,-455)],6,'#c9c3d6' if not velo else INK); line(c,[(50,-500),(44,-455)],6,'#c9c3d6' if not velo else INK)
    if flor:
        for i in range(5): a=i*2*math.pi/5; el(c,150+22*math.cos(a),-455+22*math.sin(a),17,17); fs(c,'#ff3d7f' if not velo else '#ffffff',6)
        el(c,150,-455,12,12); fs(c,'#ffc93c',5)
    eyes(c,0,-300,66,ojo,look,1.2)
    if not velo:
        for q in(-1,1): el(c,q*66,-300,56,54); fs(c,None,9,'#e0a92e')
        line(c,[(-12,-304),(12,-304)],9,'#e0a92e')
    if cejas: cejas_(c,0,-372,66,cejas,1.2)
    for q in(-1,1): el(c,q*122,-248,24,15); c.set_source_rgba(1,.45,.5,.55); c.fill()
    mouth(c,0,-222,mo,mop)
    for q,hd in((-1,hl),(1,hr)):
        a=(q*180,-215); e=(a[0]+hd[0],a[1]+hd[1]); limb(c,a,((a[0]+e[0])/2+q*30,(a[1]+e[1])/2+18),e); el(c,*e,24,24); fs(c,G,10)
    c.restore()
# ---------------- utileria
def jarron(c,x,y,k=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k)
    p=lambda: (c.move_to(-52,-300),c.curve_to(-30,-240,-140,-210,-135,-110),c.curve_to(-130,-30,-70,-10,-62,0),c.line_to(62,0),c.curve_to(70,-10,130,-30,135,-110),c.curve_to(140,-210,30,-240,52,-300),c.close_path())
    p(); fs(c,'#fffaf0',0); c.save(); p(); c.clip(); A='#1f55b5'
    for yy,hh,col in((-262,16,A),(-196,12,'#ffb52e'),(-40,14,A),(-18,10,'#ffb52e')): c.rectangle(-150,yy,300,hh); fs(c,col,0)
    for q in(-86,0,86):
        for i in range(6): a=i*math.pi/3; el(c,q+25*math.cos(a),-112+25*math.sin(a),14,14); fs(c,A,0)
        el(c,q,-112,13,13); fs(c,'#ffb52e',0)
    for q in(-43,43): line(c,[(q-14,-150),(q,-74),(q+14,-150)],8,'#1f9d5b')
    c.restore(); vol(c,p,0,-140,170,.45,.35,'#1a2550'); p(); fs(c,None,12); el(c,0,-300,56,14); fs(c,'#dfe6f5',10); c.restore()
_R=random.Random(12); TROZOS=[(_R.uniform(-1,1),_R.uniform(.25,1.15),_R.uniform(0,6),[( _R.uniform(.7,1.25)*math.cos(a+_R.uniform(-.3,.3)),_R.uniform(.6,1.2)*math.sin(a)) for a in [i*2*math.pi/n for i in range(n)]],_R.uniform(20,48),_R.choice([0,0,1,2])) for n in [_R.choice([3,4,5]) for _ in range(22)]]
def trozo(c,x,y,r,pts,s_,tipo):
    c.save(); c.translate(x,y); c.rotate(r); c.move_to(*[q*s_ for q in pts[0]]); [c.line_to(q[0]*s_,q[1]*s_) for q in pts[1:]]; c.close_path(); fs(c,'#fffaf0',9)
    if tipo==1: el(c,0,0,s_*.3,s_*.3); fs(c,'#1f55b5',0)
    if tipo==2: line(c,[(-s_*.35,0),(s_*.35,0)],s_*.22,'#ffb52e')
    c.restore()
def pedazos(c,x,y,p=1,ancho=300,k=1):
    "p: 0 estalla, 1 en el piso"
    for dx,h,r,pts,s_,tp in TROZOS: trozo(c,x+dx*ancho*(p**.5),y-h*620*k*4*p*(1-p)-abs(h-.6)*34,r+(1-p)*5,pts,s_*k,tp)
def insignia(c,x,y,L,col,k=1,rotulo=None):
    c.save(); c.translate(x,y); c.scale(k,k); p=lambda:(el(c,0,0,112,112)); p(); fs(c,col,16); el(c,0,0,92,92); c.set_line_width(6); c.set_source_rgba(1,1,1,.55); c.stroke(); vol(c,p,0,0,112,.35,.2); text(c,L,0,57,165,'#ffffff',INK,20)
    if rotulo:
        c.select_font_face('Lilita One'); c.set_font_size(60); w=c.text_extents(rotulo)[2]+64; rr(c,-w/2,128,w,86,26); fs(c,col,11); text(c,rotulo,0,192,60,'#ffffff',INK,12)
    c.restore()
def rafaga(c,x,y,a,b,t,n=16,v=1.2):
    c.set_source_rgba(*rgb(a)); c.paint(); c.save(); c.translate(x,y); c.rotate(t*v)
    for i in range(n): c.rotate(2*math.pi/n); w=150+60*(i%3); c.move_to(0,0); c.line_to(-w,1900); c.line_to(w,1900); c.close_path(); fs(c,b,0)
    c.restore()
# ---------------- fondos
def _sala(q):
    lin(q,0,BY,0,1200,((0,'#1f5d6b',1),(1,'#3a969a',1))); q.paint()
    for j in range(19):
        for i in range(12):
            x=BX+60+i*140+(70 if j%2 else 0); y=BY+40+j*100
            for a in range(4): el(q,x+13*math.cos(a*math.pi/2),y+13*math.sin(a*math.pi/2),9,9); q.set_source_rgba(1,.92,.7,.16); q.fill()
    rr(q,40,330,340,470,14); fs(q,'#6b3a1d',14); rr(q,66,356,288,418,8); q.save(); q.clip(); lin(q,0,350,0,780,((0,'#0c1540',1),(1,'#33508f',1))); q.paint(); el(q,270,440,44,44); fs(q,'#fff3c4',0)
    r=random.Random(3); [ (el(q,r.uniform(70,350),r.uniform(360,770),3.5,3.5),fs(q,'#ffffff',0)) for _ in range(26)]; q.restore(); line(q,[(210,356),(210,774)],12,'#6b3a1d'); line(q,[(66,565),(354,565)],12,'#6b3a1d')
    for k in(-1,1): X=210+k*170; q.move_to(X-k*40,300); q.curve_to(X-k*20,500,X-k*20,700,X+k*50,850); q.line_to(X+k*80,300); q.close_path(); fs(q,'#e9a23b',12)
    line(q,[(-10,300),(430,300)],20,'#6b3a1d')
    for x,y,w,h,col in((690,380,220,270,'#ffe3a6'),(960,520,170,200,'#ffd0dc')): rr(q,x,y,w,h,8); fs(q,'#c98a2b',13); rr(q,x+24,y+24,w-48,h-48,4); fs(q,col,8)
    text(q,'♥',800,560,1,'#e0243f'); q.move_to(800,575); q.curve_to(710,510,760,440,800,490); q.curve_to(840,440,890,510,800,575); fs(q,'#e0243f',8)
    el(q,1045,610,34,42); fs(q,'#ecd68c',7)
    q.rectangle(BX,1130,BW,330); lin(q,0,1130,0,1460,((0,'#f0dfbd',1),(1,'#c9ae80',1))); q.fill(); line(q,[(BX,1130),(BX+BW,1130)],16,'#8a5a2b'); 
    for i in range(9): rr(q,BX+30+i*185,1185,145,220,10); q.set_line_width(9); q.set_source_rgba(*rgb('#a9854f')); q.stroke()
    q.rectangle(BX,1455,BW,BH); lin(q,0,1455,0,2140,((0,'#7a4424',1),(1,'#b87440',1))); q.fill(); line(q,[(BX,1455),(BX+BW,1455)],13)
    for i in range(-9,20): line(q,[(540+(i-5)*90,1462),(540+(i-5)*270,2160)],6,'#5d3119')
    for y,s_ in((1530,0),(1640,1),(1800,0),(2010,1)): line(q,[(BX,y),(BX+BW,y)],4,'#5d3119')
    q.move_to(BX,190); q.curve_to(200,330,500,120,760,240); q.curve_to(950,320,1100,200,1340,230); q.set_line_width(7); q.set_source_rgba(*rgb('#153c2b')); q.stroke()
    for i in range(15):
        u=i/14; x=BX+u*1600; y=225+42*math.sin(u*9.5+.4); col=('#ff5a6e','#ffd23c','#5fd0ff','#8be86a')[i%4]; g=q; luz(g,x,y+22,70,col,.5); el(g,x,y+22,14,20); fs(g,col,6)
def _patio(q):
    lin(q,0,BY,0,1300,((0,'#0a1238',1),(1,'#3b4f9c',1))); q.paint(); r=random.Random(9)
    for _ in range(90): el(q,r.uniform(BX,BX+BW),r.uniform(BY,950),r.uniform(2,5),r.uniform(2,5)); q.set_source_rgba(1,1,1,r.uniform(.4,1)); q.fill()
    luz(q,850,330,420,'#cfe0ff',.55); el(q,850,330,105,105); fs(q,'#fdf6d8',0); el(q,820,300,18,18); fs(q,'#e8dcb0',0); el(q,885,365,26,26); fs(q,'#e8dcb0',0)
    q.rectangle(BX,930,BW,560); lin(q,0,930,0,1490,((0,'#5d4a86',1),(1,'#382a5c',1))); q.fill(); 
    for j in range(8):
        y=930+j*70; line(q,[(BX,y),(BX+BW,y)],6,'#2a1f48')
        for i in range(12): x=BX+i*150+(75 if j%2 else 0); line(q,[(x,y),(x,y+70)],6,'#2a1f48')
    rr(q,BX-10,900,BW+20,46,8); fs(q,'#7d69ab',11)
    q.rectangle(BX,1488,BW,BH); lin(q,0,1488,0,2100,((0,'#4a5da6',1),(1,'#7f95d8',1))); q.fill(); line(q,[(BX,1488),(BX+BW,1488)],12)
    for x,w in((60,220),(520,300),(980,240),(250,340)): el(q,x,1600+(x%7)*40,w,26); q.set_source_rgba(1,1,1,.35); q.fill()
def _puerta(q):
    _sala(q); q.rectangle(BX,BY,BW,BH); q.set_source_rgba(*rgb('#0d0820',.62)); q.fill()
    rr(q,230,330,620,1210,10); fs(q,'#6b3a1d',18); q.rectangle(275,378,530,1160); lin(q,0,378,0,1540,((0,'#fff2b8',1),(1,'#ffc65a',1))); q.fill()
    q.move_to(275,1540); q.line_to(805,1540); q.line_to(1180,2160); q.line_to(-100,2160); q.close_path(); lin(q,0,1540,0,2160,((0,'#ffd878',.85),(1,'#ffd878',.12))); q.fill()
def _boda(q):
    lin(q,0,BY,0,2100,((0,'#c79a63',1),(1,'#8a5a34',1))); q.paint(); rr(q,90,330,900,1260,20); fs(q,'#5a3418',20); rr(q,150,390,780,1140,8); q.save(); q.clip(); lin(q,0,390,0,1530,((0,'#f4dfb4',1),(1,'#cfa56b',1))); q.paint()
    for k in(-1,1):
        for i in range(9): el(q,540+k*(360-i*6),420+i*125,56,48); fs(q,('#fff4d8','#eac98f')[i%2],7,'#9a7038')
    q.restore()
def _ficha(q):
    q.set_source_rgba(*rgb('#c9ccd6')); q.paint()
    for i in range(-6,22): line(q,[(BX,150+i*110),(BX+BW,150+i*110)],7 if i%2 else 11,'#8b90a3')
FONDOS={'sala':_sala,'patio':_patio,'puerta':_puerta,'boda':_boda,'ficha':_ficha}
# ---------------- subtitulos y montaje
def trozos_sub(G,I,F,maxc=13):
    out=[]
    for i,q,x,_ in G:
        ch=[]; cur=[]
        for w in x.split():
            if cur and len(' '.join(cur+[w]))>maxc: ch.append(' '.join(cur)); cur=[]
            cur.append(w)
            if w[-1] in '.?!…,:': ch.append(' '.join(cur)); cur=[]
        if cur: ch.append(' '.join(cur))
        L=[len(z)+2.5+(3 if z[-1] in '.…:' else 0) for z in ch]; a=I[i]
        for n,(z,l) in enumerate(zip(ch,L)): b=a+(F[i]-I[i])*l/sum(L); out.append((a,b if n<len(ch)-1 else F[i]+.12,z,q)); a=b
    return out
def subtitulo(c,t,SUB,y=1430,col={'narrador':'#ffffff'}):
    for a,b,z,q in SUB:
        if a<=t<b:
            sz=112; c.select_font_face('Lilita One'); c.set_font_size(sz); w=c.text_extents(z)[2]
            if w>900: sz*=900/w
            c.save(); c.translate(540,y); k=.8+.2*back(rg(t,a,a+.11)); c.scale(k,k); text(c,z,0,sz*.35,sz,col.get(q,'#ffd23c'),'#170a14',30); c.restore(); return
def barrido(cortes,n=4):
    "POST: desenfoque de barrido alrededor de los cortes indicados"
    def f(im,t):
        for e in cortes:
            d=(t-e)*FPS
            if -n<=d<n:
                k=1-abs(d+.5)/n; w=int(20+190*k); sh=int(-d/n*420*(1 if d<0 else 1)); M=np.float32([[1,0,sh if d<0 else sh+0],[0,1,0]]); im=cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REFLECT); return cv2.blur(im,(w|1,1))
        return im
    return f
# ================= segunda tanda: cocina, comedor, tienda, calle, utileria y remates A/B
NA,TU='#ff7a2f','#19b5a5'
def tem(t,a=1): return a*math.sin(t*61)+a*.6*math.sin(t*97)
def caja(c,x,y,w,h,r,col,lw=11,claro=.22,osc=.25):
    p=lambda: rr(c,x,y,w,h,r); p(); fs(c,col,0); c.save(); p(); c.clip(); lin(c,x,y,x+w,y+h,((0,'#ffffff',claro),(.45,'#ffffff',0),(.6,'#2a0d20',0),(1,'#2a0d20',osc))); c.paint(); c.restore(); p(); fs(c,None,lw)
PT=['#ff7a4d','#7be05a','#ff8bd0','#3cc8ff','#ffc93c','#a77bff']
def toper(c,x,y,w,h,col,lid='#fff8ec'): caja(c,x-w/2,y-h,w,h,16,col,9); caja(c,x-w/2-9,y-h-16,w+18,28,12,lid,8,.1,.12)
def toper_tia(c,x,y,k=1,rot=0,tapa=True):
    "el toper sagrado: rojo con flor blanca. x,y = base"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); caja(c,-115,-118,230,118,26,'#ff4f33',11)
    for i in range(5): a=i*2*math.pi/5; el(c,21*math.cos(a),-56+21*math.sin(a),14,14); fs(c,'#ffffff',0)
    el(c,0,-56,11,11); fs(c,'#ffc93c',0)
    if tapa: caja(c,-128,-146,256,40,16,'#ffe9c4',10)
    c.restore()
def silueta_toper(c,x,y,k,t):
    c.save(); c.translate(x,y); c.scale(k,k); c.set_dash([30,24],t*60); rr(c,-128,-150,256,150,26); c.set_line_width(15); c.set_source_rgba(1,1,1,.95); c.stroke(); c.set_dash([]); text(c,'?',0,-28,130,'#ffffff',INK,18); c.restore()
def tapa(c,x,y,r,col,k=1): c.save(); c.translate(x,y); c.rotate(r); caja(c,-78*k,-19*k,156*k,38*k,15*k,col,8,.3,.2); c.restore()
def topers_fila(c,x0,x1,y,sem,alto=1):
    r=random.Random(sem); x=x0
    while x<x1-90:
        w=r.uniform(105,165); h=r.uniform(58,86)*alto; toper(c,x+w/2,y,w-16,h,r.choice(PT)); 
        if r.random()<.75: toper(c,x+w/2,y-h-18,w-34,h*.7,r.choice(PT))
        x+=w+14
def refri(c,x,y,op=0,k=1,primo=None,t=0):
    "refri retro; x centro, y base; op 0..1"
    c.save(); c.translate(x,y); c.scale(k,k); w,h=470,1010; V='#7fd0c2'
    if op>.02:
        rr(c,-w/2,-h,w,h,60); fs(c,V,14); rr(c,-w/2+30,-h+34,w-60,h-74,30); lin(c,0,-h,0,0,((0,'#fffdf0',1),(1,'#cfeeff',1))); c.fill_preserve(); c.set_line_width(11); c.set_source_rgba(*rgb(INK)); c.stroke()
        for j,yy in enumerate((-745,-505,-262)): line(c,[(-w/2+34,yy+6),(w/2-34,yy+6)],9,'#8fb4c8')
        c.save(); rr(c,-w/2+34,-h+38,w-68,h-82,26); c.clip()
        for j,yy in enumerate((-745,-505,-262,-44)):
            if primo and j==1: primo(c,0,yy); continue
            topers_fila(c,-w/2+40,w/2+30,yy,20+j)
        c.restore()
        if op>.5: caja(c,w/2-8,-h+8,210*(2*op-1),h-20,34,'#a9e4d8',13)
    if op<.5:
        dw=w*(1-2*op); caja(c,w/2-dw,-h,dw,h,min(60,dw/2),V,14,.4,.3)
        if op<.25: line(c,[(w/2-dw+8,-h+300),(w/2-8,-h+300)],10); caja(c,w/2-dw+34,-h+350,28,190,14,'#f4f7fb',9); caja(c,w/2-dw+34,-h+150,28,100,14,'#f4f7fb',9); caja(c,20,-h+390,100,90,8,'#ffc93c',7); caja(c,-60,-h+520,84,104,8,'#ff8bd0',7)
    c.restore()
def bote(c,x,y,k,op,tipo='helado'):
    "bote de helado (frijoles) o lata de galletas (hilos). op 0..1 tapa"
    c.save(); c.translate(x,y); c.scale(k,k)
    if op>.05:
        if tipo=='helado':
            el(c,0,-262,165,50); fs(c,'#4a1f14',11); r=random.Random(2)
            for i in range(26): a=r.uniform(0,6.28); d=r.uniform(0,1)**.5; el(c,140*d*math.cos(a),-268+34*d*math.sin(a),19,13); fs(c,r.choice(['#8a4632','#74352a','#a05a40']),6)
        else:
            for i,q in enumerate(('#e0243f','#3cc8ff','#ffc93c','#7be05a')):
                X=-118+i*78; Y=-330-(i%2)*30; caja(c,X-30,Y,60,150,8,q,9); 
                for j in range(4): line(c,[(X-26,Y+34+j*24),(X+26,Y+24+j*24)],4)
                el(c,X,Y,32,11); fs(c,'#e9c48c',8)
            line(c,[(150,-200),(186,-380)],9,'#e6edf5'); el(c,187,-384,9,9); fs(c,'#ff3d7f',6)
    if tipo=='helado':
        p=lambda:(c.move_to(-178,-265),c.line_to(-140,0),c.line_to(140,0),c.line_to(178,-265),c.close_path()); p(); fs(c,'#ffd3e6',0); vol(c,p,0,-130,190,.3,.25); p(); fs(c,None,13); text(c,'HELADO',0,-108,80,ROJO,INK,13)
        for q in(-90,0,90): el(c,q,-52,17,17); fs(c,('#ff8bd0','#ffc93c','#7be05a')[(q+90)//90],7)
    else: caja(c,-190,-215,380,215,28,'#2456b8',13); text(c,'GALLETAS',0,-86,74,'#ffc93c',INK,13)
    c.save(); c.translate(150*op,-(270 if tipo=='helado' else 220)-300*op); c.rotate(.55*op); caja(c,-196,-34,392,52,22,'#ff8fc0' if tipo=='helado' else '#4a80e6',12); c.restore(); c.restore()
ROJO='#e0243f'
def romeritos(c,x,y,n=1,k=1,t=0):
    c.save(); c.translate(x,y); c.scale(k,k); el(c,0,0,225,48); fs(c,'#ffffff',12); el(c,0,-4,175,30); fs(c,'#dfe6f2',0); r=random.Random(3)
    for j in range(n):
        w=172*(1-j/(n+3)); yy=-20-j*50; q=lambda: el(c,0,yy,w,42); q(); fs(c,'#3f7a35',0); vol(c,q,0,yy,w,.25,.4,'#0d2a08'); q(); fs(c,None,10)
        for i in range(6): el(c,-w*.7+i*w*.28,yy-14+(i*7)%19,17,11); fs(c,('#f08d49','#f7e6bb')[i%2],6)
    for q in range(3): 
        if n<4: line(c,[(-60+q*60,-75-n*30),(-48+q*60+10*math.sin(t*5+q),-105-n*30),(-60+q*60,-138-n*30)],8,'#ffffff')
    c.restore()
def mesa(c,y=1530,col=ROJO,borde='#ffffff'):
    c.rectangle(-400,y,1900,900); fs(c,col,12)
    for i in range(16): c.move_to(-400+i*120,y); c.line_to(-340+i*120,y+66); c.line_to(-280+i*120,y); c.close_path(); fs(c,borde,8)
def telefono(c,x,y,k,rot,cara):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); caja(c,-200,-350,400,700,60,INK,12,.15,.1); rr(c,-170,-312,340,624,36); lin(c,0,-312,0,312,((0,'#ff9ccb',1),(1,'#c2387f',1))); c.fill(); c.save(); rr(c,-170,-312,340,624,36); c.clip(); c.translate(0,130); c.scale(.8,.8); cara(c); c.restore()
    text(c,'TÍA CONCHA',0,-215,60,'#ffffff',INK,12)
    for q,cc in((-85,ROJO),(85,'#1fae5d')): el(c,q,225,50,50); fs(c,cc,9); line(c,[(q-20,232),(q,216),(q+20,232)],13,'#ffffff')
    c.restore()
def chancla(c,x,y,r=0,k=1):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(k,k); p=lambda:(c.move_to(0,-130),c.curve_to(75,-135,75,-30,48,30),c.curve_to(62,125,-62,125,-48,30),c.curve_to(-75,-30,-75,-135,0,-130),c.close_path()); p(); fs(c,'#3cc8ff',0); vol(c,p,0,0,130,.35,.3,'#06224a'); p(); fs(c,None,12)
    line(c,[(0,-85),(-56,-10)],18,'#ff3d7f'); line(c,[(0,-85),(56,-10)],18,'#ff3d7f'); c.restore()
def reloj(c,x,y,k,u,seg0=600):
    c.save(); c.translate(x,y); c.scale(k,k); p=lambda: el(c,0,0,330,330); p(); fs(c,'#fff8e8',0); vol(c,p,0,0,330,.3,.25); p(); fs(c,None,20)
    c.move_to(0,0); c.arc(0,0,288,-math.pi/2,-math.pi/2+2*math.pi*max(.02,1-u*.07)); c.close_path(); fs(c,ROJO,0); el(c,0,0,212,212); fs(c,'#ffffff',12); z=max(0,seg0-int(u*4)); text(c,f'{z//60}:{z%60:02d}',0,50,142,INK); c.restore()
# --- fondos
def _azulejo(q,x,y,s_):
    rr(q,x,y,s_,s_,4); fs(q,'#f4f1e6',5,'#b9c6d8'); 
    for a in range(4): el(q,x+s_/2+s_*.2*math.cos(a*math.pi/2),y+s_/2+s_*.2*math.sin(a*math.pi/2),s_*.13,s_*.13); fs(q,'#2c66b8',0)
    el(q,x+s_/2,y+s_/2,s_*.09,s_*.09); fs(q,'#ffb52e',0)
def _cocina(q):
    lin(q,0,BY,0,1100,((0,'#a8452b',1),(1,'#dd7a45',1))); q.paint()
    for i in range(3):
        x=BX+40+i*560; caja(q,x,BY+260,480,560,12,'#7a3b20',14); caja(q,x+28,BY+290,200,500,8,'#94502c',9); caja(q,x+252,BY+290,200,500,8,'#94502c',9); el(q,x+212,BY+560,12,12); fs(q,'#ffc93c',6); el(q,x+268,BY+560,12,12); fs(q,'#ffc93c',6)
    for j in range(5):
        for i in range(17): _azulejo(q,BX+i*96,650+j*96,96)
    q.rectangle(BX,1130,BW,40); fs(q,'#e8d9bd',12); 
    for i in range(6): caja(q,BX+i*280,1170,280,330,6,'#7a3b20',12); caja(q,BX+i*280+30,1200,220,270,8,'#94502c',8); el(q,BX+i*280+226,1330,12,12); fs(q,'#ffc93c',6)
    q.rectangle(BX,1500,BW,BH); fs(q,'#e9dcc0',0)
    for j in range(8):
        y0=1500+(j*j*9+j*70); y1=1500+((j+1)**2*9+(j+1)*70)
        for i in range(-10,12):
            if (i+j)%2: k0=1+(y0-1500)/900; k1=1+(y1-1500)/900; q.move_to(540+i*130*k0,y0); q.line_to(540+(i+1)*130*k0,y0); q.line_to(540+(i+1)*130*k1,y1); q.line_to(540+i*130*k1,y1); q.close_path(); fs(q,'#2f7f86',0)
    line(q,[(BX,1500),(BX+BW,1500)],13)
def _comedor(q):
    lin(q,0,BY,0,1300,((0,'#8f2f5a',1),(1,'#d9587c',1))); q.paint()
    for j in range(26):
        for i in range(15): el(q,BX+40+i*110+(55 if j%2 else 0),BY+30+j*74,8,8); q.set_source_rgba(1,.85,.6,.22); q.fill()
    rr(q,330,520,420,420,210); fs(q,'#6b3a1d',16); rr(q,362,552,356,356,178); lin(q,0,552,0,908,((0,'#8fd3ff',1),(1,'#fff0c2',1))); q.fill_preserve(); q.set_line_width(10); q.set_source_rgba(*rgb(INK)); q.stroke(); line(q,[(540,552),(540,908)],12,'#6b3a1d'); line(q,[(362,730),(718,730)],12,'#6b3a1d')
    q.save(); q.translate(0,-40); picado(q,300,0); q.restore(); q.save(); q.translate(-1080,-40); picado(q,300,0); q.restore(); q.save(); q.translate(1080,-40); picado(q,300,0); q.restore()
    q.rectangle(BX,1300,BW,BH); lin(q,0,1300,0,2100,((0,'#7a4424',1),(1,'#4e2814',1))); q.fill(); line(q,[(BX,1300),(BX+BW,1300)],13)
def _refri_in(q):
    lin(q,0,BY,0,2200,((0,'#e9fbff',1),(1,'#8fc4de',1))); q.paint(); r=random.Random(1)
    q.rectangle(BX,BY,BW,BH); g=C.RadialGradient(540,700,200,540,900,1300); g.add_color_stop_rgba(0,1,1,1,.6); g.add_color_stop_rgba(1,.1,.3,.5,.45); q.set_source(g); q.fill()
    for k in(-1,1): 
        for j in range(12): line(q,[(540+k*620,BY+j*240),(540+k*430,BY+140+j*220)],10,'#a9cfe2')
def _tienda(q):
    lin(q,0,BY,0,1500,((0,'#e8f0d8',1),(1,'#b9d6a8',1))); q.paint(); r=random.Random(7)
    for j in range(8):
        y=60+j*230; q.rectangle(BX,y,BW,34); fs(q,'#9a5a2c',12); q.rectangle(BX,y+34,BW,196); q.set_source_rgba(.2,.12,.1,.25); q.fill(); x=BX+10
        while x<BX+BW:
            w=r.uniform(60,110); h=r.uniform(100,165); caja(q,x,y+230-h,w,h,r.choice([8,30]),r.choice(PT+['#e0243f','#2456b8','#ffffff']),8); caja(q,x+10,y+230-h*.7,w-20,h*.3,6,'#fff8ec',5); x+=w+10
    caja(q,140,-60,800,150,20,'#e0243f',14); text(q,'LA TIENDITA',540,48,110,'#ffe07a',INK,18)
def _calle(q):
    lin(q,0,BY,0,1300,((0,'#ff8a5c',1),(.6,'#ffc27a',1),(1,'#ffe3a6',1))); q.paint(); luz(q,820,520,520,'#fff4c8',.8); el(q,820,520,90,90); fs(q,'#fff6d0',0); r=random.Random(4)
    for i,col in enumerate(('#e0607e','#3aa6a0','#f2a93b','#6d6fd1','#d9584a')):
        x=BX+i*330; h=r.uniform(560,820); caja(q,x,1420-h,325,h,6,col,13); 
        for a in range(2):
            for b in range(2): caja(q,x+44+a*140,1420-h+70+b*210,96,130,8,'#fff0b8',10)
    for k in range(3): q.move_to(BX,430+k*70); q.curve_to(300,560+k*70,800,560+k*70,BX+BW,410+k*70); q.set_line_width(6); q.set_source_rgba(*rgb(INK)); q.stroke()
    q.rectangle(BX,1420,BW,BH); lin(q,0,1420,0,2200,((0,'#8a7f9c',1),(1,'#5c5272',1))); q.fill(); line(q,[(BX,1420),(BX+BW,1420)],13)
    for i in range(8): line(q,[(BX+i*240,1720),(BX+i*240+130,1720)],22,'#ffe3a6')
def _entrada(q):
    _sala(q); q.rectangle(BX,BY,BW,BH); q.set_source_rgba(*rgb('#1a0f33',.35)); q.fill(); rr(q,180,240,720,1230,14); fs(q,'#5a3418',18)
FONDOS.update({'cocina':_cocina,'comedor':_comedor,'refri_in':_refri_in,'tienda':_tienda,'calle':_calle,'entrada':_entrada})
# --- remates
def duda(c,t,u,p):
    cam(c,1.85+.25*p,540,1190)
    for k,col,col2 in((0,'#d9541a','#ff8a3d'),(1,'#0f7f76','#23c4b2')): c.rectangle(-300+840*k,-300,840,2700); lin(c,0,600,0,1700,((0,col,1),(1,col2,1))); c.fill()
    l=math.copysign(1,math.sin(u*11)); tamal(c,540,1570,h=480,w=350,legs=0,eye='wide',ojos=1.15,look=(.9*l,0),mo='dientes',cejas='pena',hl=(10,60),hr=(-10,60),rot=.015*tem(t,1))
    c.save(); c.rectangle(-300,-300,840,2700); c.clip(); tinte(c,'#ffb27a',.45); c.restore(); c.save(); c.rectangle(540,-300,840,2700); c.clip(); tinte(c,'#8df0e2',.45); c.restore()
    for k,(x,y) in enumerate(((405,1050),(680,1040),(420,1160))): gota(c,x,y+((t*140+k*50)%110),.9)
def opcion(c,t,u,p,L,rot,f,cx=540):
    col,vi=((NA,'#2a0c02'),(TU,'#022422'))[L=='B']; c.save(); cam(c,1.0+.08*p,cx,1100); f(c,t); c.restore(); vineta(c,vi,.55); rr(c,14,14,1052,1892,50); c.set_line_width(28); c.set_source_rgba(*rgb(col)); c.stroke(); insignia(c,540,430,L,col,1.15*back(rg(u,0,.25))+.01,rot)
def remate(c,t,u,fa,fb,ra,rb,cxa=540,cxb=540,k=.66):
    for q,(f,cx) in enumerate(((fa,cxa),(fb,cxb))): c.save(); c.rectangle(540*q,0,540,H); c.clip(); c.translate(270+540*q,1120); c.scale(k,k); c.translate(-cx,-1180); f(c,t); c.restore()
    line(c,[(540,-20),(540,1940)],18,'#ffffff'); vineta(c,'#08040f',.45); b=u*7
    insignia(c,270,560,'A',NA,.95+.12*max(0,math.sin(b)),ra); insignia(c,810,560,'B',TU,.95+.12*max(0,-math.sin(b)),rb)
    kk=max(.01,back(rg(u,.1,.35))); c.save(); c.translate(540,300); c.scale(kk,kk); rr(c,-440,-72,880,144,72); fs(c,'#ffffff',14); c.select_font_face('Lilita One'); c.set_font_size(96); x=-352
    for z,col in(('COMENTA ',INK),('A',NA),(' O ',INK),('B',TU)): c.move_to(x,34); c.text_path(z); c.set_source_rgba(*rgb(col)); c.fill(); x+=c.text_extents(z)[4]
    c.restore()
def montar(PL,FIN,SUB):
    "PL=[(t0,plano,'w' si entra con barrido)]; devuelve (CT, frame)"
    CT=[round(a*30)/30 for a,_,_ in PL]+[FIN]; K.POST=barrido([CT[k] for k,x in enumerate(PL) if x[2]=='w'])
    def frame(c,t):
        k=max(i for i in range(len(PL)) if CT[i]<=t+1e-4); u=t-CT[k]; c.save(); PL[k][1](c,t,u,u/(CT[k+1]-CT[k])); c.restore(); subtitulo(c,t,SUB)
    return CT,frame
def guion_voz(G,cache,ini=.12,narr='dilema',revisa=None):
    import voces,pickle,os
    if not os.path.exists(cache): pickle.dump({i:voces.calida(voces.toma(narr if q=='narrador' else q,x,8 if q=='narrador' else 5,revisa)) for i,q,x,_ in G},open(cache,'wb'))
    V=pickle.load(open(cache,'rb')); I={}; F={}; t=ini
    for i,q,x,p in G: I[i]=t; F[i]=t+len(V[i])/44100; t=F[i]+p
    return V,I,F,math.ceil(t*30)/30
def correr(argv,PL,CT,FIN,frame,audio,wav):
    print('dur',FIN,[round(x,2) for x in CT])
    if argv[1]=='hoja':
        ts=[CT[k]+(CT[k+1]-CT[k])*float(argv[3]) for k in range(len(PL))] if len(argv)==4 else [float(x) for x in argv[3:]]; hoja(frame,ts,argv[2],6)
    else: audio(wav); video(frame,CT,wav,argv[1])
# ================= abuelo tejolote
def abuelo(c,x,y,k=1,look=(0,0),mo='flat',mop=1,cejas=None,ojo='open',hl=(-50,60),hr=(50,60),rot=0,joven=False,sombrero=True,step=0):
    "Abuelo tejolote (la mano del molcajete), con sombrero y bigote"
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(rot); G='#8f8a9c'
    for q in(-1,1): l=max(0,step*q)*30; line(c,[(q*52,-80),(q*56,-40-l),(q*54,-8-l)],16); el(c,q*68,-9-l,38,19); fs(c,'#5a3418',10)
    b=lambda:(c.move_to(0,-52),c.curve_to(150,-52,172,-150,140,-250),c.curve_to(120,-320,112,-370,96,-420),c.line_to(-96,-420),c.curve_to(-112,-370,-120,-320,-140,-250),c.curve_to(-172,-150,-150,-52,0,-52),c.close_path())
    b(); fs(c,G,0); c.save(); b(); c.clip(); r=random.Random(11)
    for _ in range(70): el(c,r.uniform(-160,160),r.uniform(-420,-55),r.uniform(3,7),r.uniform(3,6)); c.set_source_rgba(*rgb(r.choice(['#645f72','#bdb8c8']),.75)); c.fill()
    c.restore(); vol(c,b,0,-220,215,.32,.46,'#1d1430'); b(); fs(c,None,12)
    for q in(-1,1): c.move_to(0,-128); c.line_to(q*62,-160); c.line_to(q*62,-96); c.close_path(); fs(c,ROJO,9)
    el(c,0,-128,15,15); fs(c,ROJO,8)
    eyes(c,0,-318,50,ojo,look,1.1); H='#f6f3fa' if not joven else '#4a2a1c'
    d={'enojo':(-14,12),'pena':(10,-14),'alza':(-20,-20),None:(0,0)}[cejas]
    for q in(-1,1): line(c,[(q*86,-372+d[0]),(q*26,-372+d[1])],30); line(c,[(q*86,-372+d[0]),(q*26,-372+d[1])],15,H)
    mouth(c,0,-206,mo,mop)
    m=lambda:(c.move_to(0,-262),c.curve_to(40,-288,96,-262,128,-226),c.curve_to(92,-222,40,-214,0,-236),c.curve_to(-40,-214,-92,-222,-128,-226),c.curve_to(-96,-262,-40,-288,0,-262),c.close_path()); m(); fs(c,H,10)
    el(c,0,-272,26,20); fs(c,'#a39eb0',9)
    if sombrero:
        el(c,0,-418,230,46); fs(c,'#e3bd6a',12); w=lambda:(c.move_to(-108,-424),c.curve_to(-104,-540,-40,-560,0,-536),c.curve_to(40,-560,104,-540,108,-424),c.curve_to(60,-404,-60,-404,-108,-424),c.close_path()); w(); fs(c,'#e3bd6a',0); vol(c,w,0,-480,125,.3,.35); w(); fs(c,None,12); c.move_to(-107,-436); c.curve_to(-60,-414,60,-414,107,-436); c.set_line_width(26); c.set_source_rgba(*rgb('#7a2436')); c.stroke()
    for q,hd in((-1,hl),(1,hr)):
        a=(q*146,-205); e=(a[0]+hd[0],a[1]+hd[1]); limb(c,a,((a[0]+e[0])/2+q*26,(a[1]+e[1])/2+18),e); el(c,*e,22,22); fs(c,G,10)
    c.restore()
# ================= pensamientos de tamal: olla de peltre, cielo, cuarto, griego
def olla(c,x,y,k=1,rot=0,asas=None,tapa=None,cuerpo=None,sep=0,tapa_op=0,vapor=0,t=0,partes='actw'):
    "olla de peltre. None = pieza original azul; un color = pieza cambiada. sep separa las piezas"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); O='#2f5fb8'
    def pel(path,col,x0,y0,r):
        path(); fs(c,col or O,0); c.save(); path(); c.clip()
        if not col:
            q=random.Random(6)
            for _ in range(150): el(c,q.uniform(-230,230),q.uniform(-420,10),q.uniform(1.5,4.5),q.uniform(1.5,4)); c.set_source_rgba(1,1,1,.8); c.fill()
        c.restore(); vol(c,path,x0,y0,r,.36,.4,'#0a1238'); path(); fs(c,None,13)
    if vapor:
        for j in range(3): q=(t*.5+j/3)%1; r=20+42*q; el(c,-80+j*80+18*math.sin(q*6+j),-330-250*q,r,r); c.set_source_rgba(1,1,1,.4*math.sin(q*math.pi)); c.fill()
    if 'a' in partes:
        for i,q in enumerate((-1,1)):
            col=(asas or (None,None))[i]; c.save(); c.translate(q*(205+sep),-185); p=lambda:(c.new_sub_path(),c.arc(0,0,46,-math.pi/2 if q>0 else math.pi/2,math.pi/2 if q>0 else 1.5*math.pi)); p(); c.set_line_width(42); c.set_source_rgba(*rgb(INK)); c.stroke(); p(); c.set_line_width(20); c.set_source_rgba(*rgb(col or O)); c.stroke(); c.restore()
    if 'c' in partes: 
        b=lambda:(c.move_to(-205,-265),c.line_to(-196,-50),c.curve_to(-192,0,-150,6,-110,6),c.line_to(110,6),c.curve_to(150,6,192,0,196,-50),c.line_to(205,-265),c.close_path()); pel(b,cuerpo,0,-130,215); caja(c,-216,-284,432,34,15,'#f4f1e6' if not cuerpo else '#dfe6ee',10,.1,.15)
    if 't' in partes:
        c.save(); c.translate(0,-284-sep*1.1-tapa_op); d=lambda:(c.move_to(-205,0),c.curve_to(-180,-86,180,-86,205,0),c.close_path()); pel(d,tapa,0,-30,205); el(c,0,-78,28,22); fs(c,'#1d2b52' if not tapa else '#ffffff',10); c.restore()
    c.restore()
def nino(c,x,y,k=1,**a): c.save(); c.translate(x,y); c.scale(k,k); tamal(c,0,0,**{**dict(h=262,w=232,legs=34),**a}); c.restore()
def casco(c,x,y,k=1):
    c.save(); c.translate(x,y); c.scale(k,k); el(c,0,0,150,146); c.set_source_rgba(.75,.9,1,.24); c.fill_preserve(); c.set_line_width(26); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(12); c.set_source_rgba(1,1,1,1); c.stroke(); c.new_sub_path(); c.arc(0,0,118,-2.6,-1.9); c.set_line_width(14); c.set_source_rgba(1,1,1,.85); c.stroke()
    for q in(-1,1): caja(c,q*158-20,-34,40,68,14,ROJO,10)
    c.restore()
def _cielo(q):
    lin(q,0,BY,0,1420,((0,'#0d0830',1),(.55,'#2c1f6e',1),(.85,'#8a3f86',1),(1,'#e8866a',1))); q.paint(); r=random.Random(21)
    for _ in range(46): u=r.uniform(-.2,1.2); luz(q,BX+u*BW,900-u*1000+r.uniform(-130,130),r.uniform(80,230),r.choice(['#8f8cff','#ff9ad5','#c9d8ff']),r.uniform(.03,.09),'suma')
    for _ in range(330): z=r.uniform(1.3,4.6); el(q,r.uniform(BX,BX+BW),r.uniform(BY,1180),z,z); q.set_source_rgba(1,1,1,r.uniform(.35,1)); q.fill()
    for y,col,a,s_ in((1330,'#3b2358',60,3),(1420,'#25153f',44,8)):
        q.move_to(BX,BY+BH); q.line_to(BX,y)
        for i in range(17): q.line_to(BX+i*100,y+a*math.sin(i*.9+s_))
        q.line_to(BX+BW,BY+BH); q.close_path(); fs(q,col,0)
    caja(q,800,1230,190,170,6,'#1b0f30',0); q.move_to(780,1236); q.line_to(895,1150); q.line_to(1010,1236); q.close_path(); fs(q,'#1b0f30',0); luz(q,895,1310,240,'#ffc860',.5,'suma'); caja(q,868,1282,54,58,6,'#ffd27a',6)
    lin(q,0,1460,0,2100,((0,'#25153f',1),(1,'#140a26',1))); q.rectangle(BX,1460,BW,BH); q.fill()
def _cuarto(q):
    lin(q,0,BY,0,1400,((0,'#141b4d',1),(1,'#2f3f8f',1))); q.paint(); r=random.Random(5)
    for _ in range(26):
        x,y=r.uniform(BX,BX+BW),r.uniform(BY,980); q.save(); q.translate(x,y); q.rotate(r.uniform(0,1)); [q.line_to((16 if i%2==0 else 7)*math.cos(i*math.pi/5),(16 if i%2==0 else 7)*math.sin(i*math.pi/5)) for i in range(10)]; q.close_path(); q.set_source_rgba(1,.95,.6,.5); q.fill(); q.restore()
    rr(q,640,380,330,400,16); fs(q,'#5a4a9a',14); rr(q,666,406,278,348,8); lin(q,0,406,0,754,((0,'#0b1138',1),(1,'#3a56a8',1))); q.fill(); el(q,850,500,46,46); fs(q,'#fff3c4',0); line(q,[(805,406),(805,754)],12,'#5a4a9a')
    q.rectangle(BX,1420,BW,BH); lin(q,0,1420,0,2100,((0,'#2b2360',1),(1,'#17123a',1))); q.fill(); line(q,[(BX,1420),(BX+BW,1420)],12)
def _griego(q):
    lin(q,0,BY,0,2200,((0,'#e58a4c',1),(1,'#c4602c',1))); q.paint()
    for y in(330,1640):
        q.rectangle(BX,y-20,BW,130); fs(q,'#2a1410',0)
        for i in range(15): x=BX+i*110; line(q,[(x+8,y+90),(x+8,y),(x+88,y),(x+88,y+66),(x+38,y+66),(x+38,y+34),(x+62,y+34)],13,'#e58a4c')
FONDOS.update({'cielo':_cielo,'cuarto':_cuarto,'griego':_griego})
# ================= navidad: arbol, regalo, vela, y animacion con transparencia
def capa(c,al,f):
    "dibuja f() con transparencia al"
    if al<=.01: return
    if al>=.99: f(); return
    c.save(); c.push_group(); f(); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(al); c.restore()
def estrella(c,x,y,k,rot=0,col='#ffd23c',br=1):
    luz(c,x,y,190*k,'#fff0a8',.55*br,'suma'); c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); p=lambda:([c.line_to((64 if i%2==0 else 28)*math.cos(-math.pi/2+i*math.pi/5),(64 if i%2==0 else 28)*math.sin(-math.pi/2+i*math.pi/5)) for i in range(10)],c.close_path()); p(); fs(c,col,0); vol(c,p,0,0,64,.5,.25); p(); fs(c,None,10); c.restore()
def arbol(c,x,y,k=1,t=0,luces=1,est=True,pisos=4,triste=False):
    "arbol de navidad; y = base del tronco. luces 0..1"
    c.save(); c.translate(x,y); c.scale(k,k); caja(c,-44,-90,88,90,8,'#7a4526',12); H=200*pisos+110
    for i in range(pisos):
        w=330-i*(230/pisos); y0=-80-i*200; p=lambda:(c.move_to(-w,y0),c.curve_to(-w*.5,y0+34,-w*.2,y0-16,0,y0+22),c.curve_to(w*.2,y0-16,w*.5,y0+34,w,y0),c.curve_to(w*.55,y0-90,w*.3,y0-190,0,y0-300),c.curve_to(-w*.3,y0-190,-w*.55,y0-90,-w,y0),c.close_path()); p(); fs(c,'#1f8f55',0); vol(c,p,0,y0-110,w,.22,.45,'#04211a'); p(); fs(c,None,12)
        if not triste: c.move_to(-w*.72,y0-52); c.curve_to(-w*.3,y0+4,w*.3,y0+4,w*.72,y0-70); c.set_line_width(13); c.set_source_rgba(*rgb('#ffd98a')); c.stroke()
        n=6-i if not triste else 1
        for j in range(max(1,n)):
            u=(j+.5)/max(1,n)*2-1; X=u*w*.62; Y=y0-70+26*math.cos(u*2)-(j%2)*50; col=('#ff4f5e','#ffd23c','#5fd0ff','#ff8bd0')[(i+j)%4]; on=luces*(.55+.45*math.sin(t*3+i*1.7+j*2.1))
            if on>.05: g=C.RadialGradient(X,Y,0,X,Y,74); g.add_color_stop_rgba(0,*rgb(col,.75*on)); g.add_color_stop_rgba(1,*rgb(col,0)); c.save(); c.set_operator(C.OPERATOR_ADD); c.set_source(g); c.arc(X,Y,74,0,7); c.fill(); c.restore()
            el(c,X,Y,21,21); fs(c,col if luces>.05 else '#6d7a86',8); el(c,X-6,Y-7,6,5); c.set_source_rgba(1,1,1,.8); c.fill()
    if est: estrella(c,0,-H-140+110-20,1.0,.06*math.sin(t*2),br=max(.15,luces))
    c.restore()
def regalo(c,x,y,w,h,col,lazo,k=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); caja(c,-w/2,-h,w,h,10,col,11); caja(c,-17,-h,34,h,2,lazo,7,.1,.1); c.move_to(0,-h); c.curve_to(-70,-h-70,-90,-h-6,0,-h); c.curve_to(70,-h-70,90,-h-6,0,-h); c.close_path(); fs(c,lazo,9); c.restore()
def conchita(c,x,y,k=.55,**a): c.save(); c.translate(x,y); c.scale(k,k); concha(c,0,0,**a); c.restore()
def _nochebuena(q):
    _sala(q); q.rectangle(BX,BY,BW,BH); q.set_source_rgba(*rgb('#1a0f40',.38)); q.fill(); luz(q,300,1500,700,'#ff9d4a',.22,'suma')
FONDOS['nochebuena']=_nochebuena
