import sys,os; os.environ['LARGO_VERT']='1'; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
import video as Z; from video import *
s,c=lienzo(); c.save(); rafaga(c,680,900,'#ffb01f','#ffd23c',0,18); luz(c,680,900,900,'#ffffff',.55,'suma')
persona(c,700,2180,2.35,HG,eye='open',look=(-.75,.35),mo='smile',hl=(-60,150),hr=(60,150),rot=-.03); persona(c,290,2120,1.72,TU,eye='wide',ojos=1.3,look=(.7,-.5),mo='open',mop=1.7,cejas='pena',hl=(-40,-110),cl_=(-120,-10),hr=(40,-110),cr=(120,-10),viento=-14); c.restore()
c.save(); c.identity_matrix(); c.translate(540,300); c.rotate(-.035); text(c,'DORMÍ',0,60,230,'#ffffff','#12060f',54); text(c,'8 HORAS',0,290,250,'#ffd23c','#12060f',58); c.restore(); s.flush()
im=np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_width(),4)[...,:3]; cv2.imwrite(A+'/../../Portada_Dormir_corto.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,92]); cv2.imwrite('/tmp/pc.png',cv2.resize(im,(405,720)))
