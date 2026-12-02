# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\18-连续激光器的运行特性-保姆级版.md"
L = io.open(p, encoding="utf-8").read().split("\n")
key = u"10^{-3}"
n = 0
for i, ln in enumerate(L, 1):
    if key in ln:
        print(i, ln[:150]); n += 1
print("count", n)
