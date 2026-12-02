# -*- utf-8 -*-
import io, glob, os
d = r"E:\快速传输\839-波动光学与激光原理"
for f in sorted(glob.glob(os.path.join(d, "*.md"))):
    s = io.open(f, encoding="utf-8").read()
    if u"\\\\mathrm" in s:
        s = s.replace(u"\\\\mathrm", u"\\mathrm")
        io.open(f, "w", encoding="utf-8").write(s)
        print(os.path.basename(f), "已修正")
