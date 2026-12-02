# -*- utf-8 -*-
import io, glob, os, re
d = r"E:\快速传输\839-波动光学与激光原理"
files = sorted(glob.glob(os.path.join(d, "*-保姆级版.md")))
Q = u"\u9608\u503c\u589e\u76ca"          # 阈值增益
QK = Q + u"\u7cfb\u6570"                  # 阈值增益系数
SKIP = u"\u7269\u7406\u5149\u5b66_\u5168\u672c\u672f\u8bed\u4e0e\u7b26\u53f7.md"
total = 0
for f in files:
    s = io.open(f, encoding="utf-8").read()
    before = s.count(Q)
    if before == 0:
        continue
    s = s.replace(QK, Q + "@@K")
    n = s.count(Q)
    s = s.replace(Q, QK)
    s = s.replace(Q + "@@K", QK)
    after = s.count(QK)
    io.open(f, "w", encoding="utf-8").write(s)
    print(os.path.basename(f), "原", before, "-> 现有", after)
    total += n
print("补全处数", total)
