import bpy,math,random,sys,time
from mathutils import Vector,noise
random.seed(4);T0=time.time()

bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
D=bpy.data
def link(o): sc.collection.objects.link(o); return o
def mat(n,c,r=.5,m=0,coat=0,dirt=0,bump=0,bs=40,em=0):
    M=D.materials.new(n)
    try: M.use_nodes=True
    except: pass
    N=M.node_tree.nodes;L=M.node_tree.links
    b=next(x for x in N if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    b.inputs['Coat Weight'].default_value=coat
    if em: b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    if dirt or bump:
        tc=N.new('ShaderNodeTexCoord');nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=9;nz.inputs['Roughness'].default_value=.65
        L.new(tc.outputs['Object'],nz.inputs['Vector'])
    if dirt:
        r1=N.new('ShaderNodeValToRGB');r1.color_ramp.elements[0].position=.45;r1.color_ramp.elements[1].position=.75
        r1.color_ramp.elements[1].color=(dirt,dirt,dirt,1)
        mx=N.new('ShaderNodeMix');mx.data_type='RGBA'
        L.new(nz.outputs[0],r1.inputs[0]);L.new(r1.outputs[0],mx.inputs[0])
        mx.inputs[6].default_value=(*c,1);mx.inputs[7].default_value=(.28,.17,.09,1)
        L.new(mx.outputs[2],b.inputs['Base Color'])
    if bump:
        n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=bs;n2.inputs['Detail'].default_value=6
        L.new(tc.outputs['Object'],n2.inputs['Vector'])
        bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02
        L.new(n2.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    return M
steel=mat('steel',(.62,.64,.67),.22,1,dirt=.35,bump=.05,bs=8)
org=mat('org',(.75,.09,.0),.3,0,.6,dirt=.45);blk=mat('blk',(.025,.025,.028),.55,dirt=.3)
rub=mat('rub',(.022,.021,.02),.8,dirt=.55,bump=.3);iron=mat('iron',(.35,.3,.26),.38,1,dirt=.4,bump=.3,bs=30)
yel=mat('yel',(.85,.38,.0),.4,0,.4,dirt=.2);red=mat('red',(.75,.004,.003),.2,em=.5);wht=mat('wht',(.85,.84,.8),.5,dirt=.35)
road=mat('road',(.055,.054,.056),.75,bump=.9,bs=60,dirt=.25);soil=mat('soil',(.33,.17,.075),.95,bump=.8,bs=9)
grs=mat('grs',(.23,.24,.05),.7);lf=mat('lf',(.045,.12,.02),.55);bark=mat('bark',(.12,.07,.04),.9,bump=1,bs=12)
def fin(o,m,bev=0,seg=3,smooth=True):
    o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE'
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
        w=o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def box(x,y,z,sx,sy,sz,m,bev=.02,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=(sx,sy,sz)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return fin(o,m,bev)
def cyl(x,y,z,r,d,m,axis='y',bev=.01,v=64):
    rot={'y':(math.pi/2,0,0),'x':(0,math.pi/2,0),'z':(0,0,0)}[axis]
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d,location=(x,y,z),rotation=rot);return fin(bpy.context.object,m,bev)
def tor(x,y,z,R,r,m,rot=(math.pi/2,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=72,minor_segments=20,location=(x,y,z),rotation=rot);return fin(bpy.context.object,m)
# truck: rear at y=0, forward +y
tk=cyl(0,4.1,2.15,1.12,7.6,steel,bev=.16,v=96);tk.scale=(1.08,1,1)
for y in (.75,2.4,4.1,5.8,7.4):
    t=tor(0,y,2.15,1.13,.035,steel);t.scale=(1.08,1,1)
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=1.1,location=(0,.34,2.15));o=bpy.context.object;o.scale=(1.08,.22,1);fin(o,steel)
cyl(0,.07,2.35,.3,.12,steel);tor(0,.02,2.35,.29,.03,iron)
for a in range(10):
    cyl(.24*math.cos(a*.628),-.01,2.35+.24*math.sin(a*.628),.022,.05,iron,v=6)
box(0,4.1,.98,.95,7.8,.16,blk)
box(0,.02,.78,2.36,.12,.24,yel,.03)
for i in range(7): box(-1.02+i*.34,-.045,.78,.1,.012,.2,blk,.002,(0,.7,0))
for s in(-1,1):
    box(s*.98,-.03,1.06,.36,.1,.16,blk,.03);box(s*1.06,-.085,1.06,.13,.03,.11,red,.015);box(s*.91,-.085,1.06,.13,.03,.11,yel,.015)
    # ladder
box(.0,-.06,.5,.62,.03,.17,wht,.01)
for s in(.55,.85): cyl(s,-.02,2.0,.022,1.9,iron,'z',.0,16)
for i in range(6): cyl(.7,-.02,1.25+i*.32,.018,.3,iron,'x',0,16)
cyl(0,.02,.98,.09,.22,iron);box(0,-.12,.98,.05,.05,.3,red.copy() if 0 else iron,.01)
TR=[o for o in sc.collection.objects]
WH=[]
def wheel(x,y):
    n0=set(sc.collection.objects)
    t=tor(x,y,.52,.36,.165,rub,(0,math.pi/2,0));t.scale=(1,1,.95)
    for k in range(40):
        a=k*math.pi/20
        box(x,y+.515*math.cos(a),.52+.515*math.sin(a),.24,.03,.035,rub,.006,(a+math.pi/2,0,.35 if k%2 else -.35))
    sx=1 if x>0 else -1
    cyl(x+sx*.02,y,.52,.25,.16,org,'x',.03);cyl(x+sx*.1,y,.52,.1,.12,iron,'x',.02)
    for k in range(8):cyl(x+sx*.1,y+.17*math.cos(k*.785),.52+.17*math.sin(k*.785),.02,.05,iron,'x',0,6)
    WH.append((x,y,[o for o in sc.collection.objects if o not in n0]))
for y in(1.35,2.5,6.9):
    for x in(-1.02,-.68,.68,1.02): wheel(x,y)
    cyl(0,y,.52,.07,1.8,blk,'x')
for y in(.7,):
    for s in(-1,1): box(s*.87,y-.02,.55,.62,.025,.5,blk,.008)
for s in(-1,1): box(s*.87,1.9,1.12,.66,2.2,.04,blk,.015)
box(0,9.6,1.75,2.3,1.9,2.3,org,.12);box(0,8.62,2.2,1.6,.05,.8,blk,.04)
for s in(-1,1):
    box(s*1.16,9.75,2.25,.03,1.0,.75,blk,.05);box(s*1.17,9.6,1.45,.02,1.9,.12,yel,.01);box(s*1.17,9.6,1.2,.02,1.9,.05,wht,.01)
    box(s*1.32,10.5,2.2,.12,.08,.5,blk,.03);cyl(s*.95,3.9,.62,.27,2.0,steel,'y',.04)
    for y in(4.9,5.6,3.0):box(s*1.1,y,.95,.05,.05,.35,blk,.01)
    box(s*1.13,4.2,.72,.03,1.9,.05,wht,.01);box(s*1.13,4.2,.5,.03,1.9,.05,wht,.01)
    box(s*1.13,4.1,.98,.05,7.6,.14,org,.02)
    for y in range(9):box(s*1.165,.6+y*.88,.98,.02,.22,.06,yel if y%2 else red,.008)
def txt(t,x,y,z,size,m,rz=0):
    bpy.ops.object.text_add(location=(x,y,z),rotation=(math.pi/2,0,rz));o=bpy.context.object;o.data.body=t;o.data.size=size;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.extrude=.004;o.data.offset=0
    o.data.materials.append(m);bpy.ops.object.convert(target='MESH')
txt('BHARAT SETU',0,-.082,.5,.08,blk)
txt('HIGHLY INFLAMMABLE',.2,-.07,.625,.066,red)

BODYEND=set(sc.collection.objects)
def grid(sx,sy,x,y,z,n,m,f):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=n,y_subdivisions=n,size=1,location=(x,y,z));o=bpy.context.object;o.scale=(sx,sy,1);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    for v in o.data.vertices:v.co.z+=f(v.co.x+x,v.co.y+y)
    return fin(o,m)
grid(7.4,320,0,110,0,4,road,lambda x,y:0)
gz=lambda x,y:-.06+max(0,abs(x)-4)*.02+.14*max(0,min(1,(abs(x)-5)/6))*noise.noise(Vector((x*.25,y*.25,0)))
grid(160,320,0,110,0,300,soil,lambda x,y:gz(x,y) if abs(x)>3.65 else -.3)
for s in(-1,1):box(s*3.35,110,.004,.12,320,.008,wht,0)
for i in range(34):box(-1.9,-30+i*7,.004,.13,3,.008,wht,0)
# grass tufts
import bmesh
def tuft(n):
    bm=bmesh.new()
    for i in range(n):
        a=random.uniform(0,6.28);r=random.random()*.13;h=random.uniform(.18,.5);lean=random.uniform(.05,.25);w=.007
        bx,by=r*math.cos(a),r*math.sin(a);dx,dy=math.cos(a),math.sin(a)
        prev=None
        for k in range(4):
            t=k/3;c=Vector((bx+dx*lean*t*t,by+dy*lean*t*t,h*t));ww=w*(1-t*.9)
            q=(bm.verts.new(c+Vector((-dy*ww,dx*ww,0))),bm.verts.new(c-Vector((-dy*ww,dx*ww,0))))
            if prev:bm.faces.new((prev[0],prev[1],q[1],q[0]))
            prev=q
    me=D.meshes.new('t');bm.to_mesh(me);me.materials.append(grs);return me
T=[tuft(60) for _ in range(5)]
# trees
def leaves(n,R):
    bm=bmesh.new()
    cs=[Vector((random.gauss(0,.5),random.gauss(0,.5),random.gauss(0,.33)))*R for _ in range(26)]
    for i in range(n):
        c=random.choice(cs)+Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,.8)))*R*.17
        u=Vector([random.gauss(0,1) for _ in range(3)]).normalized();v=u.orthogonal().normalized();l=.13;w=.045
        bm.faces.new([bm.verts.new(c+q) for q in(u*l,v*w,-u*l,-v*w)])
    me=D.meshes.new('l');bm.to_mesh(me);me.materials.append(lf);return me
LV=[leaves(15000,2.6) for _ in range(3)]
for x,y,s in[((-1)**k*random.uniform(8,15),-10+k*5.2+random.random()*3,random.uniform(1,1.6)) for k in range(30)]:
    o=link(D.objects.new('L',random.choice(LV)));o.location=(x,y,4.3*s);o.scale=[s]*3;o.rotation_euler[2]=random.random()*6
    cyl(x,y,1.7*s,.2*s,3.6*s,bark,'z',0,20)
    for k in range(5):
        a=k*1.26;c=cyl(x+math.cos(a)*.6*s,y+math.sin(a)*.6*s,3.7*s,.08*s,2*s,bark,'z',0,12);c.rotation_euler=(-math.sin(a)*.65,math.cos(a)*.65,0)

# ---- rig
def join(obs,name,org0=None):
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs:o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0];bpy.ops.object.convert(target='MESH');bpy.ops.object.join();o=bpy.context.object;o.name=name
    sc.cursor.location=org0 or (0,0,0);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);bpy.ops.object.origin_set(type='ORIGIN_CURSOR');return o

print('m',time.time()-T0,flush=True)
wh=set(q for w_ in WH for q in w_[2])
truck=join([o for o in BODYEND if o not in wh and o.type=='MESH'],'truck')
for k,(x,y,obs) in enumerate(WH): join(obs,f'wheel{k}',(x,y,.52))
rest=[o for o in sc.collection.objects if o not in BODYEND and o.type=='MESH' and not o.name.startswith(('truck','wheel','g','L'))]
world=D.objects.new('world',None);link(world)
stat=join(rest,'static')
for o in sc.collection.objects:
    if o.name.startswith(('g','L','static')): o.parent=world
print('t',time.time()-T0,flush=True)
bpy.ops.mesh.primitive_torus_add(major_radius=.042,minor_radius=.0135,major_segments=32,minor_segments=14)
o=bpy.context.object
for v in o.data.vertices: v.co.x*=.72;v.co.y*=1.5
fin(o,iron);o.name='link'

def patch(seed):
    bm=bmesh.new()
    for k in range(95):
        a=random.randrange(5);o=Vector((random.random()**1.5*5,random.random()*8,0));q=random.uniform(.6,1.4);n0=len(bm.verts)
        bm.from_mesh(T[a]);bm.verts.ensure_lookup_table()
        for v in bm.verts[n0:]:v.co=v.co*q+o
    me=D.meshes.new('gp');bm.to_mesh(me);me.materials.append(grs);return me
PT=[patch(k) for k in range(4)]
for s_ in(-1,1):
    for row in range(3):
        for k in range(17):
            y=-16+k*8;x=3.8+row*4.6;o=link(D.objects.new('g',random.choice(PT)));o.parent=world
            o.location=(s_*x,y+(8 if s_<0 else 0),gz(x+1,y)-.03);o.rotation_euler=(0,0,math.pi if s_<0 else 0)
w=D.worlds.new('w');sc.world=w
N=w.node_tree.nodes if w.node_tree else None
if N is None: w.use_nodes=True;N=w.node_tree.nodes
Lk=w.node_tree.links
bg=next((x for x in N if x.type=='BACKGROUND'),None) or N.new('ShaderNodeBackground')
wo=next((x for x in N if x.type=='OUTPUT_WORLD'),None) or N.new('ShaderNodeOutputWorld')
sky=N.new('ShaderNodeTexSky');sky.sun_elevation=math.radians(15);sky.sun_rotation=math.radians(222);sky.sun_size=math.radians(1.2)
tc=N.new('ShaderNodeTexCoord');sp_=N.new('ShaderNodeSeparateXYZ');Lk.new(tc.outputs['Generated'],sp_.inputs[0])
mz=N.new('ShaderNodeMath');mz.operation='ADD';mz.inputs[1].default_value=.12;Lk.new(sp_.outputs[2],mz.inputs[0])
cb=N.new('ShaderNodeCombineXYZ')
for k in(0,1):
    dv=N.new('ShaderNodeMath');dv.operation='DIVIDE';Lk.new(sp_.outputs[k],dv.inputs[0]);Lk.new(mz.outputs[0],dv.inputs[1]);Lk.new(dv.outputs[0],cb.inputs[k])
nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.15;nz.inputs['Detail'].default_value=9;nz.inputs['Roughness'].default_value=.56;Lk.new(cb.outputs[0],nz.inputs['Vector'])
rp=N.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.5;rp.color_ramp.elements[1].position=.72;Lk.new(nz.outputs[0],rp.inputs[0])
rh=N.new('ShaderNodeMapRange');rh.inputs[1].default_value=0;rh.inputs[2].default_value=.12;Lk.new(sp_.outputs[2],rh.inputs[0])
ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';Lk.new(rp.outputs[0],ml.inputs[0]);Lk.new(rh.outputs[0],ml.inputs[1])
mx=N.new('ShaderNodeMix');mx.data_type='RGBA';Lk.new(ml.outputs[0],mx.inputs[0]);Lk.new(sky.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(13,10.5,8.6,1)
Lk.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=.085;Lk.new(bg.outputs[0],wo.inputs[0])
cam=link(D.objects.new('cam',D.cameras.new('cam')));cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36;cam.data.dof.use_dof=True;sc.camera=cam
mat('arc',(.12,.42,1),.5,em=45);D.materials['arc'].use_fake_user=True
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/bl/s.blend');print('objs',len(sc.collection.objects))
