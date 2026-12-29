import bpy,math,random,numpy as np
from skimage.measure import marching_cubes
from mathutils import Vector
A=np.array
def grid(lo,hi,h):
    ax=[np.arange(l,u+h,h,dtype=np.float32) for l,u in zip(lo,hi)];return np.stack(np.meshgrid(*ax,indexing='ij'),-1)
def ell(p,c,r):
    q=p-A(c,'f4');r=A(r,'f4');a=np.sqrt(((q/r)**2).sum(-1));b=np.sqrt(((q/r**2)**2).sum(-1))+1e-6;return a*(a-1)/b
def cap(p,a,b,ra,rb=None):
    rb=ra if rb is None else rb;a=A(a,'f4');d=A(b,'f4')-a;q=p-a;t=np.clip((q@d)/max(1e-9,float(d@d)),0,1);return np.sqrt(((q-t[...,None]*d)**2).sum(-1))-(ra+(rb-ra)*t)
def chain(p,pts,rs,k=.02):
    o=None
    for i in range(len(pts)-1):
        s=cap(p,pts[i],pts[i+1],rs[i],rs[i+1]);o=s if o is None else un(o,s,k)
    return o
def un(a,b,k):
    h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*h*k/6
def sub(a,b,k):return -un(-a,b,k)
def vn(p,f,s=0):
    x,y,z=p[...,0]*f+s,p[...,1]*f+s*1.7,p[...,2]*f-s
    return (np.sin(x+1.3*np.sin(y*.9))*np.cos(y*1.1+np.sin(z))+np.sin(z*1.2+1.7*np.sin(x*.8)))*.5
def taubin(v,f,n):
    import scipy.sparse as sp
    e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);N=len(v);W=sp.coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(N,N)).tocsr();W.data[:]=1;W=sp.diags(1/np.maximum(1,np.asarray(W.sum(1)).ravel()))@W
    for _ in range(n):
        v=v+.55*(W@v-v);v=v-.57*(W@v-v)
    return v
def mesh(name,d,lo,h,mt,col=None):
    v,f,n,_=marching_cubes(d,0,spacing=(h,)*3);v=v+A(lo)
    if name.endswith('_h'):v=taubin(v,f,14)
    elif name=='hand':v=taubin(v,f,6)
    elif name in('jacket','shirt','kurta','legs','hem','collar','col'):v=taubin(v,f,6)
    me=bpy.data.meshes.new(name);me.from_pydata(v.tolist(),[],f[:,::-1].tolist());me.materials.append(mt)
    me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    if col is not None:
        c=np.ones((len(v),4),'f4');c[:,:3]=col(v);at=me.color_attributes.new('Col','FLOAT_COLOR','POINT');at.data.foreach_set('color',c.ravel())
    o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);return o
_M={}
def M(n,c=(1,1,1),r=.5,sss=0,attr=False,bump=0,bs=100,coat=0,metal=0,sheen=0,tr=0,weave=False):
    if n in _M:return _M[n]
    m=bpy.data.materials.new(n);nt=m.node_tree
    if nt is None:m.use_nodes=True;nt=m.node_tree
    b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED');I=b.inputs;I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=r;I['Coat Weight'].default_value=coat;I['Metallic'].default_value=metal;I['Sheen Weight'].default_value=sheen;I['Transmission Weight'].default_value=tr
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(1,.35,.18);I['Subsurface Scale'].default_value=.08
    if attr:
        a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';nt.links.new(a.outputs[0],I['Base Color'])
    if bump:
        tc=nt.nodes.new('ShaderNodeTexCoord');n1=nt.nodes.new('ShaderNodeTexWave' if weave else 'ShaderNodeTexNoise');n1.inputs['Scale'].default_value=bs;nt.links.new(tc.outputs['Object'],n1.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.01;nt.links.new(n1.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],I['Normal'])
    _M[n]=m;return m
def hair(name,strands,r0,mt):
    n=len(strands);k=len(strands[0]);cu=bpy.data.hair_curves.new(name);cu.add_curves([k]*n);P=np.asarray(strands,'f4').reshape(-1,3)
    cu.points.foreach_set('position',P.ravel());cu.points.foreach_set('radius',np.tile(np.linspace(1,.15,k)*r0,n).astype('f4'));cu.materials.append(mt)
    o=bpy.data.objects.new(name,cu);bpy.context.scene.collection.objects.link(o);return o
def hmat(n,c,r=.4):
    return M(n,c,r,coat=.2)
def mats():
    M('turban',(.40,.004,.006),.75,sheen=.6,bump=.35,bs=55)
def lerp(a,b,t):return a+(b-a)*t
sm=lambda x,a,b:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def head(who,mouth=0.,smile=0.,lid=.0,brow=0.,look=(0,0),h=.022,helmet=False,glasses=True):
    """units: head about 2 tall; face to -y. returns list of objects"""
    mats();old=who=='bapa';lo=(-1.15,-1.45,-1.75);p=grid(lo,(1.15,1.1,1.25),h);x,y,z=p[...,0],p[...,1],p[...,2];q=p.copy();q[...,0]=np.abs(x)
    W=.86 if old else .9
    d=ell(q,(0,.1,.3),(.76,.84,.82));d=un(d,ell(q,(0,-.2,-.5-.10*mouth),(.44*W+.03,.52,.50)),.45)
    d=un(d,ell(q,(.40,-.50,-.16+.04*smile),(.23,.20,.20)if old else(.25,.22,.22)),.45)
    d=un(d,ell(q,(0,-.62,-.86-.17*mouth),(.18,.15,.14)),.38)
    ze=.13
    d=sub(d,ell(q,(.31,-.90,ze+.04),(.24,.17,.15)),.36)
    d=un(d,cap(q,(.20,-.74,.40+.05*brow),(.50,-.60,.38+.03*brow),.075,.055),.24)
    # nose
    nz=.0 if not old else .04
    n=chain(q,[(0,-.74,.22),(0,-.93-nz,-.02),(0,-1.04-nz,-.20)],[.065,.085,.125],.10);n=un(n,ell(q,(.115,-.92,-.23),(.085,.11,.08)),.09);n=sub(n,ell(q,(.065,-.98,-.325),(.04,.06,.05)),.05);d=un(d,n,.16)
    # ears
    e=ell(q,(.80,.12,.02),(.09,.17,.25));e=sub(e,ell(q,(.88,.03,.04),(.07,.10,.16)),.06);e=un(e,ell(q,(.80,.02,-.19),(.06,.08,.08)),.08);d=un(d,e,.08)
    # neck
    d=un(d,cap(q,(0,.12,-.6),(0,.2,-1.8),.36 if old else .33),.3)
    # lids
    R=.215;ey=(.31,-.60,ze);ball=np.sqrt(((q-A(ey,'f4'))**2).sum(-1))
    up=lerp(.115 if old else .165,-.02,lid);dn=-.165+.05*max(0,smile)
    zz=z-ze+.25*(q[...,0]-.31)**2/.2*(1) ; shell=np.abs(ball-(R+.016))-.019
    lids=np.maximum(shell,np.minimum(up-zz,zz-dn)) # keep zz>up or zz<dn
    lids=np.maximum(lids,-(0.0)+(y+.52)*1)
    d=sub(d,ball-(R+.02),.03);d=un(d,lids,.075)
    # mouth
    mw=.27+.10*smile;mz=-.53-.03*mouth;cx=q[...,0]/mw;cv=.10*smile*cx**2
    d0=d.copy()
    yy=-.80-.0*smile+.22*cx**2*mw/.3*.6
    if mouth>.02:
        zm=(z-cv-mz+.10*mouth);g=((q[...,0]/(mw*1.05))**2+(zm/np.where(zm>0,.115*mouth+.012,.235*mouth+.015))**2)**.5-1;hole=np.maximum(g*(.05+.09*mouth),y+.35)
        d=sub(d,hole,.05);lip=np.sqrt(np.maximum(np.minimum(g,3)*(.05+.09*mouth),(q[...,0]-mw*.98)*1.3)**2+(d0*.85)**2)-.036+.022*np.clip(q[...,0]/mw,0,1)**2;lip=np.maximum(lip,y+.3);d=un(d,lip,.06)
    else:
        u_=np.sqrt(((z-cv-mz-.035)*1)**2+(d0*.8)**2)-.043*(1-.62*np.minimum(1,cx)**2);l_=np.sqrt(((z-cv-mz+.045))**2+(d0*.8)**2)-.052*(1-.66*np.minimum(1,cx)**2);L=np.maximum(np.maximum(np.minimum(u_,l_),q[...,0]-mw),y+.3);d=un(d,L,.10)
        d=sub(d,np.maximum(np.sqrt((z-cv-mz)**2+(d0-.03)**2)-.018,q[...,0]-mw*1.02),.03)
    base=A((.50,.25,.125) if old else (.60,.33,.175));red=A((.60,.21,.12) if old else (.70,.25,.15))
    def col(v):
        ax=np.abs(v[:,0]);g=lambda c,s:np.exp(-(((np.stack([ax,v[:,1],v[:,2]],-1)-A(c))/s)**2).sum(-1))
        t=.38*g((.42,-.62,-.18),.30)+.18*g((0,-1.05,-.2),.20)+.35*g((.85,.1,0),.25);c=base*(1-t[:,None])+red*t[:,None]
        l=np.exp(-(((ax/(mw*1.02))**12)))*np.exp(-((v[:,2]-.10*smile*(ax/mw)**2-mz+.08*mouth)/(.075+.16*mouth))**4)*sm(-v[:,1],.58,.70)*(v[:,1]>-1.0);lc=A((.36,.10,.075)if old else(.52,.14,.10));c=c*(1-.8*l[:,None])+lc*.8*l[:,None]
        from scipy.ndimage import map_coordinates as mc0
        dv_=mc0(d0,((v-A(lo))/h).T,order=1);ins=(dv_<-.05)*(v[:,1]<-.2)*(np.abs(v[:,2]-mz+.1*mouth)<.2*mouth+.02)*(ax<mw)*(mouth>.02);c[ins>0]=(.10,.015,.012)
        if not old:
            st=sm(-v[:,2],.28,.5)*sm(-v[:,1],-.12,.15)*(1-l)*.0;c=c*(1-st[:,None])+A((.10,.065,.05))*st[:,None]
        return c
    out=[mesh(who+'_h',d,lo,h,M('skin_'+who,r=.5,sss=.35,attr=True),col)]
    # eyes
    for s in(-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=160,ring_count=120,radius=R,location=(s*.31,-.60,ze));o=bpy.context.object;me=o.data;bpy.ops.object.shade_smooth()
        co=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
        dv=A((look[0]*.8,-1,look[1]*.8));dv/=np.linalg.norm(dv);an=np.arccos(np.clip(co@dv/R,-1,1))
        c=np.ones((len(co),4),'f4');c[:,:3]=(.86,.83,.80);
        c[an<.50,:3]=(.035,.016,.008);iri=(an<.46);c[iri,:3]=A((.23,.10,.03))*(.55+an[iri,None]*1.1);c[an<.23,:3]=(.002,.002,.002)
        at=me.color_attributes.new('Col','FLOAT_COLOR','POINT');at.data.foreach_set('color',c.ravel());me.materials.append(M('eye',r=.06,attr=True,coat=1));out.append(o)
    if mouth>.02:
        lo2=(-.4,-.95,-.95);g2=grid(lo2,(.4,-.2,-.3),.014);a2=np.abs(g2[...,0]);yc=-.715+.85*a2**2
        tt=np.maximum(np.abs(g2[...,1]-yc)-.03,np.abs(g2[...,2]-(mz-.10*mouth+.085*mouth+.10*smile*(a2/mw)**2))-.05);tt=np.maximum(tt,a2-mw*.86)-.008
        from scipy.ndimage import map_coordinates as mc
        di=mc(d0,((g2-A(lo,'f4'))/h).reshape(-1,3).T,order=1).reshape(tt.shape);tt=np.maximum(np.maximum(np.abs(di+.13)-.045,tt*0-1),np.maximum(np.abs(g2[...,2]-(mz-.012*mouth+.10*smile*(a2/mw)**2))-.05,np.maximum(a2-mw*.92,g2[...,1]+.35)))-.006
        out.append(mesh('teeth',tt,lo2,.014,M('teeth',(.82,.78,.68),.2,coat=.5)))
        out.append(mesh('tongue',ell(g2,(0,-.56,mz-.16*mouth-.03),(.17,.17,.06)),lo2,.014,M('tongue',(.55,.10,.09),.35,sss=.3)))
    rnd=np.random.default_rng(5);S=[]
    hm=hmat('hair_w',(.80,.78,.74),.45) if old else hmat('hair_b',(.018,.012,.010),.35)
    # brows
    for s in(-1,1):
        for i in range(520 if old else 420):
            t=rnd.random();px=.09+.46*t;pz=.40+.10*math.sin(t*2.4)+rnd.normal(0,.021)-(.05*t)+(.10*brow*(1-t*.3));py=-.86+.27*t**1.5-.012;ln=(.17 if old else .12)*rnd.uniform(.6,1.2)
            a=np.array([px,py+.05,pz]);dr=np.array([.8,-.10 if t<.5 else .25,.42-.6*t+rnd.normal(0,.15)]);dr/=np.linalg.norm(dr)
            pts=[a+dr*ln*u+np.array([0,-.05*math.sin(u*2.6),-.03*u*u*(2 if old else 1)]) for u in np.linspace(0,1,5)];S.append([(s*b[0],b[1],b[2]) for b in pts])
    if old:
        for s in(-1,1):
            for i in range(4200):
                r=rnd.normal(0,1,2)*A((.030,.045));t0=rnd.random()**1.3*.75;L=rnd.uniform(.35,.6);pts=[]
                for u in np.linspace(0,1,9):
                    t=t0+L*u*(1.25-t0*.5);X=.02+.74*t+.04*math.sin(t*3);Z=-.36-.17*math.sin(min(t,1.2)*2.5)+(.62*max(0,t-.55)**1.35)*1.5;Y=-1.0+.36*t**1.7;f=max(.12,1-.75*max(0,t-.25));th=.8+.9*math.exp(-((t-.3)/.3)**2)
                    pts.append((s*(X-.10*max(0,t-1.05)**1.2),Y-abs(r[0])*f*1.6,Z+r[1]*f*th*1.25))
                S.append(pts)
        for i in range(900): # sideburn
            s=1 if i%2 else -1;b=A((.70+rnd.normal(0,.02),-.12+rnd.normal(0,.09),rnd.uniform(-.30,.22)));S.append([(s*(b[0]+.03*u),b[1]-.02*u,b[2]-.13*u) for u in np.linspace(0,1,9)])
        k5=[s for s in S if len(s)==5];k9=[s for s in S if len(s)==9];out+=[hair('brow',k5,.0055,hm),hair('mous',k9,.0042,hm)]
    else:
        H=[]
        for c in range(330):
            u=rnd.random();a=rnd.uniform(0,2*math.pi);ph=math.acos(1-u*1.02);n=A((math.sin(ph)*math.cos(a),math.sin(ph)*math.sin(a),math.cos(ph)))
            root=A((0,.1,.3))+n*A((.76,.84,.82))*.985
            if root[1]<-.38 and root[2]<.74 or (root[2]<.18 and root[1]<.05):continue
            tip=n*.55+A((.10*math.sin(a*3),-.22 if root[1]<0 else .15,.42))+rnd.normal(0,.13,3);L=rnd.uniform(.26,.50)*(1.0 if root[2]>.6 else .45);tip=tip/np.linalg.norm(tip)
            side=np.cross(tip,n+1e-3);side/=np.linalg.norm(side)+1e-6;bend=rnd.uniform(-.12,.12)
            for j in range(46):
                o=rnd.normal(0,.050,3);o-=n*(o@n);l=L*rnd.uniform(.75,1.05);H.append([root+o*(1-.80*u)+(n*.35*(1-u)+tip*(.65+.35*u))*l*u+side*bend*u*u for u in np.linspace(0,1,7)])
        for i in range(700):
            s=1 if i%2 else -1;b=A((.735,-.10+rnd.normal(0,.05),rnd.uniform(-.2,.35)));H.append([(s*(b[0]+.02*u),b[1]-.03*u,b[2]-.10*u) for u in np.linspace(0,1,7)])
        out+=[hair('brow',S,.0060,hm)]+([] if helmet else [hair('hair',H,.0052,hm)])
        if glasses:
            g=M('frame',(.012,.012,.014),.25,coat=.6)
            for s in(-1,1):
                bpy.ops.mesh.primitive_torus_add(major_radius=.275,minor_radius=.020,major_segments=72,minor_segments=16,location=(s*.32,-.935,.10),rotation=(math.pi/2-.05,0,s*.14));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(g);out.append(o)
            g3=grid((-1,-1.1,-.1),(1,.25,.35),.016);a3=g3.copy();a3[...,0]=np.abs(a3[...,0])
            out.append(mesh('arm',un(chain(a3,[(0,-1.005,.16),(.05,-.99,.155)],[.018,.018]),chain(a3,[(.585,-.90,.13),(.70,-.66,.13),(.78,.10,.13)],[.02,.018,.016]),.02),(-1,-1.1,-.1),.016,g))
        if helmet:
            lo4=(-1.25,-1.35,-.95);g4=grid(lo4,(1.25,1.45,1.5),.026);a4=g4.copy();a4[...,0]=np.abs(a4[...,0])
            o4=ell(g4,(0,.14,.32),(1.06,1.14,1.05));i4=ell(g4,(0,.12,.30),(.96,1.04,.95));sh4=np.maximum(o4,-i4);cut=np.maximum(np.maximum(g4[...,2]-.56-.10*(1-(g4[...,0]/.9)**2),g4[...,1]+.18+.55*np.clip(-.1-g4[...,2],0,1)),-9)
            sh4=np.maximum(sh4,-cut);sh4=np.maximum(sh4,-.62-g4[...,2]);out.append(mesh('helm',sh4-.012,lo4,.026,M('helm',(.03,.16,.55),.22,coat=1)))
            st4=np.maximum(np.maximum(np.maximum(ell(g4,(0,.14,.32),(1.075,1.155,1.065)),-o4),np.abs(g4[...,0])-.13),-cut);st4=np.maximum(st4,.1-g4[...,2]);out.append(mesh('helm',st4-.008,lo4,.026,M('helmW',(.9,.88,.82),.25,coat=1)))
            pk=np.maximum(np.abs(ell(g4,(0,-.55,.60),(.80,.80,.16)))-.025,g4[...,1]+.62);pk=np.maximum(pk,.60-g4[...,2]);out.append(mesh('helm',pk,lo4,.026,M('helm')))
            sp=chain(a4,[(.80,-.02,-.45),(.55,-.30,-.95),(0,-.42,-1.06)][:2],[.03,.03]);out.append(mesh('helm',sp-.0,lo4,.026,M('strap',(.02,.02,.02),.6)))
    if old:
        T=M('turban',(.40,.004,.006),.75,sheen=.6,bump=.35,bs=55);G=M('gold',(.75,.38,.03),.5,sheen=.3)
        lo3=(-1.5,-1.4,.2);g3=grid(lo3,(1.5,1.6,1.75),.026);dd=ell(g3,(0,.12,.62),(.86,.92,.72));dd=np.maximum(dd,.47-g3[...,2]-.12*(g3[...,1]))
        for i in range(11):
            u=i/10;tl=(.34 if i%2 else -.30)*(1-.35*u);tf=.10*math.sin(i*2.1);R1=(1.0-.55*u**1.7);cz=.58+.80*u
            w=g3-A((0,.12,cz),'f4');zz=w[...,2]-tl*w[...,0]-tf*w[...,1];rr=np.sqrt((w[...,0]/.98)**2+(w[...,1]/1.05)**2);an=np.arctan2(w[...,1],w[...,0]);cr=.145+.02*np.sin(an*2+i)
            b=np.sqrt((rr-R1*.88-.012*np.sin(zz*85+3*np.sin(an+i)))**2+(zz*.95)**2)-cr;dd=un(dd,b*.9,.035)
        out.append(mesh('turban',dd,lo3,.026,T))
    return out
def body(who,armL,armR,h=.03,hands=True):
    """head units, neck base at z=-1.35. armX=(elbow,wrist,palm dir)"""
    mats();old=who=='bapa';lo=(-2.6,-2.6,-5.2);p=grid(lo,(2.6,1.6,-1.0),h);q=p.copy();q[...,0]=np.abs(p[...,0]);out=[];z=p[...,2]
    t=ell(q,(0,.22,-2.55),(.86,.60,1.15)if old else(.90,.60,1.15));t=un(t,cap(q,(0,.22,-3.2),(0,.22,-5.4),.66 if old else .62,.86 if old else .66),.5);t=un(t,cap(q,(.2,.22,-1.68),(.86,.24,-1.88),.24,.27),.3)
    shx=.95
    arms=[]
    for s,(el,wr,_) in((-1,armL),(1,armR)):
        sh=(s*shx,.24,-1.95);fw=A(wr,'f4')-A(el,'f4');fl_=np.linalg.norm(fw);a=chain(p,[sh,el,wr],[.28,.225,.205],.14);cu=(p-A(el,'f4'))@(fw/fl_)-fl_*.93;near=np.sqrt(((p-A(wr,'f4'))**2).sum(-1))-.5;a=np.where(near<0,np.maximum(a,cu),a);a=un(a,np.maximum(np.abs(cu+.06)-.05,np.sqrt(np.maximum(((p-A(el,'f4'))**2).sum(-1)-(cu+fl_*.93)**2,0))-.225),.02);arms.append(a);t=un(t,a,.14)
    fo=.022*vn(p,5.2,1)+.012*vn(p,11,3)+.016*np.sin(z*9+4*np.sin(p[...,0]*2.2))*sm(np.abs(p[...,0]),.6,1.2)
    t=t+fo
    neck=ell(q,(0,.12,-1.40),(.42,.40,.34));t=sub(t,neck,.06)
    if old:
        out.append(mesh('kurta',t,lo,h,M('kurta',(.80,.77,.68),.85,sheen=.3,bump=.2,bs=70)))
        c=np.abs(np.sqrt((q[...,0]/.44)**2+((p[...,1]-.12)/.42)**2)-1)*.4-.035;c=np.maximum(c,np.abs(z+1.50+.22*p[...,1])-.13)-.01;out.append(mesh('col',c,lo,h,M('kurta')))
        pl=np.maximum(np.maximum(t-.03,-t-.02),np.maximum(np.abs(p[...,0])-.085,np.maximum(np.abs(z+2.3)-.72,p[...,1]-.1)));out.append(mesh('placket',pl,lo,h,M('kurta')))
        # shawl over his left shoulder
        w=p[...,0]-.62-.05*np.sin(z*2.1);s=np.maximum(np.abs(t-.055)-.035,np.abs(w)-.27);s=np.maximum(s,np.maximum(-3.9-z,0*z-9));s=s+.012*np.sin(w*42+2*np.sin(z*3));out.append(mesh('shawl',s,lo,h,M('turban')))
        for k in(-1.95,-2.3,-2.65):
            bt=np.sqrt(p[...,0]**2+(z-k)**2);i=np.argmin(np.where((bt<.04)&(p[...,1]<0),np.abs(t),9));P=p.reshape(-1,3)[i];bpy.ops.mesh.primitive_uv_sphere_add(radius=.034,location=(0,P[1]-.03,k));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(M('btn',(.75,.70,.6),.25,coat=.5));out.append(o)
    else:
        inn=t+.05;sh_=np.maximum(inn,np.abs(p[...,0])-.62);out.append(mesh('shirt',sh_,lo,h,M('shirt',(.80,.78,.70),.85,sheen=.2,bump=.2,bs=70)))
        gap=.10+.12*sm(z,-3.4,-1.7);ja=np.maximum(np.abs(t-.03)-.05,-(np.maximum(np.abs(p[...,0])-gap,p[...,1]+.0)));ja=np.maximum(ja,-3.95-z);out.append(mesh('jacket',ja,lo,h,M('jacket',(.36,.005,.007),.55,sheen=.25,bump=.18,bs=80)))
        wb=np.maximum(np.abs(t-.06)-.075,np.abs(z+3.85)-.16);wb=wb+.018*np.sin(np.arctan2(p[...,1]-.2,p[...,0])*60);out.append(mesh('rib',np.maximum(wb,-(np.maximum(np.abs(p[...,0])-.1,p[...,1]))),lo,h,M('rib',(.26,.003,.005),.8,sheen=.3)))
        c=np.abs(np.sqrt((q[...,0]/.50)**2+((p[...,1]-.14)/.47)**2)-1)*.46-.05;c=np.maximum(c,np.abs(z+1.56+.30*p[...,1])-.16);c=np.maximum(c,-(np.maximum(np.abs(p[...,0])-.17,p[...,1])))-.015;out.append(mesh('collar',c,lo,h,M('jacket')))
        for s in(-1,1):
            zp=chain(p,[(s*gap_,-.5,zz_) for gap_,zz_ in((.2,-1.75),(.12,-3.6))],[.02,.02])
        je=un(cap(q,(.33,.22,-4.0),(.36,.2,-5.6),.40),cap(q,(0,.22,-4.0),(.3,.22,-4.1),.45),.2)+.015*vn(p,9,2);out.append(mesh('jeans',np.maximum(je,z+3.9),lo,h,M('jeans',(.055,.10,.22),.8,bump=.3,bs=120)))
    if hands:
        for s,(el,wr,pd) in((-1,armL),(1,armR)):
            out.append(hand(who,A(el,float),A(wr,float),A(pd,float),s))
    return out
CURL={'open':[.12,.10,.10,.14],'fist':[1.45,1.5,1.5,1.5],'point':[.03,1.5,1.55,1.55],'hold':[.95,1.0,1.05,1.1],'relax':[.45,.5,.55,.6]}
def hand(who,el,wr,pd,s,pose=None):
    pose=pose or HP.get((who,s),'relax');f=wr-el;f/=np.linalg.norm(f);pd=pd-f*(pd@f);pd/=np.linalg.norm(pd);sd=np.cross(f,pd)*s
    lo=wr-.85;p=grid(lo,wr+.95,.0165);T=lambda a,b,c:wr+f*a+sd*b+pd*c
    d=cap(p,wr-f*.35,wr+f*.05,.135,.12);l=(p-wr)@np.stack([f,sd,pd],1).astype('f4');d=un(d,ell(l,(.24,0,0),(.24,.19,.10)),.10)
    for i,(b,L) in enumerate(((.135,.31),(.045,.35),(-.045,.33),(-.13,.26))):
        c=CURL[pose][i];pt=T(.40-.02*abs(i-1),b,.0);an=0;pts=[pt]
        for k,(ll,m) in enumerate(((.42,.75),(.32,1.1),(.26,.7))):
            an+=c*m;pt=pt+(f*math.cos(an)+pd*math.sin(an)+sd*b*.35)*L*ll*1.38;pts.append(pt)
        d=un(d,chain(p,pts,[.060,.054,.049,.040],.03),.045)
    th=[T(.10,.13,.02),T(.24,.25,.07),T(.36,.29 if pose!='fist' else .16,.13),T(.46,.29 if pose!='fist' else .02,.17)];d=un(d,chain(p,th,[.08,.07,.062,.05],.04),.06)
    return mesh('hand',d,lo,.0165,M('skh_'+who,(.50,.25,.125) if who=='bapa' else (.60,.33,.175),.5,sss=.3))
HP={}
def place(obs,loc,rot,sc,name,par=None):
    e=bpy.data.objects.new(name,None);bpy.context.scene.collection.objects.link(e);e.location=loc;e.rotation_euler=rot;e.scale=(sc,)*3
    if par:e.parent=par
    for o in obs:o.parent=e
    return e
