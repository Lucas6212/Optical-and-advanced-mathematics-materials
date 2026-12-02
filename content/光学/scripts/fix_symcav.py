import io
p = 'E:/快速传输/839-波动光学与激光原理/scripts/make_symcav.py'
t = io.open(p, encoding='utf-8').read()

old = """# 瑞利长度 z_R：从束腰到 +z_R
xr = XC + ZR
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#a8322b" stroke-width="1.6"/>' % (xr, YC - wid(xr) - 4, xr, YC - wid(xr) + 4))
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#a8322b" stroke-width="1.6"/>' % (XC, YC - W0 - 4, XC, YC - W0 + 4))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" fill="#a8322b">z_R</text>' % (XC + 26, YC - W0 - 5, F))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10.5" fill="#a8322b">此处 w = √2 w₀</text>' % (xr + 6, YC - wid(xr) - 3, F))"""

new = """# 镜面光斑 w₁ 的引线
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1f3c88" stroke-width="1.2"/>' % (XM1 + 16, YC - w1, XM1 + 11, YC - w1))

# 瑞利长度 z_R：从束腰到 +z_R 的尺寸线
xr = XC + ZR
yd = YC + 34
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#a8322b" stroke-width="1.4"/>' % (XC, yd, xr, yd))
for xx in (XC, xr):
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#a8322b" stroke-width="1.4"/>' % (xx, yd - 5, xx, yd + 5))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" fill="#a8322b">z_R</text>' % ((XC + xr) / 2 - 8, yd + 17, F))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10.5" fill="#a8322b">此处 w = √2 w₀</text>' % (xr - 4, yd + 17, F))
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#a8322b" stroke-width="1" stroke-dasharray="4 4"/>' % (xr, YC, xr, yd - 5))"""

assert t.count(old) == 1
t = t.replace(old, new)

# w₁ 标注左移，避免压到镜面
old2 = """P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" text-anchor="end" fill="#1f3c88">w₁</text>' % (XM1 - 6, YC - w1 - 4, F))"""
new2 = """P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" text-anchor="end" fill="#1f3c88">w₁</text>' % (XM1 - 12, YC - w1 + 4, F))"""
assert t.count(old2) == 1
t = t.replace(old2, new2)

io.open(p, 'w', encoding='utf-8').write(t)
print('patched')
