# -*- utf-8 -*-
import io, re, glob, os
d = r"E:\快速传输\839-波动光学与激光原理"
for f in sorted(glob.glob(os.path.join(d, "*-保姆级版.md"))):
    L = io.open(f, encoding="utf-8").read().split("\n")
    for i, ln in enumerate(L, 1):
        if re.search(u"g_0\\(\\\\nu\\)|g_\\{?0\\}?\\(\\\\nu\\)|g=\\\\frac\\{g_0", ln):
            print(os.path.basename(f), i, ln[:160])
