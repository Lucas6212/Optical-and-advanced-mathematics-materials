# -*- utf-8 -*-
import io, re, glob, os
d = r"E:\快速传输\839-波动光学与激光原理"
for f in [u"19-附录-公式速查与模拟卷.md", u"14-激光概述与产生机理-保姆级版.md", u"17-光场与物质的相互作用-保姆级版.md"]:
    L = io.open(os.path.join(d, f), encoding="utf-8").read().split("\n")
    print("=====", f)
    for i, ln in enumerate(L, 1):
        if re.search(r"g_\{?\\?text\{?th\}?\}?", ln) and u"cm" in ln:
            print(i, ln[:170])
        elif u"增益系数" in ln and u"cm" in ln:
            print(i, ln[:170])
