# -*- coding: utf-8 -*-
"""fig-15-baby-mirror.svg：15.3.4 球面镜 f = R/2（C、F 都在镜面前方，反射光向左会聚）。"""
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
CARD2 = '#e8edf7'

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


def arc_line(cx, cy, r, a1, a2, color=TEAL, wd=1.3):
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    p2 = (cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2)))
    sweep = 1 if a2 > a1 else 0
    out.append('<path d="M%.1f,%.1f A%.1f,%.1f 0 0 %d %.1f,%.1f" fill="none" stroke="%s" stroke-width="%s"/>'
               % (p1[0], p1[1], r, r, sweep, p2[0], p2[1], color, wd))


def dot(x, y, c=AMBER, r=3.6):
    out.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>' % (x, y, r, c))


AX = 212
OX = 520                     # 镜面顶点
RP = 200.0                   # 曲率半径（像素）
CX = OX - RP                 # 曲率中心在镜面前方（左侧）
FX = OX - RP / 2             # 焦点
YH = 30

# 光轴
line(52, AX, 660, AX, AXIS, 1.1, '6 4', None, 'ar15h')
t(120, AX - 8, '光轴', 11, GRAY)

# 凹面镜：以 C 为圆心、顶点在 OX 的圆弧（凹面朝左）
p1 = (CX + RP * math.cos(math.radians(-13)), AX + RP * math.sin(math.radians(-13)))
p2 = (CX + RP * math.cos(math.radians(13)), AX + RP * math.sin(math.radians(13)))
out.append('<path d="M%.1f,%.1f A%.1f,%.1f 0 0 1 %.1f,%.1f" fill="none" stroke="%s" stroke-width="2.6"/>'
           % (p1[0], p1[1], RP, RP, p2[0], p2[1], NAVY))
t(OX + 18, 148, '凹面镜（O 为顶点）', 11.5, NAVY, 'end')
t(OX + 6, AX + 16, 'O', 11.5, NAVY)

ys = AX - YH
xs = CX + math.sqrt(RP * RP - YH * YH)     # 打击点

# 平行入射光（自左向右）
line(70, ys, xs, ys, NAVY, ms=None)
t(78, ys - 9, '平行入射光（θ₁ = 0）', 11, NAVY)

# 法线（指向 C）
line(xs, ys, CX, AX, GRAY, 1.2, '5 4', None, None)
dot(CX, AX, TEAL)
t(CX, AX + 22, 'C（曲率中心）', 11, TEAL, 'middle')

# 反射光：向左会聚，过 F 后继续发散
slope = math.tan(math.radians(2 * math.degrees(math.asin(YH / RP))))
x_end = FX - 92
line(xs, ys, x_end, ys + (xs - x_end) * slope, AMBER, 2.0)
dot(FX, AX)
t(FX, AX + 22, 'F', 12, AMBER, 'middle', '700')

# 角度弧（顶点在打击点，朝左量）
a_ref = 180.0
a_norm = 180.0 - math.degrees(math.asin(YH / RP))
a_refl = 180.0 - 2 * math.degrees(math.asin(YH / RP))
arc_line(xs, ys, 34, a_norm, a_ref, TEAL)
arc_line(xs, ys, 52, a_refl, a_ref, RED, 1.2)
t(xs - 20, ys - 10, 'α', 11.5, TEAL)
t(xs - 54, ys - 22, '2α', 11.5, RED)

# 法线文字
t(xs - 130, ys + 8, '法线', 10.5, GRAY, 'end')

# y
line(xs, ys, xs, AX, GRAY, 1.0, '2 3', None, None)
t(xs + 6, ys + 20, 'y', 11.5, GRAY)

# R 与 R/2 长度条
line(CX, AX + 56, OX, AX + 56, GRAY, 1.1, None, 'ar15up', 'ar15up')
t((CX + OX) / 2, AX + 74, 'R', 12, GRAY, 'middle')
line(FX, AX + 32, OX, AX + 32, GRAY, 1.1, None, 'ar15up', 'ar15up')
t((FX + OX) / 2, AX + 46, 'R/2', 11.5, GRAY, 'middle')

# 中段说明条
out.append('<rect x="46" y="300" width="628" height="58" rx="14" fill="%s"/>' % CARD)
t(64, 324, '两个 α 的来历：法线与光轴夹角 α ≈ y/R → 入射光与法线成 α → 反射光与法线也成 α → 相对原方向共偏 2α。', 12, INK)
t(64, 348, '这 2α 就是“被掰”的总角度：与透镜的 −y/f 对照，得 −2y/R。', 11.5, GRAY)

# 底部结论条
out.append('<rect x="46" y="374" width="628" height="112" rx="14" fill="%s"/>' % CARD2)
t(64, 400, '反射光与光轴相交于距镜面 R/2 处 —— 那就是焦点 F，于是 f = R/2。', 12.5, INK)
t(64, 428, '球面镜矩阵', 11.5, GRAY)
t(152, 432, 'M = ( 1  0 ; −2/R  1 )', 14, AMBER, weight='700')
t(400, 430, '与 f = R/2 的透镜矩阵完全相同', 11.5, GRAY)
t(64, 458, '符号：R > 0 为凹面镜（会聚），R 取负为凸面镜（发散）；镜像展开后就是一块 f = R/2 的透镜。', 11.5, GRAY)
t(64, 478, '（这套符号与 16 章的 g = 1 − L/R 配套，两章必须同一套。）', 11, GRAY)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif" role="img" aria-label="球面镜焦距等于曲率半径的一半：反射光在镜面前方会聚">
  <rect width="{W}" height="{H}" rx="16" fill="#FFFFFF"/>
  <defs>
    <marker id="ar15h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{NAVY}"/>
    </marker>
    <marker id="ar15up" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{GRAY}"/>
    </marker>
  </defs>
  <text x="30" y="42" font-size="18" font-weight="700" fill="{AMBER}">球面镜：为什么焦距是 R/2</text>
  <text x="30" y="66" font-size="12.5" fill="{INK}">平行光自左向右打到凹面镜，反射后折回左侧：法线偏 α、反射再偏 α，共 2α，交于镜面前方 R/2 处的焦点 F</text>
''' + '\n'.join('  ' + s for s in out) + '\n</svg>\n'

io.open('E:/快速传输/839-波动光学与激光原理/figures/fig-15-baby-mirror.svg', 'w', encoding='utf-8').write(svg)
print('written, lines', svg.count('\n'))
