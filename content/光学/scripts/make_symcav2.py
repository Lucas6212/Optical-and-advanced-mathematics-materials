import io
import math

F = "'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif"
W, H = 700, 548

YC = 196.0
XM1, XM2 = 220.0, 480.0
XC = 350.0
HALF = 130.0                 # L/2 的像素长度
ZR_PX = 1.732 * HALF         # 本例 g=0.5 → z_R = √3·(L/2) ≈ 1.732·(L/2)
W0P = 12.0                   # 束腰半宽的画图像素（横向已放大，比例不严格）

def wid(x):
    return W0P * math.sqrt(1 + ((x - XC) / ZR_PX) ** 2)

P = []
P.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">' % (W, H, W, H))
P.append('  <rect x="0" y="0" width="%d" height="%d" rx="16" fill="#FFFFFF"/>' % (W, H))
P.append('  <text x="30" y="40" font-family="%s" font-size="19" font-weight="bold" fill="#b06a00">对称腔三式：束腰在腔心，z_R 与镜面光斑都由“波前贴合镜面”定出</text>' % F)
P.append('  <text x="30" y="66" font-family="%s" font-size="12.5" fill="#5f6368">两镜同一曲率半径 R、间距 L，g = 1 − L/R。下图按本节例子画：L = 0.50 m、R = 1.0 m、g = 0.5</text>' % F)

# 腔内光束（实线）
up, lo = [], []
x = XM1 + 7
while x <= XM2 - 6.9:
    w = wid(x); up.append((x, YC - w)); lo.append((x, YC + w)); x += 3
P.append('  <path d="M' + ' L'.join('%.1f,%.1f' % p for p in up + lo[::-1]) + '" fill="#e9effa" stroke="#1f3c88" stroke-width="1.3"/>')

# 腔外延伸（虚线，说明瑞利区伸到腔外）
for xa, xb in ((80, XM1 + 7), (XM2 - 7, 640)):
    u2, l2 = [], []
    x = xa
    step = 3 if xb > xa else -3
    while (step > 0 and x <= xb) or (step < 0 and x >= xb):
        w = wid(x); u2.append((x, YC - w)); l2.append((x, YC + w)); x += step
    P.append('  <path d="M' + ' L'.join('%.1f,%.1f' % p for p in u2 + l2[::-1]) + '" fill="none" stroke="#9fb2d4" stroke-width="1.1" stroke-dasharray="5 4"/>')

# 腔轴
P.append('  <line x1="70" y1="%.0f" x2="640" y2="%.0f" stroke="#c9cdd6" stroke-width="1.2" stroke-dasharray="7 5"/>' % (YC, YC))

# 两面镜
P.append('  <path d="M%.0f,%.0f Q%.0f,%.0f %.0f,%.0f" fill="none" stroke="#b06a00" stroke-width="6"/>'
         % (XM1, YC - 50, XM1 + 14, YC, XM1, YC + 50))
P.append('  <path d="M%.0f,%.0f Q%.0f,%.0f %.0f,%.0f" fill="none" stroke="#b06a00" stroke-width="6"/>'
         % (XM2, YC - 50, XM2 - 14, YC, XM2, YC + 50))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" text-anchor="middle" fill="#b06a00">镜 1（凹，R）</text>' % (XM1, YC - 60, F))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" text-anchor="middle" fill="#b06a00">镜 2（凹，R）</text>' % (XM2, YC - 60, F))

# 束腰
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#0f766e" stroke-width="1.8"/>' % (XC, YC - W0P, XC, YC + W0P))
for yy in (YC - W0P, YC + W0P):
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#0f766e" stroke-width="1.6"/>' % (XC - 5, yy, XC + 5, yy))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" fill="#0f766e">束腰 w₀ = 0.30 mm</text>' % (XC + 8, YC - 16, F))

# 镜面光斑 w₁（左镜）
w1 = wid(XM1)
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1f3c88" stroke-width="1.6"/>' % (XM1 + 10, YC - w1, XM1 + 10, YC + w1))
for yy in (YC - w1, YC + w1):
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1f3c88" stroke-width="1.6"/>' % (XM1 + 6, yy, XM1 + 15, yy))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11" text-anchor="end" fill="#1f3c88">w₁</text>' % (XM1 - 16, YC - w1 + 4, F))
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1f3c88" stroke-width="1.1"/>' % (XM1 - 13, YC - w1, XM1 + 7, YC - w1))

# 瑞利长度尺寸线（红）：束腰 → +z_R
xr = XC + ZR_PX
yd = YC + 34
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#a8322b" stroke-width="1.5"/>' % (XC, yd, xr, yd))
for xx in (XC, xr):
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#a8322b" stroke-width="1.5"/>' % (xx, yd - 5, xx, yd + 5))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" fill="#a8322b">z_R = 0.433 m</text>' % (XC + 34, yd + 20, F))
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#a8322b" stroke-width="1" stroke-dasharray="4 4"/>' % (xr, YC, xr, yd - 5))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10.5" fill="#a8322b">此处 w = √2 w₀</text>' % (xr - 54, YC - wid(xr) - 6, F))

# L/2 尺寸
def dim(x1, x2, y, label):
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#5f6368" stroke-width="1.1"/>' % (x1, y, x2, y))
    for xx in (x1, x2):
        P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#5f6368" stroke-width="1.1"/>' % (xx, y - 5, xx, y + 5))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11" text-anchor="middle" fill="#5f6368">%s</text>' % ((x1 + x2) / 2, y - 5, F, label))

dim(XM1, XC, YC + 92, 'L/2 = 0.25 m')
dim(XC, XM2, YC + 92, 'L/2 = 0.25 m')

# 三张公式卡
def card(x, y, w, h, title, formula, result):
    P.append('  <rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" rx="10" fill="#f1f4fa"/>' % (x, y, w, h))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="12" font-weight="bold" fill="#1c1c1e">%s</text>' % (x + 12, y + 24, F, title))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" fill="#1f3c88">%s</text>' % (x + 12, y + 53, F, formula))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10.5" fill="#5f6368">%s</text>' % (x + 12, y + 77, F, result))

card(50, 330, 190, 96, '① 瑞利长度', 'z_R = (L/2)·√[(1+g)/(1−g)]', '本例 0.25·√3 = 0.433 m')
card(255, 330, 190, 96, '② 束腰半径', 'w₀ = √(λ·z_R/π)', '本例 = 0.30 mm')
card(460, 330, 190, 96, '③ 镜面光斑', 'w₁ = w₀·√[2/(1+g)]', '本例 = 0.34 mm（直径 0.68 mm）')

P.append('  <text x="30" y="452" font-family="%s" font-size="11.5" fill="#5f6368">注意本例 z_R = 0.433 m 比半腔长 0.25 m 还长——瑞利区早就伸到腔外，腔内只用到光斑最细的一段</text>' % F)
P.append('  <text x="30" y="475" font-family="%s" font-size="11.5" fill="#5f6368">于是镜面光斑只比束腰大 15%%（0.34 对 0.30 mm）；g = 0 的共焦腔才恰好 z_R = L/2、镜面处 w₁ = √2 w₀</text>' % F)
P.append('  <text x="30" y="498" font-family="%s" font-size="11.5" fill="#5f6368">g 越大（镜越平）镜面光斑越大，g → 1 时 w₁ → ∞，趋于平行平面腔，光斑铺满整面镜</text>' % F)
P.append('  <text x="30" y="521" font-family="%s" font-size="11.5" fill="#5f6368">镜面光斑只有零点几毫米，所以小型氦氖激光器镜片做 2～3 mm 就够（横向已放大，束腰与镜面只差 16%%）</text>' % F)
P.append('</svg>')

svg = '\n'.join(P) + '\n'
p = 'E:/快速传输/839-波动光学与激光原理/figures/fig-16-baby-symcav.svg'
io.open(p, 'w', encoding='utf-8').write(svg)
print('written', len(svg))
