import bpy,math,random,sys,time,os
from mathutils import Vector,noise
sh=int(sys.argv[1]);W,H,S=map(int,sys.argv[2:5]);sel=[int(x) for x in sys.argv[5].split(',')] if sys.argv[5]!='all' else None;out=sys.argv[6]
bpy.ops.wm.open_mainfile(filepath='/home/claude/bl/s.blend');sc=bpy.context.scene;O=bpy.data.objects
FPS=24;V=14.;NF={1:52,2:36,3:52,4:64}[sh];off={1:0,2:30,3:12,4:40}[sh]
sc.render.fps=FPS;sc.frame_start=0;sc.frame_end=NF+1
def bob(t):return .012*math.sin(t*11+sh)+.008*math.sin(t*23.7)+.006*math.sin(t*37.1)
def key(o,p,f):o.keyframe_insert(p,frame=f)
wo,tr,cam=O['world'],O['truck'],O['cam']
wh=[o for o in O if o.name.startswith('wheel')]
bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
for f in range(-1,NF+2):
    t=f/FPS
    wo.location.y=-off-V*t;key(wo,'location',f)
    tr.location.z=bob(t);tr.rotation_euler.y=.004*math.sin(t*9);key(tr,'location',f);key(tr,'rotation_euler',f)
    for w in wh:w.rotation_euler.x=-(V*t)/.53;key(w,'rotation_euler',f)
# chain
me=O['link'].data;src=O['link'];src.hide_render=True;N=20;L0=.088;links=[]
for i in range(N-1):
    o=src.copy();o.hide_render=False;sc.collection.objects.link(o);links.append(o)
P=[Vector((-.38,-.09-i*.03,.70-i*.08)) for i in range(N)];Q=[p.copy() for p in P];sub=60;dt=1/FPS/sub
random.seed(sh);REL=34 if sh==4 else 10**6
for p in P:p.z=max(p.z,.03)
for f in range(-60,NF+2):
    for k in range(sub):
        t=f/FPS+k*dt
        for i in range(N):
            v=(P[i]-Q[i])*.9995;Q[i]=P[i].copy();P[i]=P[i]+v+Vector((0,-3.0,-9.8))*dt*dt
            if P[i].z<.032:
                P[i].z=.032
                Q[i].z=P[i].z-(random.random()*.0011 if random.random()<.03 else 0);Q[i].y+=2.6e-6;Q[i].x+=random.gauss(0,.00002)
        for _ in range(14):
            if f<REL:P[0]=Vector((-.38,-.09,.70+bob(t)))
            for i in range(N-1):
                d=P[i+1]-P[i];l=d.length or 1e-6;c=d*((l-L0)/l)
                if i==0 and f<REL:P[1]-=c
                else:P[i]+=c*.5;P[i+1]-=c*.5
    if f>=-1:
        for i,o in enumerate(links):
            d=P[i+1]-P[i];o.rotation_mode='QUATERNION';q=d.to_track_quat('Y','Z')
            from mathutils import Quaternion
            q=q@Quaternion((0,1,0),(math.pi/2 if i%2 else 0)+.2*noise.noise(Vector((i*3.1,f*.15,0))))
            if f>-1:q.make_compatible(o.rotation_quaternion)
            o.rotation_quaternion=q;o.location=(P[i]+P[i+1])/2;key(o,'location',f);key(o,'rotation_quaternion',f)
        if f>=0 :pass
    CH=globals().setdefault('CH',{});CH[f]=[p.copy() for p in P]
E=lambda x:x*x*(3-2*x)
def look(a,b,ln,f,fs,foc):
    n=lambda s:noise.noise(Vector((f*.11,s,sh)))
    a=Vector(a)+Vector((n(1),n(2),n(3)))*.018;b=Vector(b)+Vector((n(4),n(5),n(6)))*.02
    cam.location=a;cam.rotation_mode='QUATERNION';q=(b-a).to_track_quat('-Z','Y')
    if f>0:q.make_compatible(cam.rotation_quaternion)
    cam.rotation_quaternion=q;cam.data.lens=ln;cam.data.dof.focus_distance=(Vector(foc)-a).length;cam.data.dof.aperture_fstop=fs
    key(cam,'location',f);key(cam,'rotation_quaternion',f);cam.data.keyframe_insert('lens',frame=f);cam.data.dof.keyframe_insert('focus_distance',frame=f)
mix=lambda a,b,u:Vector(a).lerp(Vector(b),u)
for f in range(0,NF+1):
    u=f/NF
    if sh==1:look(mix((-1.35,-3.5,.42),(-.95,-2.15,.27),E(u)),mix((-.05,.3,1.35),(-.12,.2,.95),E(u)),23,f,2.8,(-.38,-.2,.5))
    if sh==2:look(mix((-3.3,-1.2,.45),(-3.1,4.6,.6),u),mix((-.6,2.4,1.25),(-.6,7.4,1.45),u),21,f,4,(-1.1,2.5+4*u,.8))
    if sh==3:look(mix((2.5,-4.7,1.7),(1.5,-3.9,2.1),E(u)),mix((0,.7,1.75),(-.05,.5,1.55),E(u)),26,f,4,(0,0,2))
    if sh==4:
        w=E(min(1,max(0,(f-40)/14)))
        look(mix(mix((-1.25,-1.15,.5),(-1.1,-1.05,.42),min(1,f/40)),(-1.25,-3.7,.7),w),mix((-.34,-.2,.42),(0,.5,1.65),w),42+(24-42)*w,f,2.8+2*w,mix((-.38,-.15,.5),(0,0,2),w))
# arcs
am=bpy.data.materials['arc'];am.use_fake_user=True
def tube(vs,fs,pts,r):
    prev=None
    for i,p in enumerate(pts):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized();a=d.orthogonal().normalized();b=d.cross(a);rr=r*(1-.55*i/len(pts));b0=len(vs)
        for k in range(5):vs.append(p+(a*math.cos(k*1.2566)+b*math.sin(k*1.2566))*rr)
        if prev is not None:
            for k in range(5):fs.append((prev+k,prev+(k+1)%5,b0+(k+1)%5,b0+k))
        prev=b0
def cap(rho,th):
    x=1.08*1.12*rho*math.cos(th);z=2.15+1.12*rho*math.sin(th);y=.34-.245*math.sqrt(max(0,1-rho*rho));return Vector((x,y-.02,z))
def side(y,th):return Vector((1.08*1.15*math.cos(th),y,2.15+1.15*math.sin(th)))
arc=bpy.data.objects.new('arcs',bpy.data.meshes.new('arcs'));sc.collection.objects.link(arc)
def jag(fn,a,b,n,j):
    r=[]
    for i in range(n+1):
        u=i/n;e=math.sin(u*math.pi)*j;r.append(fn(a[0]+(b[0]-a[0])*u+random.gauss(0,e),a[1]+(b[1]-a[1])*u+random.gauss(0,e*1.3)))
    return r
def arcs(f):
    vs,fs=[],[];random.seed(f//2*7+sh)
    pw=0
    if sh==3:pw=min(1,max(0,(f-8)/34))
    if sh==4 and f>=46:pw=min(2.2,.8+(f-46)/10)
    if pw>0:
        for _ in range(int(2+9*pw)):
            th=random.random()*6.28;r=random.uniform(.15,1);tube(vs,fs,jag(cap,(r,th),(min(1,max(.05,r+random.uniform(-.7,.7))),th+random.uniform(-1,1)),14,.05),random.uniform(.004,.009))
        for _ in range(int(2+7*pw)):
            sg=random.choice((0,1));th=random.uniform(-.9,1.4);th=math.pi-th if sg else th;y=random.uniform(.6,6);tube(vs,fs,jag(side,(y,th),(max(.5,y+random.uniform(-1.6,1.6)),th+random.uniform(-.8,.8)),18,.06),random.uniform(.005,.01))
        if sh==3:
            c=CH[f]
            tube(vs,fs,jag(cap,(random.uniform(.2,.6),random.uniform(-3,-1)),(1,-1.9),12,.05)+[Vector((-.38+random.gauss(0,.03),-.12,z)) for z in(1.0,.9,.8)]+[p+Vector([random.gauss(0,.022) for _ in range(3)]) for p in c],.007)
            e=c[-1]
            for _ in range(int(5*pw)):
                p=e+Vector((0,random.uniform(-.1,.5),0));a=random.random()*6.28;q=[p]
                for k in range(6):p=p+Vector((math.cos(a),math.sin(a),0))*.06+Vector((random.gauss(0,.025),random.gauss(0,.025),0));p.z=.02;q.append(p)
                tube(vs,fs,q,.005)
    m=bpy.data.meshes.new('a');m.from_pydata(vs,[],fs);m.materials.append(am);old=arc.data;arc.data=m;bpy.data.meshes.remove(old)
sc.render.engine='CYCLES';c=sc.cycles;c.samples=S;c.use_adaptive_sampling=False;c.use_denoising=True;c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=2;c.use_animated_seed=False;c.caustics_reflective=False;c.sample_clamp_indirect=4
sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.45;sc.render.use_persistent_data=True
sc.render.resolution_x=W;sc.render.resolution_y=H;sc.render.image_settings.file_format='PNG';sc.render.image_settings.compression=30
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Punchy';sc.view_settings.exposure=.85
os.makedirs(out,exist_ok=True)
for f in (sel or range(NF)):
    p=f'{out}/{sh}_{f:03d}.png'
    if os.path.exists(p):continue
    t=time.time();sc.frame_set(f);arcs(f);sc.render.filepath=p[:-4]+'.tmp.png';bpy.ops.render.render(write_still=True);os.rename(p[:-4]+'.tmp.png',p);print('F',sh,f,round(time.time()-t,1),flush=True)
