# -*- utf-8 -*-
import io, glob, os
d = r"E:\快速传输\839-波动光学与激光原理"
Q = u"\u9608\u503c\u589e\u76ca"
QK = Q + u"\u7cfb\u6570"
for f in sorted(glob.glob(os.path.join(d, "*.md"))):
    s = io.open(f, encoding="utf-8").read()
    a = s.count(Q)
    b = s.count(QK)
    c = s.count(QK + u"\u7cfb\u6570")
    if a:
        print(os.path.basename(f), "阈值增益", a, "其中带系数", b, "系系数", c)
