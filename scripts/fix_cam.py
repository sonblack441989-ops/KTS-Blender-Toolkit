import bpy, os
PROJ=r"F:\Projects\Nha9x10"; RENDER=PROJ+r"\render"
os.makedirs(RENDER, exist_ok=True)
sc=bpy.context.scene

# 1) AN cay nettle mau tim
n=0
for o in bpy.data.objects:
    if 'nettle' in o.name.lower():
        o.hide_render=True; o.hide_viewport=True; n+=1
print("[HIDE] nettle:",n)

# 2) SAN vang -> XAM be tong (giong anh mau B)
for o in bpy.data.objects:
    if 'LOT' in o.name.upper() and o.type=='MESH':
        m=bpy.data.materials.get('LotGray')
        if not m:
            m=bpy.data.materials.new('LotGray'); m.use_nodes=True
            b=m.node_tree.nodes['Principled BSDF']
            b.inputs['Base Color'].default_value=(0.5,0.5,0.52,1)
            b.inputs['Roughness'].default_value=0.85
        o.data.materials.clear(); o.data.materials.append(m)
        print("[LOT] doi xam")

# 3) CAMERA dung TRACK_TO (chua loi goc)
def cam_track(name, loc, tgt, lens=28):
    cam=bpy.data.objects.get(name)
    if not cam:
        cd=bpy.data.cameras.new(name); cd.lens=lens
        cam=bpy.data.objects.new(name,cd); bpy.context.collection.objects.link(cam)
    cam.location=loc
    for c in list(cam.constraints): cam.constraints.remove(c)
    e=bpy.data.objects.get('TGT_'+name)
    if not e:
        e=bpy.data.objects.new('TGT_'+name,None); bpy.context.collection.objects.link(e)
    e.location=tgt
    con=cam.constraints.new('TRACK_TO')
    con.target=e; con.track_axis='TRACK_NEGATIVE_Z'; con.up_axis='UP_Y'
    print("[CAM] "+name)

cam_track('NOI_THAT_KH',(0,8.8,1.5),(0,3,1.3),24)   # tu sau nhin vao phong khach
cam_track('HAU',(0,16,6),(0,5,3),35)                # nhin vao mat sau
cam_track('MAT_TIEN',(0,-16,5),(0,5,4),35)          # mat tien
cam_track('PHOI_2',(-13,-13,7),(0,5,3),35)          # phoi canh

# 4) RENDER
sc.render.engine='CYCLES'
try:
    sc.cycles.device='GPU'
    pr=bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type='OPTIX'
    for d in pr.devices: d.use=True
    pr.get_devices()
except Exception as e: print("[GPU]",e)
sc.cycles.samples=128; sc.cycles.use_denoising=True
sc.render.resolution_x=1280; sc.render.resolution_y=720
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'

def render_view(name):
    cam=bpy.data.objects.get(name); sc.camera=cam
    outp=os.path.join(RENDER,name+".png")
    if os.path.exists(outp): os.remove(outp)   # ghi de anh cu
    sc.render.filepath=outp
    bpy.ops.render.render(write_still=True)
    print("[RENDER] "+name)

for nm in ['NOI_THAT_KH','HAU','MAT_TIEN','PHOI_2']:
    render_view(nm)

bpy.ops.wm.save_as_mainfile(filepath=r"H:\Blender3D\DuAn\Nha9x10\3D\nha9x10.blend")
print("=== DONE ===")
