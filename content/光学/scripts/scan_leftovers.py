# -*- utf-8 -*-
import io, re, glob, os
d = r"E:\快速传输\839-波动光学与激光原理"
pat = re.compile(u"10\^\{-3\}\\ \\\\mathrm\{cm\^\{-1\}\}")
pat2 = re.compile(u"G\\\\text|G_0|\\$G\\$|G\\(\\\\nu\\)")
for f in sorted(glob.glob(os.path.join(d, "*-保姆级版.md"))):
    L = io.open(f, encoding="utf-8").read().split("\n")
    for i, ln in enumerate(L, 1):
        if pat.search(ln) or pat2.search(ln):
            print(os.path.basename(f), i, ln[:150])
