# © Atia Hegazy — atiaeno.com
# 3D mockup with true A4 trifold geometry (100/100/97 mm) and the real exported panels as textures.
# Usage: python mockup.py <main|steps> <out.png> <Exterior.png> <Interior.png> [samples] [scale]
import bpy,sys,math,os
from mathutils import Vector
SUN='--sun' in sys.argv or '--sage' in sys.argv
mode,out,ext,inn=sys.argv[1],*map(os.path.abspath,sys.argv[2:5]); SPP=int(sys.argv[5]); SC=float(sys.argv[6])
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=bpy.context.collection
def paper(path):
    m=bpy.data.materials.new('paper'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path,check_existing=True); t.interpolation='Cubic'
    n.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.55; b.inputs['Specular IOR Level'].default_value=.3; return m
EX,IN=paper(ext),paper(inn); W,H=297,210
E_=[(0,100),(100,200),(200,297)]
def strip(pts,base=0,tilt=None):
    """pts: floor points A(cover edge) B(spine) C(fold) D(flap edge), cm. Exterior reads A->D left to right."""
    g=bpy.data.objects.new('g',None); C.objects.link(g)
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        a,b=Vector((*a,0)),Vector((*b,0)); d=(b-a).normalized(); nx=Vector((d.y,-d.x,0))*.011
        u0,u1=E_[i][0]/W,E_[i][1]/W
        for m,off,(s,e) in((EX,nx,(u0,u1)),(IN,-nx,(1-u0,1-u1))):
            v=[a+off,b+off,b+off+Vector((0,0,21)),a+off+Vector((0,0,21))]
            me=bpy.data.meshes.new('p'); me.from_pydata([tuple(x) for x in v],[],[(0,1,2,3)]); uv=me.uv_layers.new()
            for k,c in enumerate(((s,0),(e,0),(e,1),(s,1))): uv.data[k].uv=c
            me.materials.append(m); o=bpy.data.objects.new('p',me); C.objects.link(o); o.parent=g
    return g
def fold(a0,a1,a2,start=(0,0)):
    """headings in degrees of the panels, starting at the spine: cover goes back from B, others forward"""
    B=Vector(start); A=B-Vector((math.cos(math.radians(a0)),math.sin(math.radians(a0))))*10; c=B+Vector((math.cos(math.radians(a1)),math.sin(math.radians(a1))))*10; D=c+Vector((math.cos(math.radians(a2)),math.sin(math.radians(a2))))*9.7
    return [tuple(A),tuple(B),tuple(c),tuple(D)]
def area(loc,tgt,size,p,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=p; l.color=col; o=bpy.data.objects.new('a',l); C.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.9,.93,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
pts=[(-60,0),(22,0)]+[(22+18*math.sin(t),18-18*math.cos(t)) for t in [math.pi/2*i/24 for i in range(1,25)]]+[(40,90)]
me=bpy.data.meshes.new('f'); me.from_pydata([(x,p[0],p[1]) for p in pts for x in(-120,120)],[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pts)-1)]); me.update()
for p in me.polygons: p.use_smooth=True
fm=bpy.data.materials.new('f'); fm.use_nodes=True; fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.36,.46,.27,1) if '--sage' in sys.argv else (1,.56,.06,1) if SUN else (.045,.022,.012,1) if '--night' in sys.argv else (.78,.5,.3,1) if '--warm' in sys.argv else (.36,.55,.55,1); fm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.8
me.materials.append(fm); C.objects.link(bpy.data.objects.new('f',me))
area((-26,-30,40),(0,0,8),18,14000); area((34,-22,20),(0,0,8),16,4200,(.9,1,1))
if mode=='main':
    # open, interior to camera: seen from inside the order is D C B A left to right
    g=strip(fold(180+14,180-9,180+16)); g.location=(19,3.5,0)
    # closed, cover to camera, spine on the right
    g=strip(fold(9,176,-4.2)); g.location=(-4 if SUN else -7,-3.5,0); g.rotation_euler[2]=math.radians(5)
    cam,tg,res,lens=*(((4,-66,17),(5.6,0,9.6)) if SUN else ((3,-66,19),(6,0,9.9))),(3000,1700),48 if SUN else 43
else:
    g=strip(fold(7,176,-4.2)); g.location=(-20,0,0)
    g=strip(fold(180-42,176,-4.2)); g.location=(0,0,0)     # cover opened: face 2 + folded-in flap
    g=strip(fold(180+14,180-9,180+16)); g.location=(32,0,0)
    cam,tg,res,lens=(6,-112,26),(6,0,9.9),(3400,1300),48
c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); C.objects.link(o); o.location=cam; o.rotation_euler=(Vector(tg)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); S.camera=o
R=S.render; R.resolution_x,R.resolution_y=int(res[0]*SC),int(res[1]*SC); R.engine='CYCLES'; S.cycles.samples=SPP; S.cycles.use_denoising=False if SPP>200 else True
bpy.ops.preferences.addon_enable(module='cycles'); p=bpy.context.preferences.addons['cycles'].preferences
try:
    p.compute_device_type='OPTIX'; p.get_devices()
    for d in p.devices: d.use=d.type=='OPTIX'
    S.cycles.device='GPU'
except Exception as e: print('CPU',e)
S.view_settings.view_transform='Standard'; R.filepath=out; R.image_settings.file_format='PNG'
if '--save' in sys.argv: bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.splitext(sys.argv[0])[0]+'.blend')
bpy.ops.render.render(write_still=True)
