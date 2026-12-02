# -*- utf-8 -*-
import io, os

P = r"E:\快速传输\839-波动光学与激光原理"
f = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
s = io.open(f, encoding="utf-8").read()

old = ("**① 三个系数只剩一个自由参数。** 两条关系把另外两个定死：知道 $A_{21}$（由寿命测出），"
       "$B_{21}$、$B_{12}$ 就都能算出来，真正要测的只有寿命。")
new = ("**① 两条关系，三个系数，其余两个系数可由一个已知系数得出。** 知道 $A_{21}$（由寿命测出），"
       "$B_{21}$、$B_{12}$ 就都能算出来，真正要测的只有寿命。")
assert s.count(old) == 1, "anchor not found"
s = s.replace(old, new)
io.open(f, "w", encoding="utf-8", newline="\n").write(s)

L = s.split("\n")
i = next(k for k, l in enumerate(L) if l.startswith("**① 两条关系"))
for k in range(i - 2, i + 5):
    print(k + 1, "|", L[k])
