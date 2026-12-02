# -*- utf-8 -*-
import io, os, re

ROOT = r"E:\快速传输\839-波动光学与激光原理"
SKIP = {"术语与符号统一-修订说明.md", "_保姆级教材编写标准.md", "物理光学_全本术语与符号.md", "未命名.md"}
A = "\u2297A"   # 已有 粒子数密度
B = "\u2297B"   # 已有 粒子数反转
C = "\u2297C"   # 反转粒子数 → 反转粒子数密度
E = "\u2297E"   # 粒子数 → 粒子数密度

files = [f for f in os.listdir(ROOT) if f.endswith(".md") and f not in SKIP]
for f in files:
    p = os.path.join(ROOT, f)
    s = io.open(p, encoding="utf-8").read()
    o = s
    s = s.replace("粒子数密度", A).replace("粒子数反转", B)
    n_dn = s.count("反转粒子数")
    s = s.replace("反转粒子数", C)
    n_pl = s.count("粒子数")
    s = s.replace("粒子数", E)
    s = s.replace(A, "粒子数密度").replace(B, "粒子数反转")
    s = s.replace(C, "反转粒子数密度").replace(E, "粒子数密度")
    if s != o:
        io.open(p, "w", encoding="utf-8").write(s)
        print(f, "反转粒子数改:", n_dn, " 其余粒子数改:", n_pl)

bad = 0
for f in files:
    s = io.open(os.path.join(ROOT, f), encoding="utf-8").read()
    for m in re.finditer(r"粒子数密度密度|反转粒子数密度反转|粒子数反转密度", s):
        print("BAD", f, m.group(0))
        bad += 1
print("坏词数:", bad)
