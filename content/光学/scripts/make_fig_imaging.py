# -*- coding: utf-8 -*-
"""fig-15-baby-imaging.svg：15.5.2 成像判据 B = 0（配 A = 0 焦面对照）。"""
import io, math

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
OX = 110            # 物面
LX = 360            # 透镜
IX = 600            # 像面
PY = 132            # 物点高度
QY = 236            # 像点高度

# 光轴
line(46, AX, 690, AX, AXIS, 1.1, '6 4', None, None)
t(678, AX - 8, '光轴', 11, GRAY, 'end')

# 物面、像面
line(OX, 118, OX, 256, TEAL, 1.8, None, None, None)
line(IX, 118, IX, 256, TEAL, 1.8, None, None, None)
t(OX, 276, '物面', 11, TEAL, 'middle')
t(IX, 276, '像面', 11, TEAL, 'middle')

# 透镜
lens(LX, 113, 257)
t(LX, 104, '薄透镜', 11, GRAY, 'middle')

# 三条光线
for (yh, c) in ((118, NAVY), (185, TEAL), (250, AMBER)):
    line(OX, PY, LX, yh, c, 1.7, None, None, None)
    line(LX, yh, IX, QY, c, 1.7)

dot(OX, PY, AMBER)
dot(IX, QY, AMBER)

# y、y′ 竖虚线
line(OX, PY, OX, AX, GRAY, 1.1, '4 3', None, None)
t(OX - 10, PY + 14, 'y', 12.5, GRAY, 'end', '700')
line(IX, QY, IX, AX, GRAY, 1.1, '4 3', None, None)
t(IX + 12, QY - 6, 'y′', 12.5, GRAY, 'start', '700')

t(OX + 12, PY - 14, '物点', 11.5, AMBER)
t(IX + 12, QY + 26, '像点', 11.5, AMBER)

# s、s′ 长度条
line(OX, 296, LX, 296, GRAY, 1.2, None, 'ar15up', 'ar15up')
t((OX + LX) / 2, 290, 's', 12.5, GRAY, 'middle', '700')
line(LX, 296, IX, 296, GRAY, 1.2, None, 'ar15up', 'ar15up')
t((LX + IX) / 2, 290, 's′', 12.5, GRAY, 'middle', '700')

# ---------------- 两张对照卡 ----------------
out.append('<rect x="46" y="312" width="308" height="150" rx="14" fill="%s"/>' % CARD)
t(64, 338, 'B = 0　成像', 13.5, NAVY, weight='700')
t(64, 364, 'y′ = A y + B θ', 13, INK)
t(64, 386, 'B = 0 → y′ = A y，与方向 θ 无关', 12, INK)
t(64, 408, '一个物点 ⇒ 一个像点', 12, INK)
t(64, 430, 'β = A = − s′ / s（负号＝倒立）', 12, INK)
t(64, 452, '照相机、投影仪按这一条对焦', 11.5, GRAY)

out.append('<rect x="366" y="312" width="308" height="150" rx="14" fill="%s"/>' % CARD)
t(384, 338, 'A = 0　焦面', 13.5, RED, weight='700')
t(384, 364, 'y′ = A y + B θ', 13, INK)
t(384, 386, 'A = 0 → y′ = B θ，与位置 y 无关', 12, INK)
t(384, 408, '同一方向的光聚成一点', 12, INK)
t(384, 430, '不同方向落到不同位置', 12, INK)
t(384, 452, '4f 系统的频谱面就是这一条', 11.5, GRAY)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif" role="img" aria-label="成像判据：系统矩阵的 B 元素为零时物点发出的光线重新聚成一个像点">
  <rect width="{W}" height="{H}" rx="16" fill="#FFFFFF"/>
  <defs>
    <marker id="ar15h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{NAVY}"/>
    </marker>
    <marker id="ar15up" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{GRAY}"/>
    </marker>
  </defs>
  <text x="30" y="42" font-size="18" font-weight="700" fill="{AMBER}">成像判据：为什么只是 B = 0</text>
  <text x="30" y="70" font-size="12.5" fill="{INK}">同一物点（高度 y）发出三条方向不同的光线（三色），出射后都落到像面上同一点（高度 y′）</text>
''' + '\n'.join('  ' + s for s in out) + '\n</svg>\n'
io.open('E:/快速传输/839-波动光学与激光原理/figures/fig-15-baby-imaging.svg', 'w', encoding='utf-8').write(svg)
print('written, lines', svg.count('\n'))
