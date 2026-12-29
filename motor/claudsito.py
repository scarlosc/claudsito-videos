import cairocffi as C, numpy as np, math, random, subprocess, sys, os, cv2
_sc=C.Context.scale
def _scale(self,sx=1,sy=None):      # cairo truena con escala 0 (globos que apenas nacen): nunca menos de .004
    sy=sx if sy is None else sy; f=lambda v: math.copysign(max(abs(v),.004),v); _sc(self,f(sx),f(sy))
C.Context.scale=_scale
W,H,FPS=1080,1920,30
INK='#2b1622'
SOMBRA=True   # volumen en los personajes
POST=None     # funcion(imagen,t) opcional al final de cada cuadro
def rgb(h,a=1): return (int(h[1:3],16)/255,int(h[3:5],16)/255,int(h[5:7],16)/255,a)
def cl(x,a=0,b=1): return max(a,min(b,x))
def ss(x): x=cl(x); return x*x*(3-2*x)
def rg(t,a,b): return cl((t-a)/(b-a))
def back(x):
    x=cl(x); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def mix(a,b,x): return a+(b-a)*x
def fs(c,fill,lw=11,st=INK):
    if fill:
        c.set_source_rgba(*rgb(fill))
        c.fill_preserve() if lw else c.fill()
    if lw:
        c.set_line_width(lw); c.set_source_rgba(*rgb(st)); c.stroke()
def rr(c,x,y,w,h,r):
    r=min(r,w/2,h/2); c.new_sub_path()
    c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def el(c,x,y,rx,ry):
    c.save(); c.translate(x,y); c.scale(max(rx,.01),max(ry,.01)); c.new_sub_path(); c.arc(0,0,1,0,2*math.pi); c.restore()
def line(c,pts,lw,col=INK):
    c.set_line_width(lw); c.set_source_rgba(*rgb(col)); c.move_to(*pts[0])
    if len(pts)==3: 
        a,b,d=pts; c.curve_to(a[0]+(b[0]-a[0])*.67,a[1]+(b[1]-a[1])*.67,d[0]+(b[0]-d[0])*.67,d[1]+(b[1]-d[1])*.67,*d)
    else:
        for p in pts[1:]: c.line_to(*p)
    c.stroke()
def text(c,s,x,y,size,fill='#ffffff',stroke=None,sw=0,font='Lilita One',al=.5):
    c.select_font_face(font); c.set_font_size(size)
    e=c.text_extents(s); c.move_to(x-e[0]-e[2]*al,y); c.text_path(s)
    if stroke: c.set_line_width(sw); c.set_source_rgba(*rgb(stroke)); c.stroke_preserve()
    c.set_source_rgba(*rgb(fill)); c.fill(); return e[2]
def caption(c,lines,y,p=1,size=104,fill='#ffffff',rot=0):
    if p<=0: return
    c.save(); c.translate(W/2,y+size*(len(lines)-1)*.5); c.rotate(rot); s=back(p); c.scale(s,s)
    for i,l in enumerate(lines): text(c,l,0,(i-(len(lines)-1)/2)*size*1.05+size*.35,size,fill,INK,22)
    c.restore()
def bubble(c,lines,x,y,p,tail,size=58,fill='#ffffff'):
    "x,y centre; tail=point it aims at"
    if p<=0: return
    c.select_font_face('Fredoka SemiBold'); c.set_font_size(size)
    w=max(c.text_extents(l)[2] for l in lines)+90; h=len(lines)*size*1.15+58
    c.save(); s=back(p); c.translate(*tail); c.scale(s,s); c.translate(-tail[0],-tail[1])
    dx=cl((tail[0]-x),-w/2+80,w/2-80); 
    sg=1 if tail[1]>y else -1
    for lw in (1,0):
        rr(c,x-w/2,y-h/2,w,h,48)
        c.move_to(x+dx-34,y+sg*(h/2-6)); c.line_to(*tail); c.line_to(x+dx+34,y+sg*(h/2-6)); c.close_path()
        if lw: c.set_line_width(20); c.set_source_rgba(*rgb(INK)); c.stroke()
        else: c.set_fill_rule(C.FILL_RULE_WINDING); c.set_source_rgba(*rgb(fill)); c.fill()
    rr(c,x-w/2,y-h/2,w,h,48); c.set_source_rgba(*rgb(fill)); c.fill()
    for i,l in enumerate(lines): text(c,l,x,y-h/2+29+size*(.86+1.15*i),size,INK,font='Fredoka SemiBold')
    c.restore()

def eyes(c,x,y,d,kind,look=(0,0),s=1):
    for k in (-1,1):
        ex=x+k*d
        if kind=='sleep':
            c.set_line_width(10); c.set_source_rgba(*rgb(INK)); c.new_sub_path(); c.arc(ex,y-6,22*s,.25,math.pi-.25); c.stroke()
        elif kind=='happy':
            c.set_line_width(11); c.set_source_rgba(*rgb(INK)); c.new_sub_path(); c.arc(ex,y+10,22*s,math.pi+.2,-.2); c.stroke()
        elif kind=='apretados':
            c.move_to(ex+k*22,y-22); c.line_to(ex-k*18,y); c.line_to(ex+k*22,y+22); c.set_line_width(12); c.set_source_rgba(*rgb(INK)); c.stroke()
        elif kind=='brillo':
            r=40*s; el(c,ex,y,r,r*1.12); fs(c,'#ffffff',8); el(c,ex+look[0]*5,y+3+look[1]*5,r*.76,r*.86); fs(c,'#3a1c12',0)
            el(c,ex-r*.24,y-r*.3,r*.27,r*.3); fs(c,'#ffffff',0); el(c,ex+r*.26,y+r*.3,r*.14,r*.15); fs(c,'#ffffff',0)
        elif kind=='one' and k<0:
            line(c,[(ex-22,y),(ex+22,y)],10)
        else:
            r=(36 if kind=='wide' else 29)*s
            el(c,ex,y,r,r*1.12); fs(c,'#ffffff',8)
            pr=(10 if kind=='wide' else 15)*s
            el(c,ex+look[0]*(r-pr-5),y+look[1]*(r-pr-3),pr,pr); fs(c,INK,0)
            if kind=='tired' or kind=='one':
                c.save(); el(c,ex,y,r,r*1.12); c.clip(); c.rectangle(ex-50,y-60,100,60); fs(c,'#e6c98a',8); c.restore()
def mouth(c,x,y,kind,o=1):
    if kind=='flat': line(c,[(x-20,y),(x+20,y)],10)
    elif kind=='sad': line(c,[(x-26,y+10),(x,y-14),(x+26,y+10)],10)
    elif kind=='smile': line(c,[(x-28,y-6),(x,y+26),(x+28,y-6)],10)
    elif kind=='o': el(c,x,y+4,15,20*o+3); fs(c,'#8c2233',8)
    elif kind=='open':
        c.move_to(x-42,y-10); c.line_to(x+42,y-10); c.curve_to(x+42,y+52*o,x-42,y+52*o,x-42,y-10); c.close_path(); fs(c,'#8c2233',9)
        c.save(); c.move_to(x-42,y-10); c.line_to(x+42,y-10); c.curve_to(x+42,y+52*o,x-42,y+52*o,x-42,y-10); c.clip(); el(c,x,y+34*o,24,14); fs(c,'#ff7f8a',0); c.restore()
    elif kind=='dientes':
        rr(c,x-44,y-16,88,42,18); fs(c,'#ffffff',9); line(c,[(x-40,y+5),(x+40,y+5)],6)
        for q in(-20,0,20): line(c,[(x+q,y-12),(x+q,y+22)],6)
    elif kind=='onda':
        c.move_to(x-36,y+4); c.curve_to(x-26,y-16,x-16,y-16,x-10,y+2); c.curve_to(x-4,y+18,x+6,y+18,x+12,y+2); c.curve_to(x+18,y-14,x+28,y-14,x+36,y+4); c.set_line_width(10); c.set_source_rgba(*rgb(INK)); c.stroke()
def cejas_(c,x,y,d,kind,s=1):
    "enojo, pena, alza"
    for k in(-1,1):
        a,b={'enojo':(-16,14),'pena':(12,-16),'alza':(-14,-14)}[kind]   # exterior, interior
        line(c,[(x+k*(d+30*s),y+a*s),(x+k*(d-24*s),y+b*s)],13*s)
def limb(c,a,b,d): line(c,[a,b,d],15); 
def santa(c,x,y,s=1,sw=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    c.move_to(-95,0); c.curve_to(-70,-120,0,-170,80,-150); c.curve_to(120+sw,-140,150+sw,-90,150+sw,-50); c.curve_to(120,-90,90,-80,95,0); c.close_path(); fs(c,'#e0243f',10)
    el(c,150+sw,-38,28,28); fs(c,'#ffffff',9); rr(c,-118,-24,236,54,27); fs(c,'#ffffff',10); c.restore()
def tamal(c,x,y,h=380,w=300,sq=0,rot=0,eye='open',look=(0,0),mo='smile',mop=1,hl=(-60,60),hr=(60,60),legs=60,beard=0,hat=False,shades=False,step=0,wig=0,fork=False,cejas=None,ojos=1):
    "x,y feet; hands are offsets from the shoulder"
    c.save(); c.translate(x,y); c.rotate(rot); 
    if legs:
        for k in(-1,1):
            l=max(0,step*k)*34
            line(c,[(k*55,-legs-20),(k*62,-legs*.5-l),(k*58,-8-l)],15); el(c,k*70,-8-l,34,17); fs(c,'#e0243f',9)
    c.translate(0,-legs); c.scale(1+sq*.5,1-sq)
    n=-h*.96
    for i,a in enumerate((-62,62,-34,34,0)):      # leaf tuft
        c.save(); c.translate(0,n+8); c.rotate(math.radians(a+wig*(8+3*i%5))); L=112 if a else 128
        c.move_to(-14,0); c.curve_to(-46,-L*.45,-22,-L*.8,0,-L); c.curve_to(22,-L*.8,46,-L*.45,14,0); c.close_path(); fs(c,('#9dbb5a','#9dbb5a','#c6cf72','#c6cf72','#ecd68c')[i],10); line(c,[(0,-20),(0,-L*.65)],5,'#8a7a3a'); c.restore()
    sy=-min(h*.42,h-190)
    hands=[]
    def body():
        c.move_to(0,0); c.curve_to(.42*w,0,.56*w,-.14*h,.5*w,-h*.5); c.curve_to(.46*w,-.76*h,.27*w,-.9*h,.13*w,n); c.line_to(-.13*w,n)
        c.curve_to(-.27*w,-.9*h,-.46*w,-.76*h,-.5*w,-h*.5); c.curve_to(-.56*w,-.14*h,-.42*w,0,0,0); c.close_path()
    body(); fs(c,'#ecd68c',0)
    c.save(); body(); c.clip()
    for k in(-.42,-.3,-.17,.17,.3,.42): line(c,[(k*w*.9,10),(k*w*1.12,-h*.5),(k*w*.3,n)],6,'#d2b45c')
    c.move_to(w*.6,20); c.line_to(-w*.35,20); c.curve_to(0,-h*.1,w*.25,-h*.2,w*.6,-h*.42); c.close_path(); fs(c,'#dcc06c',8,'#b8963f')
    c.restore()
    if SOMBRA:
        c.save(); body(); c.clip()
        g=C.LinearGradient(-w*.55,0,w*.55,0); g.add_color_stop_rgba(0,1,1,.9,.35); g.add_color_stop_rgba(.35,1,1,.9,0); g.add_color_stop_rgba(.6,.35,.16,.05,0); g.add_color_stop_rgba(1,.35,.16,.05,.42); c.set_source(g); c.paint()
        g=C.LinearGradient(0,-h*.55,0,0); g.add_color_stop_rgba(0,.35,.16,.05,0); g.add_color_stop_rgba(1,.35,.16,.05,.34); c.set_source(g); c.paint(); c.restore()
    body(); fs(c,None,12)
    rr(c,-.17*w,n-13,.34*w,34,15); fs(c,'#e0243f',9)
    fy=-(h-190)
    el(c,0,fy,w*.375,102); fs(c,'#fff1cc',9)
    if SOMBRA:
        c.save(); el(c,0,fy,w*.375-4,98); c.clip(); g=C.RadialGradient(-w*.12,fy-40,20,0,fy,w*.42); g.add_color_stop_rgba(0,1,1,1,.55); g.add_color_stop_rgba(.55,1,.9,.7,0); g.add_color_stop_rgba(1,.75,.4,.12,.38); c.set_source(g); c.paint(); c.restore()
    for k in(-1,1): el(c,k*80,fy+34,19,13); fs(c,'#ff9f8f',0)
    if beard>0:
        c.save(); c.translate(0,fy+38); b=back(beard); c.scale(.6+.4*b,b)
        c.move_to(-72,-8); 
        for bx,by in((-78,60),(-52,120),(-18,175),(18,175),(52,120),(78,60),(72,-8)): c.curve_to(bx-6,by-46,bx+10,by-20,bx,by)
        c.curve_to(30,14,-30,14,-72,-8); c.close_path(); fs(c,'#f4f4f4',9); c.restore()
    if shades:
        line(c,[(-108,fy-22),(108,fy-22)],11)
        for k in(-1,1): rr(c,k*48-42,fy-38,84,56,24); fs(c,INK,6); line(c,[(k*48-22,fy-20),(k*48-6,fy-28)],7,'#ffffff')
    else:
        eyes(c,0,fy-14,45,eye,look,ojos)
        if cejas: cejas_(c,0,fy-66,45,cejas)
    mouth(c,0,fy+42,mo,mop)
    if hat: santa(c,0,n-4,1.0,wig*10)
    for k,hd in((-1,hl),(1,hr)):
        a=(k*w*.47,sy); d=(a[0]+hd[0],a[1]+hd[1]); m=((a[0]+d[0])/2+k*22,(a[1]+d[1])/2+18)
        if fork and k>0:
            line(c,[(d[0],d[1]+50),(d[0],d[1]-90)],12,'#6f7d8c'); 
            for q in(-18,0,18): line(c,[(d[0]+q,d[1]-85),(d[0]+q,d[1]-135)],9,'#6f7d8c')
            line(c,[(d[0]-18,d[1]-87),(d[0]+18,d[1]-87)],9,'#6f7d8c')
        limb(c,a,m,d); el(c,d[0],d[1],19,19); fs(c,'#fff1cc',9)
    c.restore()
def concha(c,x,y,sq=0,rot=0,mo='open',mop=1,hl=(-50,40),hr=(70,-60),step=0,look=(.6,-.3),hat=False,cejas=None):
    c.save(); c.translate(x,y); c.rotate(rot)
    for k in(-1,1):
        l=max(0,step*k)*34; line(c,[(k*60,-80),(k*66,-40-l),(k*62,-8-l)],15); el(c,k*74,-8-l,34,17); fs(c,'#7a2bbf',9)
    c.translate(0,-55); c.scale(1+sq*.5,1-sq)
    def dome(): 
        c.move_to(-175,-40); c.curve_to(-190,-330,190,-330,175,-40); c.curve_to(170,10,-170,10,-175,-40); c.close_path()
    dome(); fs(c,'#d98f45',0); c.save(); dome(); c.clip()
    c.save(); c.translate(0,-28); c.scale(1.02,1); c.move_to(-160,-60); c.curve_to(-160,-290,160,-290,160,-60)
    for i in range(6): c.curve_to(160-i*53-8,-20,160-i*53-45,-20,160-(i+1)*53.3,-60)
    c.close_path(); fs(c,'#ff8fc0',8,'#d65594'); c.restore()
    for k in(-2,-1,0,1,2): line(c,[(0,-262),(k*52,-200),(k*66,-90)],8,'#d65594')
    c.restore()
    if SOMBRA:
        c.save(); dome(); c.clip(); g=C.RadialGradient(-70,-230,10,0,-130,235); g.add_color_stop_rgba(0,1,1,1,.38); g.add_color_stop_rgba(.45,1,1,1,0); g.add_color_stop_rgba(.6,.3,.05,.1,0); g.add_color_stop_rgba(1,.3,.05,.1,.42); c.set_source(g); c.paint(); c.restore()
    dome(); fs(c,None,12)
    el(c,0,-130,112,74); fs(c,'#f2bd7c',0)
    if cejas: cejas_(c,0,-206,50,cejas)
    for k in(-1,1):
        el(c,k*50,-150,43,40); fs(c,'#ffffff',10,'#7a2bbf'); el(c,k*50+look[0]*16,-150+look[1]*14,14,15); fs(c,INK,0)
        line(c,[(k*176,-70),(k*180,-44)],7); el(c,k*181,-26,17,20); fs(c,'#ffc93c',8)
    mouth(c,0,-92,mo,mop)
    for bx,by in((-60,-265),(0,-290),(60,-265)): el(c,bx,by,40,34); fs(c,'#5a2a1a',10)
    if hat: santa(c,0,-300,.8)
    for k,hd in((-1,hl),(1,hr)):
        a=(k*172,-90); d=(a[0]+hd[0],a[1]+hd[1]); limb(c,a,((a[0]+d[0])/2+k*24,(a[1]+d[1])/2+16),d); el(c,*d,19,19); fs(c,'#f2bd7c',9)
    c.restore()
def jarrito(c,x,y,sq=0,rot=0,eye='open',look=(0,0),mo='flat',mop=1,hl=(-60,40),hr=(60,40),step=0,hat=False):
    c.save(); c.translate(x,y); c.rotate(rot)
    for k in(-1,1):
        l=max(0,step*k)*34; line(c,[(k*55,-80),(k*60,-40-l),(k*56,-8-l)],15); el(c,k*68,-8-l,34,17); fs(c,'#17324d',9)
    c.translate(0,-55); c.scale(1+sq*.5,1-sq)
    c.new_sub_path(); c.arc(-140,-150,52,0,2*math.pi); c.set_line_width(40); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(18); c.set_source_rgba(*rgb('#b4491f')); c.stroke()
    def b(): c.move_to(-90,0); c.curve_to(-190,-60,-170,-200,-105,-250); c.line_to(-118,-310); c.line_to(118,-310); c.line_to(105,-250); c.curve_to(170,-200,190,-60,90,0); c.close_path()
    b(); fs(c,'#cf5f2b',12); c.save(); b(); c.clip()
    line(c,[(-200,-250),(0,-232),(200,-250)],16,'#ffe9c4'); 
    for i in range(-4,5): el(c,i*42,-30,12,12); fs(c,'#ffe9c4',0)
    c.restore(); el(c,0,-310,118,24); fs(c,'#7b1f3a',11)
    eyes(c,0,-170,44,eye,look); mouth(c,0,-92,mo,mop)
    c.move_to(0,-128); c.curve_to(40,-150,80,-120,98,-138); c.curve_to(88,-88,30,-92,0,-112); c.curve_to(-30,-92,-88,-88,-98,-138); c.curve_to(-80,-120,-40,-150,0,-128); fs(c,INK,4)
    if hat: santa(c,0,-318,.85)
    for k,hd in((-1,hl),(1,hr)):
        a=(k*155,-110); d=(a[0]+hd[0],a[1]+hd[1]); limb(c,a,((a[0]+d[0])/2+k*24,(a[1]+d[1])/2+16),d); el(c,*d,19,19); fs(c,'#cf5f2b',9)
    c.restore()

def bg(c,a,floor=None,fy=1500):
    c.set_source_rgba(*rgb(a)); c.paint()
    if floor: c.rectangle(-60,fy,W+120,H); fs(c,floor,0); line(c,[(-60,fy),(W+60,fy)],11)
def picado(c,y,t,cols=('#ff3d7f','#ffc93c','#19b5a5','#ffffff','#7a3fe0'),hole='#00000000'):
    n=6; w=W/n
    line(c,[(-20,y),(W/2,y+44),(W+20,y)],7)
    for i in range(n):
        x=i*w+w/2; yy=y+22*(1-((x-W/2)/(W/2))**2); c.save(); c.translate(x,yy); c.rotate(.05*math.sin(t*3+i))
        c.rectangle(-w*.42,0,w*.84,104)
        for k in range(4): 
            c.move_to(-w*.42+k*w*.21,104); c.line_to(-w*.42+(k+.5)*w*.21,130); c.line_to(-w*.42+(k+1)*w*.21,104); c.close_path()
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
        for a in range(8): el(c,30*math.cos(a*math.pi/4),52+30*math.sin(a*math.pi/4),8,8)
        el(c,0,52,13,13)
        for k in(-1,1): 
            for q in(20,84): el(c,k*56,q,8,8)
        fs(c,cols[i%5],0); c.set_fill_rule(C.FILL_RULE_WINDING); c.restore()
def pot(c,x,y,sh=0):
    c.save(); c.translate(x+sh,y)
    for k in(-1,1): rr(c,k*330-50,-300,100,70,30); fs(c,None,34); rr(c,k*330-50,-300,100,70,30); fs(c,None,14,'#8fa3b5')
    c.move_to(-320,-380); c.line_to(-300,-30); c.curve_to(-296,10,296,10,300,-30); c.line_to(320,-380); c.close_path(); fs(c,'#b9cad8',12)
    c.move_to(-270,-340); c.line_to(-255,-50); c.line_to(-205,-30); c.line_to(-215,-340); c.close_path(); fs(c,'#e4eef5',0)
    line(c,[(-306,-130),(306,-130)],7,'#8fa3b5'); rr(c,-345,-410,690,56,26); fs(c,'#d6e2ec',12); c.restore()
def steam(c,x,y,t,n=4):
    for i in range(n):
        p=(t*.45+i/n)%1; r=18+46*p; el(c,x+(i-(n-1)/2)*150+26*math.sin(p*7+i),y-300*p,r,r); c.set_source_rgba(1,1,1,.42*math.sin(p*math.pi)); c.fill()

# --- loading bar -------------------------------------------------
def bar(c,t,p,label='CARGANDO',puntos=True,dy=0,dx=0,fill='#e0243f',light=True):
    x,y,w,h=90+dx,232+dy,900,78
    c.save(); text(c,label+('' if not puntos else '.'*(int(t*2.5)%4)),x+4,y-26,58,'#ffffff',INK,16,al=0)
    text(c,f'{int(p+1e-6)}%',x+w,y-22,92,'#ffc93c',INK,18,al=1)
    rr(c,x,y,w,h,39); fs(c,'#ffffff',13)
    fw=max(0,(w-20)*min(p,100)/100)
    if fw>4:
        c.save(); rr(c,x+10,y+10,w-20,h-20,29); c.clip(); c.rectangle(x+10,y,fw,h); c.clip()
        c.rectangle(x,y,w,h); fs(c,fill,0)
        o=(t*60)%72
        for i in range(-2,16): X=x+i*72+o; c.move_to(X,y+h); c.line_to(X+36,y+h); c.line_to(X+76,y); c.line_to(X+40,y); c.close_path()
        c.set_source_rgba(1,1,1,.42); c.fill(); c.restore()
        if p<99.5: line(c,[(x+10+fw,y+10),(x+10+fw,y+h-10)],7)
    c.restore()

def conf(c,x,y,r,col,s): c.save(); c.translate(x,y); c.rotate(r); c.scale(1,abs(math.cos(r*1.7))*.8+.2); c.rectangle(-s/2,-s/3,s,s*.66); fs(c,col,0); c.restore()

def wipe(c,t,cortes,cols=('#ff3d7f','#ffc93c','#19b5a5')):
    "banda inclinada de transicion centrada en cada corte (segundos)"
    for k,e in enumerate(cortes):
        d=(t-e)*FPS
        if -6<=d<6: x=mix(-1500,1500,(d+6)/12); c.move_to(x-560,H+20); c.line_to(x+1240,H+20); c.line_to(x+1640,-20); c.line_to(x-160,-20); c.close_path(); c.set_source_rgba(*rgb(cols[k%len(cols)])); c.fill()
def lienzo(w=W,h=H):
    s=C.ImageSurface(C.FORMAT_RGB24,w,h); c=C.Context(s); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND); return s,c
def shot(frame,t):
    s,c=lienzo(); frame(c,t); s.flush()
    im=cv2.cvtColor(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
    return POST(im,t) if POST else im
def hoja(frame,ts,out,cols=5):
    "hoja de contacto para revisar cuadros"
    ims=[cv2.resize(shot(frame,t),(432,768),interpolation=cv2.INTER_AREA) for t in ts]
    while len(ims)%cols: ims.append(ims[0]*0)
    cv2.imwrite(out,cv2.cvtColor(np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),cv2.COLOR_RGB2BGR))
def render(frame,a,b,out):
    T=out[:-4]+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',T],stdin=subprocess.PIPE)
    for n in range(round(a*30),round(b*30)): p.stdin.write(shot(frame,n/30+1e-6).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(T,out)
def video(frame,cortes,wav,out):
    "render por escenas en 2 procesos, une y agrega audio; cortes=[0,...,fin]. SIGUE=1 aprovecha las escenas que ya quedaron hechas"
    from multiprocessing import Process,Value
    seg=list(zip(cortes,cortes[1:])); d=os.path.dirname(os.path.abspath(out)); b_=os.path.basename(out)[:-4]; fs_=[f'{d}/_{b_}_{i}.mp4' for i in range(len(seg))]; sig=Value('i',0)
    falta=[i for i in sorted(range(len(seg)),key=lambda i:seg[i][0]-seg[i][1]) if not(os.environ.get('SIGUE')=='1' and os.path.exists(fs_[i]))]
    def work():
        while 1:
            with sig.get_lock(): n=sig.value; sig.value+=1
            if n>=len(falta): return
            render(frame,*seg[falta[n]],fs_[falta[n]])
    ps=[Process(target=work) for _ in(0,1)]; [p.start() for p in ps]; [p.join() for p in ps]; assert all(p.exitcode==0 for p in ps)
    L=d+f'/_{b_}_l.txt'; open(L,'w').write(''.join(f"file '{f}'\n" for f in fs_))
    subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',L,'-i',wav,'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','44100','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out])
    for f in fs_+[L]: os.remove(f)
