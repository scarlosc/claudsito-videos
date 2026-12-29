"python3 episodios/largo-otra-vez-enero/video.py salida.mp4 | hoja out.png .5 | hoja out.png t1 t2 | audio x"
import sys,os,pickle; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
from largo import *
from guion import G
import datetime
V=pickle.load(open('/tmp/voz_l1.pkl','rb')); I={}; F={}; t_=.12
for i,q,x,p in G: I[i]=t_; F[i]=t_+len(V[i])/44100; t_=F[i]+p
FIN=math.ceil(t_*30)/30; SUB=trozos(G,I,F)
AZ=random.Random(77)
def fecha(n): d=datetime.date(2026,1,1)+datetime.timedelta(days=n); return d.month-1,d.day,d.weekday()
def gris(c,a): c.save(); c.set_operator(C.OPERATOR_HSL_SATURATION); c.set_source_rgba(.5,.5,.5,a); c.paint(); c.restore()
def flash(c,a,col='#ffffff'):
    if a>0: c.save(); c.identity_matrix(); c.set_source_rgba(*rgb(col,a)); c.paint(); c.restore()
def parp(t,cada=2.7,des=.0): return 'happy' if ((t+des)%cada)<.11 else 'open'
# ---- 1. el año se regresa
HJ=[(AZ.uniform(0,6.28),AZ.uniform(.75,1.35),AZ.uniform(0,1),AZ.randrange(365),AZ.uniform(-3,3),AZ.uniform(2,6)) for _ in range(74)]
def tunel(c,t,vel=.62):
    flz(c,'vacio'); 
    c.save(); c.translate(960,470); c.rotate(-t*.9)
    for i in range(22): c.rotate(2*math.pi/22); c.move_to(0,0); c.line_to(-60,1700); c.line_to(60,1700); c.close_path(); c.set_source_rgba(*rgb(('#ff7a2f','#e0488f','#5fd0ff')[i%3],.16)); c.fill()
    c.restore(); luz(c,960,470,520,'#fff0c0',.75,'suma')
    L=[]
    for a,rr_,z0,n,sp,vv in HJ:
        z=1-((z0+t*vel)%1); L.append((z,a,rr_,n,sp,vv))
    for z,a,rr_,n,sp,vv in sorted(L):                     # z chico = lejos; las hojas se van hacia el fondo
        e=z**1.7; R=1500*rr_*e; an=a-t*1.5-(1-z)*3.2; x,y=960+R*math.cos(an),470+R*.72*math.sin(an); m,d,_=fecha(n); hojita(c,x,y,.12+1.75*e,sp+t*sp,m,d,al=min(1,(1-z)*9)*min(1,z*5),volteo=math.cos(t*vv+a))
def p1(c,t,u,p):
    c.save(); cam(c,1.0+.10*p,960,500,rot=.05*math.sin(t*2.4)); tunel(c,t+.4)
    for j,(f,a0,s) in enumerate(((lambda: balon(c,0,0,92,t*4),.4,1),(lambda: paraguas(c,0,0,.8,t*3),2.5,1),(lambda: celular(c,0,0,.26,t*4,pant_fecha()),4.0,1),(lambda: copa(c,0,60,.55),5.3,1))):
        z=.62+.1*math.sin(t*2+j); an=a0-t*1.7; c.save(); c.translate(960+640*z*math.cos(an)*1.35,470+520*z*math.sin(an)); c.rotate(math.sin(t*3+j)*.6); f(); c.restore()
    s=t*9; persona(c,960+18*math.sin(t*7),1075+14*math.sin(t*5),1.42,TU,eye='wide',ojos=1.12,look=(.5*math.sin(t*6),-.3),mo='open',mop=1.35,cejas='pena',hl=(-150+26*math.sin(s),-120+40*math.cos(s)),hr=(150-26*math.cos(s),-130+40*math.sin(s)),rot=.10*math.sin(t*4.4),viento=40*math.sin(t*15),step=math.sin(t*14)); c.restore()
    m=11-int(min(11,p*12.4)); k=1+.18*max(0,1-((p*12.4)%1)*3); c.save(); c.translate(960,128); c.scale(k,k); text(c,MES[m]+' 2026',0,44,130,'#ffd23c','#12060f',30); c.restore(); vin(c,a=.6)
# ---- 2. los cuetes vuelven a su caja
CU=[(AZ.uniform(0,6.28),AZ.uniform(.45,1),AZ.choice(['#ffd23c','#ff4f7a','#5fd0ff','#ffffff'])) for _ in range(120)]
def p2(c,t,u,p):
    cam(c,1.06-.06*p,960,560); flz(c,'noche'); q=1-ss(rg(p,0,.52))
    for (cx,cy,R,dl) in ((960,330,430,0),(480,240,250,.05),(1470,260,270,.09)):
        qq=1-ss(rg(p,dl,.50+dl)); luz(c,cx,cy,R*1.5,'#ffb0d0',.5*qq,'suma')
        if qq>.02:
            for a,r_,col in CU[:120 if R>400 else 60]: r0,r1=R*r_*qq,R*r_*max(0,qq-.16); line(c,[(cx+r0*math.cos(a),cy+r0*math.sin(a)+60*qq*qq),(cx+r1*math.cos(a),cy+r1*math.sin(a)+50*qq*qq)],8 if R>400 else 6,col)
    for (cx,cy,dl) in ((960,330,0),(480,240,.05),(1470,260,.09)):
        b=rg(p,.50+dl,.86+dl*.6)
        if 0<b<1: e=b*b; x=mix(cx,960,e); y=mix(cy,850,e); line(c,[(mix(cx,960,max(0,e-.16)),mix(cy,850,max(0,e-.16))),(x,y)],14,'#ffd98a'); caja(c,x-17,y-34,34,70,8,'#e0243f',8); luz(c,x,y-30,140,'#ffd070',.8,'suma')
    sh=6*tem(t,1)*(p>.8); caja(c,760+sh,800,400,230,14,'#d8483a',14); text(c,'CUETES',960+sh,945,92,'#ffffff',INK,16); h=back(rg(p,.88,.99)); c.save(); c.translate(752+sh,802); c.rotate(-1.9*(1-h)); caja(c,-6,-40,428,48,10,'#ffc93c',13); c.restore(); vin(c)
# ---- 3. las uvas vuelven al plato
def uva(c,x,y,r): p=lambda: el(c,x,y,r,r*1.06); p(); fs(c,'#8fce4a',0); vol(c,p,x,y,r,.6,.4,'#1d4a10'); p(); fs(c,None,8)
def p3(c,t,u,p):
    cam(c,1+.05*p,960,540); flz(c,'sala',7); luz(c,960,500,900,'#ffd9a0',.35,'suma'); persona(c,650,1500,2.35,TU,eye='wide',ojos=1.1,look=(.75,.5),mo='o',mop=1.15+.5*abs(math.sin(u*18)),cejas='alza',hl=(-30,150),hr=(50,150),piernas=False)
    caja(c,LX,1000,LW,300,0,'#8f3b3f',14); el(c,1440,985,300,62); fs(c,'#ffffff',13); el(c,1440,978,210,38); fs(c,'#e8e4f2',7)
    for i in range(12):
        b=rg(u,.02+i*.075,.42+i*.075); X,Y=1440+((i%5)-2)*72+(36 if i>4 else 0),962-(i//5)*56
        if b<=0: continue
        x=mix(655,X,b); y=mix(425,Y,b)-330*4*b*(1-b)*.6; uva(c,x,y,40)
    vin(c,a=.55)
# ---- 4. despiertas
def p4(c,t,u,p):
    a=ss(rg(u,.10,.34)); cam(c,1.28-.14*ss(p),800,480,rot=-.03+.03*p); flz(c,'cuarto',3); cama(c,140,1080,1.55); b=.012*math.sin(t*3)
    persona(c,610,830,1.55,TU,sentado=True,piernas=False,eye='sleep' if u<.12 else 'wide',ojos=1+.12*a,mo='flat' if u<.12 else 'o',mop=1.1,cejas=None if u<.12 else 'alza',look=(.5*math.sin(u*7),.1),hl=(-60,140),hr=(70,140),rot=mix(-.25,0,back(a))+b,viento=14*math.sin(t*9)*(1-a)); cobija(c,140,1080,1.55); polvo(c,t,30,'#ffd9a0',.5); luz(c,1500,250,900,'#ffb070',.28,'suma'); vin(c); flash(c,1-rg(u,0,.22))
def p5(c,t,u,p):
    r=ss(rg(p,.45,.62)); cam(c,1.0+.10*p+.05*r,960,540); flz(c,'cuarto',14); luz(c,960,540,760,'#c08aff',.4,'suma'); x=6*tem(t,.6)*r
    celular(c,960+x,590+8*math.sin(t*2),1.18,.03*math.sin(t*1.7),pant_fecha(res=back(r)))
    for q in(-1,1): 
        el(c,960+q*245+x,760,64,58); fs(c,TU['piel'],14); [ (el(c,960+q*226+x,650+i*58,36,27),fs(c,TU['piel'],12)) for i in range(1,4)]
    vin(c,a=.75); flash(c,.35*(1-rg(p,.45,.6))*(p>.45),'#ffd23c')
def p6(c,t,u,p):
    k=back(rg(u,0,.16)); cam(c,1.15+.28*ss(p),960,430); flz(c,'cuarto',9); persona(c,960,1240,1.7,TU,sentado=False,eye='wide',ojos=1.2,look=(0,0),mo='dientes',cejas='pena',hl=(-10,-140),hr=(10,-140),cl_=(-130,-30),cr=(130,-30),rot=.012*tem(t,1)); vin(c,a=.75)
    c.identity_matrix(); c.save(); c.translate(960,205); c.rotate(-.04); c.scale(max(.01,1.7-.7*k),max(.01,1.7-.7*k)); text(c,'¡OTRA VEZ!',0,70,215,'#ffd23c','#12060f',44); c.restore()
# ---- cocina
def p7(c,t,u,p):
    cam(c,1.12+.12*ss(p),820,560); flz(c,'cocina',2); op=back(rg(u,.35,.75))
    persona(c,1330,1130,1.38,TU,eye='wide' if u>.7 else 'open',look=(-.8,.25),mo='o' if u>.7 else 'flat',cejas='alza' if u>.7 else None,hl=(-190,-40-70*op),cl_=(-110,60),hr=(40,140),rot=-.03)
    caja(c,LX,905,LW,300,0,'#8a3f26',14); caja(c,360,880,700,34,10,'#39343f',12); [ (el(c,560+i*46,905,15,18),fs(c,'#5fb0ff',5,'#2f6fe0')) for i in range(7)]
    c.save(); c.translate(700,880); c.scale(1.25,1.25); caja(c,-190,-230,380,230,34,'#2f5fb8',14); [ (caja(c,q*215-30,-170,60,54,20,'#2f5fb8',12)) for q in(-1,1)]; el(c,0,-230,190,34); fs(c,'#7a2f1c',12); el(c,-50,-234,56,15); fs(c,'#c9582f',0); el(c,64,-228,40,11); fs(c,'#e08a4a',0)
    c.save(); c.translate(0+40*op,-240-165*op); c.rotate(.28*op); d=lambda:(c.move_to(-200,0),c.curve_to(-170,-76,170,-76,200,0),c.close_path()); d(); fs(c,'#2f5fb8',13); el(c,0,-68,26,21); fs(c,'#1d2b52',10); c.restore()
    c.save(); c.rotate(-.05); caja(c,-120,-160,240,96,8,'#fff3b0',9); text(c,'31 DIC 2025',0,-98,42,'#c0243f'); c.restore(); c.restore()
    for j in range(6): q=(t*.42+j/6)%1; r=34+70*q; el(c,570+j*52+26*math.sin(q*6+j),560-420*q,r,r); c.set_source_rgba(1,1,1,.34*math.sin(q*math.pi)*op); c.fill()
    polvo(c,t,26,'#fff3c0',.6); vin(c,a=.5)
# ---- sala
def familia(c,t,tia={},yo=None,ab={},pr={},am=True):
    sofa(c,1010,960,1.02,an=1020); persona(c,1290,880,.98,ABUELO,sentado=True,**{**dict(eye='happy',mo='open',mop=.6+.4*abs(math.sin(t*9)),hl=(-20,140),hr=(24,140)),**ab}); persona(c,1010,880,.98,PRIMA,sentado=True,**{**dict(eye='happy',mo='open',mop=.6+.4*abs(math.sin(t*8+1)),hl=(-20,140),hr=(20,140)),**pr}); persona(c,720,880,1.02,TIA,sentado=True,**{**dict(eye='open',mo='open',look=(.5,0),hl=(-120,-60),hr=(110,-90)),**tia})
    if yo: persona(c,300,1040,1.08,TU,**yo)
def globo(c,ls,x,y,p,tail,size=54,fill='#ffffff'): bubble(c,ls,x,y,p,tail,size,fill)
def p8(c,t,u,p):
    d=F['b2']-I['b2']; b=u>d*.60; cam(c,1.04+.16*ss(p),780,560); flz(c,'sala',1.5); m=.4+.6*abs(math.sin(t*13))
    familia(c,t,dict(mop=m if not b else .5,eye='open' if not b else 'wide',hl=(-130+20*math.sin(t*6),-70),hr=(120,-110+26*math.sin(t*7))) ,dict(eye='tired' if not b else 'happy',look=(.7,0),mo='flat' if not b else 'open',mop=m,hl=(-40,150),hr=(60,140) if not b else (70,-130),cr=None if not b else (120,-30)),dict(mo='smile' if b else 'open'),{})
    globo(c,['…y el doctor le dice:'],1010,200,rg(u,.25,.45)*(not b),(740,360)); globo(c,['«¡pues que pase el otro!»'],610,170,rg(u,d*.60,d*.60+.18),(360,430),60,'#fff3b0'); vin(c,a=.5)
def p9(c,t,u,p):
    z=ss(rg(p,0,.8)); cam(c,1.25+.55*z,960,430,rot=.03*z); flz(c,'sala',9); luz(c,960,500,800,'#ff7aa8',.25,'suma'); persona(c,960,1130,1.35,TIA,eye='tired' if p<.0 else 'open',look=(-.75,.1),mo='o' if (t*7)%1<.5 else 'flat',mop=.8,cejas='enojo',hl=(-60,120),hr=(-60,10),cr=(80,90),cab=.10); vin(c,a=.75)
def p10(c,t,u,p):
    d=F['b4']-I['b4']; s=ss(rg(u,d*.42,d*.72)); cam(c,1.0+.10*ss(p)+.12*s,mix(840,560,s),mix(540,500,s)); flz(c,'sala',1.5)
    familia(c,t,dict(mo='smile',eye=parp(t),hl=(-20,140),hr=(20,140),look=(0,0)),None,dict(mo='smile',eye=parp(t,des=1)),dict(mo='smile',eye=parp(t,des=2))); 
    for k,x in enumerate((730,1010,1290)): globo(c,['?'],x,300,rg(u,.15+k*.12,.4+k*.12),(x,430),86)
    gris(c,.92*s); tinte(c,'#4a4478',.75*s); luz(c,300,560,560,'#ffe08a',.55*s,'suma')
    persona(c,300,1040,1.08,TU,eye='wide' if s>.4 else 'open',look=(.5,-.3*s),mo='flat',cejas='pena' if s>.4 else None,hl=(-40,150),hr=(56,-120) if s>.5 else (40,150),cr=(120,-10) if s>.5 else None)
    for i in range(9):
        q=(t*.22+i/9); an=q*2*math.pi; al=s*(.55+.45*math.sin(an)); m,dd,_=fecha((i*41+20)%365)
        if al>.02: hojita(c,300+350*math.cos(an),262+80*math.sin(an),.52+.16*math.sin(an),.12*math.sin(t*2+i),m,dd,al=max(0,min(1,al)))
    vin(c,a=.55+.2*s)
# ---- lo que ya sabes: bola de cristal
def bola(c,t,f,z=1,bri=1):
    luz(c,960,520,900,'#8f5cff',.5*bri,'suma'); caja(c,740,900,440,120,30,'#6b3a1d',14); el(c,960,905,250,46); fs(c,'#c98a2b',13); p=lambda: el(c,960,520,410,400); p(); c.save(); c.clip(); lin(c,560,120,1360,920,((0,'#3a1f8a',1),(1,'#0f0a3a',1))); c.paint()
    for i in range(7): luz(c,960+260*math.sin(t*.7+i*2),520+240*math.cos(t*.5+i*1.3),240,('#ff7ad0','#5fd0ff','#a77bff')[i%3],.28,'suma')
    f(); c.restore(); el(c,960,520,410,400); g=C.RadialGradient(820,340,20,960,520,415); g.add_color_stop_rgba(0,1,1,1,.42); g.add_color_stop_rgba(.35,1,1,1,.04); g.add_color_stop_rgba(.85,.1,0,.3,.05); g.add_color_stop_rgba(1,.05,0,.2,.6); c.set_source(g); c.fill_preserve(); c.set_line_width(14); c.set_source_rgba(*rgb(INK)); c.stroke(); c.new_sub_path(); c.arc(960,520,360,-2.7,-2.1); c.set_line_width(26); c.set_source_rgba(1,1,1,.75); c.stroke()
def p11(c,t,u,p):
    cam(c,1.0+.07*p,960,540); flz(c,'vacio'); polvo(c,t,60,'#d9c8ff',.8)
    def f():
        for k in range(16): a=k*math.pi/8+t*.6; c.move_to(960,470); c.line_to(960+900*math.cos(a),470+900*math.sin(a)); c.line_to(960+900*math.cos(a+.17),470+900*math.sin(a+.17)); c.close_path(); c.set_source_rgba(1,.85,.35,.22); c.fill()
        kk=back(rg(u,.05,.35)); copa(c,960,800,1.35*kk+.01); 
        for a,r_,col in CU[:46]: X=960+math.cos(a)*420*r_; Y=(200+a*110+t*260)%820+100; conf(c,X,Y,t*5+a,col,24)
    bola(c,t,f)
    for q in(-1,1): X=960+q*(545+14*math.sin(t*4+q)); tubo(c,[(960+q*1100,1120),(960+q*820,840),(X,560)],96,TU['ropa'],b=12); el(c,X,540,70,66); fs(c,TU['piel'],14); [ (c.save(),c.translate(X-q*34,520),c.rotate(-q*(.5+i*.36)),el(c,0,-52,19,44),fs(c,TU['piel'],11),c.restore()) for i in range(4)]
    vin(c,a=.65)
def p12(c,t,u,p):
    d=.62; y=mix(150,770,min(1,(p/d))**2); atr=p>d; cam(c,1.05+.1*p+.14*back(rg(p,d,d+.12)),900,620); flz(c,'calle',4); tinte(c,'#ffd9b0',.4)
    if not atr:
        for k in range(5): line(c,[(960+k*44-88,y-330-30*k%70),(960+k*44-88,y-190)],7,'#ffffff')
    persona(c,430,1180,1.5,TU,eye='wide' if not atr else 'happy',look=(.9,-.4+p),mo='flat' if not atr else 'smile',cejas='enojo' if not atr else 'alza',hl=(-60,140),hr=(300,40) if not atr else (340,-6),cr=(150,50),rot=.02+.06*atr); yy=y if not atr else 770
    celular(c,960,yy-90 if not atr else 718,.46,(p*7)*(not atr)+(-.12 if atr else 0),pant_fecha('14 FEB','2026','5:31'))
    if atr: el(c,936,882,60,40); fs(c,TU['piel'],13); [line(c,[(960+math.cos(a)*250,700+math.sin(a)*260),(960+math.cos(a)*330,700+math.sin(a)*340)],14,'#ffd23c') for a in [i*math.pi/6 for i in range(12)]]
    vin(c,a=.55)
def p13(c,t,u,p):
    s=back(rg(p,.52,.70)); cam(c,1.02+.06*p,960,560); flz(c,'sala',6)
    X=1360+max(0,p-.52)*300; persona(c,X,1090,1.32,dict(PRIMA,ropa='#2b2b3a',ropa2='#e0243f',pelo='#120c14',estilo='gorra',gorra='#e0243f'),eye='happy' if p<.52 else 'wide',mo='smile' if p<.52 else 'o',hl=(-150,-30),cl_=(-90,50),hr=(40,140),rot=.02*math.sin(t*4)+.10*s)
    if p<.6:
        c.save(); c.translate(X-330,760); [ (line(c,[(0,60),(k*46,-60)],9,'#1f7a45'),el(c,k*46,-78,32,30),fs(c,'#e0243f',9)) for k in(-1,0,1)]; c.restore()
    persona(c,520,1090,1.32,TU,eye='tired' if p<.5 else 'open',look=(.8,0),mo='flat',cejas='enojo' if p>.5 else None,hl=(-40,140),hr=(60,140) if p<.5 else (230,-70),rot=-.02)
    if s>0: c.save(); c.translate(1010,430); c.scale(max(.01,s),max(.01,s)); c.rotate(-.10); caja(c,-330,-130,660,260,40,'#e0243f',18); text(c,'NO, GRACIAS',0,38,108,'#ffffff',INK,20); c.restore()
    vin(c,a=.55)
MONT=[]
for j in range(9):
    for i in range(-j,j+1): MONT.append((960+i*150+(8 if j%2 else -8),690+j*96,(i*13+j*29)%365))
def p14(c,t,u,p):
    cam(c,1.18-.22*ss(p),960,mix(400,500,ss(p))); flz(c,'vacio'); c.save(); c.translate(960,430); c.rotate(t*.25)
    for i in range(18): c.rotate(math.pi/9); c.move_to(0,0); c.line_to(-90,1900); c.line_to(90,1900); c.close_path(); c.set_source_rgba(1,.75,.2,.20); c.fill()
    c.restore(); luz(c,960,430,760,'#ffd070',.65,'suma')
    for x,y,n in MONT: m,d,_=fecha(n); hojita(c,x,y,.70,.05*math.sin(n),m,d)
    persona(c,960,700,1.0,TU,eye='happy',mo='open',mop=1,hl=(-120,-150+10*math.sin(t*8)),hr=(120,-150-10*math.sin(t*8)),rot=.03*math.sin(t*6))
    for q in(-1,1): caja(c,960+q*54-46,118+16,92,56,16,'#17121f',9,.5,.1)
    line(c,[(948,156),(972,156)],12); c.save(); c.translate(960,30); [c.line_to(x,y) for x,y in((-92,56),(-104,-34),(-48,8),(0,-58),(48,8),(104,-34),(92,56))]; c.close_path(); fs(c,'#ffc93c',12); [ (el(c,x,28,9,9),fs(c,'#e0243f',5)) for x in(-48,0,48)]; c.restore()
    for a,r_,col in CU: X=960+(a-3.14)*340; Y=(a*517*r_+t*320)%1300-100; conf(c,X,Y,t*4+a*3,col,26)
    vin(c,a=.5)
# ---- la regla
def p15(c,t,u,p):
    cam(c,1.0+.05*p,960,540); c.set_source_rgba(*rgb('#07050f')); c.paint(); c.move_to(900,-60); c.line_to(1020,-60); c.line_to(1330,1000); c.line_to(590,1000); c.close_path(); lin(c,0,0,0,1000,((0,'#fff0c0',.34),(1,'#fff0c0',.08))); c.fill(); el(c,960,985,380,64); c.set_source_rgba(1,.94,.75,.30); c.fill()
    persona(c,960,1000,1.12,TU,eye='wide',look=(0,-.6),mo='flat',hl=(-40,150),hr=(40,150),rot=0)
    y=mix(300,955,rg(u,0,.34)**2); c.save(); c.translate(960+190*rg(u,0,.7),y-40*abs(math.sin(rg(u,.34,.7)*math.pi))); c.rotate(rg(u,0,.7)*4.2); c.scale(.8,.8); [c.line_to(a,b) for a,b in((-92,56),(-104,-34),(-48,8),(0,-58),(48,8),(104,-34),(92,56))]; c.close_path(); fs(c,'#ffc93c',12); c.restore(); polvo(c,t,24,'#fff0c0',.5)
NX,NY=22,11; IC=[AZ.randrange(6) for _ in range(NX*NY)]; RT=[AZ.uniform(0,.35) for _ in range(NX*NY)]
def muro(c,t,q,ox=960,oy=520,foco=(8,5)):
    "muro de dias encendidos; q = avance de la mancha que los borra"
    for j in range(NY):
        for i in range(NX):
            n=j*NX+i; x=ox+(i-(NX-1)/2)*112; y=oy+(j-(NY-1)/2)*112; d=math.hypot(i-foco[0],(j-foco[1])*1.05)/9+RT[n]; b=rg(q*1.35,d,d+.13); m=int(n/(NX*NY)*12); s=1-b
            if s>.01:
                rr(c,x-48,y-48,96,96,16); fs(c,mezcla(CM[m],'#ffffff',.9*math.sin(b*math.pi)),7); k=IC[n]
                if k==0: balon(c,x,y,25,n)
                elif k==1: el(c,x,y,24,24); fs(c,'#ffe08a',6)
                elif k==2: text(c,'♥',x,y+20,1); c.move_to(x,y+24); c.curve_to(x-46,y-10,x-20,y-36,x,y-10); c.curve_to(x+20,y-36,x+46,y-10,x,y+24); fs(c,'#ffffff',6)
                elif k==3: el(c,x,y-9,15,15); fs(c,TU['piel'],6); c.new_sub_path(); c.arc(x,y+32,25,math.pi,0); c.close_path(); fs(c,'#ffffff',6)
                elif k==4: caja(c,x-26,y-12,52,34,7,'#ffffff',6); line(c,[(x,y-12),(x,y+22)],7,'#e0243f')
                else: c.move_to(x-28,y+22); c.line_to(x-4,y-24); c.line_to(x+10,y); c.line_to(x+18,y-10); c.line_to(x+30,y+22); c.close_path(); fs(c,'#ffffff',6)
            if b>0: rr(c,x-48,y-48,96,96,16); c.set_source_rgba(.05,.03,.12,b); c.fill_preserve(); c.set_line_width(4); c.set_source_rgba(.5,.4,.8,.35*b); c.stroke()
            if 0<b<1: r=random.Random(n); [ (c.rectangle(x+r.uniform(-60,60)*(1+b*2),y+r.uniform(-60,60)-120*b*b,11*(1-b)+2,11*(1-b)+2),c.set_source_rgba(*rgb('#ffffff',1-b)),c.fill()) for _ in range(9)]
def p16(c,t,u,p):
    d=F['d2']-I['d2']; q=rg(u,d*.40,d*1.12); cam(c,1.62-.72*ss(rg(p,0,.8)),mix(780,960,ss(p)),540,rot=.02*math.sin(t)); flz(c,'vacio'); luz(c,960,520,1100,'#ffb0d0',.28*(1-q),'suma'); muro(c,t,q); x,y=960+(8-10.5)*112,520; k=1+.25*max(0,math.sin(t*9))*(q<=0)
    if q<.16: rr(c,x-58*k,y-58*k,116*k,116*k,20); c.set_line_width(13); c.set_source_rgba(1,.82,.24,1-q*6); c.stroke()
    vin(c,a=.6)
def p17(c,t,u,p):
    d=F['d3']-I['d3']; a=u<d*.40
    if a:
        m=ss(rg(u,d*.10,d*.32)); cam(c,1.25+.06*p,960,640); flz(c,'cocina',8); caja(c,LX,860,LW,500,0,'#a5532f',16); x=mix(830,1080,m); el(c,830,878,120,22); c.set_source_rgba(*rgb('#5a2412',.6)); c.fill(); taza(c,x,875,1.75,'#18b3a6',1,t); tubo(c,[(2050,1000),(1560,960),(x+250,770)],110,TU['ropa'],b=13); el(c,x+215,752,78,70); fs(c,TU['piel'],14); vin(c,a=.6)
    else:
        q=rg(u,d*.62,d*1.08); v=u-d*.40; cam(c,1.0+.05*v,960,540); flz(c,'vacio'); luz(c,960,500,800,'#8fd0ff',.4*(1-q),'suma'); r=random.Random(5)
        for i in(-2,-1,1,2): hojita(c,960+i*430,520+18*math.sin(t*2+i),1.65,.05*i,2,17+i,al=.55)
        sh=10*tem(t,1)*(0<q<1); c.save(); c.translate(960+sh,510); s=2.6*(1+.12*(1-back(rg(v,0,.2)))); 
        if q<1:
            c.save(); c.rectangle(-300,-330+660*q*0,600,700); c.clip(); c.push_group(); c.scale(s,s); rr(c,-108,-120,216,240,20); fs(c,'#fffdf6',8); c.save(); rr(c,-108,-120,216,240,20); c.clip(); c.rectangle(-120,-130,240,82); fs(c,'#35b56a',0); c.restore(); rr(c,-108,-120,216,240,20); fs(c,None,8); text(c,'MARTES',0,-66,46,'#ffffff'); text(c,'17',0,58,118,INK); text(c,'MARZO',0,102,34,'#8a7f8c'); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(1-ss(q)); c.restore()
        for i in range(150):
            a0=r.uniform(-280,280); b0=r.uniform(-310,310); z=rg(q,r.uniform(0,.5),1); k=22*(1-z)
            if q>0 and z>0: c.rectangle(a0+z*z*r.uniform(200,900),b0-z*z*r.uniform(-120,500),k,k); fs(c,r.choice(['#fffdf6','#35b56a','#2b1622']),0)
        c.restore(); 
        if q>.55: c.save(); c.set_dash([34,26],t*50); rr(c,680,198,560,624,50); c.set_line_width(12); c.set_source_rgba(1,1,1,.8*rg(q,.55,.9)); c.stroke(); c.restore(); text(c,'¿?',960,590,240,mezcla('#1c1244','#ffffff',rg(q,.6,.95)))
        vin(c,a=.6)
# ---- el dia marcado
def p18(c,t,u,p):
    d=F['e1']-I['e1']; b=rg(u,d*.52,d*.80); cam(c,1.0+.55*ss(rg(p,.15,.9)),mix(960,1248,ss(rg(p,.15,.9))),mix(540,470,ss(rg(p,.15,.9)))); flz(c,'cuarto',8); tinte(c,'#6a5aa8',.6); luz(c,1248,470,700,'#ff4f5e',.35*b,'suma'); caja(c,420,40,1080,980,26,'#fffaf0',16,.1,.12); c.save(); rr(c,420,40,1080,980,26); c.clip(); c.rectangle(400,30,1120,190); fs(c,CM[9],0); c.restore(); rr(c,420,40,1080,980,26); fs(c,None,16); text(c,'OCTUBRE 2026',960,172,120,'#ffffff',INK,18)
    for i,z in enumerate('DLMMJVS'): text(c,z,528+i*144,296,52,'#8a5b4a')
    for n in range(1,32):
        w=(n-1+4)%7; f_=(n-1+4)//7; x=528+w*144; y=392+f_*136
        if n==9:
            if b>0: el(c,x,y-20,60,56); c.set_source_rgba(*rgb('#ff4f5e',.25*b)); c.fill()
            text(c,'9',x,y+4,86+14*b,mezcla(INK,'#d81f3a',b))
        else: text(c,str(n),x,y,62,mezcla(INK,'#b8a8a0',.45*b))
    x,y=528+5*144,392+136-20
    if b>0: c.save(); c.translate(x,y); c.rotate(-.5); c.scale(1,.88); c.new_sub_path(); c.arc(0,0,74+4*math.sin(t*8),0,2*math.pi*1.08*b); c.set_line_width(15); c.set_source_rgba(*rgb('#d81f3a')); c.stroke(); c.restore()
    vin(c,a=.7)
def p19(c,t,u,p):
    cam(c,1.18-.13*ss(p),mix(860,960,ss(p)),590); flz(c,'calle',2); w=p*300; luz(c,560,300,620,'#ffb070',.22,'suma')
    persona(c,1210+w,985,1.0-.10*p,AMIGO,espalda=True,step=math.sin(t*8),hl=(-26,140),hr=(26,140),rot=.02*math.sin(t*8),cy=8)
    persona(c,600,1050,1.22,TU,eye='open',look=(.85,.1),mo='sad',cejas='pena',hl=(-40,150),hr=(190,-20) if p>.25 else (60,140),cr=(100,50) if p>.25 else None,viento=-10)
    for i in range(26): X=(i*83)%2100-60; q=(t*2.2+i*.37)%1; el(c,X,900+(i*47)%170,8+40*q,2+8*q); c.set_line_width(3); c.set_source_rgba(.8,.9,1,.5*(1-q)); c.stroke()
    lluvia(c,t,170,.5); tinte(c,'#6f7fd0',.35); vin(c,a=.72)
def p20(c,t,u,p):
    cam(c,1.0+.09*ss(p),960,520); degr(c,((0,'#120a2e',1),(.42,'#3a1f63',1),(.5,'#d84a5a',1),(.505,'#1a0f33',1),(1,'#0c0719',1)),0,-100,0,1180); luz(c,960,520,760,'#ff5a5a',.7,'suma')
    for i in range(46,-1,-1):
        z=((i+1-(u*1.4)%1))/46
        if z<=0: continue
        s=.10/(z*.98+.045); y=520+260*s*1.02; x=960+math.sin(z*7)*190*z*z**.3; n=281-i*6; 
        if y<1400 and s>.02: c.save(); c.translate(x,y); c.scale(s*.98,s*.42); rr(c,-300,-150,600,300,44); fs(c,mezcla(CM[(i*3)%12],'#1a0f33',cl(z*1.05,0,.8)),20); c.restore()
    c.save(); c.translate(960+math.sin(7)*150,512); c.scale(1.75,1.75); caja(c,-44,-112,88,116,10,'#d81f3a',9); text(c,'OCT',0,-76,34,'#ffffff'); text(c,'9',0,-14,72,'#ffffff'); c.restore(); luz(c,1059,430,300,'#ff8a7a',.8,'suma')
    persona(c,960,1100,.74,TU,espalda=True,hl=(-40,150),hr=(40,150),viento=8*math.sin(t*3))
    k=back(rg(u,.12,.4)); c.save(); c.translate(960,190); c.scale(max(.01,k),max(.01,k)); text(c,'281 DÍAS',0,70,220,'#ffffff','#12060f',40); c.restore(); vin(c,a=.55)
def p21(c,t,u,p):
    n=math.floor(u/.5); a=back(rg(u-n*.5,0,.14)); cam(c,1.25+.5*ss(p),960,540,rot=-.05+.05*p); flz(c,'cuarto',12); tinte(c,'#5a3a9a',.7); reloj(c,960,540,470,(n-1+a)*math.pi/30+.0,.42,3.70); flash(c,.0); vin(c,a=.85)
PL=[(0,p1,''),(I['a2']-.06,p2,'w'),(I['a3']-.06,p3,'w'),(I['a4']-.08,p4,''),(I['a4']+(F['a4']-I['a4'])*.42,p5,''),(I['a5']-.06,p6,''),(I['b1']-.12,p7,'w'),(I['b2']-.08,p8,'w'),(I['b3']-.08,p9,''),(I['b4']-.08,p10,''),(I['c1']-.08,p11,'w'),(I['c2']-.05,p12,'w'),(I['c3']-.05,p13,'w'),(I['c4']-.08,p14,'w'),(I['d1']-.10,p15,''),(I['d2']-.08,p16,''),(I['d3']-.08,p17,''),(I['e1']-.10,p18,''),(I['e2']-.08,p19,''),(I['e3']-.08,p20,''),(I['e4']-.05,p21,'')]
def audio(wav,M0=None):
    from sonido import Mezcla,colchon,box,mar,tuba,kick,noise,sl,bell,brass
    M=M0 or Mezcla(FIN); P={k.__name__:round(a*30)/30 for k,a in((f,a) for a,f,_ in PL)}
    if not M0: [M.habla(I[i],V[i],1.0) for i,*_ in G]
    # el año al reves: aire que se chupa, tictac acelerado
    z=noise(P['p4']+.02,[300,3800],'band',0); n=len(z); M.e(0,z*np.linspace(.15,1,n)**2*(1+.5*np.sin(np.linspace(0,60,n))),.17); M.e(0,sl(900,140,P['p2'],'saw'),.028)
    x=0
    while x<P['p4']-.1: M.e(x,mar(96 if int(x*9)%2 else 91,.06),.10); x+=.11
    for k in range(3): M.e(P['p2']+.05+k*.12,noise(.5,[200,2500],'band',5)[::-1],.35)
    M.golpe(P['p2']+(P['p3']-P['p2'])*.9,.6)
    for k in range(12): M.e(P['p3']+.06+k*.075,sl(320+k*38,760+k*38,.07),.10)
    M.golpe(P['p4'],.9); 
    for k in range(3): M.e(P['p5']+.02+k*.16,box(88,.35),.10); 
    r=P['p5']+(P['p6']-P['p5'])*.47; M.golpe(r,.45); M.cristal(r,(76,81,88),.07); M.golpe(P['p6'],1.1); M.metales(P['p6'],(45,51,57),.7,.07)
    # cama de musica: curiosidad (cocina y sala), brillo (ya sabes), y vacio (la regla)
    a,b=P['p7'],P['p10']; M.pizz(a,b,(57,64,69,72,69,64,55,62,67,71,67,62),.085,.25)
    for y in np.arange(a,P['p10'],4): [M.m(y,colchon(m,min(4.6,FIN-y)),.035) for m in(45,57,60,64)]
    for y in(P['p8']+(F['b2']-I['b2'])*.60,): M.e(y,box(84,.5),.13); M.e(y+.10,box(91,.6),.13)
    M.metales(P['p9'],(50,53,56),.5,.05)
    for m in(45,52,57,60): M.m(P['p10'],colchon(m,P['p11']-P['p10']+.6),.07)
    a,b=P['p11'],P['p15']; j=0; x=a
    while x<b-.1:
        ac=((60,64,67,72),(57,60,64,69),(65,69,72,77),(67,71,74,79))[int((x-a)//2)%4]; M.m(x,mar(ac[j%4]+12,.3),.12); 
        if j%2==0: M.m(x,tuba(ac[0]-24,.22),.30); M.m(x,kick(),.34)
        else: M.m(x,bell(),.10)
        x+=.25; j+=1
    M.woosh(P['p12']); M.e(P['p12'],sl(1500,260,(P['p13']-P['p12'])*.6),.05); M.e(P['p12']+(P['p13']-P['p12'])*.62,noise(.12,[700,5000],'band',18),.6); M.cristal(P['p12']+(P['p13']-P['p12'])*.64,(84,91),.08)
    M.golpe(P['p13']+(P['p14']-P['p13'])*.54,.8); M.metales(P['p14'],(60,64,67,72),1.2,.05); M.cristal(P['p14']+.05)
    M.golpe(P['p15'],1.0); M.e(P['p15']+.34,box(79,.9),.16); M.e(P['p15']+.62,box(74,.6),.09)
    for m,dt in((33,0),(45,0),(52,.0),(56,.0)): M.m(P['p15'],colchon(m,P['p18']-P['p15']+.8),.085)
    r=P['p16']+(F['d2']-I['d2'])*.42; [M.e(r+k*.075,mar(100-k,.12),.07) for k in range(26)]; M.e(r,sl(420,60,1.9),.10)
    d=F['d3']-I['d3']; M.e(P['p17']+d*.12,noise(.36,[180,900],'band',3),.5); M.e(P['p17']+d*.34,box(86,.4),.08); M.e(P['p17']+d*.62,noise(.7,[1200,7000],'band',3),.35); M.e(P['p17']+d*.62,sl(700,90,.7),.10)
    for m in(38,45,53,57): M.m(P['p18'],colchon(m,P['p20']-P['p18']+.8),.08)
    d=F['e1']-I['e1']; M.e(P['p18']+d*.54,noise(.45,[900,3200],'band',2),.4); M.golpe(P['p18']+d*.8,.7)
    ll=noise(P['p20']-P['p19']+.1,[700,6500],'band',0); M.e(P['p19'],ll*np.minimum(1,np.linspace(0,8,len(ll))),.075)
    for k,m in enumerate((69,68,65,64,62)): M.m(P['p19']+.2+k*.5,box(m,1.6),.14)
    M.golpe(P['p20'],.9); M.metales(P['p20'],(38,45,50),1.5,.05)
    for m in(38,50,57,62): M.m(P['p20'],colchon(m,FIN-P['p20']),.07)
    x=P['p21']
    while x<FIN-.05: M.e(x,mar(98,.09),.42); M.e(x+.25,mar(93,.07),.22); x+=.5
    if not M0: M.guarda(wav)
if __name__=='__main__': correr(sys.argv,PL,FIN,SUB,audio,'/tmp/l1.wav')
