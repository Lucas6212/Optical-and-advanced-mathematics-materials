# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

# 1) 图 16-2～16-7 顺延为 16-3～16-8
for n in range(7, 1, -1):
    t = t.replace('*图 16-%d　' % n, '*图 16-%d　' % (n + 1))

# 2) 在 16.0.7 生活类比之后、结论之前插入新图
anchor = '**生活类比**：数台阶。从一面镜子看另一面，中间能塞下几个"半波长台阶"；台阶越多，最边上那点"零头"越不算事，衍射（光在边缘被切）的影响就越小。\n\n**结论（本章反复用）**：'

fig = ('![[fig-16-baby-fresnel-zones.svg|700]]\n\n'
       '*图 16-2　菲涅耳数在数什么。左：从镜 1 中心 $P$ 出发，到镜 2 中心与到镜 2 边缘的光程只差 $\\Delta\\approx a^2/(2L)$，'
       '所以边缘光线比中心光线"晚到"一点点。右：把这点光程差按半个波长一份切开，镜 2 上就分成若干个同心环带（半波带）；'
       '镜面能截住几个带，就是菲涅耳数 $N=a^2/(\\lambda L)$。带数越多，最外那圈零头越不算事，衍射损耗越小。*\n\n'
       '**结论（本章反复用）**：')

assert t.count(anchor) == 1, t.count(anchor)
t = t.replace(anchor, fig)
io.open(p, 'w', encoding='utf-8').write(t)

import re
for i, l in enumerate(t.splitlines()):
    if re.match(r'^\*图 16-', l):
        print(i + 1, l[:60])
