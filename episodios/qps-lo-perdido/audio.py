import sys,pickle,numpy as np; sys.path[:0]=['/home/claude/claudsito-videos/motor']
from sonido import *
V,I,FIN=pickle.load(open('voz.pkl','rb')); M=Mezcla(FIN); D=lambda k:len(V[k])/S
for k in V: M.habla(I[k],V[k],1.0)
E1=I['e1']; G=I['f1']
# cumbia rapida hasta que tocan; silencio; vuelve con el tio
M.cumbia(0,int(E1),[45,50,52,45],.8); mel=[69,72,76,72,74,77,76,72,71,74,76,74,72,69,71,72]
x=.0; j=0
while x<E1-.1: M.m(x,mar(mel[j%16],.25),.10); x+=.25; j+=1
M.m(E1,colchon(45,1.6),.10); M.m(E1,colchon(52,1.6),.08)
for k,a in enumerate((1.52,1.74,1.96)): M.golpe(E1+a,1.0); M.e(E1+a,noise(.06,[300,1500],'band',40),.9)
M.cumbia(G+.1,int(FIN-G)+1,[48,53,55,48],.8)
for i in range(7): M.woosh(.1+i*.42,.20)
M.woosh(.05,.3)
for i in range(18): M.e(I['b1']+i*.085,noise(.07,[200,1200],'band',30),.35)
M.e(I['b1']+1.45,sl(250,900,.16),.12); M.golpe(I['b1']+1.5,.7); M.cristal(I['b1']+2.5,(64,63),.10)
for i in range(30): M.e(I['c1']+.18+.02*i,box(84+i%5,.1),.05)
M.golpe(I['c1']+.65,.6); M.e(I['c1']+1.35,sl(500,240,.35),.08)
M.cristal(I['d1']+.05,(76,81,85,88),.10); [M.e(I['d1']+.5+k*.28,noise(.05,[4000,9000],'band',50),.35) for k in range(4)]
M.woosh(E1+.3,.2); M.woosh(G+.02,.4); M.e(G,noise(1.3,[700,3000],'band',2.5),.16); M.metales(G+.1,(60,64,67,72),.5,.06); M.golpe(G+.75,.7)
M.metales(I['g1'],(65,69,72,77),.7,.07); M.golpe(I['g1']+.1,.8); [M.e(I['g1']+k*.07,box(95+k%3,.12),.06) for k in range(10)]
for i in range(3): M.woosh(FIN-.45+i*.15,.22)
M.guarda('mezcla.wav')
