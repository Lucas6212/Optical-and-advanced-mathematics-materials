import io

F = "'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif"
S = 100.0          # px / 单位
X0, Y0 = 360.0, 290.0
LEFT, RIGHT, TOP, BOT = 100.0, 660.0, 90.0, 500.0

def X(g): return X0 + S * g
def Y(g): return Y0 - S * g

def curve_pos(gmin=0.5, gmax=3.0, n=90):
    pts = []
    for i in range(n + 1):
        g = gmin + (gmax - gmin) * i / n
        pts.append((X(g), Y(1.0 / g)))
    return pts

def curve_neg(gmin=-3.0, gmax=-0.5, n=90):
    pts = []
    for i in range(n + 1):
        g = gmin + (gmax - gmin) * i / n
        pts.append((X(g), Y(1.0 / g)))
    return pts

def path(pts):
    return 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)

P = []
P.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 580" width="700" height="580">')
P.append('  <rect x="0" y="0" width="700" height="580" rx="16" fill="#FFFFFF"/>')
P.append('  <defs><clipPath id="plot"><rect x="100" y="90" width="560" height="410"/></clipPath></defs>')
P.append('  <text x="30" y="42" font-family="%s" font-size="20" font-weight="bold" fill="#b06a00">稳定图：只有 0 ≤ g₁g₂ ≤ 1 的区域里腔才稳定</text>' % F)
P.append('  <text x="30" y="68" font-family="%s" font-size="13" fill="#5f6368">金线 g₁g₂ = 1 与两条坐标轴是临界边界；浅蓝区（第一、第三象限）是稳定区，落在边界上的点属临界腔</text>' % F)

# 稳定区填充（第一象限：轴 → 右边 → 沿曲线回到轴 → 顶点）
poly1 = [(X(0), Y(0)), (RIGHT, Y(0))]
poly1 += curve_pos(3.0, 0.5)
poly1 += [(X(0), TOP)]
P.append('  <path d="%s Z" fill="#dbe4f3" stroke="none" clip-path="url(#plot)"/>' % path(poly1))

# 第三象限
poly3 = [(X(0), Y(0)), (LEFT, Y(0)), (LEFT, Y(1.0 / -2.6))]
poly3 += curve_neg(-2.6, -0.5)[1:]
poly3 += [(X(-0.5), BOT), (X(0), BOT)]
P.append('  <path d="%s Z" fill="#dbe4f3" stroke="none" clip-path="url(#plot)"/>' % path(poly3))

# 两条渐近线（坐标轴）
P.append('  <line x1="60" y1="%.0f" x2="682" y2="%.0f" stroke="#1c1c1e" stroke-width="1.4"/>' % (Y0, Y0))
P.append('  <line x1="%.0f" y1="82" x2="%.0f" y2="506" stroke="#1c1c1e" stroke-width="1.4"/>' % (X0, X0))

# 双曲线两支
gpos = curve_pos(3.0, 0.5)
gneg = curve_neg(-2.6, -0.5)
P.append('  <path d="%s" fill="none" stroke="#c8892a" stroke-width="2.4"/>' % path(gpos))
P.append('  <path d="%s" fill="none" stroke="#c8892a" stroke-width="2.4"/>' % path(gneg))

# 刻度
for g in (-2, -1, 1, 2):
    x = X(g)
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1c1c1e" stroke-width="1.2"/>' % (x, Y0, x, Y0 + 6))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="12" text-anchor="middle" fill="#1c1c1e">%d</text>' % (x, Y0 + 22, F, g))
for g in (-2, -1, 1):
    y = Y(g)
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1c1c1e" stroke-width="1.2"/>' % (X0, y, X0 - 6, y))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="12" text-anchor="end" fill="#1c1c1e">%d</text>' % (X0 - 10, y + 4, F, g))

P.append('  <text x="676" y="%.0f" font-family="%s" font-size="13" font-weight="bold" fill="#1c1c1e">g₁</text>' % (Y0 + 5, F))
P.append('  <text x="%.0f" y="82" font-family="%s" font-size="13" font-weight="bold" fill="#1c1c1e">g₂</text>' % (X0 + 8, F))

# 区域文字
P.append('  <text x="116" y="146" font-family="%s" font-size="12" fill="#5f6368">非稳区 g₁g₂ &lt; 0</text>' % F)
P.append('  <text x="556" y="122" font-family="%s" font-size="12" fill="#5f6368">非稳区 g₁g₂ &gt; 1</text>' % F)
P.append('  <text x="118" y="470" font-family="%s" font-size="12" fill="#5f6368">非稳区 g₁g₂ &gt; 1</text>' % F)
P.append('  <text x="540" y="440" font-family="%s" font-size="12" fill="#5f6368">非稳区 g₁g₂ &lt; 0</text>' % F)
P.append('  <text x="378" y="215" font-family="%s" font-size="12.5" font-weight="bold" fill="#1f3c88">稳定区</text>' % F)
P.append('  <text x="238" y="336" font-family="%s" font-size="12.5" font-weight="bold" fill="#1f3c88">稳定区</text>' % F)

# 三个临界腔点
def badge(gx, gy, num_label, dx, dy):
    P.append('  <circle cx="%.0f" cy="%.0f" r="5" fill="#1f3c88"/>' % (X(gx), Y(gy)))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="13" font-weight="bold" fill="#1f3c88">%s</text>' % (X(gx) + dx, Y(gy) + dy, F, num_label))

# 蓝点到 g1、g2 轴的投影虚线
def guides(gx, gy):
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#9aa3b2" stroke-width="1.2" stroke-dasharray="5 4"/>' % (X(gx), Y(gy), X(gx), Y0))
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#9aa3b2" stroke-width="1.2" stroke-dasharray="5 4"/>' % (X(gx), Y(gy), X0, Y(gy)))

guides(1, 1)
guides(-1, -1)

badge(0, 0, '①', 8, -8)
badge(1, 1, '②', 16, 16)
badge(-1, -1, '③', -18, 17)

P.append('  <text x="30" y="534" font-family="%s" font-size="12" fill="#1c1c1e">蓝点 = 临界腔　① (0,0) 对称共焦腔　② (1,1) 平行平面腔　③ (−1,−1) 对称共心腔</text>' % F)
P.append('  <text x="30" y="556" font-family="%s" font-size="11.5" fill="#5f6368">稳定区实际沿两轴无限延伸；图只画到 |g₁| ≈ 3、|g₂| ≈ 2</text>' % F)
P.append('</svg>')

svg = '\n'.join(P) + '\n'
p = 'E:/快速传输/839-波动光学与激光原理/figures/fig-16-baby-01.svg'
io.open(p, 'w', encoding='utf-8').write(svg)
print('written', len(svg))
