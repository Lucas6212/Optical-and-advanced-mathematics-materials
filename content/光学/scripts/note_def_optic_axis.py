# -*- coding: utf-8 -*-
"""修订说明补一条：定义：几何光轴（15.2.1），并解 13 章同名冲突。"""
import io

p = 'E:/快速传输/839-波动光学与激光原理/术语与符号统一-修订说明.md'
txt = io.open(p, encoding='utf-8').read()
head = '## 二、符号改动明细（按章）\n'
entry = ('- **补定义：几何光轴（geometric optical axis）（2026-11-23）**：15 章从符号表起就用“光轴”（$y$、$\\theta$、$w$、$R$ 全以它为基准），'
         '但全书唯一的“光轴”定义在 13 章，指的是**晶体光轴**（o 光与 e 光速度相等的那个方向），与 15 章要指的“系统对称轴”同名不同义。'
         '处理：① 15.2.1 首次出现处补定义框，标题作「定义：几何光轴（geometric optical axis）」，三层写清——对称轴的定义（球心与顶点共线、绕它旋转对称、是**一条直线**不是方向）、'
         '对高斯光束即腰心连线（$w(z)$／$R(z)$／$\\theta_0$ 与 $(y,\\theta)$ 都从它量起）、对透镜组与谐振腔由光心球心连线确定（偏心倾斜即失效）；'
         '末条辨析 13 章晶体光轴；② 13 章原定义框补一条回指，注明与 15 章几何光轴同名不同义。'
         '③ `scripts/_defs/registry.json` 登记“几何光轴”至 15 章（未复用“光轴”键，避免与 13 章同名冲突）。定义数 174→175。\n')
if head not in txt:
    raise SystemExit('heading not found')
txt = txt.replace(head, head + entry, 1)
io.open(p, 'w', encoding='utf-8').write(txt)
print('ok')
