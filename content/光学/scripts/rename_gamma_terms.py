# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

pairs = [
 ('| $\\gamma$            | 念"gamma"       | 复常数：往返一次后模场乘上的"倍数（可增可减）+ 相位"                          | 无量纲                        | 希腊字母',
  '| $\\gamma$            | 念"gamma"（希腊字母） | **往返复本征值**（round-trip complex eigenvalue）：往返一周后场乘上的复常数，倍数可增可减            | 无量纲                        | 希腊字母'),

 ('只被乘上一个复常数 $\\gamma$（念"gamma"，希腊字母，管"剩多少 + 相位转多少"）',
  '只被乘上一个复常数 $\\gamma$——正名是**往返复本征值**（round-trip complex eigenvalue，念"gamma"，希腊字母；模管"剩多少"，相移管"相位转多少"）'),

 ('- $\\arg\\gamma$（辐角，即"相位"）：往返一次相位积累多少——它管**谐振频率**。',
  '- $\\arg\\gamma$（**往返相移**，数学上叫辐角）：往返一周积累的相位——它管**谐振频率**；谐振条件就是 $\\arg\\gamma=2\\pi q$（或写作 $0\\bmod 2\\pi$）。'),

 ('| $\\gamma$             | 念"gamma"（希腊字母）  | 往返一次的复常数（剩多少 + 相位转多少）                 | 无量纲                      |',
  '| $\\gamma$             | 念"gamma"（希腊字母）  | **往返复本征值**：往返一周后场乘上的复常数（模管剩多少、相移管转多少）   | 无量纲                      |'),

 ('| $\\lvert\\gamma\\rvert$ | 念"gamma 的模" | 往返一次的振幅因子（$<1$ 有损耗、$=1$ 阈值、$>1$ 有净增益） | 无量纲 |',
  '| $\\lvert\\gamma\\rvert$ | 念"gamma 的模" | **往返振幅因子**（$<1$ 有损耗、$=1$ 阈值、$>1$ 有净增益） | 无量纲 |'),

 ('| $\\arg\\gamma$         | 念"gamma 的辐角"    | 往返一次的相位积累                             | $\\mathrm{rad}$           |',
  '| $\\arg\\gamma$         | 念"gamma 的往返相移" | **往返相移**：一周积累的相位（数学上叫辐角）            | $\\mathrm{rad}$           |'),
]

for a, b in pairs:
    n = t.count(a)
    print(n, '|', a[:38])
    if n == 1:
        t = t.replace(a, b)

io.open(p, 'w', encoding='utf-8').write(t)
print('done')
