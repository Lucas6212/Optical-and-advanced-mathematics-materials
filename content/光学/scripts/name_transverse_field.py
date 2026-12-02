# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

pairs = [
 ('**一句话**：设腔里有一种横向光场分布，往返一次之后',
  '**一句话**：设腔里有一种**横向光场复振幅分布** $\\tilde E(x,y)$（横截面上场的复振幅：模=振幅、辐角=相位），往返一次之后'),
 ('横向光场分布（复振幅）', '**横向光场复振幅分布**：横截面上场的复振幅（模=振幅、辐角=相位）'),
]
for a, b in pairs:
    n = t.count(a)
    print(n, '|', a[:40])
    if n == 1:
        t = t.replace(a, b)

io.open(p, 'w', encoding='utf-8').write(t)
print('ok')
