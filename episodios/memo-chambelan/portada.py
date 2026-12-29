import sys,os; os.environ['LARGO_VERT']='1'; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
import video as Z; from video import *
s,c=lienzo(); c.save(); base(c,1.0,(1.12,1.12),0,600,6); publico(c,1.0,860,.62,9,390,142,lambda i:dict(eye='wide',mo='o',look=(0,.3),hl=(-20,-90),hr=(20,-90),cl_=(-90,0),cr=(90,0)))
persona(c,960,1290,1.55,VIEJO,eye='wide',ojos=1.1,look=(.4,.1),mo='dientes',cejas='pena',hl=(-150,-90),hr=(150,60),cl_=(-130,20),cr=(130,20),rot=.16,step=.9); [gota(c,1300,470+j*85,1.3) for j in(0,1)]; vin(c,a=.3); c.restore()
tit(c,'NO SABE',290,230,'#ffffff',1,-.04); tit(c,'BAILAR',500,270,'#ffd23c',1,-.04); s.flush()
im=np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_width(),4)[...,:3]; cv2.imwrite(A+'/../../Portada_Memo.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,92]); cv2.imwrite('/tmp/pm.png',cv2.resize(im,(405,720)))
