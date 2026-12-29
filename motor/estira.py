"estira una frase sin cambiar su tono; canto = sube y baja el tono como gallo"
import parselmouth,numpy as np
from parselmouth.praat import call
def estira(v,f=1.3,canto=0,sr=44100):
    v=np.asarray(v,float); v=v if v.ndim==1 else v.mean(1); s=parselmouth.Sound(v,sr); m=call(s,'To Manipulation',.01,75,600); d=call('Create DurationTier','d',0,s.duration); call(d,'Add point',0,f if not canto else 1.1); 
    if canto: call(d,'Add point',s.duration*.45,1.1); call(d,'Add point',s.duration*.6,f*1.5); call(d,'Add point',s.duration*.8,f*1.5); call(d,'Add point',s.duration*.95,1.2)
    call([d,m],'Replace duration tier')
    if canto:
        p=call(m,'Extract pitch tier'); n=call(p,'Get number of points'); q=[(call(p,'Get time from index',i),call(p,'Get value at index',i)) for i in range(1,n+1)]; md=np.median([b for _,b in q]); call(p,'Remove points between',0,s.duration)
        for t,b in q: x=t/s.duration; call(p,'Add point',t,float(md*(1+canto*np.exp(-((x-.68)/.16)**2))))
        call([p,m],'Replace pitch tier')
    o=call(m,'Get resynthesis (overlap-add)').values[0]; return o*np.sqrt((v**2).mean()/((o**2).mean()+1e-12))
