"Miniaturas con el '¿QUE PASARIA SI...?' (pedido del dueño, 29 dic 2026). python3 miniatura_qps.py -> /tmp/QP_*.png (1280x720)"
import sys,os; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
import video as Z; from video import *
VIEJO=dict(TU,pelo='#d9d6e2',bigote=True)
def mitad(c,izq):
    c.new_path(); q=[(0,0),(1010,0),(850,1080),(0,1080)] if izq else [(1010,0),(1920,0),(1920,1080),(850,1080)]; c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path()
def flecha(c,x,y,k):
    c.save(); c.translate(x,y); c.rotate(-.05); c.scale(k,k); c.move_to(-130,-52); c.line_to(20,-52); c.line_to(20,-120); c.line_to(150,0); c.line_to(20,120); c.line_to(20,52); c.line_to(-130,52); c.close_path(); fs(c,'#e0243f',26); c.restore()
def titulo(c,y=190,s=200): c.save(); c.translate(960,y); c.rotate(-.012); text(c,'¿QUÉ PASARÍA SI…?',0,0,s,'#ffffff','#12060f',54); c.restore()
def mA(c):
    c.save(); mitad(c,True); c.clip(); rafaga(c,480,700,'#3a2a9a','#4a3ac0',0,18); luz(c,480,720,620,'#8fa8ff',.5,'suma')
    persona(c,446,1930,2.06,TU,eye='sleep',mo='smile',hl=(-40,150),hr=(40,150),rot=-.05); text(c,'Z',790,560,120,'#ffffff','#12060f',32); text(c,'Z',860,420,170,'#ffffff','#12060f',38); c.restore()
    c.save(); mitad(c,False); c.clip(); rafaga(c,1420,700,'#ffb01f','#ffd23c',0,18); luz(c,1420,720,640,'#ffffff',.5,'suma')
    persona(c,1430,1930,2.12,VIEJO,eye='wide',ojos=1.25,look=(-.3,.1),mo='open',mop=1.6,cejas='pena',hl=(-40,-110),cl_=(-120,-10),hr=(40,-110),cr=(120,-10),rot=.03); c.restore()
    line(c,[(1010,-20),(850,1100)],34,'#ffffff'); flecha(c,930,790,1.1); titulo(c)
def mC(c):
    global VIEJO; v=VIEJO; VIEJO=dict(tu(54)); VIEJO.pop('lentes',None); mA(c); VIEJO=v
def mB(c):
    rafaga(c,560,680,'#3a2a9a','#4a3ac0',0,18); luz(c,560,700,800,'#8fa8ff',.5,'suma'); vin(c,'#0a0430',.4)
    persona(c,520,1960,2.4,TU,eye='sleep',mo='smile',hl=(-40,150),hr=(40,150),rot=-.05); text(c,'Z',860,520,170,'#ffffff','#12060f',38); text(c,'Z',960,400,110,'#ffffff','#12060f',30)
    c.save(); c.translate(1430,690); c.rotate(.06); rr(c,-380,-330,760,700,50); c.set_source_rgba(0,0,0,.4); c.fill(); rr(c,-400,-350,760,700,50); fs(c,'#fffdf6',24); c.save(); rr(c,-400,-350,760,700,50); c.clip(); c.rectangle(-420,-360,800,190); fs(c,'#e0243f',0); c.restore(); rr(c,-400,-350,760,700,50); fs(c,None,24)
    text(c,'DESPIERTAS',-20,-215,118,'#ffffff'); text(c,'1 AÑO',-20,100,260,'#e0243f','#12060f',30); text(c,'DESPUÉS',-20,280,150,'#12060f'); c.restore(); titulo(c)
if __name__=='__main__':
    for n,f in(('A',mA),):
        s,c=lienzo(); c.save(); f(c); c.restore(); s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3]; cv2.imwrite(f'/tmp/QP_{n}.png',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA))
