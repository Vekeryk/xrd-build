pyinstaller \
  --noconfirm --clean --onedir \
  --name=predict --noconsole \
  --runtime-hook hooks\\rthook_torch_add_dll.py \
  --collect-binaries torch \
  --collect-submodules torch \
  predict.py

pyinstaller --noconfirm --clean --onedir --name=predict --noconsole --runtime-hook hooks\\rthook_torch_add_dll.py --collect-binaries torch --collect-submodules torch predict.py

 cd C:\Users\denis\Desktop\master_project\master-min\build

 & C:/Users/denis/Desktop/master_project/master-min/venv/Scripts/Activate.ps1

