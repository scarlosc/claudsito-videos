"El recalentado, dia 1"
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../../motor')
from claudsito import *
import sonido as s
CT=[0,4,8,12,16,22,26,32,37]
def toper(c,x,y,w,h,col,lid='#ffffff'):
    "x centro, y base"
    rr(c,x-w/2,y-h,w,h,16); fs(c,col,10); rr(c,x-w/2-8,y-h-14,w+16,26,11); fs(c,lid,9)
def refri(c,op,t=0,primo=False):
    x,y,w,h=400,640,460,1000
    rr(c,x,y,w,h,40); fs(c,'#f3f7fb',14)
    if op>.03:
        rr(c,x+28,y+30,w-56,h-70,22); fs(c,'#fff3b8',10)
        P=['#ff7a4d','#7be05a','#ff8bd0','#3cc8ff','#ffc93c','#a77bff']
        for r,yy in enumerate((880,1110,1340,1595)):
            if r<3: line(c,[(x+32,yy+6),(x+w-32,yy+6)],9,'#8fa3b5')
            if primo and r==1: continue
            for i,(dx,ww,hh) in enumerate(((98,128,62),(240,134,80),(374,112,56))): toper(c,x+dx,yy,ww,hh,P[(i+r*2)%6])
            for i,(dx,ww,hh) in enumerate(((98,112,48),(240,108,44),(374,100,60))): toper(c,x+dx,yy-(62,80,56)[i]-16,ww,hh,P[(i+r*2+3)%6])
        if op>.5: rr(c,x+w-6,y+10,190*(2*op-1),h-20,26); fs(c,'#dbe5ee',12)
    if op<.5: 
        dw=w*(1-2*op); rr(c,x+w-dw,y,dw,h,40); fs(c,'#f3f7fb',14)
        if op<.2: line(c,[(x+w-dw+45,1010),(x+w-dw+45,1200)],20); line(c,[(x+w-dw+6,930),(x+w-6,930)],9); rr(c,x+w-150,1000,90,90,8); fs(c,'#ffc93c',7); rr(c,x+w-220,1110,80,100,8); fs(c,'#ff8bd0',7)
def mesa(c):
    c.rectangle(-30,1560,W+60,500); fs(c,'#19a99a',12)
    for i in range(9): c.move_to(i*135-60,1560); c.line_to(i*135+7,1640); c.line_to(i*135+75,1560); c.close_path(); fs(c,'#ffc93c',9)
def e0(c,t):
    bg(c,'#33407f','#1f2a5c',1600); refri(c,0)
    x=mix(-160,250,ss(rg(t,.3,2.6))); st=math.sin(t*11)*(t<2.6)
    tamal(c,x,1700,h=400,step=st,rot=.04*st,eye='open' if t<2.7 else 'wide',look=(.9,-.1),mo='flat' if t<2.7 else 'open',mop=.7,hat=True,hl=(-20,50),hr=(50,-20))
    caption(c,['Recalentado:','día 1'],440,rg(t,0,.3)+.001,124,'#ffc93c')
def e1(c,t):
    op=back(rg(t,.15,.6)); bg(c,'#33407f','#1f2a5c',1600)
    if t>.3:
        c.save(); c.translate(630,1100); c.rotate(t*.25)
        for i in range(10): c.rotate(math.pi/5); c.move_to(0,0); c.line_to(-170,1500); c.line_to(170,1500); c.close_path(); c.set_source_rgba(1,.9,.5,.16); c.fill()
        c.restore()
    refri(c,min(1,op),t); j=abs(math.sin(t*9))*30*(t>1.2)
    tamal(c,210,1700-j,h=400,eye='wide',look=(.9,-.4),mo='open',mop=1,hat=True,hl=(-50,-80),hr=(40,-90))
    bubble(c,['¡Hay comida','para 3 meses!'],300,560,rg(t,1.2,1.45),(225,1080),70)
def sorpresa(c,t,tipo):
    helado=tipo=='h'; bg(c,'#ff7a4d' if helado else '#7a5cd6'); op=back(rg(t,1.55,1.8)); sad=t>1.9
    tamal(c,330,1700,legs=0,h=500,eye='wide' if not sad else 'tired',look=(.8,.4),mo='open' if not sad else 'sad',hat=True,hl=(-60,-60) if not sad else (-40,60),hr=(70,-50) if not sad else (50,40),sq=.05*math.sin(t*16)*(not sad))
    mesa(c); X,Y=760,1650
    if t>1.55:
        if helado:
            el(c,X,Y-250,152,46); fs(c,'#5b2a1c',11)
            for i in range(9): el(c,X-110+i*27,Y-262+(i*37)%26,17,12); fs(c,'#8a4632',6)
        else:
            for i,k in enumerate(('#e0243f','#3cc8ff','#ffc93c','#7be05a')):
                x=X-105+i*70; rr(c,x-26,Y-300-(i%2)*24,52,120,8); fs(c,k,9)
                for q in range(3): line(c,[(x-22,Y-275-(i%2)*24+q*18),(x+22,Y-283-(i%2)*24+q*18)],4)
            line(c,[(X+130,Y-200),(X+165,Y-340)],8,'#dfe6ee')
    if helado:
        c.move_to(X-165,Y-250); c.line_to(X-130,Y); c.line_to(X+130,Y); c.line_to(X+165,Y-250); c.close_path(); fs(c,'#ffd9e8',13)
        text(c,'HELADO',X,Y-110,72,'#e0243f',d_ink,12)
    else:
        rr(c,X-175,Y-200,350,200,26); fs(c,'#2456b8',13); text(c,'GALLETAS',X,Y-78,66,'#ffc93c',d_ink,12)
    c.save(); c.translate(X+130*op,Y-(255 if helado else 205)-260*op); c.rotate(.5*op); rr(c,-180,-30,360,46,20); fs(c,'#ff8fc0' if helado else '#3f78e0',12); c.restore()
    if t<1.55: bubble(c,['¡¡Helado!!' if helado else '¡¡Galletas!!'],420,900,rg(t,.2,.45),(340,1070),88)
    else: caption(c,['Frijoles.' if helado else 'Hilos.'],760,rg(t,1.7,1.9),170,'#ffc93c',-.03)
d_ink=INK
def e2(c,t): sorpresa(c,t,'h')
def e3(c,t): sorpresa(c,t,'g')
def romeritos(c,x,y,n=1):
    c.save(); c.translate(x,y); c.scale(.82,.82); c.translate(-x,-y)
    el(c,x,y,210,42); fs(c,'#ffffff',11)
    for k in range(n):
        yy=y-14-k*46; w=165*(1-k/(n+3)); 
        el(c,x,yy,w,36); fs(c,'#3f7a35',10)
        for i in range(5): el(c,x-w*.65+i*w*.32,yy-10+(i*7)%13,15,10); fs(c,('#e58a4a','#f4e2b8')[i%2],6)
    c.restore()
def e4(c,t):
    k=min(2,int(t/2)); u=t-2*k; bg(c,('#ffc02e','#ff7a4d','#33407f')[k]); picado(c,410,t)
    ch=abs(math.sin(u*14))*(u<1.5)
    tamal(c,540,1700,legs=0,h=500,w=300+k*50,eye=('happy','open','tired')[k],look=(0,.8),mo='open' if u<1.5 and k<2 else ('smile','flat','sad')[k],mop=.3+.6*ch,hat=k==0,hl=(-70,40),hr=(75,0-40*ch),fork=True)
    mesa(c); romeritos(c,540,1640)
    caption(c,[('Desayuno:','Comida:','Cena:')[k],'romeritos'],800,rg(u,0,.22)+.001,140,'#ffffff' if k!=0 else '#ffffff')
def e5(c,t):
    bg(c,'#ffc02e','#a63d6e',1600); n=1 if t<2 else min(12,1+int((t-2)*9))
    concha(c,235,1690,mo='open' if t<1.2 or t>2 else 'smile',mop=.35+.6*abs(math.sin(t*13)),hr=(90,-40-40*abs(math.sin(t*16))*(t>2)),look=(.7,-.2))
    tamal(c,835,1690,h=400,w=390,eye='tired' if t<2 else 'wide',look=(-.8,.1) if t<2 else (-.6,-.8),mo='flat' if t<1.2 else ('o' if t>2 else 'smile'),hl=(-90,20),hr=(50,60))
    romeritos(c,530,1500,n)
    if t<1.25: bubble(c,['¿Te sirvo','más, mijo?'],300,1040,rg(t,.12,.35),(270,1320),76)
    elif t<2.05: bubble(c,['No, gra…'],760,980,rg(t,1.25,1.4),(790,1170),76)
    else: bubble(c,['¡Ándale,','un poquito!'],290,800,rg(t,2.05,2.25),(250,1320),76,'#ffe9f3')
def e6(c,t):
    dr=t>3.0; z=1+.42*ss(rg(t,3.0,3.5)); c.save()
    if dr: c.translate(540,1690); c.scale(z*.8,z*.8); c.translate(-520,-1690)
    bg(c,'#19a99a' if not dr else '#3a0d1e','#0e7468' if not dr else '#1c050e',1600)
    if dr and (t<3.12 or 3.25<t<3.33): c.set_source_rgba(1,1,1,.85); c.paint()
    n=min(8,int(rg(t,.3,2.2)*8.99)) if not dr else 3; P=['#ff7a4d','#7be05a','#ff8bd0','#3cc8ff','#ffc93c','#a77bff']; w=.012*math.sin(t*6)
    concha(c,265,1690,mo='open' if t<2.4 or 3.1<t<4.9 else 'smile',mop=.35+.6*abs(math.sin(t*13)),hr=(90,-60),look=(.8,-.1) if not dr else (.95,.0))
    tamal(c,790,1690,h=400,eye='wide' if t>1 else 'open',look=(-.2,-1) if not dr else (-.9,.1),mo='o' if not dr else 'sad',hl=(-10,-190),hr=(10,-190))
    c.save(); c.translate(790,1185 if n else 1185); c.rotate(w*3)
    for i in range(n): toper(c,16*math.sin(i*2.1+t*3)*i*.2,-i*78,240-i*8,58,P[i%6])
    c.restore()
    if not dr: bubble(c,['Llévate tu','itacate'],290,1020,rg(t,.12,.35),(265,1320),80)
    c.restore()
    if dr: caption(c,['PERO ME','REGRESAS','EL TÓPER'],620,rg(t,3.15,3.4),165,'#ffc93c',.012*math.sin(t*38)*(t<4))
def e7(c,t):
    bg(c,'#33407f','#1f2a5c',1600); op=min(1,back(rg(t,.7,1.1))) if t<4 else max(0,1-rg(t,4,4.2)); refri(c,op,t,primo=True)
    if op>.6:
        primo(c,t)
    tamal(c,205,1700,h=400,w=340,eye='open' if t<1.2 else 'wide',look=(.9,-.3),mo='flat' if t<1.2 else 'o',hl=(-30,60),hr=(50,-10))
    if 1.4<t<2.6: bubble(c,['¿Primo?'],270,900,rg(t,1.4,1.6),(215,1080),92)
    if 2.6<t<4: bubble(c,['Cierra,','hace frío'],330,590,rg(t,2.6,2.8),(560,935),80,'#d9f3ff')
    if t>4.15: caption(c,['Mañana: día 2'],520,rg(t,4.15,4.4),124,'#ffc93c')
def primo(c,t):
    c.save(); c.translate(630,1114); c.scale(.5,.5); tamal(c,0,0,h=330,legs=0,eye='sleep' if t<2.55 else 'tired',look=(-.8,0),mo='flat' if t<2.6 or t>3.6 else 'open',mop=.3+.5*abs(math.sin(t*13)),hl=(20,30),hr=(-20,30),rot=.02*math.sin(t*40)); 
    c.restore()
ES=[e0,e1,e2,e3,e4,e5,e6,e7]
RES=[(0,100),(16,100),(18,99),(20,98),(22,97),(24,100),(26,120),(28.3,180),(40,180)]
def frame(c,t):
    i=max(k for k in range(len(ES)) if CT[k]<=t); u=t-CT[i]; c.save()
    z=1+.05*(1-ss(u/.35)) if i not in(1,7) else 1; c.translate(540,1100); c.scale(z,z); c.translate(-540,-1100); ES[i](c,u); c.restore()
    p=[q for a,q in RES if a<=t][-1]; bar(c,t,p,'COMIDA RESTANTE',puntos=False,fill='#1fae5d' if p<=100 else '#e0243f')
    wipe(c,t,[8,12,16,22,26,32])
def audio(out):
    m=s.Mezcla(37)
    for i,n in enumerate((57,None,60,None,64,63,62,None,57,None,60,None,64,None)): 
        if n: m.m(.3+i*.22,s.mar(n),.3); m.m(.3+i*.22,s.tuba(n-24,.15),.2)
    for i in range(10): m.e(.35+i*.23,s.noise(.05,600,'low',60),.5)
    m.e(4.15,s.noise(.12,1800,'low',30),.7)
    for k,n in enumerate((60,64,67,72,76,79,84)): m.m(4.35+k*.05,s.box(n,3),.13)
    m.voz(5.25,1.2,250,up=.2)
    # cumbia original en la menor
    A=[(69,1),(72,.5),(76,.5),(74,1),(72,1),(71,.5),(72,.5),(74,1),(71,1),(None,1),(72,1),(71,.5),(69,.5),(68,1),(71,1),(69,2),(None,2)]
    B=[(76,.5),(76,.5),(77,.5),(76,.5),(74,1),(72,1),(74,.5),(74,.5),(76,.5),(74,.5),(72,1),(71,1),(72,.5),(71,.5),(69,.5),(68,.5),(71,1),(64,1),(69,3),(None,1)]
    R=[(57,'m'),(50,'m'),(52,''),(57,'m')]
    m.cumbia(8,18,R); m.melodia(8,.25,A+A,s.acord,.16); m.melodia(16,.25,B+A[:12],s.acord,.18)
    for b in(8,12):
        m.voz(b+.2,.7,250,.4,.5); m.e(b+1.55,s.box(88,.6),.3)
        for k,(n,d) in enumerate(((58,.28),(57,.28),(56,.28),(55,.8))): m.e(b+2.0+k*.3,s.brass(n,d),.11)
        m.mus[int((b+1.7)*s.S):int((b+3.3)*s.S)]*=.25
    for k in range(3):
        for j in range(4): m.e(16.15+2*k+j*.3,s.noise(.07,[700,2500],'band',35),.55)
    m.e(21.0,s.sl(130,70,.5,'saw'),.16)
    m.voz(22.15,1.0,390,up=.2); m.voz(23.25,.5,250); m.voz(24.05,.9,390,.42,.3)
    for j in range(12): m.e(24.05+j*.11,s.noise(.08,900,'low',40),.6); m.e(24.05+j*.11,s.mar(60+j),.2)
    m.voz(26.15,1.0,390,up=.1); m.cumbia(26,3,R)
    for j in range(8): m.e(26.45+j*.21,s.mar(64+j*2),.3); m.e(26.45+j*.21,s.noise(.05,1500,'low',50),.5)
    t=s.T(2.6); m.e(29.0,s.noise(2.6,220,'low',1.5),1.6); m.e(29.0,s.noise(.25,1500,'high',18),.5)
    for n in(33,40,45,48): m.e(29.15,s.brass(n+12,1.6),.10)
    m.voz(29.2,1.6,200,.5,-.1)
    for i,n in enumerate((57,60,64,63)): m.m(32.2+i*.12,s.mar(n),.25)
    m.e(32.72,s.noise(.12,1800,'low',30),.7)
    for k,n in enumerate((72,76,79)): m.m(32.9+k*.05,s.box(n,2),.12)
    m.voz(33.45,.4,250,.4,.5); m.voz(34.65,.8,300,.36,-.2); m.e(36.15,s.noise(.15,400,'low',25),1.4)
    for k,n in enumerate((69,72,76,81)): m.m(36.25+k*.08,s.mar(n),.3)
    for e in(8,12,16,22,26,32): m.corte(e)
    m.guarda(out)
if __name__=='__main__':
    if sys.argv[1]=='hoja': hoja(frame,[float(x) for x in sys.argv[3:]],sys.argv[2])
    else: audio('/tmp/a.wav'); video(frame,CT,'/tmp/a.wav',sys.argv[1])
