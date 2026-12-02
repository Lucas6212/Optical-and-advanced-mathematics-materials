import io

F = "'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif"
W, H = 700, 486

# (列, 行, g 区间, 名称, 说明, sag像素, C位置(占L比例, None不用), F位置, C绝对偏移(相对右镜, 优先于比例))
cells = [
    (0, 0, 'g &gt; 1', '凸面镜', 'R &lt; 0，曲率中心在镜后（腔外）', -16, None, None, None),
    (1, 0, 'g = 1', '平面镜', 'R = ∞，凹凸的分界', 0, None, None, None),
    (2, 0, '0 &lt; g &lt; 1', '浅 凹（例 g = 0.5）', 'R/L = 2，焦点贴在对面镜上', 9, None, 0.0, None),
    (3, 0, 'g = 0', '凹（共焦）', 'R/L = 1，C 贴对面镜、F 在腔心', 15, 0.0, 0.5, None),
    (0, 1, '−1 &lt; g &lt; 0', '较深的凹（例 g = −0.5）', 'R/L = 0.67，C 已进腔', 20, 0.333, None, None),
    (1, 1, 'g = −1', '深 凹（共心）', 'R/L = 0.5，C 落在腔心', 26, 0.5, None, None),
    (2, 1, 'g &lt; −1', '极深（例 g = −2.5）', 'R/L = 0.29，C 几乎贴住镜面', 27, None, None, -27.0),
]

P = []
P.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">' % (W, H, W, H))
P.append('  <rect x="0" y="0" width="%d" height="%d" rx="16" fill="#FFFFFF"/>' % (W, H))
P.append('  <text x="28" y="38" font-family="%s" font-size="18" font-weight="bold" fill="#b06a00">g 从大于 1 一路减到小于 −1：右镜由凸变平、再变成越来越深的碗</text>' % F)
P.append('  <text x="28" y="62" font-family="%s" font-size="12" fill="#5f6368">腔长 L 固定，每格只改右镜的曲率半径，左镜一律是平面镜。镜面弯曲已缩放，真实数值见每格下面的 R/L</text>' % F)

CW, CH = 166, 186
GX0, GY0 = 22, 76
HALF = 19.0
LM, RM = 26.0, 112.0

for col, row, glab, name, note, sag, cf, ff, cpx in cells:
    bx = GX0 + col * CW
    by = GY0 + row * CH
    P.append('  <rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" rx="12" fill="#f7f9fd"/>' % (bx, by, CW - 8, CH - 12))
    colr = '#a8322b' if glab.startswith('g &gt;') else ('#5f6368' if glab == 'g = 1' else '#1f3c88')
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="12.5" font-weight="bold" fill="%s">%s</text>' % (bx + 10, by + 24, F, colr, glab))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="11.5" fill="#1c1c1e">%s</text>' % (bx + 10, by + 42, F, name))

    yc = by + 108
    x1 = bx + LM
    x2 = bx + RM
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#c9cdd6" stroke-width="1" stroke-dasharray="5 4"/>' % (x1 - 6, yc, x2 + 10, yc))
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#b06a00" stroke-width="5"/>' % (x1, yc - HALF, x1, yc + HALF))
    if abs(sag) < 0.5:
        P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#b06a00" stroke-width="5"/>' % (x2, yc - HALF, x2, yc + HALF))
    else:
        ctrl = x2 - 2 * sag
        P.append('  <path d="M%.0f,%.0f Q%.0f,%.0f %.0f,%.0f" fill="none" stroke="#b06a00" stroke-width="5"/>'
                 % (x2, yc - HALF, ctrl, yc, x2, yc + HALF))

    L = x2 - x1
    if cf is not None:
        xc = x1 + cf * L
    elif cpx is not None:
        xc = x2 + cpx
    else:
        xc = None
    if xc is not None:
        P.append('  <circle cx="%.0f" cy="%.0f" r="3.4" fill="#1f3c88"/>' % (xc, yc))
        if xc <= x1 + 3:
            P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10" fill="#1f3c88">C</text>' % (xc + 6, yc + 15, F))
        else:
            P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10" text-anchor="middle" fill="#1f3c88">C</text>' % (xc, yc + 17, F))
    if ff is not None:
        xf = x1 + ff * L
        P.append('  <circle cx="%.0f" cy="%.0f" r="3.4" fill="#0f766e"/>' % (xf, yc))
        if xf <= x1 + 3:
            P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10" fill="#0f766e">F</text>' % (xf + 6, yc - 6, F))
        else:
            P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10" text-anchor="middle" fill="#0f766e">F</text>' % (xf, yc - 8, F))
    P.append('  <text x="%.0f" y="%.0f" font-family="%s" font-size="10" fill="#5f6368">%s</text>' % (bx + 10, by + CH - 32, F, note))

P.append('  <text x="28" y="474" font-family="%s" font-size="11" fill="#5f6368">一条口诀：g 越小，碗越深；g 一过 1 就变凸。C = 曲率中心，F = 焦点</text>' % F)
P.append('</svg>')

svg = '\n'.join(P) + '\n'
p = 'E:/快速传输/839-波动光学与激光原理/figures/fig-16-baby-gshapes.svg'
io.open(p, 'w', encoding='utf-8').write(svg)
print('written', len(svg))
