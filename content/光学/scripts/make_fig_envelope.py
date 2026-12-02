# -*- coding: utf-8 -*-
"""fig-15-baby-envelope.svg：15.1.3 正确的图像——高斯型横截面 + 双曲线纵向包络。"""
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


CY, CW = 290, 96
PW0, PXZR = 22.0, 30.0
ZL, ZR = -0.7, 6.2


def wf(z):
    return math.sqrt(1 + z * z)


def px(z, w):
    return CW + PXZR * z, CY - PW0 * w


up, lo = [], []
for i in range(161):
    z = ZL + (ZR - ZL) * i / 160
    w = wf(z)
    up.append('%.1f,%.1f' % px(z, w))
    lo.append('%.1f,%.1f' % px(z, -w))

# 光束内部：向右淡出，表示“继续张开、出画面”
out.append('<polygon points="%s %s" fill="url(#gbeam)" stroke="none"/>' % (' '.join(up), ' '.join(reversed(lo))))
for pts in (up, lo):
    out.append('<polyline points="%s" fill="none" stroke="url(#gline)" stroke-width="2.2"/>' % ' '.join(pts))

# 光轴
line(40, CY, 452, CY, AXIS, 1.2, '6 4', 'ar15h')
t(444, CY - 9, 'z', 13, GRAY)

# 远场渐近线
for sgn in (1, -1):
    x1, y1 = px(4.2, sgn * 4.2)
    x2, y2 = px(6.2, sgn * 6.2)
    line(x1, y1, x2, y2, AMBER, 1.3, '6 4')
t(232, 112, '远场：贴着直线张开（斜率 = 半发散角 θ）', 11.5, AMBER)

# 腰
line(CW, CY - PW0, CW, CY - PW0 - 22, TEAL, 1.2, '4 4')
t(CW, CY - PW0 - 28, '腰：w₀ 最细', 12, TEAL, 'middle')

# z_R
xzr, yzr = px(1, wf(1))
out.append('<circle cx="%.1f" cy="%.1f" r="3.4" fill="%s"/>' % (xzr, yzr, TEAL))
line(xzr, yzr, xzr, CY, TEAL, 1.0, '3 3')
line(CW, CY, xzr, CY, GRAY, 1.4)
t(xzr + 4, CY + 17, 'z_R', 11.5, TEAL)

# w(z)：轴到包络的距离
xm = px(3.5, 0)[0]
ym = CY - PW0 * wf(3.5)
line(xm, CY, xm, ym, GRAY, 1.3)
out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.3" marker-start="url(#ar15up)" marker-end="url(#ar15h)"/>'
           % (xm, CY, xm, ym, GRAY))
t(xm + 6, (CY + ym) / 2, 'w(z)', 11.5, GRAY)

# 卡片①
card(470, 96, 226, 150)
t(486, 120, '① 横截面：高斯型', 13, NAVY, weight='700')
out.append('<circle cx="524" cy="186" r="33" fill="url(#gsport)" stroke="%s" stroke-width="1.1" stroke-dasharray="3 3"/>' % AMBER)
out.append('<circle cx="524" cy="186" r="2.4" fill="%s"/>' % AMBER)
t(558, 152, '中心最亮（I₀）', 11.5, GRAY)
t(558, 170, '向外平滑衰减', 11.5, GRAY)
t(558, 188, '没有硬边；光强', 11.5, GRAY)
t(558, 206, '降到中心 13.5%', 11.5, GRAY)
t(558, 224, '处才算边界', 11.5, GRAY)

# 卡片②
card(470, 258, 226, 150, CARD2)
t(486, 282, '② 纵向包络：双曲线', 13, NAVY, weight='700')
t(486, 304, '腰附近几乎不变宽：一个 z_R', 11.5, GRAY)
t(486, 322, '之内只涨到 1.41 倍（√2）；', 11.5, GRAY)
t(486, 340, '再往外贴着两条直线张开。', 11.5, GRAY)
t(486, 362, '定宽只要两个数：w₀ 与 z_R。', 11.5, GRAY)

# 底部
t(46, 470, '浅蓝 = 光束（亮度自中心向外按 e⁻² 衰减）｜深蓝 = 包络线（双曲线，不是两段直线）｜琥珀虚线 = 远场渐近线', 11.5, GRAY)
t(46, 492, '所谓“光斑半径 w(z)”，量的就是包络线到光轴的距离：腰处最小，越走越大。', 11.5, INK)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif" role="img" aria-label="15.1.3 正确的图像：高斯型横截面与双曲线纵向包络">
  <rect width="{W}" height="{H}" rx="16" fill="#FFFFFF"/>
  <defs>
    <marker id="ar15h" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{GRAY}"/>
    </marker>
    <marker id="ar15up" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{GRAY}"/>
    </marker>
    <radialGradient id="gsport" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#f6d4a0"/><stop offset="55%" stop-color="#fbeedb"/><stop offset="100%" stop-color="#fdf9f4"/>
    </radialGradient>
    <linearGradient id="gbeam" x1="180" y1="0" x2="290" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#eef3fb"/><stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>
    <linearGradient id="gline" x1="180" y1="0" x2="290" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{NAVY}"/><stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>
  </defs>
  <text x="30" y="42" font-size="18" font-weight="700" fill="{AMBER}">正确的图像：高斯型横截面 + 双曲线包络</text>
  <text x="30" y="66" font-size="12.5" fill="{INK}">横向：中心最亮、向边缘平滑衰减；纵向：腰处最细，先几乎不变宽，再贴着直线张开</text>
''' + '\n'.join('  ' + s for s in out) + '\n</svg>\n'

io.open('E:/快速传输/839-波动光学与激光原理/figures/fig-15-baby-envelope.svg', 'w', encoding='utf-8').write(svg)
print('written, lines', svg.count('\n'))
