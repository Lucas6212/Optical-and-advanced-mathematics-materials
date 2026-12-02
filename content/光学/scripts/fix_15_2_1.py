# -*- coding: utf-8 -*-
import io

p = 'E:/快速传输/839-波动光学与激光原理/15-光线矩阵与高斯光束-保姆级版.md'
s = io.open(p, encoding='utf-8').read()
a = s.replace('$\\\\theta$', '$\\theta$').replace('$90^\\\\circ$', '$90^\\circ$')
io.open(p, 'w', encoding='utf-8').write(a)
print('changed', s != a, 'remaining double:', a.count('\\\\theta'), a.count('\\\\circ'))
