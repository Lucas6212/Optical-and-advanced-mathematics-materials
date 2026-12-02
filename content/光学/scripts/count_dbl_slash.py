# -*- utf-8 -*-
import io, glob, os
d = r"E:\快速传输\839-波动光学与激光原理"
for f in sorted(glob.glob(os.path.join(d, "*.md"))):
    s = io.open(f, encoding="utf-8").read()
    db = s.count(u"\\\\mathrm")
    sg = s.count(u"\\mathrm")
    if db:
        print(os.path.basename(f), "双反斜杠", db, "总计单斜杠串", sg)
