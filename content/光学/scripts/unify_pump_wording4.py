# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()
a = '增益介质、泵浦并列'
b = '增益介质、泵浦源并列'
print('count', t.count(a))
t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)
