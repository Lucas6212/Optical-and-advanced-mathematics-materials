# -*- coding: utf-8 -*-
import io

p = 'figures/fig-15-baby-q.svg'
t = io.open(p, encoding='utf-8').read()

subs = [
    ('过系统 q′ = (Aq+B)/(Cq+D)', '过系统 q₂ = (Aq₁+B)/(Cq₁+D)'),
    ('q′ = (A·q + B) / (C·q + D)', 'q₂ = (A·q₁ + B) / (C·q₁ + D)'),
    ('高斯光束：q′ = 分式线性变换', '高斯光束：q₂ = 分式线性变换'),
    ('找新束腰：平移 q + d，令实部为零', '找新束腰：平移 q₂ + d，令实部为零'),
]

for a, b in subs:
    print(t.count(a), '|', a)
    t = t.replace(a, b)

io.open(p, 'w', encoding='utf-8').write(t)
print('left prime:', t.count('q′'))
