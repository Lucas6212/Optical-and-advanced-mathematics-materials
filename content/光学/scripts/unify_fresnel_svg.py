# -*- coding: utf-8 -*-
import io

p1 = 'figures/fig-16-baby-04.svg'
t = io.open(p1, encoding='utf-8').read()
t = t.replace('就是 N</text>', '就是 N_F</text>')
t = t.replace('>N = a² / (λL)</text>', '>N_F = a² / (λL)</text>')
io.open(p1, 'w', encoding='utf-8').write(t)

p2 = 'figures/fig-16-baby-fresnel-zones.svg'
t = io.open(p2, encoding='utf-8').read()
for a, b in [('带数就是 N。</text>', '带数就是 N_F。</text>'),
             ('共 N 个带：N = a²/(λL)', '共 N_F 个带：N_F = a²/(λL)'),
             ('读法：N 就是', '读法：N_F 就是'),
             ('N 远大于 1 时', 'N_F 远大于 1 时'),
             ('N 约等于 1', 'N_F 约等于 1'),
             ('N 远小于 1', 'N_F 远小于 1')]:
    print(t.count(a), '|', a)
    t = t.replace(a, b)
io.open(p2, 'w', encoding='utf-8').write(t)
