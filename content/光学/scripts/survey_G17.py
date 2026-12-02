# -*- utf-8 -*-
import io, re
p = r"E:\快速传输\839-波动光学与激光原理\17-光场与物质的相互作用-保姆级版.md"
L = io.open(p, encoding="utf-8").read().split("\n")
pat = re.compile(r"(?<![A-Za-z\\])G")
for i, ln in enumerate(L, 1):
    if pat.search(ln):
        print(i, "|", ln.strip()[:170])
