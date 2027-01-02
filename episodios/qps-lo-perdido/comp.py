import math,subprocess,pickle,re,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from guion import G
V,I,FIN=pickle.load(open('voz.pkl','rb')); fp='/home/claude/claudsito-videos/motor/fuentes/lilita-one-latin-400-normal.ttf'; K='#190c14'; AM='#ffd23c'
SUB=[]
for k,q,x,p in G:
    w=x.split(); g=[]; c=[]
    for a in w:
        c.append(a)
        if len(' '.join(c))>12 or a=='casa' or re.search(r'[.…?!,]$',a): g.append(' '.join(c)); c=[]
    if c: g.append(' '.join(c))
    d=len(V[k])/44100; pes=[len(s)+(4 if re.search(r'[.…!,]$',s) else 0) for s in g]
    if k=='b1': pes=[len(s)+(4 if re.search(r'[.…!,]$',s) else 0)+(6 if 'Cuarenta' in s else 0) for s in g]
    t=I[k]
    for s,pp in zip(g,pes): e=t+d*pp/sum(pes); SUB.append((t,e,s)); t=e
F={}
def fn(s):
    if s not in F: F[s]=ImageFont.truetype(fp,s)
    return F[s]
def txt(d,x,y,s,size,fill='#ffffff',sw=13,w=960):
    while fn(size).getlength(s)>w: size-=4
    d.text((x,y),s,font=fn(size),fill=fill,stroke_width=sw,stroke_fill=K,anchor='mm')
def pop(t,a,z,am=.2): return int(z*(1+am*math.exp(-max(0,t-a)*12)))
def capa(t,d):
    if t<I['b1']-.03: txt(d,540,250,'TODO LO PERDIDO',pop(t,0,112,.1)); txt(d,540,375,'¡VUELVE HOY!',pop(t,0,140,.1),AM)
    elif t<I['c1']-.03:
        v=t-I['b1']; n=int(43*min(1,max(0,v)/1.9)); txt(d,540,245,'CALCETINES: %d'%n,pop(v,1.9,104,.15))
        if v>2.45: txt(d,540,370,'PARES: 0',pop(v,2.45,140,.3),AM)
    elif t<I['d1']-.03:
        v=t-I['c1']
        if v>.7: txt(d,540,270,'¿DE QUÉ TELE ES?',pop(v,.7,116,.25),AM)
    elif t<I['e1']-.03: txt(d,540,270,'¡LAS TIJERAS BUENAS!',pop(t,I['d1'],108),AM)
    elif t<I['f1']-.03:
        for a,x,y in((1.52,300,330),(1.74,560,230),(1.96,810,340)):
            if t-I['e1']>a: txt(d,x,y,'¡TOC!',pop(t-I['e1'],a,110,.5),AM)
    elif t<I['g1']-.03:
        v=t-I['f1']
        if v>2.0: txt(d,540,215,'7 AÑOS DESPUÉS',pop(v,2.0,112,.3),AM)
if __name__=='__main__':
    N=int(FIN*30); ult=int(FIN*12)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','mezcla.wav','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',sys.argv[1]],stdin=subprocess.PIPE); C={}
    for n in range(N):
        t=n/30; i=min(ult,int(t*12))
        if i not in C: C={i:Image.open('r/%03d.png'%i).convert('RGB').resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))}
        im=C[i].copy(); d=ImageDraw.Draw(im); capa(t,d)
        for a,b,s in SUB:
            if a<=t<b: txt(d,540,1480,s,pop(t,a,104,.12))
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
