import io
p = 'E:/快速传输/839-波动光学与激光原理/scripts/make_cavtypes.py'
t = io.open(p, encoding='utf-8').read()

# 1) 共焦腔补两枚空心圈：两片镜各自的曲率中心落在对面镜顶点
a = """    if name == '对称共焦腔':
        parts.append('  <circle cx="360" cy="%d" r="4.5" fill="#1f3c88"/>' % yc)
        parts.append('  <text x="370" y="%d" font-family="%s" font-size="10.5" fill="#1f3c88">%s</text>' % (yc - 4, F, note))"""
b = """    if name == '对称共焦腔':
        parts.append('  <circle cx="225" cy="%d" r="4" fill="#FFFFFF" stroke="#1f3c88" stroke-width="1.6"/>' % yc)
        parts.append('  <circle cx="495" cy="%d" r="4" fill="#FFFFFF" stroke="#1f3c88" stroke-width="1.6"/>' % yc)
        parts.append('  <text x="204" y="%d" font-family="%s" font-size="10.5" text-anchor="end" fill="#1f3c88">C₁</text>' % (yc + 4, F))
        parts.append('  <text x="516" y="%d" font-family="%s" font-size="10.5" fill="#1f3c88">C₂</text>' % (yc + 4, F))
        parts.append('  <circle cx="360" cy="%d" r="4.5" fill="#1f3c88"/>' % yc)
        parts.append('  <text x="370" y="%d" font-family="%s" font-size="10.5" fill="#1f3c88">%s</text>' % (yc - 4, F, note))"""
assert t.count(a) == 1
t = t.replace(a, b)

# 2) 图下注：区分实心与空心
a2 = '灰虚线 = 腔轴；金线 = 镜面；蓝点 = 曲率中心 / 焦点。镜面弯曲为看清已夸张放大（真实弧高只有毫米级）'
b2 = '灰虚线 = 腔轴；金线 = 镜面；实心蓝点 = 焦点或重合的曲率中心；空心圈 = 共焦腔两片镜各自的曲率中心（各落在对面镜顶点）。镜面弯曲为看清已夸张放大'
assert t.count(a2) == 1
t = t.replace(a2, b2)

io.open(p, 'w', encoding='utf-8').write(t)
print('patched')
