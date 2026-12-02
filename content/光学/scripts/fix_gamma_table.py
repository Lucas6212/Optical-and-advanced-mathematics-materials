# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

pairs = [
 ('| $\\lvert\\gamma\\rvert$ | 念"gamma 的模" | 往返一次的振幅留存比例 | 无量纲 |',
  '| $\\lvert\\gamma\\rvert$ | 念"gamma 的模" | 往返一次的振幅因子（$<1$ 有损耗、$=1$ 阈值、$>1$ 有净增益） | 无量纲 |'),
 ('复常数：往返一次后模场剩下的"倍数 + 相位"',
  '复常数：往返一次后模场乘上的"倍数（可增可减）+ 相位"'),
]
for a, b in pairs:
    n = t.count(a)
    print(n, '|', a[:45])
    t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)
print('ok')
