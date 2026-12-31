import glob,math,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=sorted(glob.glob('/home/claude/claudsito-videos/motor/fuentes/*.ttf')); print(F)
fp=next((f for f in F if 'Lilita' in f or 'Black' in f or 'Bold' in f),F[0])
SUB=[(.2,.75,'El café no te'),(.75,1.7,'da energía.'),(1.7,2.2,'¡Le roba la'),(2.2,2.7,'silla al'),(2.7,3.15,'sueño!'),(3.15,4.0,'En tu cerebro,'),(4.0,4.7,'el sueño busca'),(4.7,4.95,'dónde'),(4.95,6.0,'sentarse.'),(6.0,6.45,'Pero llega el'),(6.45,6.95,'café…'),(6.95,7.65,'y le gana el'),(7.65,8.1,'lugar.')]
def txt(d,x,y,s,size,fill,sw):
    f=ImageFont.truetype(fp,size)
    while f.getlength(s)>1000: size-=4; f=ImageFont.truetype(fp,size)
    d.text((x,y),s,font=f,fill=fill,stroke_width=sw,stroke_fill='#190c14',anchor='mm')
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','/home/claude/claudsito-videos/El_cafe_no_da_energia.mp4','-map','0:v','-map','1:a','-t','8.1','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','Prueba_3D_cafe.mp4'],stdin=subprocess.PIPE)
C={}
for n in range(243):
    t=n/30; i=min(96,int(t*12))
    if i not in C: C={i:Image.open('f/%03d.png'%i).convert('RGB').resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))}
    im=C[i].copy(); d=ImageDraw.Draw(im)
    if t<1.7:
        k=1+.12*math.exp(-t*9)
        txt(d,540,230,'EL CAFÉ',int(190*k),'#ffd23c',14); txt(d,540,400,'NO DA ENERGÍA',int(120*k),'#ffffff',12)
    if 2.25<t<3.1: txt(d,540,420,'¡PUM!',int(240*(1+.25*math.exp(-(t-2.25)*12))),'#ffd23c',16)
    for a,b,s in SUB:
        if a<=t<b: txt(d,540,1440,s,int(104*(1+.12*math.exp(-(t-a)*18))),'#ffffff',13)
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
