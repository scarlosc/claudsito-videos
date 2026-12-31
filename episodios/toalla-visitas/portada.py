import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D_+'/../../motor',D_]; sys.argv=['x']; os.environ['VAR']='B'
from episodio import *
def f(c,t):
    c.save(); cam(c,1.12,500,990); altar(c,t); colgado(c,315,1130,t,h=470,w=360,legs=60,eye='wide',ojos=1.3,look=(-.9,-.6),mo='onda',cejas='alza',hl=(-200,-60),hr=(30,-90)); laser(c,t); vineta(c,'#05021a',.45); c.restore()
    letrero(c,'LA TOALLA',540,430,190,9,-.04,'#ffffff',0); letrero(c,'PROHIBIDA',540,620,195,9,-.04,'#ffd23c',0)
K.POST=None; im=shot(f,.3); cv2.imwrite(D_+'/../../Portada_toalla.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,92]); cv2.imwrite('/tmp/pt.png',cv2.cvtColor(cv2.resize(im,(450,800)),cv2.COLOR_RGB2BGR))
