import io
p = 'E:/快速传输/839-波动光学与激光原理/scripts/make_cavtypes.py'
t = io.open(p, encoding='utf-8').read()

old = """        parts.append('  <circle cx="225" cy="%d" r="4" fill="#FFFFFF" stroke="#1f3c88" stroke-width="1.6"/>' % yc)
        parts.append('  <circle cx="495" cy="%d" r="4" fill="#FFFFFF" stroke="#1f3c88" stroke-width="1.6"/>' % yc)
        parts.append('  <text x="204" y="%d" font-family="%s" font-size="10.5" text-anchor="end" fill="#1f3c88">C₁</text>' % (yc + 4, F))
        parts.append('  <text x="516" y="%d" font-family="%s" font-size="10.5" fill="#1f3c88">C₂</text>' % (yc + 4, F))"""
new = """        parts.append('  <circle cx="215" cy="%d" r="4" fill="#FFFFFF" stroke="#1f3c88" stroke-width="1.6"/>' % yc)
        parts.append('  <circle cx="505" cy="%d" r="4" fill="#FFFFFF" stroke="#1f3c88" stroke-width="1.6"/>' % yc)
        parts.append('  <text x="205" y="%d" font-family="%s" font-size="10.5" text-anchor="end" fill="#1f3c88">C₂</text>' % (yc + 4, F))
        parts.append('  <text x="515" y="%d" font-family="%s" font-size="10.5" fill="#1f3c88">C₁</text>' % (yc + 4, F))"""
assert t.count(old) == 1
io.open(p, 'w', encoding='utf-8').write(t.replace(old, new))
print('patched')
