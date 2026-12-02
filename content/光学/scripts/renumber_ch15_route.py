# -*- utf-8 -*-
"""第 15 章路线图：15.k -> 15.k.1～15.k.N"""
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"
fn = "15-光线矩阵与高斯光束-保姆级版.md"
L = io.open(os.path.join(P, fn), encoding="utf-8").read().split("\n")
cnt = {1: 4, 2: 5, 3: 6, 4: 5, 5: 6, 6: 4, 7: 5, 8: 7, 9: 5}

for i, s in enumerate(L):
    if not s.startswith("|"):
        continue
    cells = s.strip().strip("|").split("|")
    if len(cells) != 4:
        continue
    if re.fullmatch(r"\s*\d\s*", cells[0]) and re.fullmatch(r"\s*15\.\d+\s*", cells[1]):
        k = int(cells[0])
        n = cnt.get(k)
        if n:
            cells[1] = " 15.%d.1～15.%d.%d " % (k, k, n)
            L[i] = "|" + "|".join(cells) + "|"
            print("改行", i + 1, L[i][:80])

io.open(os.path.join(P, fn), "w", encoding="utf-8", newline="\n").write("\n".join(L))
