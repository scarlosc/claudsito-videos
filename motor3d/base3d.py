"Herramientas 3D (Blender/Cycles por codigo): mallas, materiales, camara y render por placas"
import bpy,math,random,os,time
from mathutils import Vector,Matrix,Euler
import numpy as np
pi=math.pi
def rgb(h,a=1):
    h=h.lstrip('#'); v=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in v)+(a,)
MAT={}
def limpia():
    bpy.ops.wm.read_factory_settings(use_empty=True); MAT.clear(); s=bpy.context.scene; s.render.engine='CYCLES'; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; return s
def nodo(nt,t,**k):
    n=nt.nodes.new(t)
    for a,b in k.items(): setattr(n,a,b)
    return n
def mat(nombre,col='#ffffff',rug=.55,bump=None,sss=0,emi=0,metal=0,coat=0,f=None):
    "bump=(escala,fuerza[,detalle]); f(nt,bsdf) agrega nodos"
    if nombre in MAT: return MAT[nombre]
    m=bpy.data.materials.new(nombre); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=rgb(col); b.inputs['Roughness'].default_value=rug; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.06,.03,.015); b.inputs['Subsurface Scale'].default_value=1
    if emi: b.inputs['Emission Color'].default_value=rgb(col); b.inputs['Emission Strength'].default_value=emi
    if bump:
        tc=nodo(nt,'ShaderNodeTexCoord'); n=nodo(nt,'ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bump[0]; n.inputs['Detail'].default_value=bump[2] if len(bump)>2 else 4; bm=nodo(nt,'ShaderNodeBump'); bm.inputs['Strength'].default_value=bump[1]; bm.inputs['Distance'].default_value=.02
        nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs['Fac'] if 'Fac' in n.outputs else n.outputs[0],bm.inputs['Height']); nt.links.new(bm.outputs['Normal'],b.inputs['Normal'])
    if f: f(nt,b)
    MAT[nombre]=m; return m
def rampa(nt,fac,stops):
    r=nodo(nt,'ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for q,(p,c) in zip(e,stops): q.position=p; q.color=rgb(c)
    nt.links.new(fac,r.inputs[0]); return r.outputs[0]
def ruido(nt,vec,esc,det=4,dist=0):
    n=nodo(nt,'ShaderNodeTexNoise'); n.inputs['Scale'].default_value=esc; n.inputs['Detail'].default_value=det; n.inputs['Distortion'].default_value=dist
    if vec: nt.links.new(vec,n.inputs['Vector'])
    return n.outputs[0]
def attr(nt,n): a=nodo(nt,'ShaderNodeAttribute'); a.attribute_name=n; return a.outputs['Fac']
def comb(nt,x,y,kx=1,ky=1):
    c=nodo(nt,'ShaderNodeCombineXYZ')
    for i,(o,k) in enumerate(((x,kx),(y,ky))): m=nodo(nt,'ShaderNodeMath',operation='MULTIPLY'); m.inputs[1].default_value=k; nt.links.new(o,m.inputs[0]); nt.links.new(m.outputs[0],c.inputs[i])
    return c.outputs[0]
def bumpn(nt,b,h,fz=.5,d=.02): m=nodo(nt,'ShaderNodeBump'); m.inputs['Strength'].default_value=fz; m.inputs['Distance'].default_value=d; nt.links.new(h,m.inputs['Height']); nt.links.new(m.outputs[0],b.inputs['Normal'])
# ---------------- mallas
def obj(nombre,data,padre=None,m=None,loc=(0,0,0),rot=(0,0,0),s=1):
    o=bpy.data.objects.new(nombre,data); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(s,s,s) if isinstance(s,(int,float)) else s
    if padre: o.parent=padre
    if m: data.materials.append(m)
    return o
def grupo(padre=None,loc=(0,0,0),rot=(0,0,0),s=1): o=obj('g',None,padre,None,loc,rot,s); return o
def malla(V,F,suave=True,at=None):
    m=bpy.data.meshes.new('m'); m.from_pydata(V,[],F); m.update()
    if suave: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    if at:
        for k,v in at.items(): a=m.attributes.new(k,'FLOAT','POINT'); a.data.foreach_set('value',v)
    return m
def torno(perfil,seg=72,fr=None,a0=0,a1=2*pi):
    "perfil [(r,z)] ; fr(ang,i)->factor de radio"
    V=[];F=[];A=[];H=[]; full=abs(a1-a0-2*pi)<1e-6; n=seg if full else seg+1
    for i,(r,z) in enumerate(perfil):
        for j in range(n): a=a0+(a1-a0)*j/seg; q=r*(fr(a,i/(len(perfil)-1)) if fr else 1); V.append((q*math.sin(a),-q*math.cos(a),z)); A.append(a); H.append(z)
    for i in range(len(perfil)-1):
        for j in range(seg): b=(j+1)%n; F.append((i*n+j,i*n+b,(i+1)*n+b,(i+1)*n+j))
    return malla(V,F,True,{'ang':A,'alt':H})
def esfera(r=1,seg=40,an=24): return torno([(max(1e-4,r*math.sin(pi*i/an)),-r*math.cos(pi*i/an)) for i in range(an+1)],seg)
def bola(p,c,r,m,s=(1,1,1),rot=(0,0,0),seg=36): return obj('b',esfera(1,seg,20),p,m,c,rot,(r*s[0],r*s[1],r*s[2]))
def bloque(p,c,t,m,bis=.02,rot=(0,0,0)):
    import bmesh; me=bpy.data.meshes.new('c'); b=bmesh.new(); bmesh.ops.create_cube(b,size=1); [setattr(v,'co',Vector((v.co.x*t[0],v.co.y*t[1],v.co.z*t[2]))) for v in b.verts]
    if bis: bmesh.ops.bevel(b,geom=b.edges[:]+b.verts[:],offset=min(bis,min(t)*.45),segments=3,profile=.6,affect='EDGES')
    b.to_mesh(me); b.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=obj('c',me,p,m,c,rot)
    mod=o.modifiers.new('n','WEIGHTED_NORMAL'); mod.keep_sharp=True; return o
def tubo(p,P,r,m,cerrado=False,suave=True,radios=None):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.use_fill_caps=True; c.resolution_u=10
    s=c.splines.new('BEZIER' if suave else 'POLY')
    if suave:
        s.bezier_points.add(len(P)-1)
        for i,q in enumerate(P): b=s.bezier_points[i]; b.co=q; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=radios[i] if radios else 1
    else:
        s.points.add(len(P)-1)
        for i,q in enumerate(P): s.points[i].co=(*q,1); s.points[i].radius=radios[i] if radios else 1
    s.use_cyclic_u=cerrado; return obj('t',c,p,m)
def plano(p,P,m,grosor=0):
    "poligono 3D relleno por puntos (abanico)"
    c=[sum(q[i] for q in P)/len(P) for i in range(3)]; V=[tuple(c)]+[tuple(q) for q in P]; F=[(0,i+1,(i+1)%len(P)+1) for i in range(len(P))]; o=obj('p',malla(V,F),p,m)
    if grosor: d=o.modifiers.new('s','SOLIDIFY'); d.thickness=grosor
    return o
_fu={}
def fuente(ruta):
    if ruta not in bpy.data.fonts: return bpy.data.fonts.load(ruta,check_existing=True)
def texto(p,t,c,tam,m,rot=(pi/2,0,0),ruta=None,ext=.004,al='CENTER'):
    k=bpy.data.curves.new('x','FONT'); k.body=t; k.size=tam; k.align_x=al; k.align_y='CENTER'; k.extrude=ext
    if ruta: k.font=bpy.data.fonts.load(ruta,check_existing=True)
    return obj('x',k,p,m,c,rot)
# ---------------- luces y camara
def luz(tipo,loc,col,e,tam=.5,hacia=None,ang=None,mezcla=.6):
    l=bpy.data.lights.new('l',tipo); l.color=rgb(col)[:3]; l.energy=e
    if tipo=='AREA': l.size=tam
    elif tipo!='SUN': l.shadow_soft_size=tam
    if tipo=='SPOT': l.spot_size=ang or 1.2; l.spot_blend=mezcla
    o=obj('l',l,None,None,loc)
    if hacia is not None: o.rotation_euler=(Vector(hacia)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def ambiente(col,f): b=bpy.context.scene.world.node_tree.nodes; b=[n for n in b if n.type=='BACKGROUND'] or [bpy.context.scene.world.node_tree.nodes.new('ShaderNodeBackground')]; b[0].inputs[0].default_value=rgb(col); b[0].inputs[1].default_value=f
def camara(loc,mira,lente=35,foco=None,f=2.8,giro=0):
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.lens=lente; c.sensor_fit='VERTICAL'; c.sensor_height=36; o=obj('cam',c,None,None,loc); q=(Vector(mira)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_euler=(q.to_matrix()@Matrix.Rotation(giro,3,'Z')).to_euler()
    if foco is not None: c.dof.use_dof=True; c.dof.focus_distance=(Vector(foco)-Vector(loc)).length if not isinstance(foco,(int,float)) else foco; c.dof.aperture_fstop=f
    s.camera=o; bpy.context.view_layer.update(); return o
def pantalla(P,W,H):
    from bpy_extras.object_utils import world_to_camera_view as w; s=bpy.context.scene; v=w(s,s.camera,Vector(P)); return v.x*W,(1-v.y)*H,v.z
def render(out,W=1188,H=2112,spp=32,borde=None,prof=None):
    "borde=(x0,y0,x1,y1) en pixeles; prof=ruta npy de profundidad"
    s=bpy.context.scene; r=s.render; r.resolution_x=W; r.resolution_y=H; r.resolution_percentage=100; r.image_settings.file_format='PNG'; r.image_settings.compression=10; c=s.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=3; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; r.threads_mode='FIXED'; r.threads=int(os.environ.get('HILOS','2')); s.render.use_persistent_data=False
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=EXPO[0]
    if borde: x0,y0,x1,y1=borde; r.use_border=True; r.use_crop_to_border=True; r.border_min_x=x0/W; r.border_max_x=x1/W; r.border_min_y=1-y1/H; r.border_max_y=1-y0/H
    else: r.use_border=False
    r.filepath=out; t=time.time(); bpy.ops.render.render(write_still=True); print('render',os.path.basename(out),round(time.time()-t,1),flush=True)
EXPO=[0.0]
def profundidad(W=297,H=528):
    "mapa de profundidad por rayos (chico, para el paralaje)"
    s=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get(); cam=s.camera; M=cam.matrix_world; fr=[M@v for v in cam.data.view_frame(scene=s)]; tr,br,bl,tl=fr; o=M.translation; D=np.zeros((H,W),np.float32); fw=(M.to_3x3()@Vector((0,0,-1)))
    for j in range(H):
        a=tl.lerp(bl,(j+.5)/H); b=tr.lerp(br,(j+.5)/H)
        for i in range(W):
            d=(a.lerp(b,(i+.5)/W)-o).normalized(); h,p,*_=s.ray_cast(dg,o,d); D[j,i]=(p-o).dot(fw) if h else 12
    return D
