"Pensamientos de tamal 2: las navidades de antes"
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from cine import *
import sonido as s
from guion import G
V,I,F,FIN=guion_voz(G,'/tmp/voz_nav.pkl',ini=.3,narr='filosofo'); SUB=trozos_sub(G,I,F,15)
def at(i,f): return I[i]+(F[i]-I[i])*f
def motas(c,t,n=26,col='#fff2c0',a=.6):
    for k in range(n): x=(k*151+t*(12+k%5*6))%1240-80; y=1500-((k*223+t*(26+k%7*9))%1500); r=3+k%4*1.6; el(c,x,y,r,r); c.set_source_rgba(*rgb(col,a*(.4+.6*abs(math.sin(t*1.3+k))))); c.fill()
def nieve(c,t,n=40,a=.8):
    for k in range(n): el(c,(k*137+40*math.sin(t+k)+t*20)%1300-100,(k*211+t*(70+k%5*22))%2300-250,3+k%4*1.7,3+k%4*1.7); c.set_source_rgba(1,1,1,a); c.fill()
def n1(c,t,u,p): # nino ante el arbol gigante
    q=ss(p); cam(c,1.0,540,mix(1420,900,q)); fondo(c,'nochebuena',3); luz(c,620,900,900,'#ffd27a',.3,'suma'); arbol(c,640,1660,1.65,t,1,pisos=6); regalo(c,930,1700,190,150,'#e0243f','#ffd23c'); regalo(c,420,1720,150,120,'#2f5fb8','#ffffff'); piso(c,215,1600,150); nino(c,215,1600,1.0,eye='brillo',ojos=1.05,look=(.6,-.8),mo='open',mop=1,cejas='alza',hl=(-30,-90),hr=(40,-100)); motas(c,t,30)
def n2(c,t,u,p): # contabas los dias / hasta el cielo
    if u<1.45:
        cam(c,1.1+.1*p,540,1220); fondo(c,'cuarto'); caja(c,80,560,470,470,18,'#fffaf0',13); caja(c,80,560,470,96,18,ROJO,12); text(c,'DICIEMBRE',315,630,62,'#ffffff'); 
        for k in range(24):
            x=128+(k%6)*75; y=715+(k//6)*78; text(c,str(k+1),x,y+14,38,INK)
            if k<int(rg(u,.1,1.2)*23): line(c,[(x-20,y-18),(x+20,y+18)],9,ROJO); line(c,[(x+20,y-18),(x-20,y+18)],9,ROJO)
        el(c,128+5*75,715+3*78,34,34); fs(c,None,8,'#1fae5d'); caja(c,190,1180,700,330,40,'#6b3a1d',14); caja(c,300,1220,480,130,46,'#f4f1ff',12); nino(c,560,1405-abs(math.sin(t*11))*26,1.18,legs=0,eye='brillo',ojos=1.05,look=(-.6,-.5),mo='open',mop=1,hl=(-30,-60),hr=(30,-60))
        b=lambda:(c.move_to(170,1440),c.curve_to(330,1395,750,1395,910,1440),c.line_to(930,1760),c.line_to(150,1760),c.close_path()); b(); fs(c,'#e0486f',0); vol(c,b,540,1560,480,.12,.4); b(); fs(c,None,13); vineta(c,'#04061c',.5)
    else:
        q=ss(rg(u,1.45,3.9)); cam(c,1.0,540,mix(1520,900,q)); fondo(c,'cielo'); arbol(c,600,1640,1.55,t,1,pisos=7); nino(c,190,1690,.72,eye='brillo',look=(.5,-1),mo='o',hl=(-10,-60),hr=(10,-60)); nieve(c,t,34)
def n3(c,t,u,p): # veinte minutos / al ombligo
    cam(c,1.08+.1*p,540,1300); fondo(c,'nochebuena',4); tinte(c,'#9aa0c4',.7)
    a=t*9*(u<1.75)+0; c.save(); c.translate(800,760); el(c,0,0,140,140); fs(c,'#fff8e8',14); [line(c,[(114*math.cos(i*math.pi/6),114*math.sin(i*math.pi/6)),(126*math.cos(i*math.pi/6),126*math.sin(i*math.pi/6))],7) for i in range(12)]; h=min(1,u/1.6)*2*math.pi/3; c.move_to(0,0); c.arc(0,0,104,-math.pi/2,-math.pi/2+h); c.close_path(); fs(c,'#ff9d4a',0); line(c,[(0,0),(94*math.sin(h),-94*math.cos(h))],13); el(c,0,0,12,12); fs(c,ROJO,0); c.restore()
    piso(c,390,1690,230); piso(c,740,1690,120); tamal(c,390,1690,h=480,w=350,eye='open',ojos=1.05,look=(.8,(.1 if u<1.9 else .9)),mo='flat',hl=(-40,60),hr=(60,30)); arbol(c,745,1690,.40,t,.7*(math.sin(t*11)>-.3),pisos=3,triste=True); vineta(c,'#0b0820',.55)
def bici(c,x,y,k,t):
    c.save(); c.translate(x,y); c.scale(k,k)
    for q in(-1,1):
        el(c,q*130,0,88,88); fs(c,None,20); el(c,q*130,0,88,88); fs(c,None,7,'#ffffff')
        for i in range(4): a=t*2+i*math.pi/4; line(c,[(q*130+80*math.cos(a),80*math.sin(a)),(q*130-80*math.cos(a),-80*math.sin(a))],4)
    for P in([(-130,0),(-50,-140),(80,-140),(0,0),(-130,0)],[(-50,-140),(0,0)],[(80,-140),(130,0)]): line(c,P,28); line(c,P,14,ROJO)
    line(c,[(-50,-140),(-66,-190)],16); line(c,[(-104,-194),(-26,-194)],24); line(c,[(80,-140),(66,-210),(120,-224)],18); regalo(c,20,-60,0.1,0.1,ROJO,'#ffd23c',.01); c.restore()
def nube(c,x,y,w,h):
    P=[(-.36,.1,.3),(-.12,-.16,.34),(.16,-.14,.34),(.38,.1,.28),(0,.18,.44)]
    for lw in(1,0):
        for a,b,r in P: el(c,x+a*w,y+b*h,r*w,r*h*1.25); fs(c,'#ffffff' if not lw else INK,0 if not lw else 26)
def n4(c,t,u,p): # bici / recibo de la luz
    if u<1.75:
        cam(c,1.05+.08*p,540,1330); fondo(c,'nochebuena',4); luz(c,540,900,800,'#ffd27a',.25,'suma'); piso(c,540,1700,190); nino(c,540,1690,1.45,eye='brillo',look=(.1,-.8),mo='smile',cejas='alza',hl=(80,-30),hr=(-80,-30)); el(c,420,1120,22,18); fs(c,'#ffffff',9); el(c,455,1045,32,26); fs(c,'#ffffff',9); nube(c,560,780,640,330); bici(c,560,850,.92,t); motas(c,t)
    else:
        v=u-1.75; cam(c,1.12+.1*rg(v,0,2),540,1260,0,tem(t,3) if v>.9 else 0); fondo(c,'nochebuena',6); tinte(c,'#8f96bd',.75); L=mix(120,860,back(rg(v,.05,.6))); tamal(c,350,1660,legs=0,h=520,w=370,eye='wide' if v>.5 else 'open',ojos=1.15,look=(.8,.1),mo='dientes' if v>.5 else 'flat',cejas='pena',hl=(60,-40),hr=(110,-60)); caja(c,620,820,330,L,10,'#fffaf0',12); text(c,'LUZ',785,910,84,'#e08a1e',INK,10)
        c.save(); c.rectangle(620,820,330,max(1,L-14)); c.clip(); [line(c,[(655,970+i*58),(655+(180 if i%2 else 130),970+i*58)],10,'#b9b3c4') or line(c,[(860,970+i*58),(915,970+i*58)],10,'#b9b3c4') for i in range(8)]; text(c,'$$$$',785,1540,96,ROJO,INK,12); c.restore(); [gota(c,x,y+((t*140+k*50)%100),1) for k,(x,y) in enumerate(((205,1210),(480,1190)))]; vineta(c,'#0b0820',.55)
def mesita(c,x,y,k=1):
    c.save(); c.translate(x,y); c.scale(k,k); [line(c,[(q*190,-150),(q*215,0)],30) or line(c,[(q*190,-150),(q*215,0)],13,'#ffc23c') for q in(-1,1)]; caja(c,-260,-190,520,56,20,'#ff5a6e',12); 
    for q in(-140,20,150): el(c,q,-200,52,14); fs(c,'#ffffff',8)
    c.restore()
def gorrito(c,x,y,k,col): c.save(); c.translate(x,y); c.scale(k,k); c.move_to(-58,0); c.line_to(0,-130); c.line_to(58,0); c.close_path(); fs(c,col,11); el(c,0,-132,17,17); fs(c,'#ffffff',8); c.restore()
def n5(c,t,u,p): # odiabas la mesa de los ninos
    cam(c,1.06+.08*p,540,1370); fondo(c,'comedor',2); conchita(c,235,1650-abs(math.sin(t*8))*24,.78,mo='open',mop=.9,look=(.6,0),hl=(-20,-120),hr=(20,-120)); gorrito(c,235,1650-300-abs(math.sin(t*8))*24,.8,'#5fd0ff'); c.save(); c.translate(860,1650); c.scale(.72,.72); bolillo(c,0,0,1,eye='happy',cola=.6*math.sin(t*18)); c.restore(); nino(c,545,1610,1.5,eye='open',look=(-.7,-.6),mo='flat',cejas='enojo',hl=(60,20),hr=(-60,20)); gorrito(c,545,1610-1.5*285,.8,'#ffc23c'); mesita(c,545,1730,1.1)
    for k in range(7): q=(t*.9+k/7)%1; X=235+q*640; Y=1290-260*math.sin(q*math.pi); el(c,X,Y,13,13); fs(c,('#8be86a','#ff8bd0','#ffd23c')[k%3],6)
def n6(c,t,u,p): # hoy darias lo que fuera
    cam(c,1.25-.2*ss(p),540,1310); fondo(c,'comedor',4); tinte(c,'#6e70b8',.72); luz(c,540,1300,560,'#ffd08a',.3,'suma'); piso(c,540,1700,360); tamal(c,540,1690,h=520,w=380,legs=20,eye='brillo',ojos=1.05,look=(0,.5),mo='flat' if u<1.6 else 'smile',cejas='pena',hl=(-70,95),hr=(70,95)); gorrito(c,540,1690-20-505,.85,'#ffc23c'); mesita(c,540,1720,.92)
    a=.5*ss(rg(u,.8,2.0)); capa(c,a,lambda:(conchita(c,190,1660,.7,mo='smile',look=(.6,0)),nino(c,900,1660,1.0,eye='happy',mo='smile'))); motas(c,t,20); vineta(c,'#0b0820',.65)
def n7(c,t,u,p): # Heraclito y el rio
    cam(c,1.02+.08*p,540,1120); fondo(c,'griego'); el(c,250,620,86,86); fs(c,'#ffd23c',0)
    c.move_to(-300,1290); c.curve_to(200,1240,500,1300,1400,1250); c.line_to(1400,1660); c.line_to(-300,1660); c.close_path(); fs(c,'#2f86a8',13,'#2a1410')
    for j in range(5):
        for i in range(8): x=(i*230+t*(150+j*22)+j*70)%1900-400; y=1335+j*62; c.move_to(x,y); c.curve_to(x+35,y-26,x+70,y+22,x+115,y-4); c.set_line_width(10); c.set_source_rgba(*rgb('#bfe8f2')); c.stroke()
    c.save(); c.translate(790,1290); c.scale(.92,.92); abuelo(c,0,0,1,look=(-.8,.1),mo='open',mop=.4+.5*abs(math.sin(t*11)),cejas='alza',sombrero=False,hl=(-120,-60-30*math.sin(t*5)),hr=(40,40)); c.move_to(-150,-190); c.line_to(100,-262); c.line_to(150,-190); c.line_to(140,-62); c.line_to(-130,-62); c.close_path(); fs(c,'#ffffff',12); line(c,[(-100,-170),(90,-226)],7,'#c9c3d6'); line(c,[(-100,-120),(125,-176)],7,'#c9c3d6')
    for q in(-1,1):
        for i in range(4): c.save(); c.translate(q*(100-i*17),-398-i*13); c.rotate(q*(-.9+i*.25)); el(c,0,0,30,12); fs(c,'#2fb96a',7); c.restore()
    c.restore(); b=10*math.sin(t*2.4); tamal(c,330,1470+b,h=400,w=320,legs=0,eye='open' if u<2.6 else 'wide',look=(.7,-.3) if u<2.6 else (0,.9),mo='flat' if u<2.6 else 'o',cejas=None if u<2.6 else 'alza',hl=(-60,-40),hr=(60,-40)); c.rectangle(150,1400+b*.3,370,130); fs(c,'#2f86a8',0); line(c,[(150,1400),(240,1386),(330,1402),(420,1386),(520,1400)],10,'#bfe8f2'); tinte(c,'#ffd9a8',.22); vineta(c,'#2a0c04',.45)
def fotito(c,x,y,k,rot,f):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); caja(c,-150,-180,300,360,12,'#fffaf0',12); rr(c,-126,-156,252,264,6); c.save(); c.clip(); lin(c,0,-156,0,108,((0,'#7a3f86',1),(1,'#ffb26a',1))); c.paint(); f(); c.restore(); rr(c,-126,-156,252,264,6); fs(c,None,8); c.restore()
def n8(c,t,u,p): # tampoco a la misma navidad
    cam(c,1.0+.08*p,540,1180); fondo(c,'cielo'); c.move_to(-300,1400); c.curve_to(200,1360,800,1440,1400,1390); c.line_to(1400,2600); c.line_to(-300,2600); c.close_path(); lin(c,0,1390,0,2100,((0,'#5a4fa8',1),(1,'#1a1440',1))); c.fill()
    for j in range(7):
        for i in range(7): x=(i*260+t*(90+j*20)+j*90)%1900-400; y=1460+j*70; line(c,[(x,y),(x+90,y-3)],7,'#a79be8')
    for k,(f,y,s_) in enumerate(((lambda:nino(c,0,120,.72,eye='happy',mo='smile'),1440,0),(lambda:arbol(c,0,105,.24,t,1,pisos=3),1560,.34),(lambda:abuela(c,0,130,.42,ojo='happy',mo='smile'),1690,.68))): x=-150+((u*.13+s_)%1)*1450; fotito(c,x,y+14*math.sin(t*1.7+k),.72,.12*math.sin(t*1.1+k),f)
    piso(c,250,1390,150); tamal(c,250,1390,h=360,w=290,legs=24,eye='open',look=(.8,.7),mo='flat',cejas='pena',hl=(-20,60),hr=(20,60)); motas(c,t,20,'#fff2a0',.8); vineta(c,'#07031c',.5)
def n9(c,t,u,p): # lo que no viste: puerta entreabierta
    q=ss(rg(u,.5,1.7)); cam(c,1.1+.12*p,mix(430,500,q),1240); fondo(c,'cuarto'); tinte(c,'#7f8ae0',.55); caja(c,760,640,330,850,8,'#4a3f86',14); c.rectangle(760,650,16+70*q,835); fs(c,'#ffd98a',0); c.move_to(776,1485); c.line_to(776+70*q,1485); c.line_to(560+60*q,1900); c.line_to(300-80*q,1900); c.close_path(); c.set_source_rgba(1,.85,.5,.34); c.fill(); luz(c,800,1100,420,'#ffcf7a',.45*(.4+.6*q),'suma')
    caja(c,60,1230,560,300,36,'#6b3a1d',14); caja(c,110,1260,300,110,44,'#f4f1ff',12); nino(c,270,1440,1.05,legs=0,eye='sleep',mo='smile',hl=(30,10),hr=(-30,10)); b=lambda:(c.move_to(40,1470),c.curve_to(200,1420,500,1420,650,1470),c.line_to(660,1760),c.line_to(30,1760),c.close_path()); b(); fs(c,'#e0486f',0); vol(c,b,340,1590,340,.12,.4); b(); fs(c,None,13); text(c,'z',470,1180-30*((t*.6)%1),64,'#ffffff',INK,10); vineta(c,'#04061c',.7,640,1150,380,1000)
def tarde(c,t): # cocina de madrugada
    fondo(c,'cocina',3); tinte(c,'#5a63b0',.8); luz(c,540,900,760,'#ffc56a',.42,'suma'); line(c,[(540,-300),(540,560)],9); c.move_to(400,640); c.line_to(470,555); c.line_to(610,555); c.line_to(680,640); c.close_path(); fs(c,'#e8a33d',12); el(c,540,646,40,24); fs(c,'#fff6d0',8)
    c.save(); c.translate(870,740); el(c,0,0,96,96); fs(c,'#fff8e8',12); line(c,[(0,0),(56,0)],13); line(c,[(0,0),(0,-74)],9); c.restore()
def n10(c,t,u,p): # abuela a las tres
    k=0 if t<at('d2',.47) else 1 if t<at('d2',.64) else 2 if t<at('d2',.80) else 3
    cam(c,1.06+.10*p,540,1250); tarde(c,t); st=math.sin(t*10); ye='tired'
    if k==0: abuela(c,540,1590,1.2,ojo='tired' if not .9<u%1.6<1.15 else 'sleep',look=(0,.6),mo='onda' if u%1.6>.8 else 'flat',hl=(-40,50),hr=(110,40)); caja(c,120,1530,840,70,10,'#5b3218',13); text(c,'3:00 AM',870,900,56,'#ffd23c',INK,12)
    elif k==1: abuela(c,540,1500,1.2,ojo='tired',look=(0,.7),mo='flat',hl=(40,30),hr=(-40+28*st,20)); caja(c,120,1530,840,70,10,'#5b3218',13); olla(c,540,1530,.72,vapor=1,t=t,tapa_op=12*abs(st),partes='act')
    elif k==2: abuela(c,540,1500,1.2,ojo='tired',look=(0,.7),mo='smile',hl=(60+10*st,40),hr=(-60-10*st,40)); caja(c,120,1530,840,70,10,'#5b3218',13); regalo(c,540,1530,250,170,ROJO,'#ffd23c'); regalo(c,250,1530,150,120,'#2f5fb8','#ffffff'); regalo(c,840,1530,170,100,'#1fae5d','#ffd23c')
    else:
        abuela(c,540,1500,1.2,ojo='tired',look=(.2,.8),mo='flat',cejas='pena',hl=(-10,40),hr=(30,30)); caja(c,120,1530,840,70,10,'#5b3218',13)
        for j,n in enumerate((4,3,1)):
            for i in range(n): el(c,330+j*170,1518-i*24,56,20); fs(c,'#ffc93c',9); 
        el(c,790,1500-70*abs(math.sin(t*6)),44,44); fs(c,'#ffc93c',10); text(c,'$',790,1518-70*abs(math.sin(t*6)),50,'#a86a10')
    motas(c,t,14); vineta(c,'#06081e',.6)
def n11(c,t,u,p): # cansadisima y sonriendo
    g=ss(rg(u,1.35,1.65)); cam(c,1.5+.12*p,540,1240); fondo(c,'cocina',9); tinte(c,'#5a63b0',.75); luz(c,540,900,640,'#ffc56a',.4,'suma')
    if u<1.4: abuela(c,540,1620,1.3,ojo='tired',look=(0,.8),mo='onda',cejas='pena',hl=(-10,70),hr=(10,70),rot=.05)
    else: abuela(c,540,1620-10*math.sin(g*math.pi),1.3,ojo='happy',mo='open',mop=.9,look=(-.5,.4),hl=(-20,-90),hr=(20,60)); capa(c,g,lambda:nino(c,190,1780,1.25,legs=0,eye='open',look=(.8,-.7),mo='smile',hl=(-10,40),hr=(60,-60)))
    motas(c,t,14); vineta(c,'#06081e',.65,540,1170,280,860)
def n12(c,t,u,p): # no era magica: se apaga
    cam(c,1.0+.05*p,540,1080); fondo(c,'nochebuena',4); tinte(c,'#2a2f66',.88); arbol(c,540,1660,1.15,t,0,pisos=5,est=True); nieve(c,t,0); vineta(c,'#03041a',.8)
def corona(c,cx,by,quien,peq,t,q,estr=True):
    "alguien levanta a alguien para poner la estrella"
    quien(cx,by); peq(cx+4,by-470-60*q)
def n13(c,t,u,p): # alguien la hacia magica: abuela levanta al nino
    q=back(rg(u,.15,.75)); on=ss(rg(u,.7,1.3)); cam(c,1.04+.08*p,520,1140); fondo(c,'nochebuena',4); luz(c,700,900,900,'#ffd27a',.38*on,'suma'); arbol(c,760,1680,1.05,t,on,est=False,pisos=4); piso(c,330,1690,230)
    abuela(c,330,1690,1.1,ojo='happy',mo='smile',hl=(60,-300),hr=(30,-320)); nino(c,400,1160-70*q,.95,legs=30,eye='brillo',look=(.8,-.2),mo='open',mop=.9,hl=(-30,40),hr=(150,-110)); X=mix(620,760,ss(rg(u,.4,.75))); Y=mix(880,640,ss(rg(u,.4,.75))); estrella(c,X,Y,1.05,.1*math.sin(t*3),br=.3+.9*on); motas(c,t,34*(1 if on>.5 else 0)); 
    if .7<u<1.0: c.set_source_rgba(1,.95,.7,.55*(1-(u-.7)/.3)); c.paint()
    vineta(c,'#120a2a',.45)
def n14(c,t,u,p): # la nina mira tu arbol chiquito -> hasta el cielo
    k=at('f1',.56)-CT[13]
    if u<k: cam(c,1.12+.1*rg(u,0,k),560,1400); fondo(c,'nochebuena',4); luz(c,650,1400,600,'#ffd27a',.25,'suma'); piso(c,640,1690,140); piso(c,330,1690,130); arbol(c,660,1690,.46,t,1,pisos=3); conchita(c,330,1690,.62,mo='smile',look=(.8,-.4),hl=(-10,40),hr=(30,-40)); tamal(c,900,1690,h=430,w=325,eye='open',look=(-.9,.4),mo='flat',hl=(-20,60),hr=(20,60)); motas(c,t,18); vineta(c,'#0b0820',.5)
    else:
        v=u-k; q=ss(rg(v,0,2.6)); cam(c,1.0,540,mix(1520,900,q)); fondo(c,'cielo'); arbol(c,620,1640,1.55,t,1,pisos=7); conchita(c,170,1690,.6,mo='open',mop=1,look=(.6,-1),hl=(-10,-130),hr=(10,-130),cejas='alza'); nieve(c,t,34); motas(c,t,20)
def n15(c,t,u,p): # te la pasaron: tu levantas a la nina, la abuela mira
    a=at('f2',.45)-CT[14]
    if u<a: # luz que pasa de mano en mano
        q=ss(rg(u,.1,a)); cam(c,1.15+.08*rg(u,0,a),550,1310); fondo(c,'nochebuena',7); tinte(c,'#5a5aa8',.55); abuela(c,250,1640,1.0,look=(.8,0),mo='smile',ojo='open',hr=(150,-30),hl=(-20,60)); tamal(c,850,1640,h=440,w=325,legs=0,eye='brillo',look=(-.7,.1),mo='smile',cejas='alza',hl=(-95,-10),hr=(20,60)); X=mix(490,640,q); Y=1310-70*math.sin(q*math.pi); luz(c,X,Y,420,'#ffe08a',.8,'suma'); estrella(c,X,Y,.8,t*.8,br=1.2); motas(c,t,24); vineta(c,'#0b0820',.55)
    else:
        v=u-a; q=back(rg(v,0,.5)); cam(c,1.02+.06*rg(v,0,3),500,1160); fondo(c,'nochebuena',4); luz(c,700,900,900,'#ffd27a',.38,'suma'); capa(c,.95,lambda:abuela(c,110,1650,.78,look=(.8,-.3),ojo='brillo',mo='smile',hl=(40,-20),hr=(-40,-20))); arbol(c,800,1680,1.05,t,1,est=False,pisos=4); piso(c,425,1690,210); tamal(c,425,1690,h=450,w=340,eye='happy',mo='smile',hl=(30,-330),hr=(-10,-340)); conchita(c,450,1150-60*q,.62,mo='open',mop=1,look=(.8,-.4),hl=(-20,40),hr=(150,-120)); estrella(c,mix(640,800,ss(rg(v,.2,.6))),mix(860,640,ss(rg(v,.2,.6))),1.05,.1*math.sin(t*3),br=1.1); motas(c,t,36); vineta(c,'#120a2a',.4)
def fA(c,t): # antes era mejor
    fondo(c,'nochebuena',5); tinte(c,'#ffb27a',.55); luz(c,600,1100,800,'#ffb84d',.3,'suma'); arbol(c,740,1560,1.0,t,1,pisos=5); piso(c,310,1560,170); nino(c,310,1550,1.35,eye='happy',mo='open',mop=.9,hl=(-40,-90),hr=(40,-90)); motas(c,t,18)
def fB(c,t): # ahora me toca a mi
    fondo(c,'nochebuena',5); tinte(c,'#7fe0d2',.5); luz(c,600,1200,700,'#fff0b0',.22,'suma'); arbol(c,760,1510,.85,t,1,pisos=4); piso(c,360,1550,230); tamal(c,310,1550,h=450,w=340,eye='open',look=(.4,.6),mo='smile',hl=(-30,50),hr=(110,-20)); regalo(c,560,1370,150,120,ROJO,'#ffd23c'); conchita(c,840,1560,.75,mo='open',mop=.9,look=(-.8,0),hl=(-20,-120),hr=(20,-120)); motas(c,t,18)
def n16(c,t,u,p): opcion(c,t,u,p,'A','ANTES ERA MEJOR',fA)
def n17(c,t,u,p):
    if u<1.75: opcion(c,t,u,p,'B','ME TOCA A MÍ',fB); return
    v=u-1.75; cam(c,1.0+.08*rg(v,0,3),540,1100); fondo(c,'nochebuena',3); luz(c,540,1100,900,'#ffd27a',.35,'suma'); arbol(c,540,1600,1.15,t,1,pisos=4); piso(c,200,1690,200); piso(c,870,1690,190); abuela(c,200,1690,.98,ojo='happy',mo='smile',hl=(-10,50),hr=(30,-40)); tamal(c,860,1690,h=430,w=325,eye='happy',mo='smile',hl=(-60,-60),hr=(30,-150-20*math.sin(t*6))); conchita(c,470,1720,.55,mo='open',mop=.8,look=(.2,-.4),hl=(-20,-100),hr=(20,-100)); c.save(); c.translate(650,1720); c.scale(.42,.42); bolillo(c,0,0,1,eye='happy',cola=.6*math.sin(t*18)); c.restore(); motas(c,t,34)
    k=max(.01,back(rg(v,.1,.4))); insignia(c,200,620,'A',NA,.9*k,'ANTES'); insignia(c,880,620,'B',TU,.9*k,'ME TOCA')
PL=[(0,n1,''),(I['a2']-.15,n2,''),(I['b1']-.2,n3,'w'),(I['b2']-.2,n4,'w'),(I['b3']-.2,n5,'w'),(I['b4']-.12,n6,''),(I['c1']-.35,n7,'w'),(I['c2']-.12,n8,''),(I['d1']-.4,n9,''),(I['d2']-.2,n10,''),(I['d3']-.2,n11,''),(I['e1']-.35,n12,''),(I['e2']-.15,n13,''),(I['f1']-.45,n14,''),(I['f2']-.3,n15,''),(I['g1']-.45,n16,''),(I['g2']-.15,n17,'w')]
CT,frame0=montar(PL,FIN,SUB)
def frame(c,t):
    frame0(c,t); a=max(ss(rg(t,.1,.5))*(1-ss(rg(t,2.2,2.6))),ss(rg(t,FIN-2.3,FIN-1.9)))
    if a>0: capa(c,a,lambda:(rr(c,190,196,700,88,44),fs(c,'#1c1440',11),text(c,'PENSAMIENTOS DE TAMAL',540,258,50,'#ffd98a')))
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.1) for i in I]; [m.woosh(CT[k],.12) for k,x in enumerate(PL) if x[2]=='w']
    pr=[(48,60,64,67),(45,57,60,64),(53,57,60,65),(55,59,62,67)]; x=0; k=0   # musica original en do mayor
    while x<FIN-.5:
        ch=pr[k%4]; L=min(4.0,FIN-x); fuerte=x>CT[12]-1
        for n in ch: m.m(x,s.colchon(n,L+.6),.034 if fuerte else .027)
        for j,q in enumerate((1,3,2,3,1,2,3,2) if fuerte or x<CT[2]-2 else (1,None,3,None,2,None,3,None)):
            if q is not None and x+j*.5<FIN-.6 and not CT[11]-.3<x+j*.5<CT[12]+.6: m.m(x+j*.5,s.box(ch[q]+12+(12 if j%4==2 else 0),1.8),.055)
        x+=4; k+=1
    # cascabeles
    def casc(a,b,g=.05):
        x=a
        while x<b: z=s.T(.16); m.m(x,sum(np.sin(2*np.pi*q*z) for q in(4200,5300,6700))*np.exp(-z*30),g*.5); x+=.25
    casc(0,CT[2]); casc(CT[12]+.7,CT[13]); casc(CT[14]+1.2,CT[15]); casc(CT[16]+1.8,FIN-.6)
    m.cristal(.2,(72,76,79,84),.06); m.e(CT[2]+.05,s.brass(50,.25),.07); m.e(CT[2]+.35,s.brass(46,.5),.07)
    for j in range(8): m.e(CT[2]+.2+j*.18,s.mar(96 if j%2 else 91,.08),.07)
    m.e(CT[3]+1.8,s.noise(.5,3000,'high',6),.25); m.e(CT[3]+2.3,s.sl(700,300,.35),.10)
    m.pizz(CT[4],CT[5],(72,76,79,76),.09,.18); z=s.T(CT[8]-CT[6]); m.e(CT[6],s.filt(s.rn.standard_normal(len(z)),[400,1800],'band')*(.7+.3*np.sin(2*np.pi*.6*z))*np.minimum(1,z*2)*np.clip((z[-1]-z)*2,0,1),.09)
    m.e(CT[8]+.5,s.sl(140,190,.9,'saw'),.03)
    for q,f0 in enumerate((.49,.66,.82)): m.e(at('d2',f0)-.1,s.noise(.12,1500,'high',28),.22)
    for j in range(4): m.e(at('d2',.85)+j*.16,s.box(100+j%2*3,.2),.06)
    m.e(CT[11],s.sl(520,130,.9),.10); m.golpe(CT[11],.5); m.cristal(CT[12]+.7,(72,76,79,84,88,91,96),.11); m.golpe(CT[12]+.7,.4)
    m.cristal(at('f1',.58),(76,79,84,88,91),.08); m.cristal(at('f2',.45)+.5,(72,76,79,84,88,91,96),.11); m.e(CT[15],s.box(79,1),.10); m.e(CT[16],s.box(84,1),.10); m.cristal(CT[16]+1.85,(72,76,79,84,88),.08)
    m.guarda(out)
if __name__=='__main__': correr(sys.argv,PL,CT,FIN,frame,audio,'/tmp/n.wav')
