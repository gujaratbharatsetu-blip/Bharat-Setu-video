import sys,time;sys.path.insert(0,'/home/claude/bl')
import bpy,math
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/home/claude/bl/s.blend')
import ch
from ch import *
sc=bpy.context.scene;O=bpy.data.objects;W,H,S=map(int,sys.argv[1:4])
link=O['link'];link.hide_render=True
for i in range(9):
    o=link.copy();o.hide_render=False;sc.collection.objects.link(o);o.location=(-.38,-.09,.70-i*.078);o.rotation_euler=(math.pi/2,0,math.pi/2*(i%2))
HP.update({('tiku',-1):'open',('tiku',1):'hold',('bapa',1):'point',('bapa',-1):'relax'})
k=.27
def man(who,loc,rz,hd,al,ar,tilt):
    r=place(body(who,al,ar),loc,(0,0,rz),k,who);r.location.z+=.3*k;place(head(who,**hd),(0,0,-.30),tilt,1,who+'H',r)
man('tiku',(-.45,-1.25,1.53),.42,dict(mouth=.75,smile=.85,brow=.6,look=(.35,.05)),((-1.5,-.25,-2.95),(-1.75,-1.1,-2.4),(.6,-.3,1)),((1.3,-.3,-2.95),(1.35,-1.25,-2.35),(-.6,-.2,.6)),(.05,.08,.12))
man('bapa',(.44,-1.40,1.53),-.42,dict(mouth=0,smile=.35,brow=-.25,look=(-.45,0)),((-1.3,.0,-3.1),(-1.0,-.6,-4.0),(.8,0,.5)),((1.15,-.55,-2.8),(.75,-1.25,-1.95),(-.9,-.1,.1)),(.02,-.05,-.12))
def area(l,e,s,c,t):
    L=bpy.data.lights.new('a','AREA');L.energy=e*.62;L.size=s;L.color=c;o=bpy.data.objects.new('a',L);sc.collection.objects.link(o);o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
area((-2.5,-4.2,3.0),75,1.2,(1,.88,.74),(0,-1.2,1.4));area((3,-3.8,1.8),30,1.5,(.7,.82,1),(0,-1.2,1.4))
cam=O['cam'];cam.location=(0,-4.9,1.50);tg=Vector((0.02,-1,1.56));cam.rotation_euler=(tg-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.lens=54;cam.data.dof.use_dof=True;cam.data.dof.focus_distance=3.55;cam.data.dof.aperture_fstop=1.6
sc.render.engine='CYCLES';c=sc.cycles;c.samples=S;c.use_adaptive_sampling=False;c.use_denoising=True;c.max_bounces=4;c.sample_clamp_indirect=4
sc.render.resolution_x=W;sc.render.resolution_y=H;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Punchy';sc.view_settings.exposure=.12
sc.render.filepath='/home/claude/bl/duo.png';t=time.time();bpy.ops.render.render(write_still=True);print('SEC',time.time()-t)
