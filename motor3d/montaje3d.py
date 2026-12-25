"Anima placas 3D: camara con profundidad, gestos, luz viva, polvo y textos"
import sys,os,json,math,subprocess,cv2,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../motor')
import cairocffi as C
from cine import *
PW,PH=1188,2112; XX,YY=np.meshgrid(np.arange(1080,dtype=np.float32)-539.5,np.arange(1920,dtype=np.float32)-959.5)
class Placa:
    def __init__(s,n,d,foco=None):
        s.b=cv2.imread(f'{d}/{n}.png'); s.v={'':s.b}; J=json.load(open(f'{d}/{n}.json')) if os.path.exists(f'{d}/{n}.json') else {}
        for k,(x0,y0,x1,y1) in J.items():
            q=cv2.imread(f'{d}/{n}_{k}.png'); h,w=q.shape[:2]; y1=y0+h; x1=x0+w; e=max(5,min(h,w)//12); m=np.zeros((h,w),np.float32); m[e:-e,e:-e]=1; m=cv2.GaussianBlur(m,(0,0),e*.36)[...,None]; o=s.b.copy(); o[y0:y1,x0:x1]=(o[y0:y1,x0:x1]*(1-m)+q*m+.5).astype(np.uint8); s.v[k]=o
        z=np.load(f'{d}/{n}.npy'); z=cv2.medianBlur(z.astype(np.float32),3); f=foco or float(np.median(z[90:190,40:110])); q=np.clip(f/z-1,-.75,1.0).astype(np.float32); q=cv2.GaussianBlur(q,(0,0),2.8); s.q=cv2.resize(q,(1080,1920),interpolation=cv2.INTER_CUBIC)
    def saca(s,k='',z=1.0,x=0,y=0,d=0,px=0,py=0):
        "z acercamiento, x/y centro en px de placa, d dolly con profundidad, px/py paralaje lateral"
        d*=.6; px*=.6; py*=.6; e=1/(z*(1+d*s.q)); mx=(XX*e+PW/2+x+px*s.q); my=(YY*e+PH/2+y+py*s.q); return cv2.remap(s.v.get(k,s.b),mx,my,cv2.INTER_CUBIC if z>1.15 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
_vg=None
def vineta3(im,f=.55):
    global _vg
    if _vg is None: r=np.sqrt((XX/620)**2+(YY/1080)**2); _vg={}; _vg['r']=np.clip(1-np.clip(r-.55,0,1)*1.0,0,1)
    if f not in _vg: _vg[f]=cv2.merge([((1-f*(1-_vg['r']))*255).astype(np.uint8)]*3)
    return cv2.multiply(im,_vg[f],scale=1/255)
_gr=[np.random.default_rng(i).normal(0,1,(1920//2+40,1080//2+40)) for i in range(3)]; _gr=[cv2.resize(cv2.GaussianBlur(g,(0,0),.7),None,fx=2,fy=2) for g in _gr]; GR=[(np.clip(g*5,0,40).astype(np.uint8),np.clip(-g*5,0,40).astype(np.uint8)) for g in _gr]
def grano(im,n):
    a,b=GR[n%3]; o=(n*37)%60; p=(n*53)%60; f=lambda g:cv2.merge([g[o:o+1920,p:p+1080]]*3); return cv2.subtract(cv2.add(im,f(a)),f(b))
def polvo(im,t,n=26,col=(150,205,255),a=1.0,v=1.0):
    h=np.zeros((480,270,3),np.uint8)
    for k in range(n):
        x=((k*151+t*(12+k%5*6)*v+18*math.sin(t*.7+k))%1240-80)/4; y=(1700-((k*223+t*(20+k%7*9)*v)%1800))/4; r=(.75+k%4*.42); g=.62*a*(.2+.8*abs(math.sin(t*1.1+k))); cv2.circle(h,(int(x*16),int(y*16)),int(r*16),tuple(c*g for c in col),-1,cv2.LINE_AA,4)
    h=cv2.GaussianBlur(h,(0,0),1.1); return cv2.add(im,cv2.resize(h,(1080,1920),interpolation=cv2.INTER_LINEAR))
_nb=cv2.GaussianBlur(np.random.default_rng(4).random((300,900)).astype(np.float32),(0,0),26); _nb=((_nb-_nb.min())/(_nb.max()-_nb.min())*255).astype(np.uint8)
def niebla(im,t,a=.35):
    o=int(t*14)%600; q=_nb[:,o:o+270]; g=np.linspace(0,1,300)[:,None]**1.6; q=np.clip(q/255*g*a,0,255).astype(np.uint8); q=cv2.resize(q,(1080,1100)); r=im.copy(); r[820:]=cv2.add(r[820:],cv2.merge([q,(q*.8).astype(np.uint8),(q*.7).astype(np.uint8)])); return r
def luzviva(im,g): return cv2.convertScaleAbs(im,alpha=g)
def ruido1(t,s=0): return .5*math.sin(t*2.1+s)+.3*math.sin(t*3.7+1.3*s)+.2*math.sin(t*6.1+2.1*s)
def pinta(im,f):
    "dibuja textos con cairo encima de la imagen BGR"
    b=cv2.cvtColor(im,cv2.COLOR_BGR2BGRA); b=np.ascontiguousarray(b); s=C.ImageSurface.create_for_data(memoryview(b.reshape(-1)),C.FORMAT_RGB24,1080,1920,1080*4); c=C.Context(s); f(c); s.flush(); return cv2.cvtColor(b,cv2.COLOR_BGRA2BGR)
def segmento(cuadro,a,b,out):
    T=out[:-4]+'.tmp.mp4'; p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',T],stdin=subprocess.PIPE)
    for n in range(round(a*30),round(b*30)): p.stdin.write(cv2.cvtColor(cuadro(n/30+1e-6,n),cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(T,out)
def une(segs,wav,out):
    l=out+'.txt'; open(l,'w').write(''.join(f"file '{f}'\n" for f in segs)); subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',l,'-i',wav,'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','44100','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out]); os.remove(l)
