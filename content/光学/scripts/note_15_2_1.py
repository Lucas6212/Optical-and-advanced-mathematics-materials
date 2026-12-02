# -*- coding: utf-8 -*-
"""修订说明补一条：15.2.1 补“近乎平行、并不重合”的误解澄清。"""
import io

p = 'E:/快速传输/839-波动光学与激光原理/术语与符号统一-修订说明.md'
txt = io.open(p, encoding='utf-8').read()
head = '## 二、符号改动明细（按章）\n'
entry = ('- **补澄清：15.2.1 光线与光轴的关系（2026-11-23）**：原文只说“光线与参考面交于一点、$\\theta$ 是与光轴的夹角”，'
         '易被读成“光线与光轴平行/重合，怎么还有夹角”。补一段“先消掉一个误解”：'
         '① $y$ 与 $\\theta$ 量的不是同一件事（$y$ 是到轴的距离，$\\theta$ 是与**光轴**的夹角，不是与参考面的夹角——后者近轴时接近 $90^\\circ$）；'
         '② 光线与光轴是“近乎平行、并不重合”，$\\theta$ 是偏离平行的那一点点，很小但不为零；'
         '③ $\\theta=0$ 只是特例，此时 $y$ 随 $z$ 不变、光不聚不散，没有像也没有焦面。正文其余表述未动。\n')
if head not in txt:
    raise SystemExit('heading not found')
txt = txt.replace(head, head + entry, 1)
io.open(p, 'w', encoding='utf-8').write(txt)
print('ok')
