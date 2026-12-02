# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
L = io.open(p, encoding="utf-8").read().split("\n")
for i, ln in enumerate(L, 1):
    if u"\\\\mathrm" in ln:
        print(i, ln[:200])
    if u"阈值增益" in ln and u"阈值增益系数" not in ln:
        print(i, "|", ln[:200])
