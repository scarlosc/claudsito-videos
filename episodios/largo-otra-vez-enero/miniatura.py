"python3 miniatura.py -> Miniatura_A.png y Miniatura_B.png (1280x720)"
import sys,os; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
import pickle; from largo import *
import video as VV
def hoja_g(c,x,y,k,rot,l1,l2,l3,tacha=None):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); rr(c,-262,-300,540,640,44); c.set_source_rgba(0,0,0,.45); c.fill(); rr(c,-270,-320,540,640,44); fs(c,'#fffdf6',20); c.save(); rr(c,-270,-320,540,640,44); c.clip(); c.rectangle(-300,-330,600,170); fs(c,'#e0243f',0); c.restore(); rr(c,-270,-320,540,640,44); fs(c,None,20)
    for q in(-150,150): caja(c,q-20,-372,40,96,18,'#d9dbe8',12)
    text(c,l1,0,-188,124,'#ffffff'); text(c,l2,0,48,212,'#a89ca6')
    line(c,[(-222,30),(222,-88)],34,INK); line(c,[(-222,30),(222,-88)],20,'#e0243f')
    c.restore()
def mA(c):
    c.save(); cam(c,1.12,1120,470,rot=-.05); VV.tunel(c,1.3); c.restore(); tinte(c,'#c9a8ff',.35); luz(c,1360,470,760,'#ffd070',.75,'suma'); luz(c,430,560,640,'#ff5a9a',.45,'suma'); vin(c,a=.55)
    hoja_g(c,1370,470,1.22,.06,'1 ENERO','2027','')
    persona(c,500,2010,2.7,TU,eye='wide',ojos=1.28,look=(.75,.12),mo='open',mop=1.7,cejas='pena',hl=(-40,-120),cl_=(-120,-10),hr=(40,-120),cr=(120,-10),viento=16,rot=-.03)
    c.save(); c.translate(1392,800); c.rotate(-.07); text(c,'2026',0,120,420,'#ffd23c','#12060f',64); c.restore()
def mB(c):
    c.save(); cam(c,1.0,960,560); flz(c,'sala',2)
    c.translate(150,60); VV.familia(c,1.2,dict(mo='o',eye='open',look=(-1,0),hl=(-20,140),hr=(20,140)),None,dict(mo='o',eye='open',look=(-1,0)),dict(mo='o',eye='open',look=(-1,0))); c.restore(); VV.gris(c,.95); tinte(c,'#4a4a90',.7); luz(c,470,560,760,'#ffb050',.8,'suma'); vin(c,a=.5)
    persona(c,480,1960,2.55,TU,eye='wide',ojos=1.25,look=(0,.1),mo='dientes',cejas='pena',hl=(-40,-120),cl_=(-120,-10),hr=(40,-120),cr=(120,-10))
    c.save(); c.translate(1360,150); c.rotate(-.03); text(c,'YA VIVÍ',0,60,220,'#ffffff','#12060f',50); text(c,'ESTE AÑO',0,262,220,'#ffd23c','#12060f',50); c.restore()
for n,f in(('A',mA),('B',mB)):
    s,c=lienzo(); c.save(); f(c); c.restore(); s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3]; im=cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite(f'/tmp/Miniatura_{n}.png',im)
