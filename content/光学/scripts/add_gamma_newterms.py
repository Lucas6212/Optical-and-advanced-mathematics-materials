# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

anchor = '| 自再现模（腔模） | 往返一次后形状不变、只差一个复常数的光场 | 第 2 部分 |'
new = anchor + '\n' + '\n'.join([
 '| 往返复本征值 $\\gamma$ | 往返一周后场乘上的复常数——“原样回来、只乘它” | 第 2 部分 |',
 '| 往返振幅因子 $\\lvert\\gamma\\rvert$ | 本征值的模：一周后振幅变成几倍，平方即功率因子 | 第 2 部分 |',
 '| 往返相移 $\\arg\\gamma$ | 本征值的相位：一周积累多少，谐振条件 $\\arg\\gamma=2\\pi q$ | 第 2 部分 |',
])
assert t.count(anchor) == 1
t = t.replace(anchor, new)
io.open(p, 'w', encoding='utf-8').write(t)
print('added rows')
