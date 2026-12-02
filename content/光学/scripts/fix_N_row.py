# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\14-激光概述与产生机理-保姆级版.md"
s = io.open(p, encoding="utf-8").read()
old = u"待在下/上能级的原子个数（每立方米）"
new = u"每立方米有多少个原子（不是“一共几个”）"
print("命中", s.count(old))
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8").write(s)
L = s.split("\n")
print(L[40])
