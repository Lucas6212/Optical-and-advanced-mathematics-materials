# -*- utf-8 -*-
import io, re, glob, os
d = r"E:\快速传输\839-波动光学与激光原理"
for f in sorted(glob.glob(os.path.join(d, "*-保姆级版.md"))):
    L = io.open(f, encoding="utf-8").read().split("\n")
    hits = [(i, ln) for i, ln in enumerate(L, 1)
            if re.search(r"5\.6\\times10\^\{-3\}\\\\ \\mathrm\{cm", ln)
            or re.search(r"\\mathrm\{cm\^\{-1\}\}", ln) and (u"增益" in ln or u"g_{" in ln or u"$g$" in ln)]
    if hits:
        print("=====", os.path.basename(f))
        for i, ln in hits:
            print(i, ln[:160])
