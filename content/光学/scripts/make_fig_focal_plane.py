# -*- coding: utf-8 -*-
"""fig-15-baby-focal-plane.svg：15.5.4 A = 0 是焦面（与 15-7 的 B = 0 对照）。"""
import io

W, H = 720, 520
NAVY = '#1f3c88'
AMBER = '#b06a00'
TEAL = '#0f766e'
RED = '#a8322b'
INK = '#1c1c1e'
GRAY = '#5f6368'
AXIS = '#c9d2e6'
CARD = '#f1f4fa'

out = []


def t(x, y, s, size=12.5, fill=INK, anchor='start', weight='400'):
    out.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-weight="%s">%s</text>'
               % (x, y, size, fill, anchor, weight, s))


def line(x1, y1, x2, y2, stroke=NAVY, wd=1.6, dash=None, ms='ar15h', me='ar15h'):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    s1 = ' marker-start="url(#%s)"' % ms if ms else ''
    s2 = ' marker-end="url(#%s)"' % me if me else ''
    out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s%s%s/>'
               % (x1, y1, x2, y2, stroke, wd, d, s1, s2))


def lens(x, y0, y1):
    out.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="2"/>'
               % (x, y0, x + 9, (y0 + y1) / 2, x, y1, NAVY))
    out.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="2"/>'
               % (x, y0, x - 9, (y0 + y1) / 2, x, y1, NAVY))


def dot(x, y, c=AMBER, r=3.6):
    out.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>' % (x, y, r, c))


AX = 185            # 光轴
LX = 360            # 透镜
FX = 510            # 焦面（f = 150 px）
FY = AX             # 轴上焦点
GY = 225            # 另一方向的落点

# 光轴
line(46, AX, 690, AX, AXIS, 1.1, '6 4', None, None)
t(678, 166, '光轴', 11, GRAY, 'end')

# 焦面
line(FX, 120, FX, 300, TEAL, 1.8, None, None, None)
t(FX, 318, '焦面', 11.5, TEAL, 'middle')

# 透镜
lens(LX, 113, 257)
t(LX, 104, '薄透镜', 11, GRAY, 'middle')

# ① 同一方向（θ = 0）：三条平行于光轴
t(46, 116, '同一方向（θ = 0）', 11, NAVY, weight='700')
for yh in (130, 185, 240):
    line(70, yh, LX, yh, NAVY, 1.7, None, None, None)
    line(LX, yh, FX, FY, NAVY, 1.7)

# ② 另一方向（θ ≠ 0）：两条平行斜光，先起一段
t(200, 88, '另一方向（θ ≠ 0）', 11, AMBER, weight='700')
for yh, y_in in ((150, 107.3), (205, 162.3)):
    line(200, y_in, LX, yh, AMBER, 1.6, None, None, None)
    line(LX, yh, FX, GY, AMBER, 1.6)

dot(FX, FY, AMBER)
t(FX + 10, FY - 6, 'F', 12.5, AMBER, 'start', '700')
dot(FX, GY, RED)
t(FX + 10, GY + 16, 'G', 12.5, RED, 'start', '700')

# 落点偏移标注
line(556, FY, 556, GY, RED, 1.3, None, None, None)
t(568, (FY + GY) / 2 + 4, '落点平移 B·θ', 11, RED)

# f 长度条
line(LX, 330, FX, 330, GRAY, 1.2, None, 'ar15up', 'ar15up')
t((LX + FX) / 2, 324, 'f', 12.5, GRAY, 'middle', '700')

# 说明条
out.append('<rect x="46" y="400" width="628" height="100" rx="14" fill="%s"/>' % CARD)
t(64, 428, 'A = 0 → y′ = B θ：出射高度只由入射方向决定，与入射位置 y 无关', 12.5, INK)
t(64, 454, '同一方向的光全部聚到焦面上同一点（F）；方向变了，落点就平移（G）——这就是焦面，也叫傅里叶变换面', 12, INK)
t(64, 480, '对照：B = 0 是"位置 → 位置"（物点 → 像点，见上一张图）；A = 0 是"方向 → 位置"（频谱面）', 11.5, GRAY)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif" role="img" aria-label="焦面判据：系统矩阵的 A 元素为零时同一方向的光聚成一点、不同方向落到不同位置">
  <rect width="{W}" height="{H}" rx="16" fill="#FFFFFF"/>
  <defs>
    <marker id="ar15h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{NAVY}"/>
    </marker>
    <marker id="ar15up" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{GRAY}"/>
    </marker>
  </defs>
  <text x="30" y="42" font-size="18" font-weight="700" fill="{AMBER}">焦面：为什么是 A = 0</text>
  <text x="30" y="70" font-size="12.5" fill="{INK}">入射位置 y 不同、方向相同（蓝）→ 焦面上同一点 F；方向换一个（琥珀）→ 落点平移到 G</text>
''' + '\n'.join('  ' + s for s in out) + '\n</svg>\n'

io.open('E:/快速传输/839-波动光学与激光原理/figures/fig-15-baby-focal-plane.svg', 'w', encoding='utf-8').write(svg)
print('written, lines', svg.count('\n'))
