"La silla seis, parte 1: la rosca (3D)"
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor3d',D+'/../../motor',D]
from montaje3d import *
import sonido as s
from guion import G
PL3=os.environ.get('SAL','/tmp/s3d'); V,I,F,FIN=guion_voz(G,'/tmp/voz_rosca.pkl',ini=.35,narr='filosofo'); SUB=trozos_sub(G,I,F,15)
at=lambda i,f:I[i]+(F[i]-I[i])*f
def pausas(i):
    a=V[i]; n=882; e=np.array([np.sqrt(np.mean(a[k:k+n]**2)) for k in range(0,len(a)-n,n)]); q=e<.07*e.max(); r=[]; k=0
    while k<len(q):
        if q[k]:
            j=k
            while j<len(q) and q[j]: j+=1
            if j-k>4 and k>5 and j<len(q)-3: r.append(I[i]+(j-1)*.02)
            k=j
        k+=1
    return r
P_=lambda i,k,f: (pausas(i)+[None]*4)[k] or at(i,f)
_pc={}
def pl(n,foco=None):
    if n not in _pc: _pc.clear() if len(_pc)>3 else None; _pc[n]=Placa(n,PL3,foco)
    return _pc[n]
def parp(t,ts,fin=.16):
    "parpadeos: devuelve '', 'c1' o 'c2'"
    for a in ts:
        u=t-a
        if 0<=u<fin: return 'c1' if u<.035 or u>fin-.05 else 'c2'
    return ''
lin_=lambda a,b,u:a+(b-a)*u
eo=lambda u:1-(1-min(1,max(0,u)))**3
def mano3(t,k=1): return k*2.2*ruido1(t*.8),k*2.6*ruido1(t*.7,2)
# cada escena: f(t,u,p)->imagen BGR
def e01(t,u,p): x,y=mano3(t); return polvo(luzviva(pl('S01').saca('',1.0+.05*p,x-20,y+20,d=.05*p,px=10*(p-.5)),1.12+.03*ruido1(t*3)),t,20)
def e02(t,u,p): x,y=mano3(t); return polvo(luzviva(pl('S27').saca('',1.0+.07*eo(u/2.2),x,y,d=.08*p),1.08+.03*ruido1(t*3)),t,14)
def e03(t,u,p): k='der' if u<.85 else parp(u,(1.25,)); x,y=mano3(t); return polvo(pl('S02').saca(k,1.0+.06*eo(u/1.6),x+20*(1-eo(u/.9)),y,d=.04*p),t,18)
def e04(t,u,p): x,y=mano3(t); return polvo(niebla(luzviva(pl('S03').saca('',1.0+.06*p,x,y+88,d=.05*p),1.25+(.05*ruido1(t*5) if u>.3 else 0)),t,90),t,16,(120,190,255),.7)
def e05(t,u,p): x,y=mano3(t); k='c2' if 1.0<u<1.13 or 2.6<u<2.72 else ''; return polvo(niebla(pl('S04').saca(k,1.0+.05*p,x+14*(p-.5),y+80,d=.05*p,px=-16*(p-.5)),t,70),t,16,(120,190,255),.7)
def e06(t,u,p): x,y=mano3(t); return pl('S05').saca('',1.0+.07*p,x,y,d=.06*p,px=12*(p-.5))
def e07(t,u,p): x,y=mano3(t); k='c2' if .95<u<1.08 else ''; return polvo(luzviva(pl('S06').saca(k,1.0+.06*p,x,y+34,d=.05*p),1.12+.025*ruido1(t*4)),t,34)
def med(n,s_=1):
    def f(t,u,p): x,y=mano3(t); return polvo(luzviva(pl(n).saca(parp(u,(.9,2.7)) if n in('S07','S08') else ('c2' if .55<u<.68 else ''),1.0+.05*p,x,y,d=.05*p,px=s_*18*(p-.5)),1.0+.02*ruido1(t*4)),t,18)
    return f
def e11(t,u,p): x,y=mano3(t); return polvo(luzviva(pl('S11').saca('',1.0+.03*p,x+lin_(-22,22,ss(p)),y+40,d=.05*p,px=lin_(-20,20,ss(p))),1.10+.03*ruido1(t*3)),t,20)
def e12(t,u,p): x,y=mano3(t); k='c2' if .7<u<.83 else ''; return polvo(luzviva(pl('S12').saca(k,1.0+.09*p,x,y+26*p,d=.12*p),1.02+.02*ruido1(t*4)),t,22)
def e13(t,u,p): j=1.6*math.sin(t*95); x,y=mano3(t); return pl('S13').saca('',1.04+.10*p,x+j,y+j*.6,d=.06*p)
def e14(t,u,p): x,y=mano3(t); return polvo(luzviva(pl('S14').saca('',1.02+.12*p,x-8,y+20,d=.12*p),1.12+.05*ruido1(t*6)),t,34,(255,205,160))
POS=[(124,828),(201,612),(594,459),(987,612),(1059,864),(594,1267)]
def e15(t,u,p):
    b=P_('d5',0,.4)-CUT('e15'); c0=P_('d5',1,.62)-CUT('e15'); z=1.0+.03*p; x,y=mano3(t,.5); im=pl('S15').saca('',z,x,y,d=.02*p)
    def tx(c):
        for i,(X,Y) in enumerate(POS):
            a=.18+i*(b+.25-.18)/5.2; 
            if u<a: continue
            k=max(.01,back((u-a)/.22)); sx=540+(X-PW/2)*z; sy=960+(Y-PH/2)*z-34; sx=min(1010,max(70,sx)); c.save(); c.translate(sx,sy); c.scale(k,k); el(c,0,0,46,46); fs(c,'#1c1440' if i<5 else ROJO,8,'#ffd98a'); text(c,str(i+1),0,21,60,'#ffffff',INK,8); c.restore()
    return pinta(im,tx)
def e15b(t,u,p): x,y=mano3(t); return polvo(luzviva(pl('S14').saca('',1.28+.10*p,x-8,y-60,d=.12*p),1.12+.05*ruido1(t*6)),t,34,(255,205,160))
def e16(t,u,p): x,y=mano3(t); k='c2' if 1.4<u<1.53 or 2.9<u<3.02 else ''; return polvo(pl('S16').saca(k,1.05+.05*p,x+12*p,y+125,d=.07*p,px=14*(p-.5)),t,20)
def e17(t,u,p):
    b=P_('e2',1,.55)-CUT('e17'); q=ss(rg(u,b-.25,b+.35)); x,y=mano3(t); return polvo(luzviva(pl('S17').saca('',1.02+.03*p+.42*q,x-12*q,y+lin_(200,-235,ss(rg(u,0,b-.2))) if u<b-.25 else y+lin_(-235,-330,q),d=.03*p),1.12),t,12)
def e18(t,u,p): x,y=mano3(t); return polvo(pl('S18').saca(parp(u,(1.1,),.30),1.01+.06*p,x,y+98,d=.06*p),t,16)
_env=np.array([np.sqrt(np.mean(V['f2'][k:k+1470]**2)) for k in range(0,len(V['f2'])-1470,1470)]); _env/=_env.max()
def e19(t,u,p):
    x,y=mano3(t); n=int((t-I['f2'])*30); v=_env[n] if 0<=n<len(_env) else 0; k='c2' if 0<=u<.0 else ('h1' if v>.42 else 'h2' if v>.14 else '') if t<F['f2'] else ('h3' if t>F['f2']+.18 else ''); return polvo(pl('S19').saca(k,1.03+.08*p,x,y+104,d=.06*p),t,16)
TOC=[0,0,0]
def e20(t,u,p):
    g=0;x,y=mano3(t)
    for q in TOC:
        w=t-q
        if 0<=w<.35: x+=16*math.sin(w*75)*math.exp(-w*14); y+=10*math.sin(w*60+1)*math.exp(-w*14); g+=.22*math.exp(-w*16)
    return polvo(luzviva(pl('S20').saca('',1.02+.10*p,x,y+30*p,d=.05*p),1.32+g+.02*ruido1(t*4)),t,26,(150,190,230))
def e21(t,u,p):
    b=1.25; k=''
    if u>b: w=u-b; k='m1' if w<.42 else 'm2' if w<.62 else ('m3','m2')[int((w-.62)*7)%2]
    x,y=mano3(t); return polvo(pl('S21').saca(k,1.0+.10*p,x,y+20*p,d=.10*p),t,18)
def e22(t,u,p): x,y=mano3(t); k=('i','i2','','d2','d','d2','','i2')[int(u*24)%8]; return polvo(pl('S22').saca(k,1.02+.05*p,x+10,y+40,d=.07*p),t,20)
def e23(t,u,p): x,y=mano3(t); k='' if u<.42 else 'der'; return pl('S23').saca(k,1.02+.05*p,x,y,d=.04*p)
def opc(L,rot,col,n,**k):
    def f(t,u,p):
        x,y=mano3(t); im=polvo(luzviva(pl(n).saca('',1.0+.06*p,x,y,d=.08*p),1.10),t,20)
        def tx(c): a=max(.01,back(rg(u,.02,.30))); rr(c,20,20,1040,1880,54); c.set_line_width(24); c.set_source_rgba(*rgb(col)); c.stroke(); insignia(c,540,330,L,col,1.12*a,rot)
        return pinta(im,tx)
    return f
def e26(t,u,p):
    x,y=mano3(t); im=pl('S23').saca('c2' if .75<u<.88 else 'fr',1.02+.05*p,x,y,d=.04*p)
    def tx(c): k=max(.01,back(rg(u,.05,.32))); insignia(c,290,300,'A',NA,1.0*k,'ABRES'); k=max(.01,back(rg(u,.30,.57))); insignia(c,790,300,'B',TU,1.0*k,'PARTES')
    return pinta(im,tx)
def e27(t,u,p):
    x,y=mano3(t); im=polvo(luzviva(pl('S26').saca('',1.0+.13*p,x+30*p,y+30*p,d=.13*p),1.18+.05*ruido1(t*7)),t,36); e=FIN-t
    if e<1.75: im=pinta(im,lambda c:(c.save(),c.translate(540,1430),c.scale(max(.01,back(rg(1.75-e,0,.3))),max(.01,back(rg(1.75-e,0,.3)))),rr(c,-330,-62,660,116,54),fs(c,'#1c1440',11,'#ffd98a'),text(c,'PARTE 2: TÚ DECIDES',0,20,60,'#ffd98a'),c.restore()))
    return luzviva(im,min(1,e/.25)) if e<.25 else im
ES=[(0,e01,''),(P_('a1',0,.42)-.05,e02,'g'),(I['a2']-.12,e03,''),(I['b1']-.22,e04,''),(P_('b1',0,.5)-.08,e05,''),(P_('b2',0,.5)-.08,e06,''),(I['b3']-.25,e07,''),(I['c1']-.2,med('S07'),''),(I['c2']-.15,med('S08',-1),''),(I['c3']-.15,med('S09'),''),(P_('c3',0,.55)-.05,med('S10',-1),''),(I['d1']-.2,e11,''),(I['d2']-.15,e12,'g'),(I['d4']-.35,e13,''),(at('d4',.52),e14,''),(I['d5']-.15,e15,''),(P_('d5',1,.62)-.05,e15b,'g'),(I['e1']-.25,e16,''),(I['e2']-.15,e17,''),(I['f1']-.25,e18,''),(I['f2']-.25,e19,''),(I['g1']-.3,e20,''),(I['g2']-.25,e21,''),(I['g3']-.2,e13,''),(at('g3',.50),e22,''),(I['h0']-.35,e23,''),(I['h1']-.15,opc('A','ABRES LA PUERTA',NA,'S24'),'g'),(I['h2']-.15,opc('B','PARTES LA ÚLTIMA',TU,'S25'),'g'),(I['h3']-.2,e26,''),(P_('h3',0,.36)-.05,e27,'g')]
CT=[round(a*30)/30 for a,_,_ in ES]+[FIN]
def CUT(n): return CT[[x[1].__name__ for x in ES].index(n)]
for j in range(3): TOC[j]=F['g1']+.22+j*.36
COL={'narrador':'#ffffff','abuela':'#ffb9d6'}
def cuadro(t,n):
    k=max(i for i in range(len(ES)) if CT[i]<=t+1e-4); u=t-CT[k]; im=ES[k][1](t,u,u/(CT[k+1]-CT[k])); im=vineta3(im,.5)
    if ES[k][2]=='g' and u<.10 and k: im=cv2.convertScaleAbs(im,alpha=1+1.1*(1-u/.10),beta=26*(1-u/.10))
    def tx(c):
        subtitulo(c,t,SUB,1430,COL); a=ss(rg(t,.25,.6))*(1-ss(rg(t,2.5,2.9)))
        if a>0: c.push_group(); rr(c,205,180,670,92,46); fs(c,'#1c1440',11); text(c,'LA SILLA SEIS · PARTE 1',540,244,50,'#ffd98a'); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
    return grano(pinta(im,tx),n)
def audio(out):
    m=s.Mezcla(FIN); [m.habla(I[i],V[i],1.12) for i in I]; N=s.noise; T=s.T; f=s.f; R=np.random.default_rng(8)
    def dron(a,b,ns,g): 
        for n in ns: m.m(a,s.colchon(n,b-a+1.2),g)
    dron(0,CT[6],(33,45,52),.055); dron(CT[6],CT[11],(33,45,53),.05); dron(CT[11],CT[17],(32,44,51),.06); dron(CT[17],CT[19],(33,45,52,57),.045); dron(CT[19],CT[21],(29,41,48,57),.055); dron(CT[21],CT[25],(31,43,49),.065); dron(CT[25],FIN-.3,(33,45,51),.065)
    # cajita de musica: arrullo original en la menor, un poco desafinado
    mel=((69,1),(72,1),(76,1),(74,1),(72,1),(71,1),(69,2),(65,1),(69,1),(72,1),(71,1),(68,1),(64,1),(69,2)); x=.6; k=0
    while x<FIN-3:
        n,d=mel[k%14]; z=s.box(n+12,1.9)
        if not(CT[21]-.2<x<CT[22]+.1) and not(CT[13]-.2<x<CT[15]): m.m(x,z,.05); m.m(x+.012,s.box(n+12,1.5)*np.sin(2*np.pi*3.1*T(1.5)),.02)
        x+=d*.62; k+=1
    def tic(a,b,p=.5,g=.05):
        x=a;j=0
        while x<b: m.e(x,N(.03,[1800,5200][0],'high',160),g*(1 if j%2 else .7)); x+=p; j+=1
    tic(CT[3],CT[13]); tic(CT[17],CT[21])
    def sube(b,d=.9,g=.10): z=N(d,[300,3500],'band',0)*(T(d)/d)**3; m.e(max(0,b-d),z,g)
    def choque(x,g=1): m.golpe(x,.8*g); m.e(x,s.sl(90,38,1.1,'sin',2.2),.5*g); [m.e(x,s.colchon(n,1.8)*np.exp(-T(1.8)*1.6)*(1+.35*np.sin(2*np.pi*9*T(1.8))),.035*g) for n in(74,75,81)]
    sube(CT[1],.7,.08); choque(CT[1],.8); m.e(.25,N(.35,[1500,6000],'band',9),.12); choque(CT[6],.45); 
    for j in(7,8,9,10): m.e(CT[j]+.05,s.box((76,74,72,69)[j-7],1.4),.09); m.e(CT[j],N(.2,300,'low',18),.45)
    for j in range(5): m.e(CT[11]+.15+j*.28,s.mar(57+j*2,.3),.10)
    sube(CT[12],.6); choque(CT[12],.7)
    def grune(a,b,g):
        d=b-a; z=T(d); w=2*np.pi*np.cumsum(62+9*np.sin(2*np.pi*2.3*z))/s.S; y=sum(np.sin(k*w)/k**.8 for k in range(1,16))*(.55+.45*np.sin(2*np.pi*27*z)); y=s.filt(y+1.2*R.standard_normal(len(z)),[90,900],'band')*np.minimum(1,z*6)*np.clip((d-z)*8,0,1); m.e(a,y,g)
    grune(CT[13],CT[14]+.15,.13); grune(CT[23],CT[24],.12); m.e(CT[14],N(1.4,[200,900],'band',.6),.10)
    b=P_('d5',0,.4)-CT[15]
    for i in range(6): m.e(CT[15]+.18+i*(b+.25-.18)/5.2,s.mar(60+i if i<5 else 54,.35),.16)
    sube(CT[16],.5); choque(CT[16],.8); q=P_('e2',1,.55); [m.e(q-.05+j*.07,N(.06,[1800,6000],'band',30),.16) for j in range(5)]; m.golpe(q+.1,.5)
    m.latido(CT[18]+.6,CT[19],.85); [m.e(CT[19]+.2+j*.45,s.box(n,2.2),.07) for j,n in enumerate((81,79,76,72))]
    def toc(x,g=1): z=T(.22); m.e(x,(np.sin(2*np.pi*118*z)*np.exp(-z*30)+.7*np.sin(2*np.pi*236*z)*np.exp(-z*46)),.95*g); m.e(x,N(.12,[250,1600],'band',42),1.4*g)
    [toc(x,1) for x in TOC]; m.e(TOC[2]+.1,N(1.0,220,'low',2.5),.25)
    for j in range(7): m.e(CT[22]+1.25+j*.17+.03*(j%3),N(.07,[900,3800],'band',26),.30)
    m.e(CT[22]+1.25,s.sl(180,520,.12),.30); m.e(CT[22]+1.67,s.sl(260,760,.12),.30); choque(CT[22]+1.27,.45)
    for j in range(int((CT[25]-CT[24])/.166)): m.e(CT[24]+j*.166,N(.07,240,'low',40),.9)
    [m.e(CT[24]+.15+j*.16,s.box(n,.9),.06) for j,n in enumerate((69,73,76))]
    d=1.3; z=T(d); m.e(CT[26]+.1,s.filt(s.saw(1,0*z) if 0 else np.sign(np.sin(2*np.pi*np.cumsum(34+22*z+9*np.sin(2*np.pi*3.3*z))/s.S)),[500,2600],'band')*np.sin(np.pi*z/d)**.6,.07)
    z=T(1.2); m.e(CT[27]+.15,sum(np.sin(2*np.pi*q*z)*g for q,g in((3150,1),(4710,.6),(6890,.35)))*np.exp(-z*4)*np.minimum(1,z*60),.035)
    m.e(CT[26],s.box(64,1.2),.09); m.e(CT[27],s.box(68,1.2),.09); m.latido(CT[25],CT[28],.62); m.e(CT[28]+.05,s.box(76,1),.08); m.e(CT[28]+.32,s.box(80,1),.08)
    sube(CT[29],.8,.12); choque(CT[29],1.0); m.latido(CT[29]+.7,FIN-1.6,.8); sube(FIN-.35,1.1,.10); choque(FIN-1.75,.5); m.guarda(out)
if __name__=='__main__':
    m=sys.argv[1]; print('dur',FIN,[round(x,1) for x in CT])
    if m=='hoja': ims=[cv2.resize(cuadro(t,int(t*30)),(324,576),interpolation=cv2.INTER_AREA) for t in [float(x) for x in sys.argv[3:]] or [CT[k]+(CT[k+1]-CT[k])*.6 for k in range(len(ES))]]; c=8; ims+=[ims[0]*0]*(-len(ims)%c); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)]))
    elif m=='audio': audio(sys.argv[2])
    else:
        from multiprocessing import Process; d=os.environ.get('SEG','/tmp/seg3d'); os.makedirs(d,exist_ok=True); so=[int(x) for x in sys.argv[3:]] or list(range(len(ES))); sg=[f'{d}/{i:02d}.mp4' for i in range(len(ES))]
        def w(k): cv2.setNumThreads(1); [segmento(cuadro,CT[i],CT[i+1],sg[i]) for i in so[k::2]]
        ps=[Process(target=w,args=(k,)) for k in(0,1)]; [p.start() for p in ps]; [p.join() for p in ps]; assert all(p.exitcode==0 for p in ps); audio('/tmp/n3.wav'); une(sg,'/tmp/n3.wav',m)
