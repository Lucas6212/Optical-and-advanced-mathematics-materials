# -*- utf-8 -*-
import io, os

P = r"E:\快速传输\839-波动光学与激光原理"
for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本"):
        continue
    L = io.open(os.path.join(P, f), encoding="utf-8").read().split("\n")
    for i, s in enumerate(L):
        if "定义：自发辐射" in s:
            print("==== %s %d ====" % (f, i + 1))
            for j in range(i, min(len(L), i + 10)):
                print(j + 1, "|", L[j])
