# -*- utf-8 -*-
import io

f = r"E:\快速传输\839-波动光学与激光原理\14-激光概述与产生机理-保姆级版.md"
L = io.open(f, encoding="utf-8").read().split("\n")
n = 0
for i, s in enumerate(L):
    if "\tau" in s:
        pass
    if "\t" in s:
        n += s.count("\t")
        print("tab at", i + 1, "|", s[:120])
        L[i] = s.replace("\tau", "\\tau").replace("\t", "")
L2 = [s.replace("\tau", "\\tau") for s in L]
io.open(f, "w", encoding="utf-8", newline="\n").write("\n".join(L2))
print("tabs fixed:", n)
print(L2[379])
