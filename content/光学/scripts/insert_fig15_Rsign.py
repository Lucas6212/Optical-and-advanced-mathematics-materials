# -*- coding: utf-8 -*-
import io

p = '15-光线矩阵与高斯光束-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

anchor = '> **不要读成**：不是"光传播了多远"（那是 $z$），不是"光束半径"（那是 $w$），也不是 15.3.4 里球面镜的曲率半径 $R$（那是元件的属性，本节是光束的属性，同名不同义）。'

block = anchor + '''

![[fig-15-baby-Rsign.svg|700]]

*图 15-10　$R$ 的符号：等相位面是往外扩还是往里收。左：$R>0$——波前凸向 $+z$，曲率中心 $C$ 落在波前上游，光束在扩展；右：$R<0$——波前凹向 $+z$，球心落在下游，光束在会聚。$R$ 的正负只回答"曲率中心在哪一侧"，$|R|$ 才回答"弯多少"；束腰处 $R=\\infty$ 就是平面（见图 15-9 的中段）。*'''

assert t.count(anchor) == 1, t.count(anchor)
t = t.replace(anchor, block)

# 后续两图顺延
old_q = '*图 15-10　$q$ 参数与 ABCD 定律'
new_q = '*图 15-11　$q$ 参数与 ABCD 定律'
old_f = '*图 15-11　焦深'
new_f = '*图 15-12　焦深'
print(t.count(old_q), t.count(old_f))
t = t.replace(old_q, new_q).replace(old_f, new_f)

io.open(p, 'w', encoding='utf-8').write(t)
print('done')
