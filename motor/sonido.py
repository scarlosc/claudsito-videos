"Instrumentos y mezcla. Todo sintetizado: sin musica de terceros."
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
S=44100; rn=np.random.default_rng(2)
def T(d): return np.arange(int(d*S))/S
def f(m): return 440*2**((m-69)/12)
def filt(x,a,k): return sosfilt(butter(2,a,k,fs=S,output='sos'),x)
def mar(m,d=.5): t=T(d); F=f(m); return (np.sin(2*np.pi*F*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*4*F*t)*np.exp(-t*22)+.12*np.sin(2*np.pi*10*F*t)*np.exp(-t*50))*np.minimum(1,t*400)
def box(m,d=1.6): t=T(d); F=f(m); return (np.sin(2*np.pi*F*t)+.4*np.sin(2*np.pi*2*F*t)*np.exp(-t*3)+.2*np.sin(2*np.pi*5.4*F*t)*np.exp(-t*12))*np.exp(-t*3)*np.minimum(1,t*300)
def saw(F,t,n=14): return sum(np.sin(2*np.pi*F*k*t)/k for k in range(1,n) if F*k<9000)
def brass(m,d): t=T(d+.05); F=f(m)*(1+.004*np.sin(2*np.pi*5.5*t)*(t>.15)); ph=np.cumsum(F)/S; x=sum(np.sin(2*np.pi*k*ph)/k**1.15*np.minimum(1,t*(60/k)) for k in range(1,10)); return x*np.minimum(1,t*60)*np.clip((d+.05-t)*25,0,1)*(.75+.25*np.exp(-t*8))
def tuba(m,d): t=T(d); F=f(m); return (np.sin(2*np.pi*F*t)+.5*np.sin(4*np.pi*F*t)+.25*np.sin(6*np.pi*F*t))*np.minimum(1,t*120)*np.exp(-t*3.5)*np.clip((d-t)*40,0,1)
def kick(): t=T(.3); return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))))*np.exp(-t*11)
def noise(d,a,k,dec): t=T(d); return filt(rn.standard_normal(len(t)),a,k)*np.exp(-t*dec)
def snare(): t=T(.2); return noise(.2,1500,'high',20)*.6+np.sin(2*np.pi*190*t)*np.exp(-t*28)*.6
def bell(): return noise(.14,6500,'high',30)
def guiro(d=.17): t=T(d); return noise(d,[2500,7000],'band',4)*(np.sin(2*np.pi*48*t)>.1)
def conga(F): t=T(.28); return np.sin(2*np.pi*(F*t+1.5*(1-np.exp(-t*50))))*np.exp(-t*14)
def sl(a,b,d,w='sin',dec=0): t=T(d); F=a*(b/a)**(t/d); ph=2*np.pi*np.cumsum(F)/S; x=np.sin(ph) if w=='sin' else sum(np.sin(k*ph)/k for k in range(1,9)); return x*np.minimum(1,t*200)*np.minimum(1,(d-t)*60)*np.exp(-t*dec)

def acord(m,d):
    "acordeon"
    t=T(d+.04); y=0
    for de in(.997,1.004):
        F0=f(m)*de; y=y+sum(np.sin(2*np.pi*k*F0*t)*g for k,g in((1,1),(2,.7),(3,.55),(4,.3),(5,.28),(6,.12),(7,.12)))
    return y*.5*np.minimum(1,t*70)*np.clip((d+.04-t)*30,0,1)
def colchon(m,d):
    "acorde suave de fondo, entra y sale despacio"
    t=T(d); y=0
    for de in(.996,1.0,1.005): F0=f(m)*de; y=y+np.sin(2*np.pi*F0*t)+.35*np.sin(4*np.pi*F0*t)+.12*np.sin(6*np.pi*F0*t)
    return y/3*np.minimum(1,t/.8)*np.clip((d-t)/.9,0,1)
class Mezcla:
    def __init__(s,dur): s.dur=dur; n=int((dur+4)*S); s.mus=np.zeros(n); s.fx=np.zeros(n); s.vo=np.zeros(n); s.duck=[]
    def _a(s,b,t,x,g): i=int(t*S); n=min(len(x),len(b)-i); b[i:i+n]+=x[:n]*g
    def m(s,t,x,g=1): s._a(s.mus,t,x,g)
    def e(s,t,x,g=1): s._a(s.fx,t,x,g)
    def habla(s,t,x,g=1): s._a(s.vo,t,x,g); s.duck.append((max(0,t-.05),t+len(x)/S+.05))   # voz seca, sin eco, baja la musica
    def melodia(s,t0,q,seq,ins,g):
        t=t0
        for m,d in seq:
            if m: s.m(t,ins(m,d*q),g)
            t+=d*q
    def cumbia(s,t0,compases,raices,g=1):
        "compas de 1 s; raices: midi del bajo, una por compas; menor=(raiz,'m')"
        for b in range(compases):
            r=raices[b%len(raices)]; r,me=(r if isinstance(r,tuple) else (r,'')); T0=t0+b
            for p,n in((0,r),(.5,r+7),(.75,r)): s.m(T0+p,tuba(n-12,.24),.36*g)
            for h in(.25,.75):
                for q in(0,3 if me=='m' else 4,7): s.m(T0+h,acord(r+12+q,.09),.045*g)
            for h in(0,.5): s.m(T0+h,kick(),.38*g); s.m(T0+h,guiro(),.12*g); s.m(T0+h+.25,guiro(.06),.11*g); s.m(T0+h+.375,guiro(.06),.11*g)
            for p,F0 in((.25,300),(.625,220),(.75,300),(.875,340)): s.m(T0+p,conga(F0),.16*g)
    def voz(s,t0,d,p,g=.36,up=0):
        "murmullo: Claudsito 250, tia 390, mama 330, tio 130"
        n=max(1,int(d/.095)); s.duck.append((t0,t0+d+.1))
        for i in range(n):
            t=T(.085); x=saw(p*rn.uniform(.88,1.18)*(1+up*i/n),t,22); a=rn.choice([600,750,450,350]); b=rn.choice([1100,1700,2100])
            y=filt(x,[a*.8,a*1.25],'band')+.7*filt(x,[b*.85,b*1.15],'band'); s.e(t0+i*.095,y*np.sin(np.pi*t/.085)**.5,g)
    def woosh(s,x,g=.2): z=noise(.34,[500,5000],'band',0)*np.sin(np.pi*T(.34)/.34)**2; s.e(max(0,x-.17),z,g)
    def golpe(s,x,g=1): s.e(x,kick(),.7*g); s.e(x,noise(.5,260,'low',7),1.1*g)
    def metales(s,x,ns,d=.6,g=.08): [s.e(x,brass(n,d),g) for n in ns]
    def pizz(s,a,b,seq,g=.09,paso=.2):
        x=a; j=0
        while x<b-.05:
            s.m(x,mar(seq[j%len(seq)],.25),g)
            if j%2==0: s.m(x,tuba(seq[j%len(seq)]-24,.15),g*.9)
            x+=paso; j+=1
    def latido(s,a,b,paso=.5):
        x=a
        while x<b-.1: s.e(x,kick(),.55); s.e(x+.16,kick(),.35); x+=paso
    def cristal(s,x,ns=(84,88,91,96),g=.10): [s.e(x+k*.06,box(n,.9),g) for k,n in enumerate(ns)]
    def risa(s,x): [s.e(x+j*.28,brass(n,d),.10) for j,(n,d) in enumerate(((58,.26),(57,.26),(56,.26),(55,.7)))]
    def corte(s,e): x=noise(.4,[500,4000],'band',0)*np.sin(np.pi*T(.4)/.4)**2; s.e(e-.2,x,.22)
    def guarda(s,out):
        env=np.ones(len(s.mus))
        for a,b in s.duck: env[int(a*S):int(b*S)]=.5
        k=np.hanning(4410); env=np.convolve(env,k/k.sum(),'same'); mus=s.mus*env; fxd=s.fx*(env**.6 if s.vo.any() else 1)
        ir=rn.standard_normal((int(.9*S),2))*np.exp(-np.arange(int(.9*S))/S*7)[:,None]; ir/=np.sqrt((ir**2).sum(0))
        o=np.stack([mus+fxd+s.vo+.16*fftconvolve(mus+.5*fxd,ir[:,c])[:len(mus)] for c in(0,1)],1)[:int(s.dur*S)]
        o=np.tanh(o/np.percentile(np.abs(o),99.9)*.92)*.86; o[-int(.25*S):]*=np.linspace(1,0,int(.25*S))[:,None]
        wavfile.write(out,S,(o*32767).astype(np.int16))
        for a in range(0,int(s.dur),4): x=o[a*S:(a+4)*S]; print(a,'rms dB',round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1))
