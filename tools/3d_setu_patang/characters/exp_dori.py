import sys,json;sys.path.insert(0,'/home/claude/bl')
import bpy,math,numpy as np,mathutils
bpy.ops.wm.read_factory_settings(use_empty=True)
import ch
from ch import *
OUT='/home/claude/w/dori/pub/';man={};buf=[];off=0
def legs(who):
    lo=(-1.3,-1.3,-7.9);p=grid(lo,(1.3,1.2,-3.7),.034);q=p.copy();q[...,0]=np.abs(p[...,0]);old=who=='bapa';o=[]
    l=un(cap(q,(.33,.22,-4.0),(.36,.22,-7.25),.42 if old else .39,.30 if old else .27),cap(q,(0,.22,-4.0),(.3,.22,-4.1),.45),.15)+.016*vn(p,8,2)+.012*np.sin(p[...,2]*13+3*np.sin(p[...,0]*3))*sm(-p[...,2],5.6,7);l=np.maximum(l,-7.32-p[...,2])
    o.append(mesh('legs',l,lo,.034,M('kurta') if old else M('jeans')))
    if old:
        k=ell(p,(0,.22,-4.4),(.95,.74,1.6));k=np.maximum(k,-5.6-p[...,2])+.02*np.sin(np.arctan2(p[...,1]-.2,p[...,0])*14)*sm(-p[...,2],4,5.5);o.append(mesh('hem',k,lo,.034,M('kurta')))
    s=un(ell(q,(.36,-.10,-7.50),(.24,.52,.20)),cap(q,(.36,.24,-7.2),(.36,.22,-7.5),.22),.12);s=np.maximum(s,-7.66-p[...,2]);o.append(mesh('shoe',s,lo,.034,M('shoe',(.05,.028,.018) if old else (.75,.74,.72),.4,coat=.3)))
    return o
def ev(o):
    dg=bpy.context.evaluated_depsgraph_get();mw=o.matrix_world
    if o.type=='CURVES':
        cu=o.data;P=np.empty(len(cu.points)*3,'f4');cu.points.foreach_get('position',P);P=P.reshape(-1,3);rd=np.empty(len(cu.points),'f4');cu.points.foreach_get('radius',rd)
        k=cu.curves[0].points_length;P=P.reshape(-1,k,3);rd=rd.reshape(-1,k);step=3 if len(P)>6000 else 2;P=P[::step];rd=rd[::step]*(2.3 if step==3 else 1.7);d=np.gradient(P,axis=1);d/=np.linalg.norm(d,axis=-1,keepdims=True)+1e-9
        a=np.cross(d,[.31,.52,.79]);a/=np.linalg.norm(a,axis=-1,keepdims=True)+1e-9;b=np.cross(d,a);V=[];Nn=[]
        for j in range(3):
            n=a*math.cos(j*2.0944)+b*math.sin(j*2.0944);V.append(P+n*rd[...,None]);Nn.append(n)
        V=np.stack(V,2);Nn=np.stack(Nn,2);n=len(P);idx=np.arange(n*k*3).reshape(n,k,3);T=[]
        for j in range(3):
            A0,A1,B0,B1=idx[:,:-1,j],idx[:,:-1,(j+1)%3],idx[:,1:,j],idx[:,1:,(j+1)%3];T+=[np.stack([A0,A1,B1],-1).reshape(-1,3),np.stack([A0,B1,B0],-1).reshape(-1,3)]
        return V.reshape(-1,3),Nn.reshape(-1,3),np.concatenate(T),None
    me=o.evaluated_get(dg).to_mesh();me.calc_loop_triangles();n=len(me.vertices);v=np.empty(n*3,'f4');me.vertices.foreach_get('co',v);nn=np.empty(n*3,'f4');me.vertices.foreach_get('normal',nn);t=np.empty(len(me.loop_triangles)*3,'i4');me.loop_triangles.foreach_get('vertices',t);c=None
    if 'Col' in me.color_attributes:
        c=np.empty(n*4,'f4');me.color_attributes['Col'].data.foreach_get('color',c);c=c.reshape(-1,4)[:,:3]
    R=np.array(o.matrix_basis);v=v.reshape(-1,3)@R[:3,:3].T+R[:3,3];nn=nn.reshape(-1,3)@R[:3,:3].T
    t=t.reshape(-1,3)
    if not o.name.startswith(('Sphere','Torus','Cylinder')):t=t[:,::-1].copy();nn=-nn
    return v,nn,t,c
def put(a):
    global off
    b=a.tobytes();b+=b'\0'*(-len(b)%4);buf.append(b);r=off;off+=len(b);return r
def save(name,obs):
    G={}
    for o in obs:
        v,n,t,c=ev(o);m=o.data.materials[0];b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs
        if c is None:c=np.tile(np.array(b['Base Color'].default_value[:3],'f4'),(len(v),1))
        key=m.name;G.setdefault(key,dict(r=b['Roughness'].default_value,co=b['Coat Weight'].default_value,p=[]))['p'].append((v,n,t,c))
    L=[]
    for k,g in G.items():
        V=np.concatenate([p[0] for p in g['p']]);Nn=np.concatenate([p[1] for p in g['p']]);C=np.concatenate([p[3] for p in g['p']]);s=0;I=[]
        for p in g['p']:I.append(p[2]+s);s+=len(p[0])
        I=np.concatenate(I);sw=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],-1).astype('f4')
        L.append(dict(m=k,r=round(g['r'],2),co=round(g['co'],2),n=len(V),t=len(I),v=put(sw(V)),nn=put((np.clip(sw(Nn),-1,1)*127).astype('i1').reshape(-1,3).repeat(1,0)) if 0 else put(sw(Nn)),c=put((np.sqrt(np.clip(C,0,1))*255).astype('u1')),i=put(I.astype('u4'))))
    man[name]=L;print(name,sum(x['n'] for x in L),flush=True)
    for o in obs:bpy.data.objects.remove(o)
Hh=.021
save('tK0',head('tiku',mouth=.42,smile=.62,brow=.35,look=(0,0),h=Hh,helmet=True))
save('tK1',head('tiku',mouth=1.15,smile=-.5,brow=1.6,look=(0,-.05),h=Hh,helmet=True))
save('tK2',head('tiku',mouth=0,smile=-.22,brow=.9,look=(.35,-.1),h=Hh,helmet=True))
save('tH0',head('tiku',mouth=.42,smile=.62,brow=.35,look=(0,0),h=Hh))
save('kH0',head('tiku',mouth=.42,smile=.62,brow=.5,look=(0,0),h=Hh,glasses=False))
save('bH0',head('bapa',smile=.35,brow=.3,look=(0,0),h=Hh))
save('bH1',head('bapa',mouth=.7,smile=-.4,brow=1.4,look=(-.1,.15),h=Hh))
def B(n,who,l,r,pl,pr,h=.042,lg=True):
    HP.update({(who,-1):pl,(who,1):pr});save(n,body(who,l,r,h)+(legs(who) if lg else sit()))
def sit():
    lo=(-1.5,-2.5,-6.9);p=grid(lo,(1.5,1.2,-3.5),.036);q=p.copy();q[...,0]=np.abs(p[...,0])
    l=chain(q,[(.34,.25,-4.0),(.80,-1.45,-4.10),(.72,-.75,-5.95)],[.43,.34,.25],.12);l=un(l,cap(q,(0,.25,-4.0),(.3,.25,-4.05),.46),.15)+.016*vn(p,8,2)
    s=un(ell(q,(.74,-1.15,-6.22),(.23,.52,.19)),cap(q,(.72,-.76,-5.9),(.73,-.82,-6.2),.21),.12);s=np.maximum(s,-6.38-p[...,2])
    return [mesh('legs',l,lo,.036,M('jeans')),mesh('shoe',s,lo,.036,M('shoe',(.75,.74,.72),.4,coat=.3))]
rel=((-1.28,.10,-3.05),(-1.22,-.35,-4.15),(.8,-.2,0)),((1.28,.10,-3.05),(1.22,-.35,-4.15),(-.8,-.2,0))
B('tS','tiku',((-1.62,-.85,-2.85),(-1.55,-2.12,-2.80),(0,.1,-1)),((1.62,-.85,-2.85),(1.55,-2.12,-2.80),(0,.1,-1)),'hold','hold',lg=False)
B('tB0','tiku',rel[0],((1.5,-.2,-2.7),(1.7,-1.0,-1.9),(-.3,-1,.2)),'relax','open')
B('bB0','bapa',*rel,'relax','relax')
B('bB2','bapa',rel[0],((1.35,-.35,-2.75),(1.05,-1.25,-1.85),(-.9,-.1,.1)),'relax','point')
lo=(-1.1,-1.0,-1.9);g=grid(lo,(1.1,1.3,-.6),.03);rr_=np.sqrt((g[...,0]/1.0)**2+((g[...,1]-.14)/1.0)**2);d=None
for i,(z,r,c) in enumerate(((-1.42,.52,.15),(-1.22,.47,.15),(-1.05,.44,.13))):
    b=np.sqrt((rr_-r-.02*np.sin(np.arctan2(g[...,1]-.14,g[...,0])*7+i))**2+(g[...,2]-z-.05*np.sin(np.arctan2(g[...,1]-.14,g[...,0])*2+i)+.10*(g[...,1]<-.1))**2)-c;d=b if d is None else un(d,b,.04)
save('scarf',[mesh('scarf_h',d,lo,.03,M('scarf',(.95,.50,.02),.8,sheen=.5))])
open(OUT+'ch.bin','wb').write(b''.join(buf));json.dump(man,open(OUT+'ch.json','w'));print(off/1e6,'MB')
