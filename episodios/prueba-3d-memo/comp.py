import math,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
fp='/home/claude/claudsito-videos/motor/fuentes/lilita-one-latin-400-normal.ttf'
SUB=[(.35,1.0,'Este muchacho'),(1.0,1.6,'tiene que bailar'),(1.6,2.3,'el vals frente a'),(2.3,3.0,'trescientos'),(3.0,3.5,'invitados.'),(3.5,3.95,'¡Y no sabe'),(3.95,4.55,'bailar!'),(4.6,5.5,'Se llama Memo.')]
def txt(d,x,y,s,size,fill,sw):
    f=ImageFont.truetype(fp,size)
    while f.getlength(s)>1000: size-=4; f=ImageFont.truetype(fp,size)
    d.text((x,y),s,font=f,fill=fill,stroke_width=sw,stroke_fill='#190c14',anchor='mm')
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','/home/claude/claudsito-videos/Memo_el_chambelan.mp4','-map','0:v','-map','1:a','-t','5.5','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','Memo_3D_arranque.mp4'],stdin=subprocess.PIPE)
for n in range(165):
    t=n/30; i=min(65,int(t*12))
    im=Image.open('f/%03d.png'%i).convert('RGB').resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2)); d=ImageDraw.Draw(im)
    if t<2.25: k=1+.12*math.exp(-t*9); txt(d,540,220,'¡NO SABE BAILAR!',int(130*k),'#ffd23c',13)
    elif t<3.5: txt(d,540,260,'300 INVITADOS',int(140*(1+.2*math.exp(-(t-2.25)*10))),'#ffd23c',13)
    elif t<4.55: txt(d,540,260,'¡NO SABE!',int(180*(1+.25*math.exp(-(t-3.5)*10))),'#ff5560',14)
    for a,b,s in SUB:
        if a<=t<b: txt(d,540,1530,s,int(108*(1+.12*math.exp(-(t-a)*18))),'#ffffff',13)
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
