# -*- coding: utf-8 -*-
"""fig-15-baby-lens-angle.svg：15.3.3 薄透镜出射角 θ₂ = θ₁ − y₁/f 的叠加。"""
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


def arc(cx, cy, r, a1, a2, color=TEAL, wd=1.3):
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    p2 = (cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2)))
    sweep = 1 if a2 > a1 else 0
    out.append('<path d="M%.1f,%.1f A%.1f,%.1f 0 0 %d %.1f,%.1f" fill="none" stroke="%s" stroke-width="%s"/>'
               % (p1[0], p1[1], r, r, sweep, p2[0], p2[1], color, wd))


def lens(x, y0, y1):
    out.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="2"/>'
               % (x, y0, x + 9, (y0 + y1) / 2, x, y1, NAVY))
    out.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="2"/>'
               % (x, y0, x - 9, (y0 + y1) / 2, x, y1, NAVY))


def dot(x, y, c=AMBER, r=3.6):
    out.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>' % (x, y, r, c))


# ---------------- ① θ₁ = 0 ----------------
AX1, LX, FF = 180, 300, 150
FY = AX1
F = (LX + FF, FY)

t(46, 108, '① 入射光平行于光轴（θ₁ = 0）', 13, NAVY, weight='700')
line(46, AX1, 470, AX1, AXIS, 1.1, '6 4', None, None)
t(462, AX1 - 7, '光轴', 11, GRAY)

lens(LX, AX1 - 46, AX1 + 46)
t(LX, AX1 - 56, '薄透镜', 11, GRAY, 'middle')

Y1H = 26
line(60, AX1 - Y1H, LX + 10, AX1 - Y1H, NAVY, ms=None)          # 平行入射
line(LX + 10, AX1 - Y1H, F[0], F[1], NAVY)             # 出射过 F
dot(*F)
t(F[0] - 2, AX1 + 20, 'F', 12, AMBER, 'middle', '700')
line(LX, AX1, F[0], AX1, GRAY, 1.1, None, None, None)
t((LX + F[0]) / 2, AX1 + 20, 'f', 12, GRAY, 'middle')
line(LX, AX1 - Y1H, LX, AX1, GRAY, 1.1, None, 'ar15up', 'ar15up')
t(LX - 8, AX1 - 6, 'y₁', 11.5, GRAY, 'end')

a1 = 0.0
a2 = math.degrees(math.atan2(F[1] - (AX1 - Y1H), F[0] - LX))
arc(LX, AX1 - Y1H, 52, a1, a2, TEAL)
t(LX + 62, AX1 - Y1H - 8, '−y₁/f', 11.5, TEAL)
t(160, AX1 - Y1H - 12, '平行入射：θ₁ = 0', 11, GRAY)

# ---------------- ② θ₁ ≠ 0 ----------------
AX2, LX2 = 380, 300
F2 = (LX2 + 150, AX2)
t(46, 250, '② 一般情形：原有的倾角 θ₁ 与透镜给的 −y₁/f 叠加', 13, NAVY, weight='700')

line(46, AX2, 470, AX2, AXIS, 1.1, '6 4', None, None)
lens(LX2, AX2 - 46, AX2 + 46)

Y1B = 40
th1 = 0.12                                    # 向上倾斜的斜率
y_lens = AX2 - Y1B
x_in = 52
y_in = y_lens + th1 * (LX2 - x_in)
line(x_in, y_in, LX2, y_lens, NAVY, ms=None)                          # 有倾角的入射光
t(60, y_in - 10, 'θ₁ ≠ 0', 11, NAVY)

# 若无透镜的延续（虚线）
line(LX2, y_lens, LX2 + 165, y_lens - th1 * 165, GRAY, 1.2, '6 4')
t(LX2 + 150, y_lens - th1 * 150 - 8, '没有透镜时', 10.5, GRAY, 'middle')

# 实际出射：θ₂ = θ₁ − y₁/f
th2 = th1 - Y1B / 150.0                        # 负值：向下
x_x = LX2 + Y1B / abs(th2)                     # 与光轴相交处
line(LX2, y_lens, x_x, AX2, AMBER, 1.9)
t(x_x + 8, AX2 - 6, '实际出射', 11, AMBER)

# y₁ 竖线
line(LX2, y_lens, LX2, AX2, GRAY, 1.1, None, 'ar15up', 'ar15up')
t(LX2 - 8, AX2 - 8, 'y₁', 11.5, GRAY, 'end')

# 角度弧：θ₁、−y₁/f、θ₂
a_th1 = math.degrees(math.atan2(-th1, 1))      # 屏幕上倾斜（向上为负角）
a_th2 = math.degrees(math.atan2(abs(th2), 1))  # 向下为正角
arc(LX2, y_lens, 64, a_th1, 0, NAVY)
arc(LX2, y_lens, 84, 0, a_th2, AMBER)
arc(LX2, y_lens, 104, a_th1, a_th2, TEAL, 1.1)

t(LX2 + 68, y_lens - 22, 'θ₁', 11.5, NAVY)
t(LX2 + 168, y_lens + 14, 'θ₂', 11.5, AMBER)
t(LX2 + 118, y_lens + 2, '−y₁/f', 11.5, TEAL)

# ---------------- 公式条 ----------------
out.append('<rect x="46" y="430" width="628" height="62" rx="14" fill="%s"/>' % CARD)
t(64, 458, '两部分不是两种情形，而是同一条出射线的两个来源：', 12, INK)
t(64, 480, 'θ₂ = θ₁ − y₁/f', 15, AMBER, weight='700')
t(190, 480, 'θ₁ 是"本来怎么斜"，−y₁/f 是透镜"掰回多少"（高度越高掰得越狠）', 11.5, GRAY)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif" role="img" aria-label="薄透镜出射角等于原有倾角减去 y1 除以 f">
  <rect width="{W}" height="{H}" rx="16" fill="#FFFFFF"/>
  <defs>
    <marker id="ar15h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{NAVY}"/>
    </marker>
    <marker id="ar15up" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{GRAY}"/>
    </marker>
  </defs>
  <text x="30" y="42" font-size="18" font-weight="700" fill="{AMBER}">薄透镜的出射角：两部分的叠加</text>
  <text x="30" y="70" font-size="12.5" fill="{INK}">平行入射的部分被掰向焦点（偏 −y₁/f），原有的倾角 θ₁ 原样保留；两者相加就是出射角</text>
''' + '\n'.join('  ' + s for s in out) + '\n</svg>\n'

io.open('E:/快速传输/839-波动光学与激光原理/figures/fig-15-baby-lens-angle.svg', 'w', encoding='utf-8').write(svg)
print('written, lines', svg.count('\n'))
