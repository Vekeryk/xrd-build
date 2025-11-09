# hooks/rthook_torch_add_dll.py
import os, sys, time
from pathlib import Path

exe_dir = Path(sys.executable).resolve().parent
def log(msg): 
    try: (exe_dir / "rthook_torch_add_dll.log").open("a", encoding="utf-8").write(time.strftime("%H:%M:%S ")+msg+"\n")
    except: pass

base = Path(getattr(sys, "_MEIPASS", exe_dir))
cands = [base / "torch" / "lib", base / "_internal" / "torch" / "lib"]
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")  # лише для діагностики!

added=[]
for p in cands:
    log(f"probe {p} exists={p.exists()}")
    if p.exists():
        try: os.add_dll_directory(str(p))
        except Exception as e: log(f"add_dll_directory failed: {e}")
        os.environ["PATH"] = str(p) + os.pathsep + os.environ.get("PATH","")
        added.append(str(p))
log("DLL dirs added: " + "; ".join(added))
