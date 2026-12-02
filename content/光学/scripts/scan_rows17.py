# -*- utf-8 -*-
import io, re
p = r"E:\快速传输\839-波动光学与激光原理\17-光场与物质的相互作用-保姆级版.md"
L = io.open(p, encoding="utf-8").read().split("\n")
for i, ln in enumerate(L, 1):
    if u"德尔塔 N" in ln or u"单程增益" in ln or ln.startswith(u"| $gl$") or ln.startswith(u"| $e^{gl}$"):
        print(i, ln)
