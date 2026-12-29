import bpy,json,math,random,sys,argparse
from mathutils import Vector
ap=argparse.ArgumentParser();ap.add_argument("--chunk",type=int,default=0);ap.add_argument("--of",type=int,default=1)
ap.add_argument("--mode",default="preview");ap.add_argument("--frame",type=int,default=-1)
A=ap.parse_args(sys.argv[sys.argv.index("--")+1:])
FPS=12;W=json.load(open("waktu.json"))
MAT={}
def mat(c,rough=.6,metal=0,emit=0,noise=0):
    k=(c,rough,metal,emit,noise)
    if k not in MAT:
        m=bpy.data.materials.new("m");m.use_nodes=True;nt=m.node_tree;b=nt.nodes["Principled BSDF"]
        col=[(v/255)**2.2 for v in c]+[1]
        b.inputs["Base Color"].default_value=col;b.inputs["Roughness"].default_value=rough;b.inputs["Metallic"].default_value=metal
        if emit:b.inputs["Emission Color"].default_value=col;b.inputs["Emission Strength"].default_value=emit
        if noise:
            tx=nt.nodes.new("ShaderNodeTexNoise");tx.inputs["Scale"].default_value=noise;bu=nt.nodes.new("ShaderNodeBump");bu.inputs["Strength"].default_value=.12
            co=nt.nodes.new("ShaderNodeTexCoord");nt.links.new(co.outputs["Object"],tx.inputs["Vector"])
            nt.links.new(tx.outputs["Fac"],bu.inputs["Height"]);nt.links.new(bu.outputs["Normal"],b.inputs["Normal"])
        MAT[k]=m
    return MAT[k]
def obj(o,m,parent=None):
    o.data.materials.append(m)
    if parent:o.parent=parent
    return o
def box(p,s,c,bev=.04,parent=None,**k):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False)
    if bev:md=o.modifiers.new("b","BEVEL");md.width=min(bev,min(s)*.45);md.segments=3
    return obj(o,mat(c,**k),parent)
def ball(p,s,c,parent=None,**k):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=p);o=bpy.context.object;o.scale=s;bpy.ops.object.shade_smooth();return obj(o,mat(c,**k),parent)
def cyl(p,r,h,c,parent=None,rot=(0,0,0),**k):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=p,rotation=rot,vertices=20);return obj(bpy.context.object,mat(c,**k),parent)
def root(p):
    o=bpy.data.objects.new("r",None);bpy.context.collection.objects.link(o);o.location=p;return o
BAJU={"Bayu":((195,62,55),(28,20,18)),"Ibu":((122,88,150),(112,145,115)),"Sopir":((60,105,80),(70,65,60)),"Rina":((235,170,50),(35,22,18)),"BuKos":((60,120,160),(90,80,85))}
def orang(n,p):
    baju,rambut=BAJU[n];r=root(p);kulit=(192,135,98)
    for x in(-.16,.16):cyl((x,0,.4),.11,.8,(45,52,75),r,rough=.85);box((x,-.08,.05),(.22,.36,.12),(30,28,28),parent=r)
    box((0,0,1.13),(.66,.38,.75),baju,.17,r,rough=.8,noise=40)
    for x in(-.42,.42):cyl((x,0,1.13),.09,.68,baju,r,rough=.8);ball((x,0,.76),(.09,.09,.1),kulit,r)
    ball((0,0,1.83),(.36,.33,.38),kulit,r,rough=.5)
    ball((0,.07,1.98),(.39,.36,.3),rambut,r,rough=.75,noise=25)
    if n=="Ibu":box((0,.14,1.55),(.74,.35,.6),rambut,.15,r,rough=.85)
    for x in(-.13,.13):
        ball((x,-.3,1.87),(.07,.04,.075),(240,238,232),r,rough=.2);ball((x,-.338,1.87),(.033,.02,.04),(35,22,16),r,rough=.1)
        box((x,-.33,1.98),(.14,.03,.028),(35,24,18),parent=r)
    ball((0,-.33,1.79),(.045,.05,.06),kulit,r)
    mulut=ball((0,-.31,1.67),(.09,.03,.018),(120,45,48),r)
    return r,mulut
def mobil(p,c,bus=False):
    r=root(p);L=4.2 if bus else 2.2
    box((0,0,.65 if not bus else 1.1),(L,1.1,.55 if not bus else 1.5),c,.18,r,rough=.18,metal=.4)
    if bus:
        for i in range(6):box((-1.6+i*.64,-.56,1.45),(.5,.04,.55),(95,140,170),parent=r,rough=.05,metal=.6)
    else:box((-.1,0,1.1),(1.15,1,.45),(95,140,170),.2,r,rough=.05,metal=.6)
    for x in(-L*.32,L*.32):
        for y in(-.56,.56):cyl((x,y,.3),.3,.18,(22,22,24),r,(math.pi/2,0,0),rough=.9);cyl((x,y*1.03,.3),.13,.19,(180,182,188),r,(math.pi/2,0,0),metal=.9,rough=.25)
    for y in(-.35,.35):box((L/2,y,.7),(.05,.2,.14),(255,240,200),parent=r,emit=3)
    return r
def pohon(x,y):
    cyl((x,y,.9),.14,1.8,(95,66,45),noise=15)
    for dx,dz,s in((0,2.3,.85),(.5,2,.55),(-.5,2.05,.6)):ball((x+dx,y,dz),(s,s,s*.85),(62,122,52),rough=.85,noise=9)
def gedung(x,y,i,malam):
    R=random.Random(i);w=R.uniform(2.4,3.6);h=R.uniform(5,13)
    c=R.choice([(196,170,140),(120,140,165),(170,100,80),(215,210,200),(90,120,118)]);box((x,y,h/2),(w,3,h),c,.06,rough=.7,noise=6)
    box((x,y,h+.2),(w*R.uniform(.4,.8),2,.4),(80,80,85))
    nx=R.randint(3,5)
    for a in range(nx):
        for b in range(int((h-1)/1.1)):
            on=malam and R.random()<.55
            box((x-w/2+(a+.5)*w/nx,y-1.52,1.4+b*1.1),(w/nx*.6,.05,.65),(255,205,120) if on else (70,110,145),0,emit=2.5 if on else 0,rough=.08,metal=0 if on else .7)
    box((x,y-1.9,1.05),(w*.9,.9,.1),R.choice([(190,55,50),(40,110,90),(230,170,50)]))
def rumah(x,y,c,malam):
    box((x,y,1.2),(3,2.4,2.4),c,rough=.85,noise=12)
    for s in(-1,1):
        o=box((x+s*.78,y,2.82),(1.9,2.8,.14),(160,68,48),rough=.6,noise=20);o.rotation_euler.y=s*.52
    box((x,y-1.22,.8),(.7,.06,1.6),(100,66,42),noise=30)
    for dx in(-.95,.95):box((x+dx,y-1.22,1.4),(.7,.06,.7),(255,200,110) if malam else (90,135,170),emit=2 if malam else 0,rough=.1)
def langit(jam,dalam):
    w=bpy.context.scene.world;w.use_nodes=True;bg=w.node_tree.nodes["Background"]
    if jam<5 or jam>=18.5:c,s,e,sc=(18,26,62),.5,.25,(150,170,255)
    elif jam<7:c,s,e,sc=(236,160,128),.8,2.2,(255,180,120)
    elif jam>=16:c,s,e,sc=(240,150,90),.8,2.5,(255,165,90)
    else:c,s,e,sc=(115,175,240),.9,3.5,(255,244,225)
    bg.inputs["Color"].default_value=[(v/255)**2.2 for v in c]+[1];bg.inputs["Strength"].default_value=s
    l=bpy.data.lights.new("s","SUN");l.energy=e;l.color=[v/255 for v in sc];l.angle=.05
    o=bpy.data.objects.new("s",l);bpy.context.collection.objects.link(o);o.rotation_euler=(math.radians(50),0,math.radians(-70+(jam%12)*12))
def lampu(p,e,c=(1,.72,.45)):
    l=bpy.data.lights.new("l","AREA");l.energy=e;l.color=c;l.size=1.5
    o=bpy.data.objects.new("l",l);bpy.context.collection.objects.link(o);o.location=p
def bangun(a):
    bpy.ops.wm.read_factory_settings(use_empty=True);MAT.clear()
    sc=bpy.context.scene;sc.world=bpy.data.worlds.new("w");lok=a["lok"];jam=a["jam"];malam=jam>=18 or jam<6
    dalam=lok in("kamar","dapur","kos","bus");langit(jam,dalam);mobils=[]
    if dalam:
        dinding={"kamar":(210,180,145),"dapur":(150,190,170),"kos":(165,170,158),"bus":(90,100,120)}[lok]
        box((0,1,-.1),(9,9,.2),(130,92,62) if lok!="bus" else (60,60,66),rough=.45,noise=5)
        box((0,2.6,2.4),(9,.2,5),dinding,noise=18)
        for x in(-4.4,4.4):box((x,0,2.4),(.2,6,5),dinding,noise=18)
        lampu((0,-1,3.8),130 if malam else 60);lampu((-3,-3,2.5),40,(.7,.8,1))
        if lok=="bus":
            for i in range(4):box((-3+i*2,2.48,2.1),(1.6,.05,1.3),(150,205,245),emit=1.3)
            for x in(-2.6,2.2,3.4):box((x,1.2,.55),(.8,.7,.2),(40,80,140),.12,rough=.9);box((x,1.6,1.15),(.8,.2,1.2),(40,80,140),.12,rough=.9)
        else:
            box((-2.6,2.47,2.4),(1.7,.1,1.4),(95,62,40));box((-2.6,2.42,2.4),(1.5,.05,1.2),(20,30,75) if malam else (150,200,245),emit=.6)
            for x in(-3.55,-1.65):box((x,2.33,2.35),(.4,.14,1.7),(175,70,60),.1,rough=.95,noise=30)
            box((.6,2.47,2.6),(.8,.04,.6),(235,225,200));cyl((1.9,2.45,3),.3,.07,(240,240,235),rot=(math.pi/2,0,0))
        if lok in("kamar","kos"):
            box((2.9,1.5,.3),(2,1.3,.45),(95,62,40));box((2.9,1.5,.62),(1.9,1.25,.22),(90,125,165),.1,rough=.95,noise=20);box((3.5,1.5,.82),(.6,1,.18),(235,232,225),.09)
            box((-3.4,2,1.3),(1.1,.7,2.6),(120,82,52),noise=30);box((-1.5,1.8,.75),(1,.7,.08),(150,105,65));
            for x in(-1.9,-1.1):box((x,1.8,.37),(.08,.6,.74),(110,75,48))
            ball((-1.6,1.8,1.05),(.16,.16,.2),(255,200,110),emit=6 if malam else 0);box((1.4,.4,.3),(.7,.45,.55),(70,90,65),.18,rough=.9)
        if lok=="dapur":
            box((2.6,1.9,.55),(2.8,.9,1.1),(185,150,110),noise=8);box((2.6,1.9,1.14),(2.9,1,.1),(70,70,75),rough=.2)
            for x,c in((1.8,(190,192,198)),(2.7,(60,60,65)),(3.4,(200,90,60))):cyl((x,1.9,1.38),.27,.35,c,metal=.8,rough=.3)
            for i in range(7):cyl((-.4+i*.42,2.35,3.1),.13,.3,[(210,90,60),(225,220,200),(90,140,190)][i%3],rough=.3)
            box((2,2.35,2.93),(3.4,.35,.07),(120,82,52))
    else:
        box((0,8,-.2),(60,40,.2),(105,100,88),noise=2)
        box((0,-.3,-.05),(60,3.4,.12),(185,170,150),noise=8);box((0,4,-.04),(60,5,.1),(48,50,56),rough=.35,noise=30)
        for i in range(-14,15):box((i*2,4,.02),(1,.1,.02),(235,200,60),0)
        for i in range(-4,5):
            if lok=="terminal":rumah(i*4.2,11,[(225,190,140),(150,195,185),(215,135,115),(170,165,205)][i%4],malam)
            else:gedung(i*4.1,11+(i%2),i+10,malam);gedung(i*4.6+2,17,i+50,malam)
        for i in range(-3,4):
            pohon(i*5.3+1.8,7.5);cyl((i*6,1.6,1.7),.06,3.4,(60,62,68),metal=.8);ball((i*6,1.6,3.45),(.18,.18,.18),(255,205,130),emit=8 if malam else 0)
        for i in range(9 if lok=="jalan" else 3):
            arah=1 if i%2 else -1
            m=mobil((i*5,3 if arah>0 else 5.2,0),random.Random(i).choice([(195,45,40),(240,190,35),(40,90,170),(230,230,232),(35,120,90)]),bus=i%4==3)
            if arah<0:m.rotation_euler.z=math.pi
            mobils.append((m,arah,i*5.3))
        if lok=="terminal":
            mobil((2,3,0),(35,135,175),True)
        if malam:lampu((0,-2,4),120)
    nama=[]
    for b in a["baris"]:
        if b["who"]!="Narator" and b["who"] not in nama:nama.append(b["who"])
    if not nama:nama=["Bayu"]
    pos={n:(-.9+i*1.8/max(1,len(nama)-1) if len(nama)>1 else 0,(i%2)*.3,0) for i,n in enumerate(nama)}
    org={n:orang(n,pos[n]) for n in nama}
    cam=bpy.data.cameras.new("c");co=bpy.data.objects.new("c",cam);sc.collection.objects.link(co);sc.camera=co
    sc.render.engine="CYCLES";final=A.mode=="final"
    sc.cycles.samples=24 if final else 8;sc.cycles.max_bounces=3;sc.cycles.use_denoising=True
    sc.render.resolution_x,sc.render.resolution_y=(1280,720) if final else (640,360)
    sc.view_settings.view_transform="Filmic";sc.view_settings.look="Medium High Contrast";sc.render.image_settings.file_format="JPEG"
    return co,org,mobils
def kamera(co,p,t,lens):
    co.location=p;co.data.lens=lens;co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat("-Z","Y").to_euler()
total=int(W[-1]["akhir"]*FPS);per=math.ceil(total/A.of)
frames=[A.frame] if A.frame>=0 else range(A.chunk*per,min(total,(A.chunk+1)*per))
now_i=None
for f in frames:
    t=f/FPS;i=next((k for k,a in enumerate(W) if t<a["akhir"]),len(W)-1);a=W[i]
    if i!=now_i:co,org,mobils=bangun(a);now_i=i
    b=next((b for b in a["baris"] if b["mulai"]<=t<b["akhir"]),None)
    for m,arah,o in mobils:m.location.x=((o+arah*(t*4.5))%44)-22
    for n,(r,mulut) in org.items():
        amp=b["amp"][min(len(b["amp"])-1,int((t-b["mulai"])*12))] if b and b["who"]==n else 0
        mulut.scale.z=.018+.07*amp
    dalam=a["lok"] in("kamar","dapur","kos","bus");u=(t-a["mulai"])/(a["akhir"]-a["mulai"])
    awal=t<a["baris"][0]["mulai"]-.5
    if awal:
        x=-6+12*min(1,(t-a["mulai"])/max(1,a["baris"][0]["mulai"]-a["mulai"]))
        kamera(co,(x*.3,-7,2.4),(x*.15,2,1.6),28) if dalam else kamera(co,(x,-13,6.5-3*u),(x*.4,6,3),28)
    elif b and b["who"] in org and a["baris"].index(b)%3!=0:
        p=org[b["who"]][0].location;kamera(co,(p.x*.4,-3.3,1.85),(p.x,p.y,1.6),55)
    else:kamera(co,(1.2-2.4*u,-6.3,2.2),(0,1,1.35),38)
    bpy.context.scene.render.filepath=f"//frames/{f:06d}.jpg" if not bpy.data.filepath else f"frames/{f:06d}.jpg"
    bpy.context.scene.render.filepath=__import__("os").path.abspath(f"frames/{f:06d}.jpg")
    try:bpy.ops.render.render(write_still=True)
    except RuntimeError:
        bpy.context.scene.cycles.use_denoising=False;bpy.ops.render.render(write_still=True)
