# -*- coding: utf-8 -*-
"""fig-15-baby-hyperbola.svg：光束外形为什么是喇叭口（双曲线包络 + 远场渐近线）。"""
import io, math

W, H = 720, 520
NAVY = '#1f3c88'
AMBER = '#b06a00'
TEAL = '#0f766e'
INK = '#1c1c1e'
GRAY = '#5f6368'
AXIS = '#c9d2e6'
CARD = '#f1f4fa'
CARD2 = '#e8edf7'

out = []


def t(x, y, s, size=12.5, fill=INK, anchor='start', weight='400'):
    out.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-weight="%s">%s</text>'
               % (x, y, size, fill, anchor, weight, s))


def card(x, y, w, h, fill=CARD):
    out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="14" fill="%s"/>' % (x, y, w, h, fill))


def line(x1, y1, x2, y2, stroke=AXIS, wd=1.2, dash=None, marker=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    m = ' marker-end="url(#%s)"' % marker if marker else ''
    out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s%s/>'
               % (x1, y1, x2, y2, stroke, wd, d, m))


CX, CY = 262, 278
PXZR = 50.0
PW0 = 40.0
ZS = 2.6


def wfun(zr):
    return math.sqrt(1 + zr * zr)


def px(zr, wr):
    return CX + PXZR * zr, CY - PW0 * wr


up, lo = [], []
for i in range(121):
    zr = -ZS + 2 * ZS * i / 120
    wr = wfun(zr)
    up.append('%.1f,%.1f' % px(zr, wr))
    lo.append('%.1f,%.1f' % px(zr, -wr))
out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.2"/>' % (' '.join(up), NAVY))
out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.2"/>' % (' '.join(lo), NAVY))

for sgn in (1, -1):
    x1, y1 = px(-ZS, sgn * ZS)
    x2, y2 = px(ZS, sgn * ZS)
    line(x1, y1, x2, y2, AMBER, 1.4, '7 5')

# 光轴
line(44, CY, 452, CY, AXIS, 1.2, '6 4', 'ar15h')
t(444, CY - 8, 'z', 13, GRAY)

# 腰斑（全宽 2w₀）
line(CX, CY - PW0, CX, CY + PW0, TEAL, 2)

# z_R 处
xzr, yzr = px(1, wfun(1))
out.append('<circle cx="%.1f" cy="%.1f" r="3.6" fill="%s"/>' % (xzr, yzr, AMBER))
line(xzr, yzr, xzr, CY, AMBER, 1.1, '4 4')
line(CX, CY, xzr, CY, GRAY, 1.4)
t((CX + xzr) / 2, CY + 18, 'z_R', 11.5, GRAY, 'middle')

# 右上空白处标注（避开曲线与渐近线）
t(302, 126, 'z = z_R 处：w = √2 w₀', 11.5, AMBER)
line(xzr + 8, yzr - 8, 334, 136, AMBER, 1.0, '3 3')

# 图例
t(46, 410, '蓝线 = 双曲线包络（腰处全宽 2w₀ 最细）｜琥珀虚线 = 远场渐近线 w = w₀|z|/z_R，斜率即半发散角 θ', 11.5, GRAY)

# 右侧卡片
card(470, 92, 226, 148)
t(486, 116, '① 两头是直线', 13, NAVY, weight='700')
t(486, 138, '远场 |z| ≫ z_R 时根号里的 1', 11.5, GRAY)
t(486, 156, '可忽略，w ≈ w₀|z|/z_R。', 11.5, GRAY)
t(486, 178, '这两条直线就是双曲线的渐近线，', 11.5, GRAY)
t(486, 196, '斜率 w₀/z_R 恰好等于半发散角 θ。', 11.5, GRAY)

card(470, 252, 226, 148, CARD2)
t(486, 276, '② 中间是圆滑过渡', 13, NAVY, weight='700')
t(486, 298, '腰处最平（曲率半径 z_R²/w₀），', 11.5, GRAY)
t(486, 316, '越往两头曲率越小、越接近直线。', 11.5, GRAY)
t(486, 338, '若把包络画成两段直线，腰处', 11.5, GRAY)
t(486, 356, '会成一个尖点——光束不会那样长。', 11.5, GRAY)

# 底部结论
card(40, 424, 656, 66)
t(58, 452, '把 w = w₀√(1+(z/z_R)²) 两边平方、移项，就得到双曲线的标准方程', 12, INK)
t(58, 476, 'w²/w₀² − z²/z_R² = 1      （原文 15-16）', 13, AMBER, weight='700')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif" role="img" aria-label="光束外形为什么是喇叭口：双曲线包络与远场渐近线">
  <rect width="{W}" height="{H}" rx="16" fill="#FFFFFF"/>
  <defs>
    <marker id="ar15h" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{GRAY}"/>
    </marker>
  </defs>
  <text x="30" y="42" font-size="18" font-weight="700" fill="{AMBER}">光束外形为什么是“喇叭口”：双曲线包络</text>
  <text x="30" y="66" font-size="12.5" fill="{INK}">w(z) = w₀·√(1+(z/z_R)²)：两头贴着直线渐近线走，中间圆滑过渡——上下两支合起来就是“号嘴”形状</text>
''' + '\n'.join('  ' + s for s in out) + '\n</svg>\n'

io.open('E:/快速传输/839-波动光学与激光原理/figures/fig-15-baby-hyperbola.svg', 'w', encoding='utf-8').write(svg)
print('written, lines', svg.count('\n'))
