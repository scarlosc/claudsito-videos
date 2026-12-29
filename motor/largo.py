"""Motor de los LARGOS horizontales (1920x1080) para YouTube: personas, escenarios y utileria.
Es otro mundo que el de Claudsito: aqui no sale el tamal. Uso: from largo import *"""
import claudsito as K, cine
from cine import *
import os
VERT=os.environ.get('LARGO_VERT')=='1'      # el episodio pone os.environ['LARGO_VERT']='1' ANTES de importar para 1080x1920
W,H=(1080,1920) if VERT else (1920,1080); K.W,K.H=W,H; cine.W,cine.H=W,H; SX,SY=W//2,H//2
LX,LY,LW,LH=(-420,-760,2760,2700) if VERT else (-420,-320,2760,1720)      # los fondos son mas grandes que el cuadro para mover la camara
_lb={}
def flz(c,nombre,blur=0):
    "pinta un fondo de FL (con grano), guardado en memoria"
    k=(nombre,blur)
    if k not in _lb:
        s=C.ImageSurface(C.FORMAT_RGB24,LW,LH); q=C.Context(s); q.set_line_join(C.LINE_JOIN_ROUND); q.set_line_cap(C.LINE_CAP_ROUND); q.translate(-LX,-LY); FL[nombre](q); o=cine._tex(s,4)
        if blur: o=cv2.GaussianBlur(o,(0,0),blur)
        _lb[k]=cine._surf(o)
    c.set_source_surface(_lb[k],LX,LY); c.paint()
def cam(c,z=1,x=960,y=540,rot=0,dx=0,dy=0): c.translate(SX+dx,SY+dy); c.rotate(rot); c.scale(z,z); c.translate(-x,-y)
def vin(c,col='#07030f',a=.7,x=960,y=540,r0=430,r1=1230):
    if VERT: c.save(); c.identity_matrix(); vineta(c,col,a,540,900,520,1330); c.restore()
    else: vineta(c,col,a,x,y,r0,r1)
def degr(c,st,x0=0,y0=LY,x1=0,y1=LY+LH): lin(c,x0,y0,x1,y1,st); c.paint()
# ---------------- video y hoja horizontales
def lienzo(): 
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND); return s,c
K.lienzo=lienzo
def hoja(frame,ts,out,cols=None,w=None):
    cols=cols or (8 if VERT else 4); w=w or (320 if VERT else 640); ims=[cv2.resize(K.shot(frame,t),(w,w*H//W),interpolation=cv2.INTER_AREA) for t in ts]
    while len(ims)%cols: ims.append(ims[0]*0)
    cv2.imwrite(out,cv2.cvtColor(np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),cv2.COLOR_RGB2BGR))
def subt(c,t,SUB,y=985,sz=62,col={'narrador':'#ffffff'}):
    for a,b,z,q in SUB:
        if a<=t<b:
            if VERT:
                sz=94; c.select_font_face('Lilita One'); c.set_font_size(sz); w=c.text_extents(z)[2]; sz*=min(1,900/w); c.save(); c.translate(540,1450); k=.84+.16*back(rg(t,a,a+.1)); c.scale(k,k); text(c,z,0,sz*.35,sz,col.get(q,'#ffd23c'),'#12060f',28); c.restore(); return
            c.save(); c.translate(960,y); k=.9+.1*back(rg(t,a,a+.1)); c.scale(k,k); text(c,z,0,sz*.35,sz,col.get(q,'#ffd23c'),'#12060f',18,font='Fredoka SemiBold'); c.restore(); return
def trozos(G,I,F,maxc=36):
    "corta por frases y reparte cada una en partes parejas, sin palabras sueltas"
    import re; out=[]
    for i,q,x,_ in G:
        ch=[]
        for f_ in re.findall(r'[^.?!…]+[.?!…]*',x):
            f_=f_.strip(); n=math.ceil(len(f_)/maxc); W_=f_.split(); cur=[]; meta=len(f_)/n
            for k,w in enumerate(W_):
                cur.append(w); L=len(' '.join(cur)); 
                if k<len(W_)-1 and len(ch)>=0 and n>1 and (L>=meta-3 or (w[-1]==',' and L>meta*.6)): ch.append(' '.join(cur)); cur=[]
            if cur:
                if ch and len(' '.join(cur))<9 and n>1: ch[-1]+=' '+' '.join(cur)
                else: ch.append(' '.join(cur))
        L=[len(z)+2.5+(4 if z[-1] in '.…:?!' else 1.5 if z[-1]==',' else 0) for z in ch]; a=I[i]
        for n,(z,l) in enumerate(zip(ch,L)): b=a+(F[i]-I[i])*l/sum(L); out.append((a,b if n<len(ch)-1 else F[i]+.14,z,q)); a=b
    return out
def correr(argv,PL,FIN,SUB,audio,wav,barridos=True):
    "PL=[(t0,plano,modo)]; modo 'w' = entra con barrido. plano(c,t,u,p)"
    CT=[round(a*30)/30 for a,_,_ in PL]+[FIN]; K.POST=barrido([CT[k] for k,x in enumerate(PL) if x[2]=='w'])
    def frame(c,t):
        k=max(i for i in range(len(PL)) if CT[i]<=t+1e-4); u=t-CT[k]; c.save(); PL[k][1](c,t,u,u/(CT[k+1]-CT[k])); c.restore(); subt(c,t,SUB)
    print('dur',FIN,[round(x,2) for x in CT])
    if argv[1]=='hoja':
        ts=[CT[k]+(CT[k+1]-CT[k])*float(argv[3]) for k in range(len(PL))] if len(argv)==4 else [float(x) for x in argv[3:]]; hoja(frame,ts,argv[2])
    elif argv[1]=='audio': audio(wav)
    else: audio(wav); K.video(frame,CT,wav,argv[1])
# ---------------- personas
def tubo(c,pts,w,col,st=INK,b=8):
    for lw,cc in((w+2*b,st),(w,col)):
        c.move_to(*pts[0])
        if len(pts)==3: a,m,d=pts; c.curve_to(a[0]+(m[0]-a[0])*.67,a[1]+(m[1]-a[1])*.67,d[0]+(m[0]-d[0])*.67,d[1]+(m[1]-d[1])*.67,*d)
        else: [c.line_to(*p) for p in pts[1:]]
        c.set_line_width(lw); c.set_source_rgba(*rgb(cc)); c.stroke()
TU=dict(piel='#e8b088',pelo='#2a1a22',estilo='mechon',ropa='#18b3a6',ropa2='#0e7f78',pant='#33467e',zap='#ffffff',capucha=True)
TIA=dict(piel='#dba07a',pelo='#6b2137',estilo='chongo',ropa='#e0488f',ropa2='#a82a66',pant='#5b2a6e',zap='#ffc93c',lentes=False,aretes='#ffc93c',labios=True)
AMIGO=dict(piel='#c98a5e',pelo='#17131c',estilo='gorra',gorra='#f2b632',ropa='#ef6a3a',ropa2='#b5441d',pant='#3a3f55',zap='#e8e8f0',capucha=True)
ABUELO=dict(piel='#dfa883',pelo='#eceaf2',estilo='calvo',ropa='#c9a26a',ropa2='#94713f',pant='#5a4a3a',zap='#4a2f1c',bigote=True,lentes=True)
PRIMA=dict(piel='#e3aa80',pelo='#3d2416',estilo='largo',ropa='#7b5be0',ropa2='#5235b0',pant='#2c3350',zap='#ff7f9c')
def pelo_(c,P,hy,atras=False,viento=0):
    e=P['estilo']; col=P['pelo']
    if atras:
        if e=='largo': c.move_to(-128,hy-30); c.curve_to(-190,hy+120,-165,hy+215,-120,hy+225); c.line_to(120,hy+225); c.curve_to(165,hy+215,190,hy+120,128,hy-30); c.close_path(); fs(c,col,12)
        if e=='chongo': el(c,0,hy-150,72,62); fs(c,col,12)
        return
    if e=='mechon':
        c.move_to(-138,hy+6)
        for (a,b,x,y) in((-176,-70,-128,-74),(-168,-150,-92,-118),(-96,-196,-34,-132),(-10,-214,26,-136),(82,-196,84,-118),(160,-150,124,-72),(172,-66,138,6)): c.curve_to(a+viento*.4,hy+b,a+viento,hy+b-6,x,hy+y)
        c.curve_to(112,hy-46,70,hy-70,34,hy-52); c.curve_to(16,hy-78,-30,hy-66,-46,hy-44); c.curve_to(-80,hy-66,-112,hy-40,-138,hy+6); c.close_path(); fs(c,col,12)
        for a in(-70,0,66): line(c,[(a,hy-112),(a+8,hy-88)],7,'#5a3c4c')
    elif e in('chongo','largo','partido'):
        c.move_to(-138,hy+22); c.curve_to(-160,hy-110,-70,hy-142,0,hy-140); c.curve_to(70,hy-142,160,hy-110,138,hy+22); c.curve_to(112,hy-40,70,hy-70,20,hy-80); c.curve_to(-40,hy-50,-100,hy-44,-138,hy+22); c.close_path(); fs(c,col,12)
    elif e=='rizado':
        for i,(x,y,k_) in enumerate(((-128,-10,40),(-122,-62,46),(-84,-108,52),(-30,-132,56),(30,-132,56),(84,-108,52),(122,-62,46),(128,-10,40),(-60,-62,44),(0,-78,48),(60,-62,44))): el(c,x,hy+y,k_,k_); fs(c,col,11)
        for x,y,k_ in((-84,-100,40),(-30,-120,44),(30,-120,44),(84,-100,40),(0,-92,44),(-100,-56,34),(100,-56,34)): el(c,x,hy+y,k_,k_); fs(c,col,0)
        for x,y in((-70,-110),(0,-126),(66,-108)): c.new_sub_path(); c.arc(x,hy+y,17,3.4,5.6); c.set_line_width(7); c.set_source_rgba(*rgb(mezcla(col,'#ffffff',.28))); c.stroke()
    elif e=='copete':
        c.move_to(-138,hy+4); c.curve_to(-150,hy-90,-110,hy-130,-60,hy-128); c.curve_to(-40,hy-210,90,hy-236,150,hy-180); c.curve_to(190,hy-150,150,hy-110,132,hy-90); c.curve_to(146,hy-50,142,hy-20,138,hy+4); c.curve_to(120,hy-60,60,hy-84,0,hy-80); c.curve_to(-70,hy-78,-120,hy-50,-138,hy+4); c.close_path(); fs(c,col,12); line(c,[(-20,hy-150),(50,hy-186),(116,hy-168)],8,'#ffffff44' if False else mezcla(col,'#ffffff',.3))
    elif e=='gorra':
        for q in(-1,1): c.move_to(q*132,hy-34); c.line_to(q*138,hy+26); c.line_to(q*112,hy-20); c.close_path(); fs(c,col,9)
        g=lambda:(c.move_to(-138,hy-36),c.curve_to(-140,hy-150,-60,hy-158,0,hy-156),c.curve_to(60,hy-158,140,hy-150,138,hy-36),c.curve_to(60,hy-60,-60,hy-60,-138,hy-36),c.close_path()); g(); fs(c,P['gorra'],0); vol(c,g,0,hy-90,150,.3,.35); g(); fs(c,None,12)
        if P.get('visera',True): c.move_to(-20,hy-52); c.curve_to(60,hy-74,170,hy-66,206,hy-30); c.curve_to(150,hy-22,60,hy-30,-20,hy-34); c.close_path(); fs(c,P['gorra'],11)
    elif e=='calvo':
        for q in(-1,1): c.move_to(q*138,hy-34); c.curve_to(q*182,hy-20,q*176,hy+44,q*132,hy+34); c.close_path(); fs(c,col,11)
def persona(c,x,y,k=1,P=TU,eye='open',look=(0,0),mo='smile',mop=1,cejas=None,hl=(-40,150),hr=(40,150),cl_=None,cr=None,rot=0,step=0,cab=0,cx=0,cy=0,sentado=False,viento=0,ojos=1,piernas=True,espalda=False,manos=True):
    "x,y = pies (o cadera si sentado). hl/hr: mano respecto al hombro; cl_/cr: codo"
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(rot); L=0 if sentado else 185; pi=P['piel']
    if piernas and not sentado:
        for q in(-1,1): l=max(0,step*q)*46; tubo(c,[(q*46,-200),(q*54,-100-l*.5),(q*54,-26-l)],54,P['pant']); el(c,q*66,-20-l,52,25); fs(c,P['zap'],10)
    if piernas and sentado:
        for q in(-1,1): tubo(c,[(q*44,-20),(q*96,-28),(q*92,112)],54,P['pant']); el(c,q*106,128,52,25); fs(c,P['zap'],10)
    c.translate(0,-L); hy=-352+cy; hx=cx
    c.save(); c.translate(hx,0); c.translate(0,hy+110); c.rotate(cab); c.translate(0,-hy-110); pelo_(c,P,hy,True); c.restore()
    b=lambda:(c.move_to(-88,0),c.curve_to(-104,-60,-108,-130,-104,-190),c.curve_to(-96,-238,-60,-246,0,-246),c.curve_to(60,-246,96,-238,104,-190),c.curve_to(108,-130,104,-60,88,0),c.curve_to(50,14,-50,14,-88,0),c.close_path())
    b(); fs(c,P['ropa'],0); vol(c,b,0,-120,165,.22,.42,'#120a28'); c.save(); b(); c.clip(); c.rectangle(-130,-22,260,50); fs(c,P['ropa2'],8); c.restore(); b(); fs(c,None,12)
    if P.get('traje') and not espalda:
        c.move_to(-58,-244); c.line_to(0,-78); c.line_to(58,-244); c.close_path(); fs(c,'#ffffff',9); 
        for q in(-1,1): c.move_to(q*60,-246); c.line_to(q*4,-74); c.line_to(q*64,-128); c.line_to(q*52,-160); c.line_to(q*84,-170); c.close_path(); fs(c,P['ropa2'],8)
        for q in(-1,1): c.move_to(0,-212); c.line_to(q*46,-236); c.line_to(q*46,-188); c.close_path(); fs(c,P['traje'],8)
        el(c,0,-212,12,13); fs(c,P['traje'],7); [ (el(c,0,y,6,6),fs(c,INK,0)) for y in(-164,-132)]
    if P.get('capucha') and not espalda:
        c.move_to(-60,-28); c.line_to(-46,-92); c.line_to(46,-92); c.line_to(60,-28); c.set_line_width(8); c.set_source_rgba(*rgb(P['ropa2'])); c.stroke()
        for q in(-1,1): line(c,[(q*24,-232),(q*28,-160)],8,'#ffffff')
        c.move_to(-92,-222); c.curve_to(-60,-176,60,-176,92,-222); c.curve_to(60,-262,-60,-262,-92,-222); c.close_path(); fs(c,P['ropa2'],10)
    c.save(); c.translate(hx,0); c.translate(0,hy+110); c.rotate(cab); c.translate(0,-hy-110)
    for q in(-1,1): el(c,q*136,hy+14,26,32); fs(c,pi,10)
    h=lambda: el(c,0,hy,138,126); h(); fs(c,pi,0); vol(c,h,0,hy,150,.28,.34,'#5a1c10'); h(); fs(c,None,12)
    if P.get('barba') and not espalda:
        c.save(); h(); c.clip(); c.move_to(-160,hy+6); c.curve_to(-120,hy+40,-90,hy+44,-52,hy+50); c.curve_to(-20,hy+40,20,hy+40,52,hy+50); c.curve_to(90,hy+44,120,hy+40,160,hy+6); c.line_to(160,hy+160); c.line_to(-160,hy+160); c.close_path(); c.set_source_rgba(*rgb(P['barba'],P.get('barba_a',.9))); c.fill(); c.restore(); h(); fs(c,None,12)
    if P.get('aretes') and not espalda: [ (el(c,q*138,hy+58,15,15),fs(c,P['aretes'],8)) for q in(-1,1)]
    if espalda:
        go=P['estilo']=='gorra'; yb=hy+(26 if go else 62)
        c.save(); h(); c.clip(); c.move_to(-200,hy-200); c.line_to(200,hy-200); c.line_to(200,yb-26); [c.line_to(128-i*32,yb+(16 if i%2 else -8)) for i in range(9)]; c.line_to(-200,yb-26); c.close_path(); fs(c,P['pelo'] if not go else '#3a2830',9); c.restore(); h(); fs(c,None,12); pelo_(c,{**P,'visera':False},hy,False,viento)
        if go: c.new_sub_path(); c.arc(0,hy-44,40,math.pi,0); c.close_path(); fs(c,'#3a2830',10); caja(c,-46,hy-54,92,20,8,P['gorra'],8)
    else:
        for q in(-1,1): el(c,q*88,hy+46,26,17); c.set_source_rgba(1,.35,.35,.35); c.fill()
        eyes(c,0,hy+6,54,eye,look,1.12*ojos)
        if P.get('lentes'): [ (el(c,q*54,hy+6,50,48),fs(c,None,9,'#3a2a3a')) for q in(-1,1)]; line(c,[(-6,hy+2),(6,hy+2)],9,'#3a2a3a')
        line(c,[(-7,hy+36),(4,hy+42),(9,hy+34)],7,'#9a5238')
        if P.get('bigote'): c.move_to(0,hy+46); c.curve_to(40,hy+34,76,hy+52,90,hy+74); c.curve_to(56,hy+76,24,hy+74,0,hy+62); c.curve_to(-24,hy+74,-56,hy+76,-90,hy+74); c.curve_to(-76,hy+52,-40,hy+34,0,hy+46); c.close_path(); fs(c,P['pelo'],8)
        c.save(); c.translate(0,hy+76); c.scale(1.05,1.05); mouth(c,0,0,mo,mop); c.restore()
        pelo_(c,P,hy,False,viento)
        if cejas: cejas_(c,0,hy-56,54,cejas,1.05)
    c.restore()
    if manos:
        for q,hd,co in((-1,hl,cl_),(1,hr,cr)):
            a=(q*98,-200); e=(a[0]+hd[0],a[1]+hd[1]); m=(a[0]+co[0],a[1]+co[1]) if co else ((a[0]+e[0])/2+q*34,(a[1]+e[1])/2+16); tubo(c,[a,m,e],46,P['ropa']); el(c,*e,29,28); fs(c,pi,10)
    c.restore()
# ---------------- utileria
MES=['ENE','FEB','MAR','ABR','MAY','JUN','JUL','AGO','SEP','OCT','NOV','DIC']; DM=[31,28,31,30,31,30,31,31,30,31,30,31]
CM=['#3f7be0','#e0488f','#35b56a','#f29a2e','#d94f3d','#18b3a6','#f2c12e','#8a5be0','#c0392b','#ff7a2f','#6d5a8c','#d8304a']
def hojita(c,x,y,k,rot,mes,dia,al=1,volteo=1,anio=None,col=None):
    "hoja de calendario; volteo -1..1 la gira en 3D"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k*max(.04,abs(volteo)),k); 
    if al<1: c.push_group()
    rr(c,-92,-112,184,224,18); fs(c,'#fffdf6' if volteo>0 else '#e6dfd2',10); 
    if volteo>0:
        c.save(); rr(c,-92,-112,184,224,18); c.clip(); c.rectangle(-100,-120,200,74); fs(c,col or CM[mes],0); c.restore(); rr(c,-92,-112,184,224,18); fs(c,None,10); text(c,MES[mes],0,-62,50,'#ffffff'); text(c,str(dia),0,64 if not anio else 48,112 if not anio else 100,INK)
        if anio: text(c,str(anio),0,92,36,'#8a7f8c')
    if al<1: g=c.pop_group(); c.set_source(g); c.paint_with_alpha(al)
    c.restore()
def celular(c,x,y,k=1,rot=0,f=None,col='#1b1826',brillo=1):
    "celular de frente; f(c) dibuja la pantalla en un area de 360x740 centrada"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); caja(c,-200,-400,400,800,54,col,13,.3,.3); rr(c,-180,-376,360,752,38); c.save(); c.clip()
    if f: f(c)
    else: c.set_source_rgba(*rgb('#0c0f22')); c.paint()
    c.restore(); rr(c,-180,-376,360,752,38); fs(c,None,6); rr(c,-52,-362,104,24,12); fs(c,'#0a0810',0); c.restore()
def pant_fecha(fecha='1 ENE',anio='2026',hora='7:04',res=0):
    def f(c):
        lin(c,0,-376,0,376,((0,'#2b1a6b',1),(.6,'#8a3f9c',1),(1,'#ff8a5c',1))); c.paint(); r=random.Random(4)
        for _ in range(30): el(c,r.uniform(-180,180),r.uniform(-376,100),2.4,2.4); c.set_source_rgba(1,1,1,.7); c.fill()
        text(c,hora,0,-196,128,'#ffffff'); text(c,fecha,0,-92,74,'#ffffff',font='Fredoka SemiBold')
        kk=1+.28*res; c.save(); c.translate(0,44); c.scale(kk,kk); text(c,anio,0,40,112,mezcla('#ffffff','#ffd23c',res),'#2a0f3a',16*res+.01); c.restore()
        for i,z in enumerate(('Tía: Feliz año mijo','Tía: Ya bájate')): rr(c,-156,156+i*88,312,72,22); c.set_source_rgba(1,1,1,.24); c.fill(); text(c,z,-132,204+i*88,30,'#ffffff',font='Fredoka SemiBold',al=0)
    return f
def mezcla(a,b,x): A,B=rgb(a),rgb(b); return '#%02x%02x%02x'%tuple(int(255*mix(A[i],B[i],cl(x))) for i in range(3))
def balon(c,x,y,r,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); p=lambda: el(c,0,0,r,r); p(); fs(c,'#ffffff',0); c.save(); p(); c.clip()
    for i in range(6):
        a=i*math.pi*2/5; R=0 if i==5 else r*.92; c.save(); c.translate(R*math.cos(a),R*math.sin(a)); [c.line_to(r*.34*math.cos(j*2*math.pi/5+a),r*.34*math.sin(j*2*math.pi/5+a)) for j in range(5)]; c.close_path(); fs(c,INK,0); c.restore()
        if i<5: line(c,[(r*.3*math.cos(a),r*.3*math.sin(a)),(r*.65*math.cos(a),r*.65*math.sin(a))],r*.06)
    c.restore(); vol(c,p,0,0,r,.3,.4); p(); fs(c,None,max(6,r*.09)); c.restore()
def paraguas(c,x,y,k=1,rot=0,col='#e0488f'):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); line(c,[(0,-150),(0,90)],12); c.new_sub_path(); c.arc(-24,90,24,0,math.pi); c.set_line_width(12); c.set_source_rgba(*rgb(INK)); c.stroke()
    c.move_to(-170,-40); c.curve_to(-160,-200,160,-200,170,-40); [c.curve_to(170-i*85-14,-80,170-i*85-71,-80,170-(i+1)*85,-40) for i in range(4)]; c.close_path(); fs(c,col,11); line(c,[(0,-160),(-85,-44)],7); line(c,[(0,-160),(85,-44)],7); c.restore()
def copa(c,x,y,k=1,col='#ffc93c'):
    "trofeo generico inventado"
    c.save(); c.translate(x,y); c.scale(k,k); caja(c,-80,-40,160,44,10,'#5a3418',11); caja(c,-52,-78,104,42,8,'#8a5a2b',11); line(c,[(0,-80),(0,-150)],34); line(c,[(0,-80),(0,-150)],18,col)
    for q in(-1,1): c.new_sub_path(); c.arc(q*112,-262,46,0,7); c.set_line_width(30); c.set_source_rgba(*rgb(INK)); c.stroke(); c.new_sub_path(); c.arc(q*112,-262,46,0,7); c.set_line_width(13); c.set_source_rgba(*rgb(col)); c.stroke()
    b=lambda:(c.move_to(-118,-340),c.curve_to(-112,-190,-60,-140,0,-140),c.curve_to(60,-140,112,-190,118,-340),c.close_path()); b(); fs(c,col,0); vol(c,b,0,-250,130,.55,.35,'#7a3a00'); b(); fs(c,None,12); el(c,0,-340,118,24); fs(c,'#fff0a8',11); c.restore()
def taza(c,x,y,k=1,col='#e0488f',vap=0,t=0):
    c.save(); c.translate(x,y); c.scale(k,k)
    if vap: [ (el(c,-30+i*30+10*math.sin(t*3+i),-190-90*((t*.5+i/3)%1),14+16*((t*.5+i/3)%1),14+16*((t*.5+i/3)%1)),c.set_source_rgba(1,1,1,.4*math.sin(math.pi*((t*.5+i/3)%1))),c.fill()) for i in range(3)]
    c.new_sub_path(); c.arc(92,-82,38,0,7); c.set_line_width(36); c.set_source_rgba(*rgb(INK)); c.stroke(); c.new_sub_path(); c.arc(92,-82,38,0,7); c.set_line_width(17); c.set_source_rgba(*rgb(col)); c.stroke()
    caja(c,-84,-160,168,160,30,col,12,.35,.3); el(c,0,-156,76,20); fs(c,'#4a2412',10); c.restore()
def reloj(c,x,y,r,seg,mn=0,hr=0,col='#fffaf0',aro='#c0392b'):
    c.save(); c.translate(x,y); p=lambda: el(c,0,0,r,r); p(); fs(c,aro,r*.05); vol(c,p,0,0,r,.35,.4); q=lambda: el(c,0,0,r*.86,r*.86); q(); fs(c,col,r*.03)
    for i in range(60):
        a=i*math.pi/30; l=.70 if i%5==0 else .77; line(c,[(r*l*math.sin(a),-r*l*math.cos(a)),(r*.8*math.sin(a),-r*.8*math.cos(a))],r*(.03 if i%5==0 else .012))
    for a,l,w,cc in((hr,.42,.07,INK),(mn,.62,.05,INK),(seg,.72,.024,'#e0243f')): line(c,[(-r*.12*math.sin(a),r*.12*math.cos(a)),(r*l*math.sin(a),-r*l*math.cos(a))],r*w,cc)
    el(c,0,0,r*.05,r*.05); fs(c,'#e0243f',r*.012); c.restore()
def polvo(c,t,n=40,col='#ffe9b8',a=.5,seed=3,v=18):
    r=random.Random(seed)
    for i in range(n):
        x,y,z=r.uniform(-100,2020),r.uniform(-50,1130),r.uniform(1.5,5.5); X=x+v*math.sin(t*.4+i); Y=(y-t*v*(.4+z/6))%1200-60; el(c,X,Y,z,z); c.set_source_rgba(*rgb(col,a*(.4+.6*abs(math.sin(t*.9+i))))); c.fill()
def lluvia(c,t,n=130,a=.45,inc=.18,v=1700,seed=2):
    r=random.Random(seed); c.set_source_rgba(.78,.88,1,a)
    for i in range(n): x=r.uniform(-300,2200); y=(r.uniform(0,1400)+t*v*r.uniform(.8,1.2))%1400-160; L=r.uniform(40,95); c.set_line_width(r.uniform(2,4.5)); c.move_to(x-y*inc,y); c.line_to(x-(y+L)*inc,y+L); c.stroke()
# ---------------- escenarios
FL={}
def _ventana(q,x,y,w,h,cielo,marco='#5a3b6b'):
    rr(q,x,y,w,h,14); fs(q,marco,14); rr(q,x+24,y+24,w-48,h-48,6); q.save(); q.clip(); lin(q,0,y,0,y+h,cielo); q.paint(); q.restore(); line(q,[(x+w/2,y+20),(x+w/2,y+h-20)],13,marco); line(q,[(x+20,y+h/2),(x+w-20,y+h/2)],13,marco)
def _cuarto(q):
    degr(q,((0,'#1a1748',1),(.7,'#3a3482',1),(1,'#4a3f92',1)))
    for i in range(14): x=LX+i*200; q.rectangle(x,LY,96,LH); q.set_source_rgba(1,1,1,.028); q.fill()
    _ventana(q,1240,90,430,430,((0,'#ff9d6b',1),(.6,'#ffcf8a',1),(1,'#ffe9b8',1)))
    for s in(-1,1): X=1455+s*265; q.move_to(X-s*70,60); q.curve_to(X-s*30,260,X-s*20,420,X-s*60,590); q.line_to(X+s*70,600); q.line_to(X+s*60,60); q.close_path(); fs(q,'#d8506f',12)
    line(q,[(1120,62),(1790,62)],20,'#3a2347')
    for x,y,w,h,col in((210,120,230,300,'#ffc93c'),(480,190,190,240,'#18b3a6')): caja(q,x,y,w,h,8,col,11)
    text(q,'2025',325,240,82,INK); text(q,'¡YA!',325,350,90,'#ffffff',INK,14); el(q,575,300,52,52); fs(q,'#ffffff',9); q.move_to(560,274); q.line_to(604,300); q.line_to(560,326); q.close_path(); fs(q,'#e0243f',7)
    caja(q,760,330,330,26,6,'#8a5a3a',10)
    for i,(w,h,col) in enumerate(((34,120,'#e0488f'),(28,96,'#ffc93c'),(40,132,'#3f7be0'),(30,108,'#35b56a'))): caja(q,782+i*46,330-h,w,h,4,col,8)
    balon(q,1030,290,42,.4)
    q.rectangle(LX,860,LW,1200); lin(q,0,860,0,1300,((0,'#5c3a63',1),(1,'#321d44',1))); q.fill(); line(q,[(LX,860),(LX+LW,860)],16,'#241238')
    luz(q,1455,300,900,'#ffb070',.35,'suma')
def _cocina(q):
    degr(q,((0,'#f2b45c',1),(.55,'#e8954a',1),(1,'#b85f35',1)))
    for j in range(5):
        for i in range(24): x=LX+i*118; y=420+j*92; rr(q,x+4,y+4,110,84,8); fs(q,('#fff1d6','#7fd0c5')[(i+j)%2],0); 
    q.rectangle(LX,412,LW,470); q.set_source_rgba(.35,.1,.05,.12); q.fill()
    for x,w in((120,420),(560,360),(1330,470)): caja(q,x,-60,w,330,14,'#8f4a2c',13); line(q,[(x+w/2,-50),(x+w/2,262)],8); [ (el(q,x+w/2+s*26,150,11,11),fs(q,'#ffc93c',7)) for s in(-1,1)]
    _ventana(q,960,20,320,330,((0,'#ffd9a0',1),(1,'#fff3d0',1)),'#8f4a2c')
    caja(q,LX,860,LW,60,8,'#fff1d6',12); caja(q,LX,920,LW,1200,0,'#a5532f',12)
    for i in range(9): x=LX+40+i*300; caja(q,x,960,260,900,14,'#bf6638',10)
    for i,(h,col) in enumerate(((150,'#e0488f'),(120,'#35b56a'),(170,'#3f7be0'))): caja(q,1420+i*110,860-h,84,h,18,col,11); caja(q,1412+i*110,860-h-26,100,34,10,'#fff1d6',9)
    luz(q,1120,200,900,'#fff0b0',.45,'suma')
def _sala(q):
    degr(q,((0,'#7a2f4a',1),(.6,'#b0455a',1),(1,'#c9605c',1)))
    for i in range(26):
        for j in range(16): x=LX+i*110+(55 if j%2 else 0); y=LY+j*104; q.save(); q.translate(x,y); q.rotate(math.pi/4); q.rectangle(-9,-9,18,18); q.set_source_rgba(1,.86,.6,.13); q.fill(); q.restore()
    for x,y,w,h,col in((250,70,210,260,'#ffe3a6'),(500,120,170,200,'#bfe6ff'),(1500,90,230,280,'#ffd0dc')): caja(q,x,y,w,h,8,'#c98a2b',13); caja(q,x+24,y+24,w-48,h-48,4,col,8); el(q,x+w/2,y+h*.45,w*.16,w*.16); fs(q,'#c98a5e',7); q.new_sub_path(); q.arc(x+w/2,y+h*.80,w*.24,math.pi,0); q.close_path(); fs(q,'#5235b0',7)
    cols=('#ffd23c','#ff4f5e','#5fd0ff','#7be05a')
    q.move_to(LX,30); [q.curve_to(LX+i*340+60,130,LX+i*340+280,130,LX+(i+1)*340,30) for i in range(9)]; q.set_line_width(9); q.set_source_rgba(*rgb('#1f6b45')); q.stroke()
    for i in range(54): u=(i%6+.5)/6; x=LX+(i//6)*340+u*340; y=30+75*4*u*(1-u); luz(q,x,y+14,60,cols[i%4],.5,'suma'); el(q,x,y+16,14,17); fs(q,cols[i%4],7)
    q.rectangle(LX,850,LW,1200); lin(q,0,850,0,1300,((0,'#7a3f2c',1),(1,'#42201c',1))); q.fill(); line(q,[(LX,850),(LX+LW,850)],16,'#3a1620')
    el(q,960,1010,820,150); fs(q,'#e9a23b',12); el(q,960,1010,700,118); fs(q,'#c0392b',9); luz(q,960,300,1100,'#ffc878',.28,'suma')
def _noche(q):
    degr(q,((0,'#0a0a2e',1),(.55,'#251f63',1),(.8,'#6b3a86',1),(1,'#c4608a',1))); r=random.Random(8)
    for _ in range(260): z=r.uniform(1.2,4); el(q,r.uniform(LX,LX+LW),r.uniform(LY,700),z,z); q.set_source_rgba(1,1,1,r.uniform(.3,1)); q.fill()
    for col,b,s_ in(('#2a1f5c',740,3),('#17103a',850,9)):
        rr_=random.Random(s_); x=LX
        while x<LX+LW:
            w=rr_.uniform(110,230); h=rr_.uniform(60,300); q.rectangle(x,b-h,w,1300+h); fs(q,col,0)
            for i in range(int(w//44)):
                for j in range(int((h+120)//54)):
                    if rr_.random()<.42: rr(q,x+16+i*44,b-h+22+j*54,20,28,4); q.set_source_rgba(1,.82,.45,.85 if b>800 else .45); q.fill()
            x+=w+rr_.uniform(-6,14)
def _vacio(q): degr(q,((0,'#0c0820',1),(.5,'#1c1244',1),(1,'#0a0618',1))); luz(q,960,480,1100,'#5a3fd0',.35,'suma')
def _calle(q):
    degr(q,((0,'#1c2350',1),(.5,'#4a3f7e',1),(.75,'#9c5a7c',1),(1,'#d98a6c',1)))
    r=random.Random(14); x=LX
    PAL=['#c9584a','#e0a23c','#3a9c90','#8a5bc0','#d8709a','#4a78c0']; i=0
    while x<LX+LW:
        w=r.uniform(270,400); h=r.uniform(440,600); y=820-h; caja(q,x,y,w,h+10,4,PAL[i%6],12,.1,.4); q.rectangle(x-6,y-18,w+12,36); fs(q,'#f1dcc0',10)
        for a in(.25,.72): 
            X=x+w*a; on=r.random()<.55; caja(q,X-42,y+90,84,120,8,'#ffd27a' if on else '#39406e',10); line(q,[(X,y+90),(X,y+210)],7)
            if on: luz(q,X,y+150,170,'#ffc860',.35,'suma')
        caja(q,x+w/2-52,660,104,162,10,'#5a2f22',11); el(q,x+w/2+32,744,7,7); fs(q,'#ffc93c',5); x+=w+8; i+=1
    q.rectangle(LX,818,LW,60); fs(q,'#8a7f94',11); q.rectangle(LX,876,LW,1200); lin(q,0,876,0,1250,((0,'#3a3558',1),(1,'#1d1a34',1))); q.fill()
    for i in range(12): X=LX+i*260; q.move_to(X,990); q.line_to(X+120,990); q.line_to(X+100,1012); q.line_to(X-24,1012); q.close_path(); q.set_source_rgba(1,.85,.45,.5); q.fill()
    for _ in range(26): X=r.uniform(LX,LX+LW); Y=r.uniform(900,1250); el(q,X,Y,r.uniform(60,190),r.uniform(6,14)); q.set_source_rgba(*rgb(r.choice(['#ffb070','#a77bff','#5fd0ff']),.16)); q.fill()
    tinte(q,'#8f8fd8',.42)
def _bano(q):
    degr(q,((0,'#8fd6cf',1),(1,'#5fa9b0',1)))
    for j in range(16):
        for i in range(24): x=LX+i*118; y=LY+j*118; rr(q,x+5,y+5,108,108,8); q.set_source_rgba(1,1,1,.20 if (i+j)%2 else .30); q.fill()
    caja(q,LX,900,LW,80,8,'#f4efe6',13); caja(q,LX,980,LW,900,0,'#c98a5e',13)
    el(q,960,905,300,40); fs(q,'#ffffff',13); el(q,960,900,230,24); fs(q,'#cfe3e8',8); line(q,[(960,880),(960,800),(960,800),(1010,800)],30); line(q,[(960,880),(960,800),(1010,800)],15,'#d9dbe8')
    caja(q,1480,790,70,112,10,'#e0488f',11); line(q,[(1500,790),(1490,700)],16,'#5fb0ff'); line(q,[(1530,790),(1545,710)],16,'#ffc93c'); luz(q,960,200,1100,'#fff6d8',.35,'suma')
def _azotea(q):
    _noche(q); caja(q,LX,800,LW,60,6,'#7a5a8a',14); q.rectangle(LX,860,LW,1200); lin(q,0,860,0,1300,((0,'#5c4470',1),(1,'#2a1c40',1))); q.fill(); line(q,[(LX,862),(LX+LW,862)],14)
    for i in range(30): x=LX+i*96; caja(q,x,740,20,64,4,'#7a5a8a',9)
    caja(q,LX,716,LW,30,6,'#8f6ca0',12)
    line(q,[(LX,150),(960,300),(LX+LW,120)],7,'#1a1030')
    for i in range(24): u=i/23; x=LX+u*LW; y=(1-u)**2*150+2*u*(1-u)*450+u*u*120; luz(q,x,y+18,80,'#ffd27a',.55,'suma'); el(q,x,y+18,13,16); fs(q,'#ffe6a8',6)
def _salon(q):
    degr(q,((0,'#ffd0e6',1),(.6,'#ffb3d1',1),(1,'#ff9cc0',1)))
    for i in range(30): x=LX+i*100; q.rectangle(x,LY,50,LH); q.set_source_rgba(1,1,1,.13); q.fill()
    for i in range(9):
        x=LX+i*340; q.move_to(x,LY); q.line_to(x,40); q.curve_to(x+70,190,x+270,190,x+340,40); q.line_to(x+340,LY); q.close_path(); fs(q,('#c22c7a','#e0488f')[i%2],12)
        el(q,x,60,34,34); fs(q,'#ffc93c',10)
    for i in range(12):
        x=LX+60+i*235; y=430+36*math.sin(i*2.1)
        for dx,dy,cc in((-34,0,'#ffc93c'),(34,-10,'#ffffff'),(0,-52,'#a77bff')): line(q,[(x+dx,y+dy+40),(x,y+260)],5,'#ffffff'); el(q,x+dx,y+dy,40,48); fs(q,cc,9); el(q,x+dx-12,y+dy-16,9,13); q.set_source_rgba(1,1,1,.7); q.fill()
    for i in range(8):
        x=LX+120+i*370; el(q,x,850,150,34); fs(q,'#ffffff',11); q.move_to(x-150,850); q.line_to(x-120,980); q.line_to(x+120,980); q.line_to(x+150,850); q.close_path(); fs(q,'#fff0f7',11); caja(q,x-16,780,32,66,10,'#ffc93c',8); el(q,x,766,40,30); fs(q,'#ff5a9a',8)
    q.rectangle(LX,900,LW,1300); fs(q,'#fff7fb',14)
    for j in range(9):
        y0=900+j*j*13+j*36; y1=900+(j+1)**2*13+(j+1)*36
        for i in range(-16,17):
            if (i+j)%2: continue
            f0,f1=.55+(y0-900)/900,.55+(y1-900)/900; q.move_to(960+i*150*f0,y0); q.line_to(960+(i+1)*150*f0,y0); q.line_to(960+(i+1)*150*f1,y1); q.line_to(960+i*150*f1,y1); q.close_path(); fs(q,'#ff8fbf',0)
    line(q,[(LX,900),(LX+LW,900)],14); luz(q,960,500,1100,'#fff6c8',.35,'suma')
FL.update(salon=_salon,bano=_bano,azotea=_azotea,cuarto=_cuarto,cocina=_cocina,sala=_sala,noche=_noche,vacio=_vacio,calle=_calle)
def cama(c,x,y,k=1,col='#3f7be0'):
    "cama de lado, x,y = esquina inferior izquierda; la parte de enfrente se pinta con cobija()"
    c.save(); c.translate(x,y); c.scale(k,k); caja(c,-30,-330,60,340,16,'#8a4a2c',12); caja(c,0,-150,980,120,20,'#f3ecff',12); caja(c,40,-215,250,90,40,'#ffffff',12); caja(c,950,-230,50,240,14,'#8a4a2c',12); c.restore()
def cobija(c,x,y,k=1,col='#3f7be0'):
    c.save(); c.translate(x,y); c.scale(k,k); p=lambda:(c.move_to(280,-190),c.curve_to(420,-250,700,-230,960,-200),c.line_to(960,-20),c.line_to(270,-20),c.close_path()); p(); fs(c,col,0); c.save(); p(); c.clip(); [ (c.rectangle(260+i*110,-300,34,320),fs(c,'#ffc93c',0)) for i in range(7)]; c.restore(); vol(c,p,600,-140,420,.2,.4); p(); fs(c,None,12); c.move_to(280,-190); c.curve_to(300,-120,290,-60,270,-20); c.set_line_width(30); c.set_source_rgba(*rgb('#ffffff')); c.stroke(); c.restore()
def sofa(c,x,y,k=1,col='#2f8f83',an=900):
    c.save(); c.translate(x,y); c.scale(k,k); caja(c,-an/2,-330,an,260,50,col,13); caja(c,-an/2-60,-240,120,230,46,col,13); caja(c,an/2-60,-240,120,230,46,col,13); caja(c,-an/2+50,-150,an-100,120,30,col,12); line(c,[(0,-146),(0,-36)],8); c.restore()
