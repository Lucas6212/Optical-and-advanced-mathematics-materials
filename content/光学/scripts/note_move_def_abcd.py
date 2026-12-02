# -*- coding: utf-8 -*-
"""修订说明补一条：定义框“光线矩阵的四个元素”迁到 15.3.1。"""
import io

p = 'E:/快速传输/839-波动光学与激光原理/术语与符号统一-修订说明.md'
txt = io.open(p, encoding='utf-8').read()
head = '## 二、符号改动明细（按章）\n'
entry = ('- **定义框迁移：光线矩阵的四个元素（2026-11-23）**：「定义：光线矩阵的四个元素」原在 15.0.2 分工表之后，'
         '按“定义框放首次具体介绍处”的口径改放到 **15.3.1**（通式 $y_2=Ay_1+B\\theta_1$、$\\theta_2=Cy_1+D\\theta_1$ 与“把 $A,B,C,D$ 填对、乘对”一句之后）。'
         '15.0.2 保留分工表、口诀、类比与自检，框内文字一字未改（其回指 15.2.2 符号约定、15.5.2 成像判据、15.3.3／15.3.4 均仍成立）。定义数不变（175）。\n')
if head not in txt:
    raise SystemExit('heading not found')
txt = txt.replace(head, head + entry, 1)
io.open(p, 'w', encoding='utf-8').write(txt)
print('ok')
