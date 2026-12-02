# -*- utf-8 -*-
import io

p = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
L = io.open(p, encoding="utf-8").read().split("\n")
out = []
hit = False
for s in L:
    if s.startswith("- **补定义：透射率"):
        s = ("- **补定义：透射率（2026-11-21）**：第 5 章原只有“透射系数 $t$”（振幅比）与“反射率 $R$”两条定义框，"
             "“透射率 $T$”用了 25 处却没定义。在 5.4.1 式 (5-8) 前补定义框，写清“功率比 + $n$ 因子 + 截面积余弦 + $R+T=1$ 只在无吸收时成立”；"
             "同时统一口径：振幅量一律叫“系数”（原文旧称“振幅反射率”“振幅透射率”，共 12 处，改称反射系数／透射系数），"
             "能量量一律叫“率”（旧称“能量透射率”改称透射率）。全书定义数 160→161。")
        hit = True
    out.append(s)
assert hit
io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("ok")
