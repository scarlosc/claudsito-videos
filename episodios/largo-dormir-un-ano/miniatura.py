import sys,os; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../../motor']
import video as Z; from video import *
def mA(c):
    rafaga(c,1390,470,'#ffb01f','#ffd23c',0,18); luz(c,1390,470,700,'#ffffff',.55,'suma'); luz(c,300,900,900,'#ff5a2e',.35); vin(c,'#7a2a00',.35)
    persona(c,1390,2020,2.75,HG,eye='open',look=(-.75,.25),mo='smile',hl=(-60,150),hr=(60,150),rot=-.03)
    persona(c,470,1560,1.75,TU,eye='wide',ojos=1.3,look=(.8,-.35),mo='open',mop=1.7,cejas='pena',hl=(-40,-110),cl_=(-120,-10),hr=(40,-110),cr=(120,-10),viento=-14,rot=-.05); cobija(c,-420,1230,1.6,'#3f7be0')
    c.save(); c.translate(560,140); c.rotate(-.035); text(c,'DORMÍ',0,70,190,'#ffffff','#12060f',50); text(c,'8 HORAS',30,262,215,'#ffd23c','#12060f',54); c.restore()
def mB(c):
    c.save(); cam(c,1.05,960,520); flz(c,'cuarto2',8); c.restore(); tinte(c,'#6a5aff',.3); luz(c,1400,500,800,'#ffb040',.8,'suma'); luz(c,480,500,700,'#5fd0ff',.5,'suma'); vin(c,a=.45)
    persona(c,500,1700,2.15,HN,eye='brillo',mo='smile',hl=(-40,150),hr=(40,150)); persona(c,1420,1960,2.65,HG,eye='open',look=(-.4,.2),mo='smile',hl=(-40,150),hr=(40,150))
    c.move_to(850,520); c.line_to(1010,520); c.line_to(1010,460); c.line_to(1120,570); c.line_to(1010,680); c.line_to(1010,620); c.line_to(850,620); c.close_path(); fs(c,'#e0243f',22)
    tit(c,'AYER',480,160,210,'#ffffff',1,-.03,54); tit(c,'HOY',1010,170,210,'#ffd23c',1,.03,54)
if __name__=='__main__':
    for n,f in(('A',mA),('B',mB)):
        s,c=lienzo(); c.save(); f(c); c.restore(); s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3]; cv2.imwrite(f'/tmp/MD_{n}.png',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA))
