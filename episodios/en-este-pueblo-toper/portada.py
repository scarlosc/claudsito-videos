import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D_+'/../../motor',D_]; sys.argv=['x']
from episodio import *
def f(c,t):
    c.save(); cam(c,1.02,540,1080); fondo(c,'plaza',3); tinte(c,'#4a3f9a',.3); tias(c,0,(0,.7),hasta=4); mitoper(c,760,1530,1.35,.12); yo(c,540,1860,1.35,eye='wide',ojos=1.2,look=(.2,-.8),mo='dientes',cejas='pena',hl=(-20,70),hr=(150,-40)); vineta(c,'#1b0a20',.45); c.restore()
    letrero(c,'TODOS LO',540,250,190,9,-.04,'#ffffff',0); letrero(c,'DEVUELVEN',540,430,190,9,-.04,'#ffffff',0); letrero(c,'MENOS YO',540,630,205,9,-.04,'#ffd23c',0)
K.POST=None; im=shot(f,0); cv2.imwrite(D_+'/../../Portada_pueblo_toper.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,92]); cv2.imwrite('/tmp/pp.png',cv2.cvtColor(cv2.resize(im,(405,720)),cv2.COLOR_RGB2BGR))
