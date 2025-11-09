# predict.spec
from PyInstaller.utils.hooks import collect_dynamic_libs, collect_submodules

a = Analysis(
    ['predict.py'],
    pathex=[],
    binaries=collect_dynamic_libs('torch'),      # підтягне torch\lib\*.dll
    datas=[],
    hiddenimports=collect_submodules('torch'),   # підтягне підмодулі
    hookspath=[],
    runtime_hooks=['hooks/rthook_torch_add_dll.py'],
    excludes=['onnx','numba','llvmlite','tbb'],  # зайві важкі пакети
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data)
exe = EXE(pyz, a.scripts, a.binaries, a.zipfiles, a.datas,
          name='predict', console=True, upx=False)
