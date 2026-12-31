"Miniatura con '¿QUE PASARIA SI...?' para el largo del 31 (misma linea que la del largo de dormir, pedida por el dueño el 29 dic). -> /tmp/QE.png"
import sys,os; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
import miniatura as M; from miniatura import *; from cine import rafaga
def titulo(c,y=190,s=200): c.save(); c.translate(960,y); c.rotate(-.012); text(c,'¿QUÉ PASARÍA SI…?',0,0,s,'#ffffff','#12060f',54); c.restore()
def mQ(c):
    rafaga(c,1360,680,'#3a2a9a','#4a3ac0',0,18); luz(c,1390,680,720,'#ffd070',.7,'suma'); luz(c,430,760,620,'#ff5a9a',.4,'suma')
    M.hoja_g(c,1380,640,1.0,.06,'1 ENERO','2027','')
    persona(c,470,1930,2.1,TU,eye='wide',ojos=1.25,look=(.75,.1),mo='open',mop=1.6,cejas='pena',hl=(-40,-110),cl_=(-120,-10),hr=(40,-110),cr=(120,-10),rot=-.03)
    c.save(); c.translate(1390,900); c.rotate(-.07); text(c,'2026',0,120,370,'#ffd23c','#12060f',60); c.restore(); titulo(c)
s,c=lienzo(); c.save(); mQ(c); c.restore(); s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3]; cv2.imwrite('/tmp/QE.png',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA))
