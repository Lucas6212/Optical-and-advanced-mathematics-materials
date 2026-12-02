import io

F = "'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif"

DEPTH = {'weak': 10, 'arc': 20, 'strong': 20, 'deep': 40}

rows = [
    # yc, 名称, 镜1 类型, 镜2 类型, 参数三行, 附加标注
    (130, '平行平面腔', 'flat', 'flat',
     ['R₁ = R₂ = ∞', 'g₁ = 1，g₂ = 1', 'g₁g₂ = 1 → 临界'], None),
    (226, '对称共焦腔', 'arc', 'arc',
     ['R₁ = R₂ = L', 'g₁ = 0，g₂ = 0', 'g₁g₂ = 0 → 临界'], 'F 两焦点重合'),
    (322, '对称共心腔', 'deep', 'deep',
     ['R₁ = R₂ = L/2', 'g₁ = −1，g₂ = −1', 'g₁g₂ = 1 → 临界'], 'C₁、C₂ 同在中心'),
    (418, '平凹腔', 'flat', 'weak',
     ['R₁ = ∞，R₂ = 2L', 'g₁ = 1，g₂ = 0.5', 'g₁g₂ = 0.5 → 稳定'], 'C₂ 在左侧腔外'),
    (514, '半共心腔', 'flat', 'strong',
     ['R₁ = ∞，R₂ = L', 'g₁ = 1，g₂ = 0', 'g₁g₂ = 0 → 临界'], 'C₂ 落在平面镜上'),
]

parts = []
parts.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 620" width="700" height="620">')
parts.append('  <rect x="0" y="0" width="700" height="620" rx="16" fill="#FFFFFF"/>')
parts.append('  <text x="30" y="40" font-family="%s" font-size="20" font-weight="bold" fill="#b06a00">五种典型腔型：镜子怎么摆，g 各是多少</text>' % F)
parts.append('  <text x="30" y="66" font-family="%s" font-size="13" fill="#5f6368">判稳定的唯一依据是 g₁g₂；镜型只决定 g₁、g₂ 各取什么值</text>' % F)

for yc, name, m1, m2, params, note in rows:
    top, bot = yc - 28, yc + 28
    # 名称
    parts.append('  <text x="40" y="%d" font-family="%s" font-size="12.5" font-weight="bold" fill="#1c1c1e">%s</text>' % (yc + 4, F, name))
    # 腔轴
    parts.append('  <line x1="200" y1="%d" x2="520" y2="%d" stroke="#c9cdd6" stroke-width="1.2" stroke-dasharray="6 5"/>' % (yc, yc))

    def mirror(x, kind, side):
        if kind == 'flat':
            return '  <line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#b06a00" stroke-width="6"/>' % (x, top, x, bot)
        if side == 'L':
            ctrl = x - DEPTH[kind]
        else:
            ctrl = x + DEPTH[kind]
        return ('  <path d="M%d,%d Q%d,%d %d,%d" fill="none" stroke="#b06a00" stroke-width="6"/>'
                % (x, top, ctrl, yc, x, bot))

    parts.append(mirror(225, m1, 'L'))
    parts.append(mirror(495, m2, 'R'))

    # 圆点与标注
    if name == '对称共焦腔':
        parts.append('  <circle cx="215" cy="%d" r="4" fill="#FFFFFF" stroke="#1f3c88" stroke-width="1.6"/>' % yc)
        parts.append('  <circle cx="505" cy="%d" r="4" fill="#FFFFFF" stroke="#1f3c88" stroke-width="1.6"/>' % yc)
        parts.append('  <text x="205" y="%d" font-family="%s" font-size="10.5" text-anchor="end" fill="#1f3c88">C₂</text>' % (yc + 4, F))
        parts.append('  <text x="515" y="%d" font-family="%s" font-size="10.5" fill="#1f3c88">C₁</text>' % (yc + 4, F))
        parts.append('  <circle cx="360" cy="%d" r="4.5" fill="#1f3c88"/>' % yc)
        parts.append('  <text x="370" y="%d" font-family="%s" font-size="10.5" fill="#1f3c88">%s</text>' % (yc - 4, F, note))
    elif name == '对称共心腔':
        parts.append('  <circle cx="360" cy="%d" r="4.5" fill="#1f3c88"/>' % yc)
        parts.append('  <text x="370" y="%d" font-family="%s" font-size="10.5" fill="#1f3c88">%s</text>' % (yc - 4, F, note))
    elif name == '平凹腔':
        parts.append('  <text x="236" y="%d" font-family="%s" font-size="10.5" fill="#5f6368">%s</text>' % (yc + 21, F, note))
    elif name == '半共心腔':
        parts.append('  <circle cx="225" cy="%d" r="4.5" fill="#1f3c88"/>' % yc)
        parts.append('  <text x="234" y="%d" font-family="%s" font-size="10.5" fill="#1f3c88">%s</text>' % (yc + 16, F, note))

    # 右侧参数三行
    ys = [yc - 18, yc + 1, yc + 20]
    for i, p in enumerate(params):
        col = '#5f6368' if i < 2 else '#1f3c88'
        parts.append('  <text x="540" y="%d" font-family="%s" font-size="11.5" fill="%s">%s</text>' % (ys[i], F, col, p))

parts.append('  <text x="30" y="586" font-family="%s" font-size="11.5" fill="#5f6368">灰虚线 = 腔轴；金线 = 镜面；实心蓝点 = 焦点或重合的曲率中心；空心圈 = 共焦腔两片镜各自的曲率中心（各落在对面镜顶点）。镜面弯曲为看清已夸张放大</text>' % F)
parts.append('</svg>')

svg = '\n'.join(parts) + '\n'
p = 'E:/快速传输/839-波动光学与激光原理/figures/fig-16-baby-cavtypes.svg'
io.open(p, 'w', encoding='utf-8').write(svg)
print('written', len(svg))
