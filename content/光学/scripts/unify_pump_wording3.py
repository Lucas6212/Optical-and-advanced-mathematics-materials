# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()
pairs = [
 ('与增益介质、泵浦并列', '与增益介质、泵浦源并列', 4),
 ('与增益介质、泵浦无关', '与增益介质、泵浦源无关', 1),
]
for a, b, n in pairs:
    got = t.count(a)
    print(got, 'expected', n, '|', a)
    t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)

p2 = 'figures/fig-18-baby-power.svg'
s = io.open(p2, encoding='utf-8').read()
a = '泵浦超出阈值的部分'
b = '泵浦功率超出阈值的部分'
print(s.count(a))
s = s.replace(a, b)
io.open(p2, 'w', encoding='utf-8').write(s)
print('ok')
