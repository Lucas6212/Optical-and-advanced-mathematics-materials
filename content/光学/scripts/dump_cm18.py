# -*- utf-8 -*-
import io, re
p = r"E:\快速传输\839-波动光学与激光原理\18-连续激光器的运行特性-保姆级版.md"
L = io.open(p, encoding="utf-8").read().split("\n")
print("total", len(L))
for i, ln in enumerate(L, 1):
    if "cm" in ln:
        print(i, "|", ln)
