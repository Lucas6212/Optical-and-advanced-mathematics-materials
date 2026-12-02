# -*- utf-8 -*-
"""生成 6.6.1 定义框配图：频率宽度 Δν（白底 SVG）。"""
import math, io

W, H = 720, 400
X0, X1 = 120, 640          # 绘图区左右
YB, YT = 300, 70           # 基线 / 顶部
VMIN, VMAX = -2.0, 2.0     # 以 Δν 为单位（ν-ν0）/Δν
XNU0 = X0 + (X1 - X0) * 0.5
XHALF = (X1 - X0) * 0.25   # Δν/2 对应的像素
XL, XR = XNU0 - XHALF, XNU0 + XHALF
YHALF = YT + (YB - YT) * 0.5

def xmap(v):
    return X0 + (X1 - X0) * (v - VMIN) / (VMAX - VMIN)

def ymap(i):
    return YB - (YB - YT) * i

def path(fn, dash=False):
    pts = []
    n = 260
    for k in range(n + 1):
        v = VMIN + (VMAX - VMIN) * k / n
        pts.append("%.1f,%.1f" % (xmap(v), ymap(fn(v))))
    style = 'stroke="#a8322b" stroke-width="1.6" stroke-dasharray="6 4"' if dash else 'stroke="#1f3c88" stroke-width="2.2"'
    return '<path d="M%s" fill="none" %s/>' % (" L".join(pts), style)

lor = lambda v: 1.0 / (1.0 + (2 * v) ** 2)          # 洛伦兹（半高在 v=±0.5 处）
gau = lambda v: math.exp(-math.log(2) * (2 * v) ** 2)

FONT = "Microsoft YaHei, PingFang SC, SimSun, sans-serif"
MATH = "Cambria Math, Times New Roman, serif"

parts = []
parts.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">' % (W, H, W, H))
parts.append('  <rect width="100%" height="100%" fill="#ffffff"/>')
parts.append('  <defs>')
parts.append('    <marker id="arL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#5f6368"/></marker>')
parts.append('    <marker id="arB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1f3c88"/></marker>')
parts.append('  </defs>')

parts.append('  <text x="360" y="34" text-anchor="middle" font-family="%s" font-size="15" fill="#1c1c1e">频率宽度 Δν：谱线在峰值一半处的整段频率跨度</text>' % FONT)

# 阴影带：Δν 覆盖的频率区间，从半高线到基线
parts.append('  <rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="rgba(31,60,136,0.06)"/>' % (XL, YHALF, XR - XL, YB - YHALF))

# 坐标轴
parts.append('  <line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#9aa3b2" stroke-width="1.2" marker-end="url(#arL)"/>' % (X0, YB, X1, YB))
parts.append('  <line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#9aa3b2" stroke-width="1.2" marker-end="url(#arL)"/>' % (X0, YB, X0, YT - 12))
parts.append('  <text x="%d" y="%d" text-anchor="end" font-family="%s" font-size="13" fill="#5f6368">ν（频率）</text>' % (X1, YB + 38, FONT))
parts.append('  <text x="%d" y="%d" text-anchor="middle" font-family="%s" font-size="13" fill="#5f6368" transform="rotate(-90 %d %d)">I（相对强度）</text>' % (X0 - 44, (YT + YB) // 2, FONT, X0 - 44, (YT + YB) // 2))

# 曲线
parts.append("  " + path(lor))
parts.append("  " + path(gau, dash=True))

# 半高线
parts.append('  <line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#9aa3b2" stroke-width="1.1" stroke-dasharray="5 4"/>' % (X0, YHALF, X1, YHALF))
parts.append('  <text x="%d" y="%.1f" text-anchor="end" font-family="%s" font-size="12" fill="#5f6368">I_max/2</text>' % (X1 + 6, YHALF - 6, MATH))

# 中心频率竖线
parts.append('  <line x1="%.1f" y1="%.1f" x2="%.1f" y2="%d" stroke="#9aa3b2" stroke-width="1" stroke-dasharray="3 3"/>' % (XNU0, YT - 4, XNU0, YB))
parts.append('  <circle cx="%.1f" cy="%.1f" r="3.2" fill="#1f3c88"/>' % (XNU0, YT))
parts.append('  <text x="%.1f" y="%.1f" font-family="%s" font-size="12.5" fill="#1c1c1e" font-style="italic">I_max</text>' % (XNU0 + 8, YT - 8, MATH))

# 左右刻度
for xv, lab in ((XL, "ν0 − Δν/2"), (XNU0, "ν0"), (XR, "ν0 + Δν/2")):
    parts.append('  <line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#9aa3b2" stroke-width="1"/>' % (xv, YB - 4, xv, YB + 4))
parts.append('  <text x="%.1f" y="%d" text-anchor="middle" font-family="%s" font-size="12" fill="#5f6368" font-style="italic">ν0 − Δν/2</text>' % (XL, YB + 20, MATH))
parts.append('  <text x="%.1f" y="%d" text-anchor="middle" font-family="%s" font-size="12" fill="#5f6368" font-style="italic">ν0</text>' % (XNU0, YB + 20, MATH))
parts.append('  <text x="%.1f" y="%d" text-anchor="middle" font-family="%s" font-size="12" fill="#5f6368" font-style="italic">ν0 + Δν/2</text>' % (XR, YB + 20, MATH))

# Δν 双向箭头（画在阴影带内、半高线下方）
YA = YHALF + 30
parts.append('  <line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#1f3c88" stroke-width="1.4" marker-start="url(#arB)" marker-end="url(#arB)"/>' % (XL + 2, YA, XR - 2, YA))
parts.append('  <text x="%.1f" y="%.1f" text-anchor="middle" font-family="%s" font-size="13" fill="#1f3c88" font-style="italic">Δν</text>' % (XNU0, YA + 18, MATH))
parts.append('  <text x="%.1f" y="%.1f" text-anchor="middle" font-family="%s" font-size="11.5" fill="#5f6368">整段跨度，不是它的一半</text>' % (XNU0, YA + 36, FONT))

# 图例
parts.append('  <line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#1f3c88" stroke-width="2.2"/>' % (X0 + 300, YT + 6, X0 + 336, YT + 6))
parts.append('  <text x="%d" y="%d" font-family="%s" font-size="12" fill="#5f6368">洛伦兹型</text>' % (X0 + 342, YT + 10, FONT))
parts.append('  <line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#a8322b" stroke-width="1.6" stroke-dasharray="6 4"/>' % (X0 + 410, YT + 6, X0 + 446, YT + 6))
parts.append('  <text x="%d" y="%d" font-family="%s" font-size="12" fill="#5f6368">高斯型</text>' % (X0 + 452, YT + 10, FONT))

parts.append('  <text x="360" y="378" text-anchor="middle" font-family="%s" font-size="12" fill="#5f6368">停在半高处量（不是量到零，尾巴没有确定的边界）；量的是整段 Δν（不是 Δν/2）</text>' % FONT)
parts.append('</svg>')

io.open(r"E:\快速传输\839-波动光学与激光原理\figures\fig-06-04b.svg", "w", encoding="utf-8", newline="\n").write("\n".join(parts))
print("ok")
