# -*- utf-8 -*-
import io, re, glob, os
d = r"E:\快速传输\839-波动光学与激光原理"
for f in [u"18-连续激光器的运行特性-保姆级版.md"]:
    L = io.open(os.path.join(d, f), encoding="utf-8").read().split("\n")
    for i, ln in enumerate(L, 1):
        if re.search(r"\}\\{10\\}", ln) or re.search(u"\\\\times10=0\\.056", ln):
            print(i, ln[:170])
