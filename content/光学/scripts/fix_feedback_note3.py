# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

t = t.replace('**这就是累积放大**——：每跑一趟', '**这就是累积放大**——每跑一趟')
t = t.replace('（阈值与稳态功率见第 18 章）。\n**生活类比**', '（阈值与稳态功率见第 18 章）。\n\n**生活类比**')

io.open(p, 'w', encoding='utf-8').write(t)
print('fixed')
