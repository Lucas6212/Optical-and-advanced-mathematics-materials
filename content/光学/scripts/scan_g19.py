# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\19-附录-公式速查与模拟卷.md"
L = io.open(p, encoding="utf-8").read().split("\n")
for i, ln in enumerate(L, 1):
    if u"g_{\\text{th}}" in ln or u"g_0" in ln or u"增益系数" in ln:
        print(i, ln[:200])
