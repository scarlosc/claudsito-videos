"El toper perdido, capitulo 1 (serie A/B con narrador)"
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
from claudsito import *
import sonido as s, voces, pickle
from guion import G
NARR='narrador1'
CACHE=f'/tmp/voz_toper01_{NARR}.pkl'
if not os.path.exists(CACHE): pickle.dump({i:voces.di(NARR if q=='narrador' else q,x) for i,q,x,_ in G},open(CACHE,'wb'))
V=pickle.load(open(CACHE,'rb')); I={}; F={}; t_=.3
for i,q,x,p in G: I[i]=t_; F[i]=t_+len(V[i])/44100; t_=F[i]+p
FIN=math.ceil(t_*30)/30
Q={i:q for i,q,_,_ in G}
ROJO='#e0243f'
def habla(q,t):
    for i in I:
        if Q[i]==q and I[i]<=t<F[i]: return .3+.65*abs(math.sin((t-I[i])*14))
    return 0
def subs():
    out=[]
    for i,q,x,_ in G:
        w=x.split(); ch=[]; cur=[]
        for k in w:
            cur.append(k)
            if len(' '.join(cur))>=15 or k[-1] in '.:?!…,' and len(' '.join(cur))>=7: ch.append(' '.join(cur)); cur=[]
        if cur:
            if ch and len(' '.join(cur))<6: ch[-1]+=' '+' '.join(cur)
            else: ch.append(' '.join(cur))
        L=[len(z)+3 for z in ch]; a=I[i]
        for z,l in zip(ch,L): b=a+(F[i]-I[i])*l/sum(L); out.append((a,b if z is not ch[-1] else F[i]+.15,z,q)); a=b
    return out
SUB=subs()
def subtitulo(c,t):
    for a,b,z,q in SUB:
        if a<=t<b:
            sz=92; c.select_font_face('Lilita One'); c.set_font_size(sz); w=c.text_extents(z)[2]
            if w>940: sz*=940/w
            c.save(); c.translate(W/2,455); k=.86+.14*back(rg(t,a,a+.12)); c.scale(k,k)
            text(c,z,0,sz*.35,sz,{'narrador':'#ffffff','tia':'#ff9fd0','claudsito':'#ffe07a'}[q],INK,22); c.restore(); return
def titulo(c):
    rr(c,150,150,780,88,44); fs(c,ROJO,11); text(c,'EL TÓPER PERDIDO · CAP. 1',540,214,54,'#ffffff')
def sagrado(c,x,y,k=1,rot=0,tapa=True):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k)
    rr(c,-110,-110,220,110,24); fs(c,'#ff5a3c',11)
    for i in range(5): a=i*2*math.pi/5; el(c,20*math.cos(a),-52+20*math.sin(a),13,13); fs(c,'#ffffff',0)
    el(c,0,-52,11,11); fs(c,'#ffc93c',0)
    if tapa: rr(c,-122,-134,244,36,15); fs(c,'#ffe9c4',10)
    c.restore()
def tapa(c,x,y,r,col,k=1): c.save(); c.translate(x,y); c.rotate(r); rr(c,-70*k,-17*k,140*k,34*k,14*k); fs(c,col,8); c.restore()
def rayos(c,x,y,a,b,t):
    c.set_source_rgba(*rgb(a)); c.paint(); c.save(); c.translate(x,y); c.rotate(t*.2)
    for i in range(12): c.rotate(math.pi/6); c.move_to(0,0); c.line_to(-200,1600); c.line_to(200,1600); c.close_path(); fs(c,b,0)
    c.restore()
def chancla(c,x,y,r=0,k=1):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(k,k)
    c.move_to(0,-130); c.curve_to(75,-135,75,-30,48,30); c.curve_to(62,125,-62,125,-48,30); c.curve_to(-75,-30,-75,-135,0,-130); c.close_path(); fs(c,'#3cc8ff',12)
    line(c,[(0,-85),(-58,-10)],18,'#ff3d7f'); line(c,[(0,-85),(58,-10)],18,'#ff3d7f'); c.restore()
def movil(c,x,y,t,k=1):
    sh=.07*math.sin(t*70); c.save(); c.translate(x,y); c.rotate(sh); c.scale(k,k)
    rr(c,-190,-330,380,660,60); fs(c,INK,12); rr(c,-162,-290,324,580,34); fs(c,'#ff8fc0',0)
    c.save(); c.translate(0,85); c.scale(.72,.72); concha(c,0,0,mo='smile',look=(0,.2),hl=(-10,60),hr=(10,60)); c.restore()
    text(c,'TÍA CONCHA',0,-170,56,'#ffffff',INK,12)
    for q,cc in((-80,'#e0243f'),(80,'#1fae5d')): el(c,q,210,46,46); fs(c,cc,9)
    c.restore()
# --- escenas; reciben tiempo global
def a_(c,t):
    rayos(c,540,1200,'#7a1fa8','#8f2fc0',t); el(c,540,1690,520,90); fs(c,'#4f0f73',0)
    j=abs(math.sin(t*4))*14; tamal(c,540,1700-j,h=430,eye='open',look=(.2,-.7),mo='smile',hl=(20,-150),hr=(-20,-150)); 
    c.save(); c.translate(0,-j); sagrado(c,540,1150,1.1); c.restore()
def b_(c,t):
    bg(c,'#ffc02e','#a63d6e',1600); g=ss(rg(t,I['c1']-.1,I['c1']+.35)); m=habla('tia',t); n=habla('claudsito',t)
    concha(c,265,1700,mo='open' if m else 'smile',mop=m,hr=(mix(150,60,g),-60),look=(.7,-.1))
    tamal(c,805,1700,h=400,eye='open' if t<I['c1'] else 'happy',look=(-.8,.1),mo='open' if n else 'smile',mop=n,hl=(mix(-60,-85,g),mix(60,-70,g)),hr=(50,60))
    sagrado(c,mix(590,585,g),mix(1500,1480,g),.8)
def c_(c,t):
    u=t-I['n2']; bg(c,'#33407f','#1f2a5c',1600)
    rr(c,250,680,580,640,30); fs(c,'#ffffff',14); rr(c,250,680,580,150,30); fs(c,ROJO,14); n=min(21,int(rg(u,.1,1.6)*21)+1); text(c,'DÍA',540,785,96,'#ffffff'); text(c,str(n),540,1170,330,INK)
    for i in range(4):
        q=(u*1.6-i*.33); 
        if 0<q<1.2: c.save(); c.translate(540+700*q*(1 if i%2 else -1),900-300*q+600*q*q); c.rotate(q*3); rr(c,-140,-160,280,320,16); fs(c,'#ffffff',10); c.restore()
    tamal(c,540,1840,h=360,legs=0,eye='sleep',mo='smile',hl=(10,40),hr=(-10,40))
def d_(c,t):
    u=(t-I['n3'])/(F['n3']-I['n3']); q=u>.77 and u<.9; sh=14*math.sin(t*60)*(.72<u<.84); bg(c,'#19a99a','#0e7468',1600)
    c.save(); c.translate(540,1130); c.rotate(t*.3)
    for i in range(10): c.rotate(math.pi/5); c.move_to(0,0); c.line_to(-90,560); c.line_to(90,560); c.close_path(); c.set_source_rgba(1,.95,.6,.3); c.fill()
    c.restore(); c.save(); c.translate(sh,0)
    c.move_to(390,1720); c.line_to(430,1330); c.line_to(650,1330); c.line_to(690,1720); c.close_path(); fs(c,'#ffe9c4',13); rr(c,390,1300,300,50,14); fs(c,'#ffffff',12)
    sagrado(c,540,1300,1.7,rot=.05*math.sin(t*50)*(sh!=0))
    if .3>u>.14: el(c,540,1010-0,120,26); fs(c,None,16,'#ffc93c')
    if u>.24: caption(c,['30 AÑOS'],700,rg(u,.24,.28) if u<.45 else max(0,1-rg(u,.45,.48)),150,'#ffc93c')
    if u>.52: # mudanza
        k=back(rg(u,.52,.56)); c.save(); c.translate(215,1480); c.scale(k,k); c.rectangle(-120,-160,240,200); fs(c,'#d9a066',12); line(c,[(0,-160),(0,40)],22,'#b87f45'); text(c,'x2',0,-190,90,'#ffffff',INK,16); c.restore()
    if u>.88:
        k=back(rg(u,.88,.92)); c.save(); c.translate(540,1185); c.scale(k,k)
        for i,(x,y,r) in enumerate(((-120,-110,60),(-40,-150,72),(60,-130,64),(130,-90,48),(-90,-20,34),(80,0,30))): el(c,x,y,r,r*.8); fs(c,'#6b2a14',0)
        text(c,'MOLE',5,-100,70,'#ffffff',INK,14); c.restore()
    c.restore()
R=random.Random(8); TP=[(R.uniform(-1,1),R.uniform(.7,1.25),R.uniform(0,6),R.choice(['#ff7a4d','#7be05a','#ff8bd0','#3cc8ff','#ffc93c','#a77bff','#ffffff']),R.uniform(0,2.3)) for _ in range(47)]
def e_(c,t):
    u=t-I['n4']; e=I['n4']+2.55; v=t-e; bg(c,'#ff7a4d','#b8432a',1700)
    op=back(rg(v,0,.25)) if v>0 else 0
    tamal(c,540,1560,legs=0,h=480,eye='open' if v<.1 else 'wide',look=(0,.9) if v<.1 else (0,-.8),mo='smile' if v<.1 else 'o',hl=(-50,70 if v<.1 else -80),hr=(50,70 if v<.1 else -80))
    rr(c,170,1500,740,300,26); fs(c,'#c98a4b',14)
    if v>0:
        for dx,vy,r,col,dl in TP:
            q=v-dl
            if q>0: tapa(c,540+dx*q*330,1500-vy*1150*q+640*q*q,r+q*6,col)
        text(c,str(min(47,int(rg(v,.1,2.3)*47)+1)),540,840,260,'#ffc93c',INK,34) if v>.1 else 0
    y=1540+60*op; rr(c,130,y,820,250,26); fs(c,'#e0a868',14); rr(c,450,y+100,180,44,20); fs(c,INK,0)
def f_(c,t):
    u=t-I['n5']; z=1+1.1*ss(rg(t,I['c2']-.1,F['c2'])); n=habla('claudsito',t); bg(c,'#5a2130')
    c.save(); c.translate(540,1250); c.scale(z,z); c.translate(-540,-1250)
    for i,(dx,vy,r,col,dl) in enumerate(TP): tapa(c,60+(i*137)%980,1640+(i*53)%240,r,col)
    tamal(c,540,1690,h=430,eye='wide',look=(.5*math.sin(t*9),.1),mo='flat' if not n else 'open',mop=n,hl=(20,-130) if t>I['c2']-.2 else (-40,60),hr=(-20,-130) if t>I['c2']-.2 else (40,60),rot=.03*math.sin(t*28)*(n>0))
    if u<1.6: tapa(c,540,1085-back(rg(u,.7,.9))*0-(1-rg(u,.5,.8)**2)*900,.1,'#3cc8ff',1.2)
    c.restore()
def g_(c,t):
    rayos(c,540,1130,'#33407f','#3d4b92',t*2); movil(c,540,1130,t if (t*1.3)%1<.6 else 0,1.12)
def h_(c,t):
    m=habla('tia',t); n=habla('claudsito',t)
    c.rectangle(0,0,W,1120); fs(c,'#ffc02e',0); c.rectangle(0,1120,W,H); fs(c,'#33407f',0)
    c.save(); c.rectangle(0,0,W,1120); c.clip(); c.save(); c.translate(540,1240); c.scale(1.5,1.5); concha(c,0,0,mo='open' if m else 'smile',mop=m,look=(.2,0),hr=(-10,-90),hl=(-20,50)); rr(c,150,-290,56,110,14); fs(c,INK,6); c.restore(); c.restore()
    line(c,[(0,1120),(W,1120)],18)
    c.save(); c.rectangle(0,1130,W,H); c.clip(); tamal(c,540,1980,legs=0,h=560,w=360,eye='wide' if not(t>I['c3']+.75) else 'happy',look=(0,-.6),mo='open' if n else 'sad',mop=n,hl=(-60,40),hr=(-10,-90)); 
    for i in range(3): q=(t*1.1+i/3)%1; el(c,(270,790,850)[i],1500+260*q,13,19); fs(c,'#8fe0ff',7)
    c.restore()
def i_(c,t):
    u=t-I['n7']; bg(c,'#1b1030'); k=1+.05*max(0,math.sin(u*2*math.pi*1.0)); c.save(); c.translate(540,1030); c.scale(k,k)
    el(c,0,0,330,330); fs(c,'#ffffff',18); c.move_to(0,0); c.arc(0,0,290,-math.pi/2,-math.pi/2+2*math.pi*(1-u*.05)); c.close_path(); fs(c,ROJO,0); el(c,0,0,215,215); fs(c,'#ffffff',10); s_=600-int(u*3); text(c,f'{s_//60}:{s_%60:02d}',0,50,140,INK); c.restore()
    tamal(c,540,1800,h=300,legs=50,eye='wide',look=(0,-1),mo='sad',hl=(20,-110),hr=(-20,-110),step=math.sin(t*18))
def opc(c,x,y,L,col,k=1): c.save(); c.translate(x,y); c.scale(k,k); el(c,0,0,120,120); fs(c,col,16); text(c,L,0,62,180,'#ffffff',INK,20); c.restore()
def A(c,t,fx=540):
    concha(c,fx-245,1720,mo='flat',hr=(75,-190+20*math.sin(t*7)),look=(.8,.2)); chancla(c,fx+30,1330+20*math.sin(t*7),.35)
    tamal(c,fx+235,1720,h=330,legs=25,w=280,eye='wide',look=(-.8,-.6),mo='sad',hl=(5,-70),hr=(-5,-70),rot=.02*math.sin(t*40))
def B(c,t,fx=540):
    for y in(1080,1330): line(c,[(fx-400,y),(fx+400,y)],20,'#8a4b1f')
    for i in range(3): sagrado(c,fx-270+i*270,1072,.85)
    sagrado(c,fx-270,1322,.85); sagrado(c,fx+270,1322,.85)
    tamal(c,fx,1740,h=390,eye='open',look=(math.sin(t*3),-.1),mo='flat',shades=True,hl=(-30,60),hr=(30,-60)); sagrado(c,fx+175,1540,.62)
def j_(c,t): rayos(c,540,1200,'#c21f3f','#d23450',t); opc(c,540,760,'A','#ff7a2f',back(rg(t,I['n8'],I['n8']+.3))+.01); A(c,t)
def k_(c,t): rayos(c,540,1200,'#1767b8','#2578cc',t); opc(c,540,760,'B','#19b5a5',back(rg(t,I['n9'],I['n9']+.3))+.01); B(c,t)
def l_(c,t):
    c.rectangle(0,0,540,H); fs(c,'#c21f3f',0); c.rectangle(540,0,540,H); fs(c,'#1767b8',0)
    pa=1+.12*max(0,math.sin((t-I['n10'])*6)); pb=1+.12*max(0,-math.sin((t-I['n10'])*6))
    opc(c,270,850,'A','#ff7a2f',1.5*pa); opc(c,810,850,'B','#19b5a5',1.5*pb)
    text(c,'Confesar',270,1130,86,'#ffffff',INK,18); text(c,'Fingir',810,1130,86,'#ffffff',INK,18); line(c,[(540,560),(540,1200)],14)
    chancla(c,270,1330,.3+.1*math.sin(t*6),.9); sagrado(c,810,1390,1.1)
    rr(c,-20,1470,1120,500,0.1); fs(c,'#1b1030',14); tamal(c,540,1790,h=330,legs=40,eye='wide',look=(math.sin(t*5),0),mo='sad',hl=(-70,-40),hr=(70,-40))
def m_(c,t):
    g=sum(math.exp(-(t-k)*14) for k in(I['t3']-.45,I['t3']-.2,F['t3']+.15,F['t3']+.35) if t>=k); sh=16*g*math.sin(t*90); n=habla('claudsito',t); bg(c,'#33407f','#1f2a5c',1650)
    c.save(); c.translate(sh,0); rr(c,470,640,480,1010,16); fs(c,'#a5562a',15)
    for y in(700,1010,1330): rr(c,530,y,360,240,14); fs(c,'#c06a38',10)
    el(c,540,1290,24,24); fs(c,'#ffc93c',9); rr(c,630,790,160,60,10); c.restore()
    tamal(c,240,1740,h=400,eye='wide',look=(.9,-.2) if not n else (0,0),mo='open' if n else 'sad',mop=n,hl=(20,-130),hr=(-20,-130),rot=.03*math.sin(t*40))
    if t>I['c4']: caption(c,['¿A o B?'],860,rg(t,I['c4'],I['c4']+.25),200,'#ffc93c',.03*math.sin(t*10))
P=[(0,a_),(I['t1']-.2,b_),(I['n2']-.2,c_),(I['n3']-.25,d_),(I['n4']-.2,e_),(I['n5']-.15,f_),(I['n6']-.2,g_),(I['t2']-.12,h_),(I['n7']-.25,i_),(I['n8']-.2,j_),(I['n9']-.2,k_),(I['n10']-.2,l_),(I['t3']-.55,m_)]
CT=[round(a*30)/30 for a,_ in P]+[FIN]
def frame(c,t):
    k=max(i for i in range(len(P)) if CT[i]<=t+1e-4); c.save(); u=t-CT[k]
    z=1+.05*(1-ss(u/.3)); c.translate(540,1100); c.scale(z,z); c.translate(-540,-1100); P[k][1](c,t); c.restore()
    titulo(c); subtitulo(c,t); wipe(c,t,[CT[2],CT[3],CT[4],CT[8]],('#ffc93c','#ff3d7f','#19b5a5'))
def audio(out):
    m=s.Mezcla(FIN)
    for i in I: m.e(I[i],V[i],1.0 if Q[i]=='narrador' else 1.1)
    # base de suspenso original (la menor)
    prog=[(57,60,64),(53,57,60),(50,53,57),(52,56,59)]; t=0; k=0
    while t<FIN-1:
        ch=prog[k%4]; m.m(t,s.tuba(ch[0]-12,.5),.10); m.m(t+1,s.tuba(ch[0]-12,.4),.08)
        for j in range(8): m.m(t+j*.25,s.mar(ch[(0,1,2,1,0,1,2,1)[j]]+12,.3),.055)
        t+=2; k+=1
    def golpe(x,n=(45,48,52,57),g=.10):
        for q in n: m.e(x,s.brass(q,.7),g*.6)
        m.e(x,s.noise(.7,250,'low',5),.9)
    golpe(.02,(57,60,64,69),.07); golpe(F['n2']+.05); golpe(I['n5']+.95); golpe(F['n10']+.02)
    for q in(76,79,84): m.e(I['n3']+.1,s.box(q,2.2),.05)
    e=I['n4']+2.55; m.e(e,s.noise(.15,500,'low',22),.9)
    for x in TP: m.e(e+x[4],s.mar(68+int(x[1]*20),.12),.07)
    m.e(I['n3']+.72*(F['n3']-I['n3']),s.noise(1.1,120,'low',1.5),1.6); m.e(I['n3']+.88*(F['n3']-I['n3']),s.noise(.2,700,'low',18),.7)
    x=I['n6']-.1
    while x<I['t2']-.4:
        for j in range(8): m.e(x+j*.055,s.box((88,93)[j%2],.12),.09)
        x+=.77
    x=I['n7']
    while x<I['n8']-.1: m.e(x,s.mar(96,.1),.10); m.e(x+.5,s.mar(91,.1),.08); x+=1
    for q in('n8','n9'): m.e(I[q]-.1,s.box(81,.8),.14)
    for x in(I['t3']-.45,I['t3']-.2,F['t3']+.15,F['t3']+.35): m.e(x,s.noise(.13,350,'low',28),2.0); m.e(x,s.mar(40,.2),.4)
    for a in CT[1:-1]: m.e(a-.15,s.noise(.3,[600,4000],'band',9),.09)
    m.guarda(out)
if __name__=='__main__':
    print('dur',FIN,{k:round(v,1) for k,v in I.items()})
    if sys.argv[1]=='hoja': hoja(frame,[float(x) if x[0].isdigit() else I[x.split('+')[0]]+float((x.split('+')+['0'])[1]) for x in sys.argv[3:]],sys.argv[2])
    else: audio('/tmp/b.wav'); video(frame,CT,'/tmp/b.wav',sys.argv[1])
