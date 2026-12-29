import sys,os; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A]
import video as Z; from video import *
def tit(c,l1,l2,y=1330,s1=150,s2=150):
    c.identity_matrix(); 
    for i,(z,col,s) in enumerate(((l1,'#ffffff',s1),(l2,'#ffd23c',s2))): text(c,z,540,y+i*165,s,col,'#12060f',44)
if __name__=='__main__':
    sello_=Z.sello; Z.sello=lambda *a,**k:None
    s,c=lienzo(); c.save(); Z.p1(c,1.0,1.0,.3); tit(c,'TUS DESEOS,','AL PIE DE LA LETRA',s2=112); c.restore(); s.flush()
    im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3]; cv2.imwrite(A+'/../../Portada_Doce_deseos.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,92]); cv2.imwrite('/tmp/pd.png',cv2.resize(im,(405,720)))
