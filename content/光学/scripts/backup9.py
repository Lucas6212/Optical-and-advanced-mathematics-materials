# -*- utf-8 -*-
import io, os, shutil

ROOT = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(ROOT, "scripts", "_backup9")
os.makedirs(BAK, exist_ok=True)
for f in os.listdir(ROOT):
    if f.endswith(".md"):
        shutil.copyfile(os.path.join(ROOT, f), os.path.join(BAK, f))
print("backup ok:", len([f for f in os.listdir(BAK) if f.endswith('.md')]))
