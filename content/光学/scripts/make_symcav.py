import io
import math

F = "'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif"
W, H = 700, 545

YC = 200.0
XM1, XM2 = 180.0, 520.0
XC = (XM1 + XM2) / 2.0
W0 = 13.0
ZR = 140.0
HM = 52.0

def wid(x):
    return W0 * math.sqrt(1 + ((x - XC) / ZR) ** 2)

P = []
P.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">' % (W, H, W, H))
P.append('  <rect x="0" y="0" width="%d" height="%d" rx="16" fill="#FFFFFF"/>' % (W, H))
P.append('  <text x="30" y="40" font-family="%s" font-size="19" font-weight="bold" fill="#b06a00">对称腔三式：束腰在正中央，z_R 与镜面光斑一次算出</text>' % F)
P.append('  <text x="30" y="66" font-family="%s" font-size="12.5" fill="#5f6368">两镜同一曲率半径 R、间距 L，g = 1 − L/R。只要让“镜面处等相位面的曲率半径 = 镜面曲率半径”，三个量就全定下来</text>' % F)

# 光斑包络
up, lo = [], []
x = XM1
while x <= XM2 + 0.1:
    w = wid(x)
    up.append((x, YC - w))
    lo.append((x, YC + w))
    x += 4
poly = up + lo[::-1]
P.append('  <path d="M' + ' L'.join('%.1f,%.1f' % p for p in poly) + '" fill="#e9effa" stroke="#1f3c88" stroke-width="1.3"/>')

# 腔轴
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#c9cdd6" stroke-width="1.2" stroke-dasharray="7 5"/>' % (XM1 - 10, YC, XM2 + 10, YC))

# 两面镜（凹面朝腔内）
P.append('  <path d="M%.0f,%.0f Q%.0f,%.0f %.0f,%.0f" fill="none" stroke="#b06a00" stroke-width="6"/>'
         % (XM1, YC - HM, XM1 + 16, YC, XM1, YC + HM))
P.append('  <path d="M%.0f,%.0f Q%.0f,%.0f %.0f,%.0f" fill="none" stroke="#b06a00" stroke-width="6"/>'
         % (XM2, YC - HM, XM2 - 16, YC, XM2, YC + HM))

# 镜名
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" text-anchor="middle" fill="#b06a00">镜 1（凹，R）</text>' % (XM1, YC - HM - 10, F))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" text-anchor="middle" fill="#b06a00">镜 2（凹，R）</text>' % (XM2, YC - HM - 10, F))

# 束腰标注
P.append('  <circle cx="%.0f" cy="%.0f" r="2.6" fill="#0f766e"/>' % (XC, YC - W0))
P.append('  <circle cx="%.0f" cy="%.0f" r="2.6" fill="#0f766e"/>' % (XC, YC + W0))
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#0f766e" stroke-width="1.6"/>' % (XC, YC - W0, XC, YC + W0))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" fill="#0f766e">束腰 w₀</text>' % (XC + 7, YC + 16, F))

# 镜面光斑 w₁（左镜处）
w1 = wid(XM1)
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1f3c88" stroke-width="1.8"/>' % (XM1 + 9, YC - w1, XM1 + 9, YC + w1))
for yy in (YC - w1, YC + w1):
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1f3c88" stroke-width="1.8"/>' % (XM1 + 4, yy, XM1 + 14, yy))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" text-anchor="end" fill="#1f3c88">w₁</text>' % (XM1 - 12, YC - w1 + 4, F))

# 镜面光斑 w₁ 的引线
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#1f3c88" stroke-width="1.2"/>' % (XM1 + 16, YC - w1, XM1 + 11, YC - w1))

# 瑞利长度 z_R：从束腰到 +z_R 的尺寸线
xr = XC + ZR
yd = YC + 34
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#a8322b" stroke-width="1.4"/>' % (XC, yd, xr, yd))
for xx in (XC, xr):
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#a8322b" stroke-width="1.4"/>' % (xx, yd - 5, xx, yd + 5))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" fill="#a8322b">z_R</text>' % ((XC + xr) / 2 - 8, yd + 17, F))
P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10.5" fill="#a8322b">此处 w = √2 w₀</text>' % (xr - 4, yd + 17, F))
P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#a8322b" stroke-width="1" stroke-dasharray="4 4"/>' % (xr, YC, xr, yd - 5))

# L/2 尺寸线
def dim(x1, x2, y, label):
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#5f6368" stroke-width="1.1"/>' % (x1, y, x2, y))
    for xx in (x1, x2):
        P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#5f6368" stroke-width="1.1"/>' % (xx, y - 5, xx, y + 5))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" text-anchor="middle" fill="#5f6368">%s</text>' % ((x1 + x2) / 2, y - 6, F, label))

dim(XM1, XC, YC + HM + 26, 'L/2')
dim(XC, XM2, YC + HM + 26, 'L/2')

# 三张公式卡
def card(x, y, w, h, title, formula, result):
    P.append('  <rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" rx="10" fill="#f1f4fa"/>' % (x, y, w, h))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="12" font-weight="bold" fill="#1c1c1e">%s</text>' % (x + 12, y + 24, F, title))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" fill="#1f3c88">%s</text>' % (x + 12, y + 55, F, formula))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10.5" fill="#5f6368">%s</text>' % (x + 12, y + 80, F, result))

card(50, 330, 190, 100, '① 瑞利长度', 'z_R = (L/2)·√[(1+g)/(1−g)]', '本例 g=0.5 → 0.433 m')
card(255, 330, 190, 100, '② 束腰半径', 'w₀ = √(λ·z_R/π)', '本例 → 0.30 mm')
card(460, 330, 190, 100, '③ 镜面光斑', 'w₁ = w₀·√[2/(1+g)]', '本例 → 0.34 mm（直径 0.68 mm）')

P.append('  <text x="30" y="455" font-family="%s" font-size="11.5" fill="#5f6368">验算共焦腔 g = 0：z_R = L/2，w₁ = √2 w₀（正好是光斑长到 √2 倍的距离）</text>' % F)
P.append('  <text x="30" y="478" font-family="%s" font-size="11.5" fill="#5f6368">g 越大（镜越平）镜面光斑越大；g → 1 时 w₁ → ∞，趋于平行平面腔，光斑铺满整面镜</text>' % F)
P.append('  <text x="30" y="501" font-family="%s" font-size="11.5" fill="#5f6368">镜面光斑只有零点几毫米，所以小型氦氖激光器的镜子做 2～3 mm 就够</text>' % F)
P.append('</svg>')

svg = '\n'.join(P) + '\n'
p = 'E:/快速传输/839-波动光学与激光原理/figures/fig-16-baby-symcav.svg'
io.open(p, 'w', encoding='utf-8').write(svg)
print('written', len(svg))
