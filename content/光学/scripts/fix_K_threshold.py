# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\14-激光概述与产生机理-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

old = u"""**起振条件**：$K\\ge1$（不衰减才能自持）。两边取对数：

$$\\ln(R_1R_2)+2(g-\\alpha)L\\ge0$$
"""
new = u"""**起振条件**：$K>1$——每往返一趟都有净赚，光强才能从腔内噪声（自发辐射）长起来，这就叫起振。三种情形要分清：

- $K>1$：**能起振**，光强逐趟增大，直到增益被消耗到账本刚好平（18 章饱和）；
- $K=1$：**不赚不赔**，是**阈值**——有光就维持原样、不会长大，没光就一直没光，所以它只是临界点，不是"能用"的状态；
- $K<1$：**衰减**，光走几趟就熄掉。

下面把 $K=1$ 这个临界点写成增益的判据：$K\\ge1$ 等价于
"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)

old2 = u"""$$g\\ge\\alpha+\\frac{1}{2L}\\ln\\frac{1}{R_1R_2}\\qquad\\text{（原文 14-10）}$$
"""
new2 = u"""$$g\\ge\\alpha+\\frac{1}{2L}\\ln\\frac{1}{R_1R_2}\\qquad\\text{（原文 14-10）}$$

这条里**等号处就是阈值** $g_{\\text{th}}$（$K$ 恰好为 $1$），真正振荡要略大于它——所以阈值公式习惯写 $\\ge$、起振判断必须写 $>$。
"""
assert s.count(old2) == 1, s.count(old2)
s = s.replace(old2, new2)

io.open(p, "w", encoding="utf-8").write(s)
L = s.split("\n")
i = [k for k, x in enumerate(L) if u"**起振条件**：" in x][0]
for k in range(i - 2, i + 20):
    print(L[k][:160])
