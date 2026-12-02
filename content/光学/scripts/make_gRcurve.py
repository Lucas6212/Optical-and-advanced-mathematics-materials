import io

F = "'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif"
W, H = 700, 470

X0, X1 = 96.0, 652.0
Y0, Y1 = 392.0, 108.0
GMIN, GMAX = -4.0, 3.2
RMIN, RMAX = -3.0, 4.0

def px(g):
    return X0 + (g - GMIN) / (GMAX - GMIN) * (X1 - X0)

def py(r):
    return Y0 - (r - RMIN) / (RMAX - RMIN) * (Y0 - Y1)

def r_of(g):
    return 1.0 / (1.0 - g)

P = []
P.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">' % (W, H, W, H))
P.append('  <rect x="0" y="0" width="%d" height="%d" rx="16" fill="#FFFFFF"/>' % (W, H))
P.append('  <text x="28" y="38" font-family="%s" font-size="18" font-weight="bold" fill="#b06a00">把 g 反解回 R：R/L = 1/(1 − g)</text>' % F)
P.append('  <text x="28" y="60" font-family="%s" font-size="11.5" fill="#5f6368">横轴 g，纵轴 R/L（曲率半径与腔长之比）。曲线把每个 g 唯一地换成一个 R</text>' % F)
P.append('  <text x="28" y="78" font-family="%s" font-size="11.5" fill="#5f6368">上半支 R &gt; 0 全是凹面镜，下半支 R &lt; 0 全是凸面镜；g = 1 处 R = ∞（平面镜）</text>' % F)

P.append('  <rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" fill="#fbfcfe"/>' % (X0, Y1, X1 - X0, Y0 - Y1))
P.append('  <rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" fill="#eaf0fa"/>' % (X0, Y1, px(1) - X0, py(0) - Y1))

P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1c1c1e" stroke-width="1.3"/>' % (X0 - 10, py(0), X1 + 6, py(0)))
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1c1c1e" stroke-width="1.3"/>' % (px(0), Y1 - 8, px(0), Y0 + 6))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="12" font-weight="bold" fill="#1c1c1e">g</text>' % (X1 + 8, py(0) - 8, F))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="12" font-weight="bold" fill="#1c1c1e">R/L</text>' % (px(0) + 7, Y1 - 6, F))

for g in (-3, -2, -1, 1, 2, 3):
    x = px(g)
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1c1c1e" stroke-width="1"/>' % (x, py(0), x, py(0) + 6))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11" text-anchor="middle" fill="#1c1c1e">%d</text>' % (x, py(0) + 20, F, g))
for r in (-2, -1, 1, 2, 3, 4):
    y = py(r)
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1c1c1e" stroke-width="1"/>' % (px(0), y, px(0) - 6, y))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11" text-anchor="end" fill="#1c1c1e">%d</text>' % (px(0) - 10, y + 4, F, r))

P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#c8892a" stroke-width="1.6" stroke-dasharray="7 5"/>' % (px(1), Y1 - 6, px(1), Y0 + 4))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" fill="#c8892a">g = 1：R = ∞（平面镜）</text>' % (px(1) + 9, Y1 + 4, F))

def branch(gs, ge, n=140):
    pts = []
    for i in range(n + 1):
        g = gs + (ge - gs) * i / n
        r = r_of(g)
        if RMIN - 0.2 <= r <= RMAX + 0.2:
            pts.append((px(g), py(r)))
    return pts

up = branch(-4.0, 0.75)
lo = branch(1.34, 3.2)
P.append('  <path d="M' + ' L'.join('%.1f,%.1f' % p for p in up) + '" fill="none" stroke="#1f3c88" stroke-width="2.4"/>')
P.append('  <path d="M' + ' L'.join('%.1f,%.1f' % p for p in lo) + '" fill="none" stroke="#a8322b" stroke-width="2.4"/>')

marks = [(-1.0, 0.5, 'g = −1 → R/L = 0.5', -10, -10, 'end'),
         (0.0, 1.0, 'g = 0 → R/L = 1', -9, -9, 'end'),
         (0.5, 2.0, 'g = 0.5 → R/L = 2', -10, -9, 'end'),
         (1.5, -2.0, 'g = 1.5 → R/L = −2', 9, 17, 'start')]
for g, r, lab, dx, dy, anc in marks:
    P.append('  <circle cx="%.0f" cy="%.0f" r="4" fill="#1c1c1e"/>' % (px(g), py(r)))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10.5" text-anchor="%s" fill="#1c1c1e">%s</text>' % (px(g) + dx, py(r) + dy, F, anc, lab))

P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="12.5" font-weight="bold" fill="#1f3c88">凹面镜区（R &gt; 0）</text>' % (X0 + 22, Y1 + 32, F))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="12.5" font-weight="bold" text-anchor="end" fill="#a8322b">凸面镜区（R &lt; 0）</text>' % (X1 - 6, Y0 - 6, F))

P.append('  <text x="28" y="450" font-family="%s" font-size="11" fill="#5f6368">读法：从 g 轴往上／下走，撞到曲线就得到 R/L；曲线钻进 g = 1 的虚线，说明 R → ∞；越过 g = 1，R 翻负号，镜子由凹变凸</text>' % F)
P.append('</svg>')

svg = '\n'.join(P) + '\n'
p = 'E:/快速传输/839-波动光学与激光原理/figures/fig-16-baby-gRcurve.svg'
io.open(p, 'w', encoding='utf-8').write(svg)
print('written', len(svg))
