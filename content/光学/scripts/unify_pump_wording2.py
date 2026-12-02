# -*- coding: utf-8 -*-
import io

p = '18-连续激光器的运行特性-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

pairs = [
    ('阈值反转与阈值泵浦', '阈值反转与阈值泵浦功率', 2),
    ('泵浦能给的上限', '泵浦功率能给的上限', 2),
    ('泵浦是"进"', '泵浦过程是"进"', 1),
    ('下标 p 泵浦、th 阈值', '下标 p 取自 pump（泵浦）、th 阈值', 1),
]
for a, b, n in pairs:
    got = t.count(a)
    print(n, got, '|', a)
    t = t.replace(a, b)

io.open(p, 'w', encoding='utf-8').write(t)
print('ok')
