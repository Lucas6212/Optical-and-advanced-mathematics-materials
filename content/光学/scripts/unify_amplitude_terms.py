# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup6")
os.makedirs(BAK, exist_ok=True)

PAIRS = [
    ("s/p 偏振的振幅反射率", "s/p 偏振的反射系数"),
    ("s/p 的振幅反射率", "s/p 的反射系数"),
    ("振幅反射率 $r=E_r/E_i$", "反射系数 $r=E_r/E_i$"),
    ("p 偏振振幅反射率", "p 偏振反射系数"),
    ("s 偏振振幅反射率", "s 偏振反射系数"),
    ("**振幅反射率**", "**反射系数**"),
    ("界面的振幅反射率、透射率", "界面的反射系数、透射系数"),
    ("振幅反射率（光撞到界面", "反射系数（光撞到界面"),
    ("振幅反射率 $r$、透射率 $t$", "反射系数 $r$、透射系数 $t$"),
    ("振幅反射率", "反射系数"),
    ("振幅透射率", "透射系数"),
    ("能量透射率", "透射率"),
]

for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本") or f == "未命名.md":
        continue
    p = os.path.join(P, f)
    s = io.open(p, encoding="utf-8").read()
    s2 = s
    for a, b in PAIRS:
        s2 = s2.replace(a, b)
    if s2 != s:
        shutil.copyfile(p, os.path.join(BAK, f + ".bak6"))
        io.open(p, "w", encoding="utf-8", newline="\n").write(s2)
        print("改", f)
print("done")
