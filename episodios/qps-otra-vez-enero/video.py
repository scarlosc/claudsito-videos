"python3 episodios/qps-otra-vez-enero/video.py salida.mp4 | hoja out.png .5 | hoja out.png t1 t2 | audio x   (vertical, 1 minuto)"
import sys,os,pickle,importlib.util; os.environ['LARGO_VERT']='1'; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
from largo import *
def _mod(n,p,q): 
    for k in('guion','video'): sys.modules.pop(k,None)
    sys.path.insert(0,q); s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); sys.path.remove(q); return m
HZ=_mod('hz',A+'/../largo-otra-vez-enero/video.py',A+'/../largo-otra-vez-enero')      # utileria de la muestra horizontal
G=_mod('gv',A+'/guion.py',A).G
V={**pickle.load(open('/tmp/voz_l1.pkl','rb')),**pickle.load(open('/tmp/voz_f.pkl','rb'))}; I={}; F={}; t_=.12
for i,q,x,p in G: I[i]=t_; F[i]=t_+len(V[i])/44100; t_=F[i]+p
FIN=math.ceil(t_*30)/30; SUB=[z for z in trozos(G,I,F,21) if not (abs(z[0]-I['a5'])<.01 or z[0]>I['f5']-.01)]
CU,HJ,fecha,gris,flash,uva=HZ.CU,HZ.HJ,HZ.fecha,HZ.gris,HZ.flash,HZ.uva
def ident(c): c.identity_matrix()
def tit(c,z,y,s,col='#ffd23c',k=1,rot=0,sw=40):
    if k<=0: return
    c.save(); ident(c); c.translate(540,y); c.rotate(rot); c.scale(max(.01,k),max(.01,k)); c.select_font_face('Lilita One'); c.set_font_size(s); w=c.text_extents(z)[2]; s*=min(1,960/w); text(c,z,0,s*.35,s,col,'#12060f',sw); c.restore()
def tunel(c,t,vel=.62):
    flz(c,'vacio'); c.save(); c.translate(960,430); c.rotate(-t*.9)
    for i in range(22): c.rotate(2*math.pi/22); c.move_to(0,0); c.line_to(-70,2000); c.line_to(70,2000); c.close_path(); c.set_source_rgba(*rgb(('#ff7a2f','#e0488f','#5fd0ff')[i%3],.17)); c.fill()
    c.restore(); luz(c,960,430,560,'#fff0c0',.75,'suma')
    L=sorted((1-((z0+t*vel)%1),a,r_,n,sp,vv) for a,r_,z0,n,sp,vv in HJ)
    for z,a,r_,n,sp,vv in L: e=z**1.7; R=1350*r_*e; an=a-t*1.5-(1-z)*3.2; m,d,_=fecha(n); hojita(c,960+R*.74*math.cos(an),430+R*1.15*math.sin(an),.12+1.6*e,sp+t*sp,m,d,al=min(1,(1-z)*9)*min(1,z*5),volteo=math.cos(t*vv+a))
def p1(c,t,u,p):
    cam(c,1.0+.10*p,960,520,rot=.05*math.sin(t*2.4)); tunel(c,t+.4)
    for j,(f,a0) in enumerate(((lambda: balon(c,0,0,86,t*4),.4),(lambda: paraguas(c,0,0,.75,t*3),2.5),(lambda: celular(c,0,0,.26,t*4,pant_fecha()),4.0),(lambda: copa(c,0,60,.55),5.3))): an=a0-t*1.7; c.save(); c.translate(960+400*math.cos(an),430+640*math.sin(an)); c.rotate(math.sin(t*3+j)*.6); f(); c.restore()
    s=t*9; persona(c,960+18*math.sin(t*7),1130+14*math.sin(t*5),1.45,TU,eye='wide',ojos=1.12,look=(.5*math.sin(t*6),-.3),mo='open',mop=1.35,cejas='pena',hl=(-120+26*math.sin(s),-130+40*math.cos(s)),hr=(120-26*math.cos(s),-140+40*math.sin(s)),rot=.10*math.sin(t*4.4),viento=40*math.sin(t*15),step=math.sin(t*14)); vin(c,a=.5)
    m=11-int(min(11,p*12.4)); tit(c,MES[m]+' 2026',330,170,k=1+.16*max(0,1-((p*12.4)%1)*3))
def p2(c,t,u,p):
    cam(c,1.12-.05*p,960,540); flz(c,'noche'); E=((960,240,400,0),(690,480,230,.05),(1250,440,250,.09))
    for cx,cy,R,dl in E:
        q=1-ss(rg(p,dl,.50+dl)); luz(c,cx,cy,R*1.5,'#ffb0d0',.5*q,'suma')
        if q>.02:
            for a,r_,col in CU[:120 if R>300 else 60]: r0,r1=R*r_*q,R*r_*max(0,q-.16); line(c,[(cx+r0*math.cos(a),cy+r0*math.sin(a)+60*q*q),(cx+r1*math.cos(a),cy+r1*math.sin(a)+50*q*q)],8,col)
    for cx,cy,R,dl in E:
        b=rg(p,.50+dl,.86+dl*.6)
        if 0<b<1: e=b*b; g=max(0,e-.16); x,y=mix(cx,960,e),mix(cy,760,e); line(c,[(mix(cx,960,g),mix(cy,760,g)),(x,y)],14,'#ffd98a'); caja(c,x-17,y-34,34,70,8,'#e0243f',8); luz(c,x,y-30,140,'#ffd070',.8,'suma')
    sh=6*tem(t,1)*(p>.8); caja(c,740+sh,700,440,250,14,'#d8483a',14); text(c,'CUETES',960+sh,860,100,'#ffffff',INK,16); h=back(rg(p,.88,.99)); c.save(); c.translate(732+sh,702); c.rotate(-1.9*(1-h)); caja(c,-6,-40,468,48,10,'#ffc93c',13); c.restore(); vin(c)
def p3(c,t,u,p):
    cam(c,1.12+.05*p,960,540); flz(c,'sala',7); luz(c,960,500,900,'#ffd9a0',.35,'suma'); persona(c,960,1260,1.85,TU,eye='wide',ojos=1.1,look=(0,.8),mo='o',mop=1.15+.5*abs(math.sin(u*18)),cejas='alza',hl=(-40,150),hr=(40,150),piernas=False)
    caja(c,LX,1010,LW,900,0,'#8f3b3f',14); el(c,960,1130,340,86); fs(c,'#ffffff',13); el(c,960,1120,240,54); fs(c,'#e8e4f2',7)
    for i in range(12):
        b=rg(u,.02+i*.075,.42+i*.075); X,Y=960+((i%5)-2)*78+(39 if i>4 else 0),1104-(i//5)*62
        if b>0: sx=(1 if i%2 else -1); uva(c,mix(960,X,b)+sx*210*4*b*(1-b),mix(420,Y,b*b),44)
    vin(c,a=.5)
def p4(c,t,u,p):
    a=ss(rg(u,.10,.34)); cam(c,1.36-.12*ss(p),800,500,rot=-.03+.03*p); flz(c,'cuarto',3); cama(c,330,1120,1.35); b=.012*math.sin(t*3)
    persona(c,770,900,1.42,TU,sentado=True,piernas=False,eye='sleep' if u<.12 else 'wide',ojos=1+.12*a,mo='flat' if u<.12 else 'o',mop=1.1,cejas=None if u<.12 else 'alza',look=(.5*math.sin(u*7),.1),hl=(-60,140),hr=(70,140),rot=mix(-.25,0,back(a))+b,viento=14*math.sin(t*9)*(1-a)); cobija(c,330,1120,1.35); polvo(c,t,30,'#ffd9a0',.5); luz(c,1400,250,900,'#ffb070',.28,'suma'); vin(c,a=.55); flash(c,1-rg(u,0,.22))
def p5(c,t,u,p):
    r=ss(rg(p,.45,.62)); cam(c,1.42+.12*p+.06*r,960,540); flz(c,'cuarto',14); luz(c,960,540,760,'#c08aff',.4,'suma'); x=6*tem(t,.6)*r; celular(c,960+x,500+8*math.sin(t*2),1.18,.03*math.sin(t*1.7),pant_fecha(res=back(r)))
    for q in(-1,1): el(c,960+q*245+x,690,64,58); fs(c,TU['piel'],14); [ (el(c,960+q*226+x,580+i*58,36,27),fs(c,TU['piel'],12)) for i in range(1,4)]
    vin(c,a=.65); flash(c,.35*(1-rg(p,.45,.6))*(p>.45),'#ffd23c')
def p6(c,t,u,p):
    k=back(rg(u,0,.16)); cam(c,1.05+.25*ss(p),960,470); flz(c,'cuarto',9); persona(c,960,1330,1.75,TU,eye='wide',ojos=1.2,mo='dientes',cejas='pena',hl=(-10,-140),hr=(10,-140),cl_=(-130,-30),cr=(130,-30),rot=.012*tem(t,1)); vin(c,a=.6); tit(c,'¡OTRA VEZ!',440,230,k=1.6-.6*k if k>0 else 0,rot=-.04,sw=46)
def p7(c,t,u,p):
    op=back(rg(u,.35,.75)); cam(c,1.10+.10*ss(p),960,560); flz(c,'cocina',2); persona(c,960,1050,1.45,TU,eye='wide' if u>.7 else 'open',look=(0,.8),mo='o' if u>.7 else 'flat',cejas='alza' if u>.7 else None,hl=(-60,120),hr=(150,20-70*op),cr=(120,70),rot=.0)
    caja(c,LX,990,LW,1200,0,'#8a3f26',14); caja(c,620,956,680,38,10,'#39343f',12); [ (el(c,820+i*46,988,15,18),fs(c,'#5fb0ff',5,'#2f6fe0')) for i in range(7)]
    c.save(); c.translate(960,960); c.scale(1.35,1.35); [ (caja(c,q*215-30,-150,60,54,20,'#2f5fb8',12)) for q in(-1,1)]; caja(c,-190,-210,380,210,34,'#2f5fb8',14); el(c,0,-210,190,34); fs(c,'#7a2f1c',12); el(c,-50,-214,56,15); fs(c,'#c9582f',0); el(c,64,-208,40,11); fs(c,'#e08a4a',0)
    c.save(); c.rotate(-.05); caja(c,-130,-150,260,100,8,'#fff3b0',9); text(c,'31 DIC 2025',0,-85,46,'#c0243f'); c.restore()
    c.save(); c.translate(262*op,-222-130*op); c.rotate(.95*op); d=lambda:(c.move_to(-200,0),c.curve_to(-170,-76,170,-76,200,0),c.close_path()); d(); fs(c,'#2f5fb8',13); el(c,0,-68,26,21); fs(c,'#1d2b52',10); c.restore(); c.restore()
    for j in range(6): q=(t*.42+j/6)%1; r=34+70*q; el(c,820+j*54+26*math.sin(q*6+j),640-460*q,r,r); c.set_source_rgba(1,1,1,.30*math.sin(q*math.pi)*op); c.fill()
    vin(c,a=.45)
def p8(c,t,u,p):
    d=F['b2']-I['b2']; b=u>d*.60; m=.4+.6*abs(math.sin(t*13)); cam(c,1.06+.10*ss(p),960,540); flz(c,'sala',1.5); sofa(c,960,880,.8,an=760); persona(c,850,820,.78,PRIMA,sentado=True,eye='happy',mo='open',mop=m,hl=(-20,140),hr=(20,140)); persona(c,1090,820,.78,ABUELO,sentado=True,eye='happy',mo='open',mop=m,hl=(-20,140),hr=(20,140))
    persona(c,1210,1270,1.18,TIA,mo='open',mop=m if not b else .5,eye='open' if not b else 'wide',look=(-.6,0),hl=(-90+20*math.sin(t*6),-20),hr=(70,-90+26*math.sin(t*7))); persona(c,700,1270,1.18,TU,eye='tired' if not b else 'happy',look=(.7,0),mo='flat' if not b else 'open',mop=m,hl=(-40,150),hr=(50,140) if not b else (60,-130),cr=None if not b else (110,-30))
    bubble(c,['…y el doctor','le dice:'],1120,230,rg(u,.25,.45)*(not b),(1200,540),66); bubble(c,['«¡pues que','pase el otro!»'],820,220,rg(u,d*.60,d*.60+.18),(720,520),74,'#fff3b0'); vin(c,a=.45)
def p9(c,t,u,p):
    z=ss(rg(p,0,.8)); cam(c,1.25+.45*z,960,470,rot=.03*z); flz(c,'sala',9); persona(c,960,1260,1.45,TIA,look=(-.75,.1),mo='o' if (t*7)%1<.5 else 'flat',mop=.8,cejas='enojo',hl=(-60,120),hr=(-60,10),cr=(80,90),cab=.10); vin(c,a=.65)
def p10(c,t,u,p):
    d=F['b4']-I['b4']; s=ss(rg(u,d*.42,d*.72)); cam(c,1.05+.12*ss(p),960,560); flz(c,'sala',1.5)
    for k,(x,P) in enumerate(((640,TIA),(960,PRIMA),(1280,ABUELO))): persona(c,x,1010,.92,P,mo='smile',eye='happy' if (t+k)%2.4<.12 else 'open',hl=(-20,150),hr=(20,150)); bubble(c,['?'],x,150,rg(u,.12+k*.12,.37+k*.12),(x,330),92)
    gris(c,.92*s); tinte(c,'#4a4478',.75*s); luz(c,960,980,700,'#ffe08a',.55*s,'suma'); persona(c,960,1560,1.35,TU,eye='wide' if s>.4 else 'open',look=(0,-.6*s),mo='flat',cejas='pena' if s>.4 else None,hl=(-40,150),hr=(40,150))
    for i in range(9):
        an=(t*.22+i/9)*2*math.pi; al=s*(.55+.45*math.sin(an)); m,dd,_=fecha((i*41+20)%365)
        if al>.02: hojita(c,960+400*math.cos(an),385+80*math.sin(an),.62+.18*math.sin(an),.12*math.sin(t*2+i),m,dd,al=max(0,min(1,al)))
    vin(c,a=.5+.2*s)
def p11(c,t,u,p):
    cam(c,1.12+.08*p,960,540); flz(c,'vacio'); polvo(c,t,60,'#d9c8ff',.8)
    def f():
        for k in range(16): a=k*math.pi/8+t*.6; c.move_to(960,470); c.line_to(960+900*math.cos(a),470+900*math.sin(a)); c.line_to(960+900*math.cos(a+.17),470+900*math.sin(a+.17)); c.close_path(); c.set_source_rgba(1,.85,.35,.22); c.fill()
        copa(c,960,800,1.35*back(rg(u,.05,.35))+.01)
        for a,r_,col in CU[:46]: conf(c,960+math.cos(a)*420*r_,(200+a*110+t*260)%820+100,t*5+a,col,24)
    c.save(); c.translate(0,-20); HZ.bola(c,t,f); c.restore()
    for q in(-1,1): X,Y=960+q*(330+12*math.sin(t*4+q)),820; tubo(c,[(960+q*560,1700),(960+q*520,1200),(X,Y+20)],100,TU['ropa'],b=12); el(c,X,Y,74,70); fs(c,TU['piel'],14); [ (c.save(),c.translate(X-q*30,Y-20),c.rotate(-q*(.15+i*.36)),el(c,0,-56,20,46),fs(c,TU['piel'],11),c.restore()) for i in range(4)]
    vin(c,a=.6)
def p12(c,t,u,p):
    d=.62; y=mix(-260,560,min(1,p/d)**2); atr=p>d; cam(c,1.14+.08*p+.10*back(rg(p,d,d+.12)),960,560); flz(c,'calle',4); tinte(c,'#ffd9b0',.4)
    if not atr: [line(c,[(1180+k*50-100,y-330-30*k%70),(1180+k*50-100,y-190)],8,'#ffffff') for k in range(5)]
    persona(c,760,1290,1.42,TU,eye='wide' if not atr else 'happy',look=(.8,-.7+p),mo='flat' if not atr else 'smile',cejas='enojo' if not atr else 'alza',hl=(-50,140),hr=(196,-10) if not atr else (200,-64),cr=(120,60),rot=.02+.04*atr)
    celular(c,1190,y if not atr else 590,.52,(p*7)*(not atr)+(-.10 if atr else 0),pant_fecha('14 FEB','2026','5:31'))
    if atr: el(c,1176,772,66,44); fs(c,TU['piel'],13); [line(c,[(1190+math.cos(a)*230,580+math.sin(a)*290),(1190+math.cos(a)*300,580+math.sin(a)*370)],14,'#ffd23c') for a in [i*math.pi/6 for i in range(12)]]
    vin(c,a=.5)
def p13(c,t,u,p):
    s=back(rg(p,.52,.70)); cam(c,1.04+.06*p,960,540); flz(c,'sala',6); EX=dict(PRIMA,ropa='#2b2b3a',ropa2='#e0243f',pelo='#120c14',estilo='gorra',gorra='#e0243f'); X=1210+max(0,p-.52)*160; persona(c,X,1280,1.35,EX,eye='happy' if p<.52 else 'wide',mo='smile' if p<.52 else 'o',hl=(-100,-30),cl_=(-90,50),hr=(40,140),rot=.02*math.sin(t*4)+.10*s)
    if p<.6: c.save(); c.translate(X-238,880); [ (line(c,[(0,60),(k*46,-60)],9,'#1f7a45'),el(c,k*46,-78,32,30),fs(c,'#e0243f',9)) for k in(-1,0,1)]; c.restore()
    persona(c,690,1280,1.35,TU,eye='tired' if p<.5 else 'open',look=(.8,0),mo='flat',cejas='enojo' if p>.5 else None,hl=(-40,140),hr=(50,140) if p<.5 else (150,-90),rot=-.02)
    if s>0: c.save(); c.translate(960,300); c.scale(max(.01,s)*1.18,max(.01,s)*1.18); c.rotate(-.10); caja(c,-330,-130,660,260,40,'#e0243f',18); text(c,'NO, GRACIAS',0,38,108,'#ffffff',INK,20); c.restore()
    vin(c,a=.5)
def p15(c,t,u,p):
    cam(c,1.10+.06*p,960,540); c.set_source_rgba(*rgb('#07050f')); c.paint(); c.move_to(880,-460); c.line_to(1040,-460); c.line_to(1340,1180); c.line_to(580,1180); c.close_path(); lin(c,0,-400,0,1180,((0,'#fff0c0',.34),(1,'#fff0c0',.08))); c.fill(); el(c,960,1165,390,70); c.set_source_rgba(1,.94,.75,.30); c.fill(); persona(c,960,1180,1.35,TU,eye='wide',look=(0,-.6),mo='flat',hl=(-40,150),hr=(40,150)); polvo(c,t,24,'#fff0c0',.5)
def p16(c,t,u,p):
    HZ.NX,HZ.NY=12,19; d=F['d2']-I['d2']; q=rg(u,d*.40,d*1.12); cam(c,1.55-.62*ss(rg(p,0,.8)),960,540,rot=.02*math.sin(t)); flz(c,'vacio'); HZ.muro(c,t,q,960,540,(5,9)); k=1+.25*max(0,math.sin(t*9))*(q<=0); x,y=960+(5-5.5)*112,540
    if q<.16: rr(c,x-58*k,y-58*k,116*k,116*k,20); c.set_line_width(13); c.set_source_rgba(1,.82,.24,1-q*6); c.stroke()
    vin(c,a=.55)
def p17(c,t,u,p):
    d=F['d3']-I['d3']
    if u<d*.40:
        m=ss(rg(u,d*.10,d*.32)); cam(c,1.25+.06*p,960,640); flz(c,'cocina',8); caja(c,LX,860,LW,1200,0,'#a5532f',16); x=mix(790,1010,m); el(c,790,878,120,22); c.set_source_rgba(*rgb('#5a2412',.6)); c.fill(); taza(c,x,875,1.9,'#18b3a6',1,t); tubo(c,[(1560,1500),(1500,1000),(x+270,770)],116,TU['ropa'],b=13); el(c,x+232,746,82,74); fs(c,TU['piel'],14); vin(c,a=.5); return
    q=rg(u,d*.62,d*1.08); v=u-d*.40; cam(c,1.0+.05*v,960,540); flz(c,'vacio'); luz(c,960,500,800,'#8fd0ff',.4*(1-q),'suma'); r=random.Random(5)
    for i in(-1,1): hojita(c,960+14*math.sin(t*2+i),500+i*690,2.1,.05*i,2,17+i,al=.55)
    sh=10*tem(t,1)*(0<q<1); c.save(); c.translate(960+sh,510); s=3.3*(1+.12*(1-back(rg(v,0,.2))))
    if q<1: c.save(); c.push_group(); c.scale(s,s); rr(c,-108,-120,216,240,20); fs(c,'#fffdf6',8); c.save(); rr(c,-108,-120,216,240,20); c.clip(); c.rectangle(-120,-130,240,82); fs(c,'#35b56a',0); c.restore(); rr(c,-108,-120,216,240,20); fs(c,None,8); text(c,'MARTES',0,-66,46,'#ffffff'); text(c,'17',0,58,118,INK); text(c,'MARZO',0,102,34,'#8a7f8c'); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(1-ss(q)); c.restore()
    for i in range(170):
        a0,b0=r.uniform(-350,350),r.uniform(-390,390); z=rg(q,r.uniform(0,.5),1); k=26*(1-z); e1,e2=r.uniform(100,600),r.uniform(-120,700); col=r.choice(['#fffdf6','#35b56a','#2b1622'])
        if q>0 and z>0: c.rectangle(a0+z*z*e1,b0-z*z*e2,k,k); fs(c,col,0)
    c.restore()
    if q>.55: c.save(); c.set_dash([34,26],t*50); rr(c,610,115,700,790,60); c.set_line_width(13); c.set_source_rgba(1,1,1,.8*rg(q,.55,.9)); c.stroke(); c.restore(); text(c,'¿?',960,600,280,mezcla('#1c1244','#ffffff',rg(q,.82,1)) if q>.82 else '#1c1244') if q>.82 else None
    vin(c,a=.55)
def p18(c,t,u,p):
    d=F['e1']-I['e1']; b=rg(u,d*.52,d*.80); e=ss(rg(p,.15,.9)); cam(c,.94+.80*e,mix(960,1248,e),mix(560,470,e)); flz(c,'cuarto',8); tinte(c,'#6a5aa8',.6); luz(c,1248,470,700,'#ff4f5e',.35*b,'suma'); caja(c,420,40,1080,1000,26,'#fffaf0',16,.1,.12); c.save(); rr(c,420,40,1080,1000,26); c.clip(); c.rectangle(400,30,1120,190); fs(c,CM[9],0); c.restore(); rr(c,420,40,1080,1000,26); fs(c,None,16); text(c,'OCTUBRE 2026',960,172,120,'#ffffff',INK,18)
    for i,z in enumerate('DLMMJVS'): text(c,z,528+i*144,296,56,'#8a5b4a')
    for n in range(1,32):
        w,f_=(n+3)%7,(n+3)//7; x=528+w*144; y=392+f_*136
        if n==9:
            if b>0: el(c,x,y-20,60,56); c.set_source_rgba(*rgb('#ff4f5e',.25*b)); c.fill()
            text(c,'9',x,y+4,86+14*b,mezcla(INK,'#d81f3a',b))
        else: text(c,str(n),x,y,66,mezcla(INK,'#b8a8a0',.45*b))
    if b>0: c.save(); c.translate(528+5*144,392+136-20); c.rotate(-.5); c.scale(1,.88); c.new_sub_path(); c.arc(0,0,74+4*math.sin(t*8),0,2*math.pi*1.08*b); c.set_line_width(15); c.set_source_rgba(*rgb('#d81f3a')); c.stroke(); c.restore()
    vin(c,a=.6)
def ida(c,t,u,p,llu=True):
    cam(c,1.16-.10*ss(p),960,560); flz(c,'calle',2); w=p*190; 
    if not llu: tinte(c,'#ffb27a',.45); luz(c,960,200,1100,'#ff9a5a',.35,'suma')
    persona(c,1180+w,1080,1.02-.16*p,AMIGO,espalda=True,step=math.sin(t*8),hl=(-26,140),hr=(26,140),rot=.02*math.sin(t*8),cy=8); persona(c,730,1300,1.35,TU,look=(.85,-.1),mo='sad',cejas='pena',hl=(-40,150),hr=(150,-30) if p>.25 else (50,140),cr=(100,50) if p>.25 else None,viento=-10)
    if llu:
        for i in range(26): X=440+(i*83)%1050; q=(t*2.2+i*.37)%1; el(c,X,960+(i*47)%420,8+40*q,2+8*q); c.set_line_width(3); c.set_source_rgba(.8,.9,1,.5*(1-q)); c.stroke()
        c.save(); ident(c); c.translate(-200,0); c.scale(1,1.5); lluvia(c,t,150,.5); c.restore(); tinte(c,'#6f7fd0',.35)
    vin(c,a=.62)
def p19(c,t,u,p): ida(c,t,u,p)
def garab(c,x,y,p,t,col,tail,sd):
    "globo con garabatos: discuten"
    if p<=0: return
    c.save(); c.translate(*tail); k=max(.01,back(min(1,p))); c.scale(k,k); c.translate(-tail[0],-tail[1])
    for lw in(1,0):
        rr(c,x-185,y-100,370,200,64); q=x+(40 if tail[0]>x else -40); c.move_to(q-34,y+92); c.line_to(*tail); c.line_to(q+34,y+92); c.close_path(); c.set_source_rgba(*rgb(INK if lw else '#ffffff'))
        if lw: c.set_line_width(24); c.stroke()
        else: c.fill()
    r=random.Random(sd+int(t*8))
    for j in range(3): c.move_to(x-130,y-50+j*50); [c.line_to(x-130+i*26,y-50+j*50+r.uniform(-19,19)) for i in range(1,11)]; c.set_line_width(13); c.set_source_rgba(*rgb(col)); c.stroke()
    c.restore()
def p20(c,t,u,p):
    d=F['f1']-I['f1']; k=d*.34; j=d*.60
    if u<k: e=back(rg(u,0,.25)); cam(c,1.0+.15*p,960,540); degr(c,((0,'#3a1f63',1),(.5,'#d84a5a',1),(1,'#1a0f33',1))); luz(c,960,520,800,'#ff8a5a',.6,'suma'); hojita(c,960,500,3.6*max(.02,mix(1.5,1,e) if e>0 else 1),-.05+.03*math.sin(t*3),9,9,col='#d81f3a'); vin(c,a=.6)
    elif u<j:
        cam(c,1.10+.1*p,960,540,dx=4*tem(t,1)); flz(c,'calle',3); tinte(c,'#ffb27a',.45); luz(c,960,200,1100,'#ff9a5a',.35,'suma'); m=.3+.9*abs(math.sin(t*15))
        persona(c,710,1290,1.32,TU,look=(.8,0),mo='open',mop=m,cejas='enojo',hl=(-50,120),hr=(70,-20+40*math.sin(t*12)),rot=.03); persona(c,1210,1290,1.32,AMIGO,look=(-.8,0),mo='open',mop=1.2-m*.7,cejas='enojo',hl=(-70,-20-40*math.sin(t*12)),hr=(50,120),rot=-.03); garab(c,720,250,rg(u,k,k+.2),t,'#e0243f',(720,480),3); garab(c,1190,60,rg(u,k+.15,k+.35),t,'#7a3fe0',(1200,480),9); vin(c,a=.5)
    else: ida(c,t,u,rg(u,j,d+.4),False)
def p21(c,t,u,p):
    a=ss(rg(p,.45,.75)); cam(c,1.35+.15*ss(p),960,480); flz(c,'calle',9); tinte(c,'#7a6ad0',.45); luz(c,960,900,700,'#8fe0ff',.55*a,'suma'); persona(c,960,1240,1.5,TU,eye='open',look=(0,mix(.1,.75,a)),mo='flat',cejas='pena' if p<.5 else 'alza',hl=(-40,150),hr=(mix(40,-60,a),mix(150,10,a)),cr=(90,70),viento=6*math.sin(t*3)); 
    if a>0: celular(c,980,mix(1400,900,a),.40,-.06,lambda q:(q.set_source_rgba(*rgb('#bfe9ff')),q.paint())); el(c,1010,mix(1500,985,a),48,42); fs(c,TU['piel'],13)
    vin(c,a=.6)
def llamada(nom,t,contesta=0):
    def f(c):
        lin(c,0,-376,0,376,((0,mezcla('#1b2a6b','#0f6b52',contesta),1),(1,mezcla('#0f1238','#0a3a3a',contesta),1))); c.paint()
        for k in range(3): q=(t*.9+k/3)%1; el(c,0,-90,96+110*q,96+110*q); c.set_line_width(7); c.set_source_rgba(1,1,1,.45*(1-q)); c.stroke()
        c.save(); el(c,0,-90,96,96); c.clip(); c.set_source_rgba(*rgb('#5fb0ff')); c.paint(); c.translate(0,150); c.scale(.62,.62); persona(c,0,185,1,AMIGO,mo='smile'); c.restore(); el(c,0,-90,96,96); fs(c,None,8,'#ffffff')
        text(c,nom,0,78,48,'#ffffff'); text(c,'00:01' if contesta else 'Llamando'+'.'*(int(t*4)%4),0,136,36,'#ffffff',font='Fredoka SemiBold'); el(c,0,268,56,56); fs(c,'#2fd06a',7); c.save(); c.translate(0,268); c.rotate(-.6); c.move_to(-26,-8); c.curve_to(-14,-24,14,-24,26,-8); c.set_line_width(16); c.set_source_rgba(1,1,1,1); c.stroke(); c.restore()
    return f
def p22(c,t,u,p):
    d=F['f3']-I['f3']; k=d+.18
    if u<k:
        cam(c,1.5+.06*p+.02*math.sin(t*30)*(math.sin(t*5)>0),960,540); flz(c,'calle',14); tinte(c,'#6a5ad0',.4); luz(c,960,540,800,'#6affb0',.3,'suma'); celular(c,960,520,1.15,.02*math.sin(t*2),llamada('Mi mejor amigo',t)); el(c,960+240,700,64,58); fs(c,TU['piel'],14); [ (el(c,960-222,590+i*58,36,27),fs(c,TU['piel'],12)) for i in range(1,4)]; vin(c,a=.6)
    else:      # contesta: pantalla partida
        v=u-k; e=back(rg(v,0,.18))
        for q,(P,fo,ti,x) in enumerate(((TU,'calle','#8f7ae0',1),(AMIGO,'cuarto','#ffcf8a',-1))):
            c.save(); c.rectangle(0,960*q,1080,960); c.clip(); c.translate(mix(900*x,0,e),960*q-20); c.scale(1.45,1.45); c.translate(-960+372,-170); flz(c,fo,8); tinte(c,ti,.4); persona(c,960,1010,1.12,P,eye='wide' if q else 'open',look=(0,0),mo='smile' if q else 'o',cejas='alza',hl=(-40,150),hr=(52,-104),cr=(120,-6)); celular(c,960+150*1.12,470,.23,.12); c.restore()
        line(c,[(-20,960),(1100,960)],20,'#ffffff'); bubble(c,['¿Bueno?'],240,1085,rg(v,.14,.32),(392,1225),80)
def p23(c,t,u,p):
    cam(c,1.02+.10*ss(p),960,540); flz(c,'noche',1); 
    for k,(cx,cy) in enumerate(((680,30),(1240,-90),(960,-240))):
        q=(t*.62+k*.33)%1; R=270*ss(q*1.8); al=1-q; luz(c,cx,cy,360,('#ffd23c','#ff7ab0','#6ad8ff')[k],.35*al,'suma'); [line(c,[(cx+R*.7*math.cos(a),cy+R*.7*math.sin(a)+60*q*q),(cx+R*math.cos(a),cy+R*math.sin(a)+76*q*q)],9,mezcla('#1a1748',('#ffd23c','#ff4f7a','#5fd0ff')[k],al)) for a in [i*math.pi/10 for i in range(20)]]
    for i in range(14): a=random.Random(i); q=(t*.11+a.random())%1; m,dd,_=fecha(i*26+5); hojita(c,430+a.random()*1060+40*math.sin(t+i),-500+q*1700,.42,.5*math.sin(t*1.4+i),m,dd,al=.75,volteo=math.cos(t*1.7+i))
    caja(c,LX,1110,LW,1200,0,'#3a2a5a',16); caja(c,560,1040,800,60,18,'#b4552f',14); [caja(c,x,1090,44,190,8,'#8a3f26',12) for x in(620,1256)]; r=.03*math.sin(t*9)
    persona(c,800,1040,1.28,TU,sentado=True,eye='happy',mo='open',mop=.7+.4*abs(math.sin(t*8)),hl=(-50,120),hr=(230,-10),cr=(120,-40),rot=.05+r); persona(c,1130,1040,1.28,AMIGO,sentado=True,eye='happy',mo='open',mop=.7+.4*abs(math.sin(t*8+1)),hl=(-20,140),hr=(50,120),rot=-.05-r); el(c,1130+98*1.28-14,1040-200*1.28+34,36,34); fs(c,TU['piel'],12)
    vin(c,a=.5)
def p24(c,t,u,p):
    cam(c,1.42+.08*ss(p),960,540); flz(c,'noche',9); luz(c,960,540,900,'#6affb0',.35,'suma')
    def f(q):
        lin(q,0,-376,0,376,((0,'#2b1a6b',1),(1,'#0f6b52',1))); q.paint(); el(q,0,-110,110,110); q.set_source_rgba(1,1,1,.16); q.fill_preserve(); q.set_dash([22,18],t*40); q.set_line_width(8); q.set_source_rgba(1,1,1,.9); q.stroke(); q.set_dash([]); text(q,'?',0,-58,160,'#ffffff'); text(q,'31 DIC 2026',0,96,50,'#ffffff')
        s=1+.10*abs(math.sin(t*6)); el(q,0,240,74*s,74*s); fs(q,'#2fd06a',8); q.save(); q.translate(0,242); q.rotate(-.6); q.move_to(-34,-10); q.curve_to(-18,-32,18,-32,34,-10); q.set_line_width(21); q.set_source_rgba(1,1,1,1); q.stroke(); q.restore()
    celular(c,960,625,1.0,.03*math.sin(t*2),f); vin(c,a=.6); k=back(rg(u,.04,.28)); tit(c,'¿A QUIÉN LE VAS',330,132,'#ffffff',k); tit(c,'A HABLAR HOY?',480,150,'#ffd23c',k)
PL=[(0,p1,''),(I['a2']-.06,p2,'w'),(I['a3']-.06,p3,'w'),(I['a4']-.08,p4,''),(I['a4']+(F['a4']-I['a4'])*.42,p5,''),(I['a5']-.06,p6,''),(I['b1']-.12,p7,'w'),(I['b2']-.08,p8,'w'),(I['b3']-.08,p9,''),(I['b4']-.08,p10,''),(I['c1']-.08,p11,'w'),(I['c2']-.05,p12,'w'),(I['c3']-.05,p13,'w'),(I['d1']-.12,p15,''),(I['d2']-.08,p16,''),(I['d3']-.08,p17,''),(I['e1']-.10,p18,''),(I['e2']-.08,p19,''),(I['f1']-.10,p20,''),(I['f2']-.10,p21,''),(I['f3']-.08,p22,''),(I['f4']-.12,p23,''),(I['f5']-.10,p24,'')]
def audio(wav):
    from sonido import Mezcla,colchon,box,mar,tuba,kick,noise,sl,bell,brass
    M=Mezcla(FIN); P={k.__name__:round(a*30)/30 for a,k,_ in PL}
    for i,*_ in G: M.habla(I[i],V[i],1.0)
    z=noise(P['p4']+.02,[300,3800],'band',0); n=len(z); M.e(0,z*np.linspace(.15,1,n)**2*(1+.5*np.sin(np.linspace(0,60,n))),.17); M.e(0,sl(900,140,P['p2'],'saw'),.028); x=0
    while x<P['p4']-.1: M.e(x,mar(96 if int(x*9)%2 else 91,.06),.10); x+=.11
    for k in range(3): M.e(P['p2']+.05+k*.12,noise(.5,[200,2500],'band',5)[::-1],.35)
    M.golpe(P['p2']+(P['p3']-P['p2'])*.9,.6); [M.e(P['p3']+.06+k*.075,sl(320+k*38,760+k*38,.07),.10) for k in range(12)]; M.golpe(P['p4'],.9); [M.e(P['p5']+.02+k*.16,box(88,.35),.10) for k in range(3)]
    r=P['p5']+(P['p6']-P['p5'])*.47; M.golpe(r,.45); M.cristal(r,(76,81,88),.07); M.golpe(P['p6'],1.1); M.metales(P['p6'],(45,51,57),.7,.07)
    M.pizz(P['p7'],P['p10'],(57,64,69,72,69,64,55,62,67,71,67,62),.085,.25); [M.m(y,colchon(m,4.6),.035) for y in np.arange(P['p7'],P['p10'],4) for m in(45,57,60,64)]
    y=P['p8']+(F['b2']-I['b2'])*.60; M.e(y,box(84,.5),.13); M.e(y+.10,box(91,.6),.13); M.metales(P['p9'],(50,53,56),.5,.05); [M.m(P['p10'],colchon(m,P['p11']-P['p10']+.6),.07) for m in(45,52,57,60)]
    a,b=P['p11'],P['p15']; j=0; x=a
    while x<b-.1:
        ac=((60,64,67,72),(57,60,64,69),(65,69,72,77),(67,71,74,79))[int((x-a)//2)%4]; M.m(x,mar(ac[j%4]+12,.3),.12)
        if j%2==0: M.m(x,tuba(ac[0]-24,.22),.30); M.m(x,kick(),.34)
        else: M.m(x,bell(),.10)
        x+=.25; j+=1
    q=P['p13']-P['p12']; M.woosh(P['p12']); M.e(P['p12'],sl(1500,260,q*.6),.05); M.e(P['p12']+q*.62,noise(.12,[700,5000],'band',18),.6); M.cristal(P['p12']+q*.64,(84,91),.08); M.golpe(P['p13']+(P['p15']-P['p13'])*.54,.8)
    M.golpe(P['p15'],1.0); [M.m(P['p15'],colchon(m,P['p18']-P['p15']+.8),.085) for m in(33,45,52,56)]
    r=P['p16']+(F['d2']-I['d2'])*.42; [M.e(r+k*.075,mar(100-k,.12),.07) for k in range(26)]; M.e(r,sl(420,60,1.9),.10)
    d=F['d3']-I['d3']; M.e(P['p17']+d*.12,noise(.36,[180,900],'band',3),.5); M.e(P['p17']+d*.34,box(86,.4),.08); M.e(P['p17']+d*.62,noise(.7,[1200,7000],'band',3),.35); M.e(P['p17']+d*.62,sl(700,90,.7),.10)
    [M.m(P['p18'],colchon(m,P['p20']-P['p18']+.8),.08) for m in(38,45,53,57)]; d=F['e1']-I['e1']; M.e(P['p18']+d*.54,noise(.45,[900,3200],'band',2),.4); M.golpe(P['p18']+d*.8,.7)
    ll=noise(P['p20']-P['p19']+.1,[700,6500],'band',0); M.e(P['p19'],ll*np.minimum(1,np.linspace(0,8,len(ll))),.075); [M.m(P['p19']+.2+k*.5,box(m,1.6),.14) for k,m in enumerate((69,68,65,64,62))]
    d=F['f1']-I['f1']; M.golpe(P['p20'],1.0); [M.m(P['p20'],colchon(m,P['p21']-P['p20']+.6),.085) for m in(36,48,51,55)]; x=P['p20']+d*.34; M.voz(x+.1,.5,130,.20); M.voz(x+.65,.45,180,.20); [M.m(P['p20']+d*.62+k*.45,box(m,1.5),.13) for k,m in enumerate((67,65,63,62))]
    # se abre: de menor a mayor
    [M.m(P['p21'],colchon(m,P['p23']-P['p21']+.8),.085) for m in(41,53,57,60)]; [M.m(P['p21']+.1+k*.42,box(m,1.3),.13) for k,m in enumerate((65,69,72,76))]
    d=F['f3']-I['f3']; [M.e(P['p22']+k*.09,(np.sin(2*np.pi*440*np.arange(int(.08*44100))/44100)+np.sin(2*np.pi*480*np.arange(int(.08*44100))/44100))*np.hanning(int(.08*44100)),.09) for k in range(7)]; M.cristal(P['p22']+d+.18,(72,76,79,84),.10)
    a=P['p23']; M.golpe(a,.7); [M.m(a,colchon(m,FIN-a+.2),.095) for m in(48,55,60,64)]; mel=(72,76,79,84,83,79,76,79,81,84,88,84,79,84,88,91,88,84); x=a; j=0
    while x<FIN-.35: M.m(x,box(mel[j%len(mel)],1.4),.13); M.m(x,mar(mel[j%len(mel)]-12,.3),.06); x+=.32; j+=1
    [M.e(a+.25+k*.55,noise(.7,[150,1800],'band',6),.22) for k in range(6)]; M.guarda(wav)
if __name__=='__main__': correr(sys.argv,PL,FIN,SUB,audio,'/tmp/oe.wav')
