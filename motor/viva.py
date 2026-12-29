"mas viva: agranda las subidas y bajadas de la voz (PSOLA) sin cambiar la velocidad"
import parselmouth,numpy as np,pickle,sys
from parselmouth.praat import call
def viva(v,ex=1.32,up=1.10,sr=44100):
    v=np.asarray(v,float); v=v if v.ndim==1 else v.mean(1); s=parselmouth.Sound(v,sr); m=call(s,'To Manipulation',.01,75,420); p=call(m,'Extract pitch tier'); n=call(p,'Get number of points')
    if n<3: return v
    q=[(call(p,'Get time from index',i),call(p,'Get value at index',i)) for i in range(1,n+1)]; md=np.median([b for _,b in q]); call(p,'Remove points between',0,s.duration)
    for t,b in q: x=np.clip(12*np.log2(b/md),-9,10); call(p,'Add point',t,float(md*up*2**(x*ex/12)))
    call([p,m],'Replace pitch tier'); o=call(m,'Get resynthesis (overlap-add)').values[0]; o=o[:len(v)]; return o*np.sqrt((v[:len(o)]**2).mean()/((o**2).mean()+1e-12))
def hnr(v): h=parselmouth.Sound(np.asarray(v,float),44100).to_harmonicity(); x=h.values; return x[x>-150].mean()
