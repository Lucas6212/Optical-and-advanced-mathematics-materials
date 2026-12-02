# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()
a = '往返一次的振幅因子（$<1$ 有损耗、$=1$ 阈值、$>1$ 有净增益）'
b = '**往返振幅因子**（$<1$ 有损耗、$=1$ 阈值、$>1$ 有净增益）'
print(t.count(a))
t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)
print('ok')
