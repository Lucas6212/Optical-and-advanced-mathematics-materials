# -*- coding: utf-8 -*-
import io

p = 'figures/fig-14-baby-3v4.svg'
t = io.open(p, encoding='utf-8').read()
a = '<text x="458" y="300" fill="#b06a00" font-size="12">泵浦光</text>'
b = '<text x="458" y="332" fill="#b06a00" font-size="12">泵浦光</text>'
assert t.count(a) == 1
io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))
print('moved')
