# -*- coding: utf-8 -*-
import io

p = 'E:/快速传输/839-波动光学与激光原理/scripts/make_fig_laser.py'
s = io.open(p, encoding='utf-8').read()

# 焦深：色带不越过卡片底边；w₀′ 标注上移一点
old = "    b += '<rect x=\"%d\" y=\"176\" width=\"%d\" height=\"248\" fill=\"#e8edf7\" opacity=\"0.9\"/>\\n' % (zx - dz, 2 * dz)"
new = "    b += '<rect x=\"%d\" y=\"178\" width=\"%d\" height=\"204\" fill=\"#e8edf7\" opacity=\"0.9\"/>\\n' % (zx - dz, 2 * dz)"
assert old in s
s = s.replace(old, new)
old = "    b += t(zx - 8, zy - 28, 'w₀′', 12, '#b06a00', 'end', '700')"
new = "    b += t(zx - 12, zy - 34, 'w₀′', 12, '#b06a00', 'end', '700')"
assert old in s
s = s.replace(old, new)

# 频率牵引：梳齿先画、增益曲线后画（曲线压在梳齿上，更像真实叠加）
old = """    pts = []
    for k in range(0, 121):
        x = x0 + k * (x1 - x0) / 120.0
        pts.append('%.1f,%.1f' % (x, axy - peak / (1 + ((x - c0) / hw) ** 2)))
    b += path('M' + ' L'.join(pts), '#b06a00', 2.0)
    b += line(x0, axy, x1, axy, '#c9d2e6', 1.4)"""
new = """    for i in range(-4, 5):
        xm = c0 + i * 62
        if x0 + 12 < xm < x1 - 12:
            b += line(xm, axy, xm, 250, '#1f3c88', 1.6, None, 0.45)
    pts = []
    for k in range(0, 121):
        x = x0 + k * (x1 - x0) / 120.0
        pts.append('%.1f,%.1f' % (x, axy - peak / (1 + ((x - c0) / hw) ** 2)))
    b += path('M' + ' L'.join(pts), '#b06a00', 2.0)
    b += line(x0, axy, x1, axy, '#c9d2e6', 1.4)"""
assert old in s
s = s.replace(old, new)
old = """    for i in range(-4, 5):
        xm = c0 + i * 62
        if x0 + 12 < xm < x1 - 12:
            b += line(xm, axy, xm, 250, '#1f3c88', 1.6, None, 0.45)
    b += t(c0 + 62 + 6, 234, 'νq', 11.5, '#1f3c88', 'start', '700')"""
new = """    b += t(c0 + 62 + 6, 234, 'νq', 11.5, '#1f3c88', 'start', '700')"""
assert old in s
s = s.replace(old, new)

io.open(p, 'w', encoding='utf-8').write(s)
print('patched2')
