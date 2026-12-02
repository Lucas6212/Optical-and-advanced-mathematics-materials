# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup5c")
os.makedirs(BAK, exist_ok=True)

for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本") or f == "未命名.md":
        continue
    p = os.path.join(P, f)
    s = io.open(p, encoding="utf-8").read()
    s2 = s.replace("多普勒宽度", "多普勒频率宽度")
    s2 = s2.replace("频率宽度是**峰半高处的频率宽度**", "频率宽度是**峰值一半处的整个频率跨度**")
    if s2 != s:
        shutil.copyfile(p, os.path.join(BAK, f + ".bak5c"))
        io.open(p, "w", encoding="utf-8", newline="\n").write(s2)
        print("改", f)
print("done")
