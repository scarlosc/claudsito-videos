"Familiares que comparten varios episodios (el primo) y utileria de la rosca"
from finales import *
import random
def primo(c,x,y,k=1,cobija=False,h=390,**a):
    "el primo del refri: bufanda azul y escarcha"
    c.save(); c.translate(x,y); c.scale(k,k); tamal(c,0,0,**{**dict(h=h,legs=0,eye='open',look=(0,0),mo='flat'),**a}); q=0 if a.get('legs',0)==0 else -a['legs']
    c.translate(0,q); c.rectangle(-150,-120,300,44); fs(c,'#3cc8ff',10); rr(c,40,-110,52,110,10); fs(c,'#3cc8ff',10); line(c,[(50,-20),(82,-20)],8,'#ffffff')
    for j in range(4): el(c,-110+j*70,-330+(j*37)%50,11,11); fs(c,'#ffffff',5,'#a8d8f0')
    if cobija:
        p=lambda:(c.move_to(-215,-88),c.curve_to(-100,-125,100,-125,215,-88),c.line_to(240,26),c.line_to(-240,26),c.close_path()); p(); fs(c,'#e0486f',0); c.save(); p(); c.clip()
        for j in range(-3,4): c.rectangle(j*74-14,-140,28,190); fs(c,'#ffd23c' if j%2 else '#ffffff',0)
        c.restore(); vol(c,p,0,-20,240,.15,.35); p(); fs(c,None,12)
    c.restore()

def primazo(c,x,y,k=1,h=440,**a):
    "el primo fuerte: tamal ancho con banda azul en la frente"
    c.save(); c.translate(x,y); c.scale(k,k); r=a.pop('rot',0); c.rotate(r); tamal(c,0,0,**{**dict(h=h,w=370,legs=0),**a}); q=-a.get('legs',0); c.translate(0,q)
    p=lambda:(c.move_to(-118,-h*.735),c.curve_to(-60,-h*.70,60,-h*.70,118,-h*.735),c.line_to(134,-h*.655),c.curve_to(70,-h*.62,-70,-h*.62,-134,-h*.655),c.close_path()); p(); fs(c,'#3c8bff',10); el(c,122,-h*.69,19,19); fs(c,'#3c8bff',9)
    c.restore()
def muneco(c,x,y,k=1,rot=0,ojos='punto',br=1,look=(0,0)):
    "muñequito de plastico de la rosca. x,y = pies"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); P='#fff1e2'
    for q in(-1,1): line(c,[(q*20,-34),(q*34,-8)],36); el(c,q*34,-8,18,18); fs(c,INK,0); line(c,[(q*20,-34),(q*34,-8)],17,P); el(c,q*34,-8,8.5,8.5); fs(c,P,0)
    for q in(-1,1): e=(q*66,-70-46*br); line(c,[(q*30,-74),e],34); el(c,*e,17,17); fs(c,INK,0); line(c,[(q*30,-74),e],16,P); el(c,*e,8,8); fs(c,P,0)
    b=lambda:el(c,0,-58,42,46); b(); fs(c,P,0); vol(c,b,0,-58,46,.4,.25,'#8a4a2a'); b(); fs(c,None,10); el(c,0,-50,4,5); fs(c,INK,0)
    b=lambda:el(c,0,-138,56,52); b(); fs(c,P,0); vol(c,b,0,-138,56,.4,.22,'#8a4a2a'); b(); fs(c,None,10); c.move_to(-6,-188); c.curve_to(2,-212,24,-204,14,-190); c.set_line_width(8); c.set_source_rgba(*rgb(INK)); c.stroke()
    for q in(-1,1): el(c,q*36,-122,12,8); fs(c,'#ffa9a0',0)
    for q in(-1,1): el(c,q*20+look[0]*6,-142+look[1]*5,7.5,9); fs(c,INK,0)
    c.move_to(-14,-122); c.curve_to(-8,-108,8,-108,14,-122); c.set_line_width(7); c.set_source_rgba(*rgb(INK)); c.stroke(); c.restore()
FR=['#e0243f','#2f9d4e','#ffd23c','#fff6e4']
def rosca(c,x,y,k=1,charola=True,falta=0,cereza=None):
    "rosca vista de tres cuartos. falta: angulo del hueco (rebanada que ya no esta), centrado al frente"
    c.save(); c.translate(x,y); c.scale(k,k)
    if charola: el(c,0,44,400,176); fs(c,'#e9ecf3',12); el(c,0,36,372,158); fs(c,'#ffffff',0)
    def anillo(dy=0):
        if falta: a=math.pi/2+falta/2; b=math.pi/2-falta/2+2*math.pi; c.save(); c.translate(0,dy); c.save(); c.scale(340,142); c.new_sub_path(); c.arc(0,0,1,a,b); c.restore(); c.save(); c.scale(128,46); c.arc_negative(0,0,1,b,a); c.restore(); c.close_path(); c.restore()
        else: el(c,0,dy,340,142); c.new_sub_path(); el(c,0,dy,128,46)
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD); anillo(38); fs(c,'#a55c22',12); anillo(0); fs(c,'#dd9142',0); vol(c,lambda:anillo(0),0,-10,340,.38,.32,'#6a2a05'); anillo(0); fs(c,None,12); c.set_fill_rule(C.FILL_RULE_WINDING)
    for i in range(12):
        a=i*math.pi/6+.26; 
        if falta and abs((a-math.pi/2+math.pi)%(2*math.pi)-math.pi)<falta/2+.2: continue
        c.save(); c.translate(236*math.cos(a),96*math.sin(a)-4); c.scale(1,.62); c.rotate(math.atan2(math.sin(a)*1.0,math.cos(a))); rr(c,-52,-19,104,38,19); fs(c,FR[i%4],8); c.restore()
    r=random.Random(3)
    for i in range(46): a=r.random()*6.283; q=r.uniform(.5,.93); el(c,340*q*math.cos(a),142*q*math.sin(a)-6,4,3); fs(c,'#fffaf0',0)
    if cereza is not None: luz(c,0,-112,200,'#ff2a1e',.75*cereza,'suma'); el(c,0,-112,34,31); fs(c,'#ff3a2e' if cereza>.4 else '#8a1420',10); el(c,-10,-122,9,7); fs(c,'#ffffff',0)
    c.restore()
def cuchillo(c,x,y,rot=0,k=1):
    "cuchillo de cocina; x,y = mano, la hoja apunta hacia abajo"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); p=lambda:(c.move_to(-26,20),c.line_to(-26,250),c.curve_to(-20,300,14,320,30,330),c.line_to(30,20),c.close_path()); p(); fs(c,'#dfe6f2',0); vol(c,p,0,170,150,.5,.25,'#20304a'); p(); fs(c,None,11); caja(c,-32,-110,66,136,20,'#6b3a24',11); [(el(c,0,-80+i*42,7,7),fs(c,'#e8c89a',0)) for i in range(3)]; c.restore()
def coladera(c,x,y,k=1,rot=0):
    "coladera de casco; x,y = centro del borde"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); p=lambda:(c.move_to(-132,0),c.curve_to(-128,-172,128,-172,132,0),c.close_path()); p(); fs(c,'#c3cad8',0); vol(c,p,0,-60,135,.5,.35,'#20304a')
    for i in range(3):
        for j in range(-3+i//2,4-i//2): el(c,j*36+(i%2)*18,-24-i*36,8,8); fs(c,'#4a5268',0)
    p(); fs(c,None,12); caja(c,-150,-14,300,30,14,'#aab3c6',11); c.restore()
def portada(out,l1,l2,cols,dibuja):
    "portada: rayos de un color, personaje grande y titulo de dos renglones dentro del recorte 3:4"
    import cv2
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920); c=C.Context(s); c.set_source_rgba(*rgb(cols[0])); c.paint(); c.save(); c.translate(540,1150)
    for i in range(18): c.rotate(math.pi/9); c.move_to(0,0); c.line_to(-150,1700); c.line_to(150,1700); c.close_path(); c.set_source_rgba(*rgb(cols[1])); c.fill()
    c.restore(); luz(c,540,1150,900,'#ffffff',.30,'suma'); c.save(); dibuja(c); c.restore()
    for z,y,col in((l1,480,'#ffffff'),(l2,655,'#ffd23c')):
        t=190; c.select_font_face('Lilita One'); c.set_font_size(t); w=c.text_extents(z)[2]; t=min(t,t*900/w); c.save(); c.translate(540,y); c.rotate(-.03); text(c,z,0,0,t,col,INK,34); c.restore()
    s.write_to_png('/tmp/_p.png'); cv2.imwrite(out,cv2.imread('/tmp/_p.png'),[cv2.IMWRITE_JPEG_QUALITY,94])
def voces_en(G,cache,ini):
    "como guion_voz, pero cada linea entra en el segundo indicado"
    V=guion_voz(G,cache)[0]; I=dict(ini); F={i:I[i]+len(V[i])/44100 for i in I}; return V,I,F
