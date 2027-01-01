import math,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
fp='/home/claude/claudsito-videos/motor/fuentes/lilita-one-latin-400-normal.ttf'; K='#190c14'
SUB=[(.35,1.0,'Este muchacho'),(1.0,1.6,'tiene que bailar'),(1.6,2.3,'el vals frente a'),(2.3,3.0,'trescientos'),(3.0,3.5,'invitados.'),(3.5,3.95,'¡Y no sabe'),(3.95,4.55,'bailar!'),(4.6,5.5,'Se llama Memo.'),
(5.5,5.93,'Faltó a diez'),(5.93,6.6,'ensayos…'),(6.6,7.2,'¡de doce!'),(7.23,8.23,'Se sabe un paso.'),(8.23,8.63,'¡Uno!'),(8.63,9.3,'Y lo hace al'),(9.3,9.88,'revés.'),(9.9,10.7,'Y en primera fila'),(10.7,11.65,'va a estar la'),(11.65,12.0,'muchacha que le'),(12.0,12.47,'gusta.'),
(12.47,13.43,'Su propia tía ya'),(13.43,14.03,'apostó cien'),(14.03,14.5,'pesos…'),(14.5,15.45,'a que se cae.'),(15.5,16.2,'¡Así no puede'),(16.2,16.7,'salir!'),(16.7,17.43,'Con cien likes:'),(17.43,17.93,'traje de su'),(17.93,18.6,'talla.'),
(18.6,18.87,'Con mil:'),(18.87,19.4,'un maestro de'),(19.4,20.05,'baile.'),(20.1,20.83,'Y con diez mil…'),(20.83,21.47,'¡entra en un'),(21.47,22.5,'caballo bailarín!'),(22.5,23.63,'Si sigues la cuenta,'),(23.63,24.33,'sales con él en'),(24.33,24.93,'el vals.'),
(25.27,25.8,'Y el comentario'),(25.8,26.67,'con más likes…'),(26.67,27.6,'es el paso que va'),(27.6,28.2,'a bailar.'),(28.6,29.0,'¡Tal cual!'),(29.0,29.7,'¡Paso por paso!'),(29.85,30.43,'La fiesta es en'),(30.43,31.13,'siete días.'),(31.13,32.9,'¿Qué baila Memo?')]
F={}
def fn(s):
    if s not in F: F[s]=ImageFont.truetype(fp,s)
    return F[s]
def txt(d,x,y,s,size,fill,sw,w=1000):
    while fn(size).getlength(s)>w: size-=4
    d.text((x,y),s,font=fn(size),fill=fill,stroke_width=sw,stroke_fill=K,anchor='mm')
def pop(t,a,z,amt=.2): return int(z*(1+amt*math.exp(-max(0,t-a)*10)))
def box(d,x,y,w,h,col,r=26): d.rounded_rectangle((x,y,x+w,y+h),r,fill=col,outline=K,width=8)
def likes(d,t):
    n=0 if t<16.9 else int(100*min(1,(t-16.9)/.6)) if t<18.6 else int(100+900*min(1,(t-18.6)/.5)) if t<20.1 else int(1000+9000*min(1,(t-20.1)/1.0))
    box(d,90,90,900,130,'#241636',40); d.text((150,130),'♥',font=fn(60),fill='#ff4d7d',anchor='mm'); d.text((200,130),f'{n:,} LIKES',font=fn(52),fill='#ffffff',anchor='lm')
    d.rounded_rectangle((130,175,950,200),12,fill='#4a3a66')
    p=0 if n==0 else .33*min(1,n/100) if n<=100 else .33+.33*(n-100)/900 if n<=1000 else .66+.34*(n-1000)/9000
    if p: d.rounded_rectangle((130,175,130+int(820*p),200),12,fill='#ffd23c')
def capa(t,d):
    if t<2.25: txt(d,540,220,'¡NO SABE BAILAR!',pop(t,0,130,.12),'#ffd23c',13)
    elif t<3.5: txt(d,540,260,'300 INVITADOS',pop(t,2.25,140),'#ffd23c',13)
    elif t<4.55: txt(d,540,260,'¡NO SABE!',pop(t,3.5,180,.25),'#ff5560',14)
    elif t<5.5: box(d,390,170,300,170,'#241636'); txt(d,540,225,'MEMO',80,'#ffffff',4); txt(d,540,295,'♥ 0 LIKES',44,'#ff8fb0',3)
    elif t<7.23:
        si={0,5}
        for i in range(12):
            if t<5.5+i*.04: continue
            x=140+(i%4)*205; y=100+(i//4)*150; done=t>6.05+i*.05
            col='#fdf8f0' if not done else '#2fae62' if i in si else '#e0243f'
            box(d,x,y,185,130,col,20); d.text((x+92,y+30),'ENSAYO',font=fn(30),fill='#8a7a7a' if not done else '#ffffff',anchor='mm')
            d.text((x+92,y+85),str(i+1) if not done else ('SÍ' if i in si else 'NO'),font=fn(66),fill=K if not done else '#ffffff',anchor='mm')
    elif t<9.9:
        txt(d,540,190,'PASOS QUE SE SABE: 1',90,'#ffffff',11)
        if t>8.6: txt(d,540,340,'¡AL REVÉS!',pop(t,8.6,160,.3),'#ff5560',14)
    elif t<12.47: txt(d,540,220,'PRIMERA FILA',pop(t,9.9,130),'#ffffff',13)
    elif t<15.5:
        box(d,220,80,640,340,'#1f5c48'); txt(d,540,140,'APUESTAS',80,'#fff6d8',5); txt(d,390,230,'SE CAE',54,'#ffd23c',3); txt(d,710,230,'NO',54,'#ffffff',3)
        txt(d,390,330,str(int(3+34*min(1,(t-12.5)/2.2))),110,'#ffd23c',5); txt(d,710,330,'0',110,'#ffffff',5)
    elif t<22.5:
        likes(d,t)
        if t<16.7:
            for x,y,s,a in((190,760,'del tío',15.6),(870,1180,'le queda grande',16.0),(200,1290,'rotos',16.3)):
                if t>a: txt(d,x,y,s,pop(t,a,56,.3),'#ffffff',9,330)
        elif 17.43<t<18.6: txt(d,540,340,'TRAJE NUEVO',pop(t,17.43,130),'#ffd23c',13)
        elif 18.9<t<20.1: txt(d,540,340,'¡UNO, DOS, TRES!',pop(t,18.9,110),'#ffd23c',12)
        elif t>20.95: txt(d,540,340,'¡CABALLO BAILARÍN!',pop(t,20.95,120,.3),'#ffd23c',13)
    elif t<24.93:
        if t>23.0:
            for x,s,col in((260,'TÚ','#e0243f'),(820,'TU COMPA','#2f6fe0')):
                w=fn(56).getlength(s)+60; box(d,x-w/2,560,w,90,col,20); d.text((x,605),s,font=fn(56),fill='#ffffff',anchor='mm')
        txt(d,540,220,'SALES EN EL VALS',pop(t,22.5,110),'#ffffff',12)
    elif t<28.2:
        for i,(s,col) in enumerate((('la lagartija','#4aa3ff'),('robot sin pilas','#53c27a'),('el gusano','#f28a3a'))):
            if t<25.1+i*.25: continue
            gana=i==1 and t>26.7; y=240+i*140; box(d,190,y,700,115,'#fff0a8' if gana else '#ffffff',30); d.ellipse((215,y+25,280,y+90),fill=col); d.text((305,y+58),s,font=fn(52),fill=K,anchor='lm'); d.text((835,y+58),'♥',font=fn(60),fill='#ff3d6e',anchor='mm')
        if t>26.7: txt(d,540,150,'EL MÁS VOTADO GANA',pop(t,26.7,86),'#ffd23c',11)
    elif t<29.7: txt(d,540,260,'«robot sin pilas»',pop(t,28.2,100),'#ffffff',12)
    elif t>31.13: txt(d,540,220,'COMENTA SU PASO',pop(t,31.13,120),'#ffd23c',13)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','/home/claude/claudsito-videos/Memo_el_chambelan.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart','-shortest','Memo_3D_completo.mp4'],stdin=subprocess.PIPE)
C={}
for n in range(988):
    t=n/30; i=min(395,int(t*12))
    if i not in C: C={i:Image.open('f/%03d.png'%i).convert('RGB').resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))}
    im=C[i].copy(); d=ImageDraw.Draw(im); capa(t,d)
    for a,b,s in SUB:
        if a<=t<b: txt(d,540,1530,s,pop(t,a,108,.12),'#ffffff',13)
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
