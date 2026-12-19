import bpy, os, shutil, datetime
PROJ = r"F:\Projects\Nha9x10"
BAK = r"H:\Backup\Nha9x10"
MAIN = r"H:\Blender3D\DuAn\Nha9x10\3D\nha9x10.blend"
os.makedirs(PROJ, exist_ok=True); os.makedirs(BAK, exist_ok=True)

def save_all():
    try:
        bpy.ops.wm.save_as_mainfile(filepath=MAIN)
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M")
        shutil.copy(MAIN, os.path.join(BAK, f"nha9x10_{ts}.blend"))
        print(f"[SAVE+BACKUP] {ts}")
    except Exception as e:
        print(f"[SAVE ERROR] {e}")
    return 300

bpy.app.timers.register(save_all, first_interval=10)
print("[AUTO-SAVE] Da bat, luu moi 5 phut")
