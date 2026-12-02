# -*- utf-8 -*-
"""把表示 k=2π/λ 的「波数」统一改称「角波数」。
跳过：光谱学意义的波数（ν̃=1/λ）、「数波数」这一类计数说法、德语词源句（单独改）。
"""
import io, os, re, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup4")
os.makedirs(BAK, exist_ok=True)

SKIP_MARKS = ("数波数", "含波数", "折成波数", "光谱学中的", "Wellenzahl", "cm^{-1}}")

for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本"):
        continue
    p = os.path.join(P, f)
    L = io.open(p, encoding="utf-8").read().split("\n")
    n = 0
    out = []
    for s in L:
        if "波数" in s and not any(k in s for k in SKIP_MARKS):
            s2 = s.replace("角波数", "波数").replace("波数", "角波数")
            if s2 != s:
                n += s2.count("角波数") - s.count("角波数")
                s = s2
        out.append(s)
    if n:
        shutil.copyfile(p, os.path.join(BAK, f + ".bak4"))
        io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out))
        print("%s  改 %d" % (f, n))
