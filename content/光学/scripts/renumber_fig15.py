# -*- coding: utf-8 -*-
import io

p = '15-光线矩阵与高斯光束-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

subs = [
    ('*图 15-10　$R$ 的符号：等相位面是往外扩还是往里收。',
     '*图 15-9　$R$ 的符号：等相位面是往外扩还是往里收。'),
    ('*图 15-9　高斯光束的传播。上下包络是双曲线',
     '*图 15-10　高斯光束的传播。上下包络是双曲线'),
    ('（见图 15-9 的中段）', '（见图 15-10 的中段）'),
]

for a, b in subs:
    print(t.count(a), '|', a[:38])
    t = t.replace(a, b)

io.open(p, 'w', encoding='utf-8').write(t)
print('ok')
