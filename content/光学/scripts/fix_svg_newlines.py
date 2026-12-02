# -*- coding: utf-8 -*-
"""修复上一步 PowerShell -NoNewline 造成的换行丢失：从备份恢复后用 Python 重做。"""
import io, shutil, os

root = 'E:/快速传输/839-波动光学与激光原理'
fig = os.path.join(root, 'figures')
bak = os.path.join(root, 'scripts', '_backup18', 'figures')

for fn in ('fig-04-03.svg', 'fig-04-baby-sphere.svg'):
    shutil.copy(os.path.join(bak, fn), os.path.join(fig, fn))

p = os.path.join(fig, 'fig-04-03.svg')
t = io.open(p, encoding='utf-8').read()
pairs = [
    ('球面波与傍轴近似：远处的波面看起来几乎是平的', '球面波与近轴近似：远处的等相位面几乎是平的'),
    ('>这一段波面</text>', '>这一段等相位面</text>'),
    ('球面波源于点光源 S：波面是同心球面，振幅随距离按 1/r 衰减',
     '球面波源于点光源 S：等相位面是同心球面，振幅随距离按 1/r 衰减'),
    ('viewBox="0 0 640 350" width="640" height="350"', 'viewBox="0 0 640 380" width="640" height="380"'),
    ('<text x="320" y="325" text-anchor="middle" font-family="Microsoft YaHei, PingFang SC, SimSun, sans-serif" font-size="12.5" fill="#5f6368">球面波源于点光源',
     '<text x="320" y="362" text-anchor="middle" font-family="Microsoft YaHei, PingFang SC, SimSun, sans-serif" font-size="12.5" fill="#5f6368">球面波源于点光源'),
]
for old, new in pairs:
    if old not in t:
        print('未命中:', old[:30])
    t = t.replace(old, new)
io.open(p, 'w', encoding='utf-8').write(t)

p2 = os.path.join(fig, 'fig-04-baby-sphere.svg')
t2 = io.open(p2, encoding='utf-8').read()
print('baby-sphere 傍轴', t2.count('傍轴'))
t2 = t2.replace('傍轴', '近轴')
io.open(p2, 'w', encoding='utf-8').write(t2)

for fn in ('fig-04-03.svg', 'fig-04-baby-sphere.svg'):
    tt = io.open(os.path.join(fig, fn), encoding='utf-8').read()
    print(fn, '行数', tt.count('\n'), '傍轴', tt.count('傍轴'), '波面', tt.count('波面'), '波前', tt.count('波前'))
