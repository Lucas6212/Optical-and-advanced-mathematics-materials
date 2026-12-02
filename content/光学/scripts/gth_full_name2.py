# -*- utf-8 -*-
import io, glob, os
d = r"E:\快速传输\839-波动光学与激光原理"
Q = u"\u9608\u503c\u589e\u76ca"
QK = Q + u"\u7cfb\u6570"
skip = {u"\u672a\u547d\u540d.md", u"\u7269\u7406\u5149\u5b66_\u5168\u672c\u672f\u8bed\u4e0e\u7b26\u53f7.md"}
for f in sorted(glob.glob(os.path.join(d, "*.md"))):
    base = os.path.basename(f)
    if base in skip:
        continue
    s = io.open(f, encoding="utf-8").read()
    if s.count(Q) == 0:
        continue
    s = s.replace(QK, Q + "@@K")
    n = s.count(Q)
    s = s.replace(Q, QK)
    s = s.replace(Q + "@@K", QK)
    io.open(f, "w", encoding="utf-8").write(s)
    print(base, "补", n)
