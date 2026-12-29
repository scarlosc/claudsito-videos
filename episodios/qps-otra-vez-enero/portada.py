import sys,os; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A]
import importlib.util as _u; _s=_u.spec_from_file_location('oe',A+'/video.py'); Z=_u.module_from_spec(_s); sys.modules['oe']=Z; _s.loader.exec_module(Z); from oe import *; A=os.path.dirname(os.path.abspath(__file__))
s,c=lienzo(); c.save(); cam(c,1.0,960,540,rot=-.05); Z.tunel(c,1.3); c.restore(); tinte(c,'#c9a8ff',.3); luz(c,540,620,760,'#ffd070',.6,'suma'); vineta(c,'#07030f',.5,540,900,560,1350)
c.save(); c.translate(560,640); c.rotate(.05); c.scale(1.25,1.25); rr(c,-270,-320,540,640,44); fs(c,'#fffdf6',20); c.save(); rr(c,-270,-320,540,640,44); c.clip(); c.rectangle(-300,-330,600,170); fs(c,'#e0243f',0); c.restore(); rr(c,-270,-320,540,640,44); fs(c,None,20)
for q in(-150,150): caja(c,q-20,-372,40,96,18,'#d9dbe8',12)
text(c,'1 ENERO',0,-188,124,'#ffffff'); text(c,'2027',0,28,205,'#a89ca6'); line(c,[(-222,10),(222,-98)],34,INK); line(c,[(-222,10),(222,-98)],20,'#e0243f'); c.restore()
persona(c,540,2560,2.5,TU,eye='wide',ojos=1.28,look=(0,-.5),mo='open',mop=1.7,hl=(-40,-120),cl_=(-120,-10),hr=(40,-120),cr=(120,-10),viento=14)
c.save(); c.translate(560,790); c.rotate(-.05); text(c,'2026',0,120,380,'#ffd23c','#12060f',60); c.restore(); s.flush()
im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3]; cv2.imwrite(A+'/../../Portada_Otra_vez_enero.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,92]); cv2.imwrite('/tmp/po.png',cv2.resize(im,(405,720)))
