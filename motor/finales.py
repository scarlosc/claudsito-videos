"Piezas compartidas de los finales de serie: rotulo, marcos A/B, reloj de pared, letrero"
from cine import *
def rotulo(c,t,s_,a=.0,b=2.3,y=0):
    k=ss(rg(t,a,a+.01) if a==0 else rg(t,a,a+.25))*(1-ss(rg(t,b,b+.25)))
    if k>0: capa(c,k,lambda:(caja(c,540-19*len(s_)-40,232+y,38*len(s_)+80,128,64,'#ffffff',14,0,.05),text(c,s_,540,322+y,72,ROJO)))
def marca(c,t,u,L,rot):
    col,vi=((NA,'#2a0c02'),(TU,'#022422'))[L=='B']; vineta(c,vi,.55); rr(c,14,14,1052,1892,50); c.set_line_width(28); c.set_source_rgba(*rgb(col)); c.stroke(); insignia(c,540,400,L,col,1.05*back(rg(u,0,.25))+.01,rot)
def esquina(c,L):
    col=(NA,TU)[L=='B']; rr(c,14,14,1052,1892,50); c.set_line_width(28); c.set_source_rgba(*rgb(col)); c.stroke(); insignia(c,170,330,L,col,.72)
def letrero(c,s_,x,y,tam,u,rot=-.04,col='#ffd23c',d=0):
    k=max(.01,back(rg(u,d,d+.2))); c.save(); c.translate(x,y); c.scale(k,k); c.rotate(rot); text(c,s_,0,tam*.32,tam,col,INK,tam*.17); c.restore()
def corazon(c,x,y,k): c.save(); c.translate(x,y); c.scale(k,k); c.move_to(0,40); c.curve_to(-95,-30,-40,-100,0,-46); c.curve_to(40,-100,95,-30,0,40); fs(c,ROJO,14); c.restore()
def corazones(c,x,y,t,n=4,an=520):
    for j in range(n): q=(t*.7+j/n)%1; corazon(c,x-an/2+j*an/(n-1)+20*math.sin(q*6+j),y-330*q,.5*math.sin(q*math.pi)+.01)
def pared_reloj(c,x,y,r,h,m,tw=0):
    c.save(); c.translate(x,y); el(c,0,0,r,r); fs(c,'#c98a3a',16); el(c,0,0,r*.84,r*.84); fs(c,'#fffaf0',10)
    for i in range(12): a=i*math.pi/6; line(c,[(r*.7*math.sin(a),-r*.7*math.cos(a)),(r*.78*math.sin(a),-r*.78*math.cos(a))],9)
    a=(h+m/60)*math.pi/6; line(c,[(0,0),(r*.42*math.sin(a),-r*.42*math.cos(a))],24); a=m*math.pi/30; line(c,[(0,0),(r*.64*math.sin(a),-r*.64*math.cos(a))],15); a=tw; line(c,[(0,0),(r*.68*math.sin(a),-r*.68*math.cos(a))],6,ROJO); el(c,0,0,13,13); fs(c,ROJO,0); c.restore()
def confeti(c,t,n=46):
    for k in range(n): conf(c,(k*197)%1120-20,((k*131+t*(330+k%5*70))%2000)-60,t*(3+k%4)+k,('#ff3d7f','#ffc93c','#19b5a5','#ffffff','#7a3fe0')[k%5],34)
def cuchara(c,x,y,r=0,k=1):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(k,k); line(c,[(0,20),(0,170)],30); line(c,[(0,20),(0,170)],14,'#cfd8e3'); el(c,0,-22,34,50); fs(c,'#dfe6f0',11); el(c,-9,-34,9,18); c.set_source_rgba(1,1,1,.8); c.fill(); c.restore()
def cazuela(c,x,y,k=1,vacia=True):
    c.save(); c.translate(x,y); c.scale(k,k); p=lambda:(c.move_to(-230,-150),c.curve_to(-225,-40,-150,0,0,0),c.curve_to(150,0,225,-40,230,-150),c.close_path()); p(); fs(c,'#b2542a',0); vol(c,p,0,-70,220,.3,.4); p(); fs(c,None,13); el(c,0,-150,232,52); fs(c,'#8a3b1c',12); el(c,0,-142,196,36); fs(c,'#5e2512' if vacia else '#3f7a35',0)
    for q in(-1,1): c.new_sub_path(); c.arc(q*238,-120,30,-1.6 if q>0 else 1.5,1.5 if q>0 else 4.7); c.set_line_width(26); c.set_source_rgba(*rgb(INK)); c.stroke_preserve(); c.set_line_width(12); c.set_source_rgba(*rgb('#b2542a')); c.stroke()
    if vacia: 
        for i in range(5): el(c,-90+i*44,-140+(i*13)%22,7,5); fs(c,'#5d9a4b',0)
    c.restore()
