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
