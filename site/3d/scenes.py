# © Atia Hegazy — atiaeno.com
# 3D artwork for the website (orange palette). Usage: python scenes.py <scene> <out.png> [samples] [scale]
import bpy, sys, math, json, os
from mathutils import Vector
HERE=os.path.dirname(os.path.abspath(__file__)); A=os.path.join(HERE,'..','..','04_SOURCE','assets')
scene,out=sys.argv[1],os.path.abspath(sys.argv[2]); SPP=int(sys.argv[3]) if len(sys.argv)>3 else 128; SC=float(sys.argv[4]) if len(sys.argv)>4 else 1
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=bpy.context.collection
NAVY,TEAL,WHITE,AMBER='#252C32','#EC6418','#FFFFFF','#FFAE3B'
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)]
    return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
def mat(h,rough=.35,metal=0,coat=.3,emit=0,trans=0):
    m=bpy.data.materials.new(h); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(h); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.15
    b.inputs['Transmission Weight'].default_value=trans
    if emit: b.inputs['Emission Color'].default_value=lin(h); b.inputs['Emission Strength'].default_value=emit
    return m
def put(o,m,loc=(0,0,0),rot=(0,0,0),parent=None):
    if o.name not in C.objects: C.objects.link(o)
    o.location=loc; o.rotation_euler=[math.radians(r) for r in rot]
    if m: o.data.materials.append(m)
    if parent: o.parent=parent
    return o
def empty(loc=(0,0,0),rot=(0,0,0),s=1,parent=None):
    e=bpy.data.objects.new('grp',None); C.objects.link(e); e.location=loc; e.rotation_euler=[math.radians(r) for r in rot]; e.scale=(s,)*3; e.parent=parent; return e
def poly(pts_list,depth,bevel=.03,res=4):
    c=bpy.data.curves.new('p','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=max(depth/2-bevel,0); c.bevel_depth=bevel; c.bevel_resolution=res
    for pts in pts_list:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=True
        for p,q in zip(s.points,pts): p.co=(q[0],q[1],0,1)
    return bpy.data.objects.new('poly',c)
def rrpts(w,h,r,n=12,cx=0,cy=0):
    P=[]
    for sx,sy,a in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(n+1):
            t=math.radians(a+90*i/n); P.append((cx+sx*(w/2-r)+r*math.cos(t),cy+sy*(h/2-r)+r*math.sin(t)))
    return P
def rr(w,h,r,d,bevel=.03): return poly([rrpts(w-2*bevel,h-2*bevel,max(r-bevel,.01))],d,bevel)
def tube(pts,r,cyc=False,smooth=True):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.use_fill_caps=True; c.resolution_u=24
    s=c.splines.new('NURBS' if smooth else 'POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=cyc
    if smooth: s.use_endpoint_u=not cyc; s.order_u=4
    for p,q in zip(s.points,pts): p.co=(*q,1)
    return bpy.data.objects.new('tube',c)
def mesh(op,**k):
    op(**k); o=bpy.context.object
    for p in o.data.polygons: p.use_smooth=True
    return o
def sphere(r): return mesh(bpy.ops.mesh.primitive_uv_sphere_add,radius=r,segments=64,ring_count=32)
def cyl(r,d): 
    o=mesh(bpy.ops.mesh.primitive_cylinder_add,radius=r,depth=d,vertices=96); b=o.modifiers.new('b','BEVEL'); b.width=min(r,d)*.15; b.segments=4; b.limit_method='ANGLE'; return o
def torus(R,r): return mesh(bpy.ops.mesh.primitive_torus_add,major_radius=R,minor_radius=r,major_segments=128,minor_segments=32)
def lathe(prof,n=96):
    V,F=[],[]
    for r,z in prof:
        for i in range(n): a=2*math.pi*i/n; V.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    m=bpy.data.meshes.new('l'); m.from_pydata(V,[],F); m.update()
    for p in m.polygons: p.use_smooth=True
    return bpy.data.objects.new('lathe',m)
def area(loc,tgt,size,power,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col; o=bpy.data.objects.new('a',l); C.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,tgt,w,h,px,lens=85):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); C.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.camera=o
    S.render.resolution_x=int(px*SC); S.render.resolution_y=int(px*h/w*SC); return o
def world(col,s):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=lin(col); w.node_tree.nodes['Background'].inputs[1].default_value=s
M=dict(navy=mat(NAVY,.3),teal=mat(TEAL,.32,coat=.5),white=mat('#F4F7F8',.45),amber=mat(AMBER,.35),dark=mat('#101418',.25,coat=.6),metal=mat('#AEB9C2',.22,metal=1),
  cream=mat('#F3E9D9',.6,coat=0),wood=mat('#B9814C',.6,coat=.1),water=mat('#0E9C90',.08,coat=1),glass=mat('#FFF3E2',.03,trans=.95),ink=mat('#3A444C',.35))
# --- props (front faces -Y, up is Z)
def phone(w,h,parent,screen=None,rim='metal'):
    put(rr(w,h,w*.14,.62,.12),M[rim],rot=(90,0,0),parent=parent)
    put(rr(w-.16,h-.16,w*.13,.05,.02),M['dark'],loc=(0,-.31,0),rot=(90,0,0),parent=parent)
    if screen: put(rr(w-.52,h-.52,w*.1,.03,.01),screen,loc=(0,-.345,0),rot=(90,0,0),parent=parent)
def pin(parent,loc,s,m='amber'):
    g=empty(loc,s=s,parent=parent); R,H=1,2.6; a=math.asin(R/(H-0)); prof=[(0,0)]
    zt=H-R*math.sin(a); rt=R*math.cos(a)
    prof=[(.001,0),(.06,.05)]+[(rt*t,zt*t) for t in(.15,.4,.7,1)]+[(R*math.cos(t),H+R*math.sin(t)) for t in [(-a)+(math.pi/2+a)*i/24 for i in range(1,25)]]
    prof[-1]=(.001,H+R); put(lathe(prof),M[m],parent=g); put(cyl(.44,.3),M['white'],loc=(0,-.92,H),rot=(90,0,0),parent=g); return g
LIT=.9
def shop(parent,loc=(0,0,0),s=1,rot=0):
    g=empty(loc,(0,0,rot),s,parent)
    put(rr(4.6,3.0,.18,3.2,.08),M['cream'],loc=(0,0,1.6),rot=(0,0,0),parent=g)            # walls
    put(rr(5.0,3.4,.16,.32,.07),M['white'],loc=(0,0,3.3),parent=g)                          # parapet
    put(rr(5.4,4.6,.25,.22,.06),M['white'],loc=(0,-.5,-.05),parent=g)                       # pavement
    d=[(-.55,0),(.55,0),(.55,1.55)]+[(.55*math.cos(t),1.55+.55*math.sin(t)) for t in [math.pi*i/16 for i in range(1,16)]]+[(-.55,1.55)]
    put(poly([d],.16,.03),M['ink'],loc=(-1.35,-1.53,.08),rot=(90,0,0),parent=g)             # arched door
    put(sphere(.07),M['amber'],loc=(-1.0,-1.66,1.0),parent=g)
    put(rr(2.3,1.35,.1,.14,.04),M['white'],loc=(.85,-1.52,1.35),rot=(90,0,0),parent=g)
    put(rr(2.05,1.1,.07,.1,.02),mat('#FFA845',.3,emit=LIT),loc=(.85,-1.58,1.35),rot=(90,0,0),parent=g)
    for x,h,m in((.15,.5,'teal'),(.5,.35,'amber'),(.95,.6,'ink'),(1.4,.4,'teal')): put(rr(.26,h,.06,.1,.02),M[m],loc=(x,-1.66,.84+h/2),rot=(90,0,0),parent=g)
    n=8; w=5.0/n
    for i in range(n):                                                                       # awning
        x=-2.5+w*(i+.5); m=M['teal'] if i%2==0 else M['white']
        pr=[(0,0),(1.25,-.62),(1.25,-.95),(1.17,-.95),(1.17,-.68),(0,-.1)]
        put(poly([pr],w-.005,.012),m,loc=(x,-1.5,2.95),rot=(90,0,-90),parent=g)
        put(cyl(w/2-.01,.07),m,loc=(x,-2.71,2.0),rot=(90,0,0),parent=g)
    put(rr(2.9,.5,.25,.14,.04),M['navy'],loc=(0,-1.72,3.35),rot=(90,0,0),parent=g)           # blank search-shaped sign
    put(torus(.1,.03),M['white'],loc=(1.1,-1.83,3.38),rot=(90,0,0),parent=g); put(tube([(1.17,-1.83,3.31),(1.26,-1.83,3.22)],.03,smooth=False),M['white'],parent=g)
    for cx in(.35,1.45):                                                                     # crates of oranges
        put(rr(.95,.6,.05,.42,.03),M['wood'],loc=(cx,-2.25,.28),parent=g)
        for i in range(4):
            for j in range(2): put(sphere(.13),M['amber'],loc=(cx-.33+.22*i,-2.38+.25*j,.53),parent=g)
    return g
def studio(k=1):
    world('#DCE8EE',.55*k); area((-7,-9,11),(0,0,1),7,900*k); area((9,-5,5),(0,0,1),6,380*k,(1,.9,.8)); area((2,9,8),(0,0,2),5,520*k)
fn=bpy.data.fonts.load(os.path.join(A,'fonts','Cairo-Black.ttf'))
def digits(parent):
    for ch,x,r,y in(('2',-3.52,7,0),('0',-1.15,-5,.25),('2',1.2,5,-.1),('7',3.45,-8,.2)):
        t=bpy.data.curves.new('d','FONT'); t.body=ch; t.font=fn; t.size=5.9; t.align_x='CENTER'; t.extrude=.62; t.bevel_depth=.11; t.bevel_resolution=8; t.resolution_u=32
        put(bpy.data.objects.new('D'+ch,t),M['teal'],loc=(x,y,0),rot=(90,0,r),parent=parent)
film=True
if '--cream' in sys.argv: M['teal']=mat('#FFF1E0',.4)   # variant for orange backgrounds
if scene.startswith('cover'):
    # view plane at y=0 measures 10.3 x 21.6 cm = cover panel with outer bleed
    D,hc=46,7; c=cam((0,-D,hc),(0,0,hc),10.3,21.6,1240); c.data.sensor_fit='VERTICAL'; c.data.sensor_height=24; c.data.lens=24*D/21.6; c.data.shift_y=-hc/21.6
    world('#16355E',.35); FL=-8.05
    back=mat(NAVY,1,coat=0); back.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.08; pts=[(-20,0),(6,0)]+[(6+4*math.sin(t),4-4*math.cos(t)) for t in [math.pi/2*i/20 for i in range(1,21)]]+[(10,40)]
    V=[(x,p[0],FL+p[1]) for p in pts for x in(-40,40)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pts)-1)]
    m=bpy.data.meshes.new('b'); m.from_pydata(V,[],F); m.update(); [setattr(p,'use_smooth',True) for p in m.polygons]; bo=put(bpy.data.objects.new('back',m),back)
    ph=empty((.35,1.5,-4.9),(0,9,0)); phone(8.1,13.2,ph,mat('#F08A12',.5,coat=0,emit=.85))
    dg=empty((.16,-1.0,FL+.1),s=.96); digits(dg)
    area((-8,-13,9),(0,0,-5),6,1700); area((9,-8,1),(0,0,-6),5,1100,(.7,1,.97)); area((0,5,9),(0,0,-2),5,900); area((0,-14,-4),(0,0,-6),6,560)
    film=False; bpy.context.view_layer.update()
    if scene=='coverfront':
        film=True
        for o in S.objects:
            if o.type in('CURVE','MESH') and o.parent!=dg: o.visible_camera=False
    from bpy_extras.object_utils import world_to_camera_view as wv
    q=[wv(S,c,ph.matrix_world@Vector((x,-.36,z))) for x,z in((-3.79,6.34),(3.79,6.34),(3.79,-6.34),(-3.79,-6.34))]
    print('SCREEN_MM',[(round(v.x*103-3,2),round((1-v.y)*216-3,2)) for v in q])
elif scene=='lagoon':
    studio(1.05); L=json.load(open(os.path.join(A,'marchica-outline.json'))); L=L[::4]
    W=10.6; sea=os.path.join(A,'coast-outline.json'); g=empty()
    put(rr(W,W,.9,.7,.12),M['water'],loc=(0,0,-.55),parent=g)
    if os.path.exists(sea): land=json.load(open(sea)); put(poly(land,.5,.012,2),M['cream'],loc=(0,0,0),parent=g)
    else: put(poly([rrpts(W,W,.9),L],.5,.05,3),M['cream'],parent=g)
    pin(g,(-3.2,1.6,.25),.72); shop(g,(-3.25,-1.55,.33),.52,-22)
    p2=empty((3.35,2.9,2.3),(0,0,-20),1,g); phone(2.1,4.1,p2,mat('#DFF7F3',.4,emit=.5)); pin(p2,(0,-.55,-.55),.34,'amber')
    put(tube([(-3.2,1.6,3.0),(-2.4,1.9,5.6),(0,2.4,6.9),(2.4,2.8,6.4),(3.2,2.7,4.5)],.07),M['amber'],parent=g)
    cam((-3.5,-21,17),(0,.25,1.15),1,1,1500,70)
elif scene=='find':
    studio(); g=empty((0,0,0),(0,0,-14)); r=empty((.1,0,2.9),(0,-38,0),1,g)
    put(torus(1.75,.26),M['navy'],rot=(90,0,0),parent=r); put(cyl(1.66,.08),M['glass'],rot=(90,0,0),parent=r)
    put(cyl(.2,.7),M['metal'],loc=(0,0,-2.25),parent=r); put(cyl(.34,2.3),M['teal'],loc=(0,0,-3.6),parent=r)
    pin(g,(.1,-.75,1.45),.66); cam((0,-20,5),(1.0,0,1.75),1,1,1000,106)
elif scene=='basket':
    studio(); g=empty((0,0,0),(0,0,-24))
    def ring(w,d,z,r,m): put(tube([(x,y,z) for x,y in rrpts(w,d,.5,6)],r,True,False),M[m],parent=g)
    for i in range(6): t=i/5; ring(3.5+1.1*t,2.2+.8*t,.15+2.1*t,.2 if i==5 else .085,'teal')
    a,b=rrpts(3.5,2.2,.5,6),rrpts(4.6,3.0,.5,6)
    def per(P,n):
        import itertools; Q=P+[P[0]]; d=[0]
        for u,v in zip(Q,Q[1:]): d.append(d[-1]+math.dist(u,v))
        R=[]
        for k in range(n):
            s=d[-1]*k/n; i=max(j for j in range(len(d)) if d[j]<=s); i=min(i,len(Q)-2); f=(s-d[i])/max(d[i+1]-d[i],1e-6); R.append([Q[i][0]+(Q[i+1][0]-Q[i][0])*f,Q[i][1]+(Q[i+1][1]-Q[i][1])*f])
        return R
    for u,v in zip(per(a,26),per(b,26)): put(tube([(*u,.15),(*v,2.25)],.07,smooth=False),M['teal'],parent=g)
    put(rr(3.4,2.1,.45,.14,.05),M['teal'],loc=(0,0,.12),parent=g)
    put(tube([(-2.25,0,2.2),(-2.1,0,4.3),(0,0,5.5),(2.1,0,4.3),(2.25,0,2.2)],.15),M['navy'],parent=g)
    put(rr(1.5,1.3,.1,1.9,.06),M['amber'],loc=(-.95,.1,1.95),rot=(0,0,8),parent=g); put(rr(1.2,1.2,.1,2.3,.06),M['white'],loc=(.5,.35,2.0),rot=(0,0,-10),parent=g)
    put(rr(1.22,.24,.03,2.32,.02),M['teal'],loc=(.5,.35,2.0),rot=(0,0,-10),parent=g); put(cyl(.42,1.9),M['ink'],loc=(1.35,-.4,1.9),parent=g); put(cyl(.25,.4),M['amber'],loc=(1.35,-.4,3.0),parent=g)
    cam((0,-20,8.5),(0,0,2.55),1,1,1000,122)
elif scene=='board':
    studio(); g=empty((0,0,2.5),(-8,0,-22))
    put(rr(5.6,4.1,.4,.4,.1),M['navy'],rot=(90,0,0),parent=g); put(rr(5.2,3.7,.28,.06,.02),M['white'],loc=(0,-.2,0),rot=(90,0,0),parent=g)
    for i,(h,m) in enumerate(((.7,'ink'),(1.15,'teal'),(.95,'ink'),(1.7,'teal'),(2.25,'amber'))): put(rr(.34,h,.08,.5,.05),M[m],loc=(-2.05+.5*i,-.42,-1.5+h/2),rot=(90,0,0),parent=g)
    put(torus(.62,.2),M['teal'],loc=(1.5,-.36,.85),rot=(90,0,0),parent=g)
    put(tube([(1.5+.62*math.cos(t),-.4,.85+.62*math.sin(t)) for t in [math.radians(20+8*i) for i in range(11)]],.215),M['amber'],parent=g)
    for i,w in enumerate((1.7,1.3,1.5)): put(rr(w,.2,.1,.12,.03),M['ink' if i else 'teal'],loc=(1.5,-.28,-.45-.42*i),rot=(90,0,0),parent=g)
    put(rr(2.2,.3,.15,.12,.03),M['ink'],loc=(-1.1,-.28,1.35),rot=(90,0,0),parent=g)
    put(rr(2.8,1.5,.3,.2,.06),M['metal'],loc=(0,.5,.1)); put(cyl(.2,1.2),M['metal'],loc=(0,.55,.6)); cam((0,-20,6),(0,0,2.35),1,1,1000,112)
elif scene=='phone':
    studio(); g=empty(); phone(7,14,g,mat('#FFFFFF',.5,coat=0,emit=.7)); c=cam((0,-60,0),(0,0,0),7.6,14.6,900); c.data.sensor_fit='VERTICAL'; c.data.sensor_height=24; c.data.lens=24*60/14.6
elif scene in('souk_on','souk_off'):
    film=False; on=scene=='souk_on'; world('#15191D',.55)
    def lamp(loc,p,col=(1,.5,.16),r=.25):
        l=bpy.data.lights.new('l','POINT'); l.energy=p; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('l',l); C.objects.link(o); o.location=loc
    fl=mesh(bpy.ops.mesh.primitive_plane_add,size=160); put(fl,mat('#1B2025',.38,coat=.25))
    aw={'o':mat('#EC5F14',.4),'a':mat('#FFAE3B',.4),'s':mat('#56626C',.45),'r':mat('#C24A0E',.4)}
    row=[(-13.6,1.9,'a',16),(-7.1,.5,'s',8),(0,0,'o',0),(7.1,.5,'r',-8),(13.6,1.9,'a',-16)]
    for i,(x,y,c,a) in enumerate(row):
        lit=i!=2 or on; M['teal']=aw[c]; LIT=1.15 if lit else 0
        if i==2 and not on: LIT=.0
        shop(None,(x,y,.1),1.25,a)
        if lit:
            lamp((x,y-3.9,2.1),95 if i!=2 else 190); lamp((x+1.2,y-2.7,1.6),30,(1,.66,.3),.15)
    bulb=mat('#FF9838',.3,emit=1.45); wire=M['dark']; M['metal']
    for y0,z0,sag in((-3.6,7.9,1.0),(-5.4,8.9,1.3)):                         # lantern strings across the street
        f=lambda x:z0-sag*(1-(x%8/4-1)**2)
        put(tube([(x*.5,y0,f(x*.5)) for x in range(-44,45)],.03,smooth=False),wire)
        for j,x in enumerate(range(-21,22,2)):
            if not on and abs(x)<3: b=M['ink']
            else: b=bulb
            z=f(x)-.42; put(sphere(.26),b,loc=(x,y0,z)); put(cyl(.12,.16),M['dark'],loc=(x,y0,z+.27))
            if b is bulb and j%3==0: lamp((x,y0,z-.5),45)
    pin(None,(0,-.3,4.75),.55 if on else .001); M['teal']=aw['o']
    if on: lamp((0,-3,6.2),70)
    area((0,-24,16),(0,0,2),16,700,(.62,.75,1)); c=cam((0,-36,6.2),(0,0,4.0),2.1,1,2400,50)
elif scene=='horn':
    studio(); g=empty((0,0,2.6),(0,-18,-32)); h=empty((0,0,0),(0,90,0),1,g)
    put(lathe([(.001,-1.5),(.55,-1.5),(.62,-1.4),(.66,0),(.85,.7),(1.35,1.6),(1.95,2.3),(2.05,2.35),(2.0,2.45),(1.8,2.35),(1.2,1.6),(.6,.6),(.001,.5)]),M['teal'],parent=h)
    put(torus(1.98,.15),M['amber'],loc=(0,0,2.38),parent=h); put(cyl(.7,.5),M['navy'],loc=(0,0,-1.5),parent=h); put(sphere(.42),M['amber'],loc=(0,0,1.7),parent=h)
    put(rr(.55,1.7,.22,.5,.1),M['navy'],loc=(-.5,0,-1.2),rot=(90,-14,0),parent=g)
    for a in(-24,0,24): put(tube([((3.55+d)*math.cos(math.radians(a)),0,(3.55+d)*math.sin(math.radians(a))) for d in(0,.4,.9)],.15),M['amber'],parent=g)
    cam((0,-20,5),(1.15,0,2.75),1,1,1000,88)
elif scene=='cube':
    studio(); g=empty((0,0,2.5),(0,0,35)); q=1.5
    for a in(-q,q):
        for b in(-q,q):
            for P in([(-q,a,b),(q,a,b)],[(a,-q,b),(a,q,b)],[(a,b,-q),(a,b,q)]): put(tube(P,.2,smooth=False),M['teal'],parent=g)
    for a in(-q,q):
        for b in(-q,q):
            for c_ in(-q,q): put(sphere(.36),M['amber'],loc=(a,b,c_),parent=g)
    put(rr(1.35,1.35,.16,1.35,.12),M['navy'],rot=(0,0,20),parent=g); cam((0,-20,8),(0,0,2.5),1,1,1000,100)
elif scene=='buoy':
    studio(); g=empty((0,0,2.5),(0,0,-28)); t=put(torus(1.7,.62),M['teal'],rot=(90,0,0),parent=g)
    for k in range(4):
        put(tube([(1.7*math.cos(x),0,1.7*math.sin(x)) for x in [math.radians(45+90*k-15+30*i/10) for i in range(11)]],.66),M['white'],parent=g)
    put(torus(2.52,.09),M['amber'],rot=(90,0,0),parent=g); cam((0,-20,6),(0,0,2.45),1,1,1000,100)
elif scene=='lantern':
    studio(.55); g=empty((0,0,0),(0,0,12)); br=mat('#5A3A22',.35,metal=.6); N=8
    def oct(prof,m,n=N):
        o=put(lathe(prof,n),m,parent=g)
        for p_ in o.data.polygons: p_.use_smooth=False
    oct([(.001,0),(.5,0),(.62,.12),(1.0,.3),(1.05,.45),(.95,.5)],br); oct([(.9,.48),(1.12,1.5),(.9,2.55)],mat('#FF9A3C',.3,emit=1.25))
    oct([(.95,2.5),(1.15,2.55),(1.1,2.72),(.7,3.1),(.5,3.5),(.28,3.75),(.2,4.0),(.001,4.05)],br)
    for i in range(N):
        t=2*math.pi*i/N; put(tube([(r*math.cos(t),r*math.sin(t),z) for r,z in((.93,.48),(1.15,1.5),(.93,2.55))],.05,smooth=False),br,parent=g)
        u=t+math.pi/N; q=[(1.07*math.cos(u)+.0,1.07*math.sin(u),z) for z in(.95,2.05)]; put(tube(q,.028,smooth=False),br,parent=g)
    for r,z in((1.16,1.5),(1.04,1.0),(1.04,2.03)): put(tube([(r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N),z) for i in range(N)],.045,True,False),br,parent=g)
    put(torus(.2,.05),br,loc=(0,0,4.22),rot=(90,0,0),parent=g); put(sphere(.14),br,loc=(0,0,-.08),parent=g)
    cam((0,-20,4),(0,0,2.05),1,1.5,520,150)
elif scene=='chat':
    studio(); g=empty((0,0,2.5),(0,0,-24)); put(rr(4.4,3.2,.9,.9,.2),M['teal'],rot=(90,0,0),parent=g); put(poly([[(-1.5,-1.3),(-.3,-1.4),(-1.7,-2.5)]],.8,.12),M['teal'],rot=(90,0,0),parent=g)
    for x in(-1.1,0,1.1): put(sphere(.34),M['white'],loc=(x,-.5,.05),parent=g)
    cam((0,-20,6),(0,0,2.3),1,1,1000,100)
elif scene=='shop':
    studio(); shop(None); cam((-6.5,-19,8),(0,-.5,1.75),1.15,1,1100,82)
R=S.render; R.engine='CYCLES'; S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=8; R.film_transparent=film; S.cycles.film_transparent_glass=True
p=bpy.context.preferences.addons['cycles'].preferences if 'cycles' in bpy.context.preferences.addons else None
if p is None: bpy.ops.preferences.addon_enable(module='cycles'); p=bpy.context.preferences.addons['cycles'].preferences
for t in('OPTIX','CUDA'):
    try:
        p.compute_device_type=t; p.get_devices()
        ds=[d for d in p.devices if d.type==t]
        if ds:
            for d in p.devices: d.use=d.type==t
            S.cycles.device='GPU'; break
    except Exception: pass
print('DEVICE',S.cycles.device)
S.view_settings.view_transform='Standard'; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGBA' if film else 'RGB'; R.filepath=out
if '--save' in sys.argv: bpy.ops.wm.save_as_mainfile(filepath=os.path.splitext(out)[0]+'.blend')
bpy.ops.render.render(write_still=True)
