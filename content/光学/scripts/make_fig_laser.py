# -*- coding: utf-8 -*-
"""生成 14-18 章补充示意图（统一 720x520、白底、既有配色）。"""
import math, io, os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'figures')
FONT = "-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif"


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def head(title, sub):
    return ('  <text x="30" y="42" fill="#b06a00" font-size="18" font-weight="700">%s</text>\n'
            '  <text x="30" y="66" fill="#1c1c1e" font-size="12.5">%s</text>\n') % (esc(title), esc(sub))


def card(x, y, w, h, fill='#f1f4fa', rx=14, op=None):
    o = '' if op is None else ' opacity="%s"' % op
    return '  <rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s/>\n' % (x, y, w, h, rx, fill, o)


def t(x, y, s, size=12, fill='#1c1c1e', anchor='start', weight=None):
    w = '' if weight is None else ' font-weight="%s"' % weight
    a = '' if anchor == 'start' else ' text-anchor="%s"' % anchor
    return '  <text x="%s" y="%s" fill="%s" font-size="%s"%s%s>%s</text>\n' % (x, y, fill, size, w, a, esc(s))


def esup(x, y, pre, sup_, post='', size=12, fill='#1c1c1e', anchor='start', weight=None):
    """pre + 上标 + post 的整段文字。"""
    w = '' if weight is None else ' font-weight="%s"' % weight
    a = '' if anchor == 'start' else ' text-anchor="%s"' % anchor
    s = ('  <text x="%s" y="%s" fill="%s" font-size="%s"%s%s>%s<tspan dy="-5" font-size="%s">%s</tspan>%s</text>\n')
    return s % (x, y, fill, size, w, a, esc(pre), int(round(size * 0.72)), esc(sup_), esc(post))


def line(x1, y1, x2, y2, color='#c9d2e6', w=1.2, dash=None, op=None):
    d = '' if dash is None else ' stroke-dasharray="%s"' % dash
    o = '' if op is None else ' opacity="%s"' % op
    return '  <line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s%s/>\n' % (
        x1, y1, x2, y2, color, w, d, o)


def path(d, color='#1f3c88', w=2, dash=None, marker=None, fill='none', op=None):
    ds = '' if dash is None else ' stroke-dasharray="%s"' % dash
    mk = '' if marker is None else ' marker-end="url(#%s)"' % marker
    o = '' if op is None else ' opacity="%s"' % op
    return ('  <path d="%s" stroke="%s" stroke-width="%s" fill="%s"%s%s%s/>\n'
            % (d, color, w, fill, ds, mk, o))


def mirror(x, y, h, w=11):
    return '  <rect x="%s" y="%s" width="%s" height="%s" rx="4" fill="#1f3c88" opacity="0.85"/>\n' % (x, y, w, h)


def wrap(body, label):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 520" width="720" height="520" '
            'font-family="%s" role="img" aria-label="%s">\n'
            '  <rect width="720" height="520" rx="16" fill="#FFFFFF"/>\n'
            '  <defs>\n'
            '    <marker id="arA" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
            '<path d="M0,0 L7,3 L0,6 Z" fill="#b06a00"/></marker>\n'
            '    <marker id="arB" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
            '<path d="M0,0 L7,3 L0,6 Z" fill="#1f3c88"/></marker>\n'
            '    <marker id="arG" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
            '<path d="M0,0 L7,3 L0,6 Z" fill="#5f6368"/></marker>\n'
            '    <marker id="arT" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
            '<path d="M0,0 L7,3 L0,6 Z" fill="#0f766e"/></marker>\n'
            '  </defs>\n%s</svg>\n') % (FONT, esc(label), body)


# ---------------------------------------------------------------- 14.5.2 指数增长
def fig_exp():
    b = head('增益怎么把光"滚"大：指数增长', '每走 1/g 的距离，光强乘 e ≈ 2.72；换到对数纵轴上看，就是一条直线')
    b += card(20, 88, 336, 300) + card(368, 88, 332, 300)
    b += t(188, 116, '线性纵轴：越走越快', 12.5, '#1f3c88', 'middle', '700')
    b += t(534, 116, '半对数纵轴：一条直线', 12.5, '#1f3c88', 'middle', '700')

    b += line(62, 352, 332, 352) + line(62, 352, 62, 152)
    pts = []
    for k in range(0, 51):
        u = k / 50.0
        pts.append('%.1f,%.1f' % (62 + u * 270, 352 - (math.exp(2.0 * u) - 1) / 6.389 * 196))
    b += path('M' + ' L'.join(pts), '#b06a00', 2.2)
    b += line(197, 352, 197, 200, '#0f766e', 1, '5 4', 0.7)
    b += t(197, 194, 'z = 1/g', 10.5, '#0f766e', 'middle')
    b += t(206, 333, '此处已乘 e ≈ 2.72', 10.5, '#b06a00')
    b += t(50, 300, 'I', 11, '#5f6368')
    b += t(48, 368, 'I₀', 11, '#5f6368')
    b += t(300, 374, 'z →', 11.5, '#1c1c1e', 'middle')

    b += line(396, 352, 668, 352) + line(396, 352, 396, 152)
    pts = []
    for k in range(0, 31):
        u = k / 30.0
        pts.append('%.1f,%.1f' % (396 + u * 272, 352 - u * 200))
    b += path('M' + ' L'.join(pts), '#1f3c88', 2.2)
    b += t(420, 148, 'ln(I/I₀)', 10.5, '#5f6368')
    b += t(468, 244, '斜率 = g', 11, '#1f3c88')
    b += line(474, 250, 496, 274, '#5f6368', 0.9, '4 3', 0.8)
    b += t(560, 374, 'z →', 11.5, '#1c1c1e', 'middle')

    b += card(20, 404, 680, 96)
    b += esup(40, 430, '解 (14-9)：I(z) = I₀·e', 'gz', ' —— g 的单位是 m⁻¹，"每米涨多少个 e"。', 13, '#b06a00', weight='700')
    b += t(40, 453, '1/g 就是"光强涨 e 倍（×2.72）要走的距离"：g = 2.0 m⁻¹ 时正好 0.50 m，与 14.5.2 的算例一致。', 11.5)
    b += t(40, 476, 'g = 0 时曲线拉平；g 为负则同一条式子往下掉（吸收占优）；g_th 是"刚好拉平"的那条线。', 11.5, '#5f6368')
    return wrap(b, '光强随距离指数增长：线性纵轴上是越来越陡的曲线，半对数纵轴上是斜率为 g 的直线')


# ---------------------------------------------------------------- 14.5.4 阈值往返账本
def fig_roundtrip():
    b = head('阈值从哪来：光在一个来回里的收支', '每一趟乘一个增益因子，每次反射掉一块；总增益 K 必须 ≥ 1 才能起振')
    b += card(20, 88, 680, 218)

    b += mirror(100, 140, 130) + mirror(609, 140, 130)
    b += path('M124,190 L595,190', '#1f3c88', 1.8, marker='arB')
    b += path('M596,226 L125,226', '#b06a00', 1.8, marker='arA')
    b += t(130, 182, '出发 I₀', 11, '#1f3c88')
    b += esup(470, 182, '去程放大 ×e', 'gL', '', 11, '#1f3c88')
    b += esup(470, 246, '回程再放大 ×e', 'gL', '', 11, '#b06a00')
    b += t(130, 246, '回到 M₁：再乘 R₁R₂', 11, '#b06a00')
    b += line(355, 140, 355, 270, '#c9d2e6', 1, '6 5', 0.9)
    b += t(355, 128, '增益介质：净增益 (g − α)，长度 L', 11, '#0f766e', 'middle')
    b += t(105, 292, 'M₁　R₁', 11, '#5f6368', 'middle')
    b += t(614, 292, 'M₂　R₂', 11, '#5f6368', 'middle')
    b += t(355, 292, '光程 2L', 11, '#5f6368', 'middle')

    chips = [(30, '① 去程 L', '×e<sup>gL</sup>（净增益）', '#1f3c88'),
             (200, '② 打 M₂', '×R₂（R₂ < 1）', '#1f3c88'),
             (370, '③ 回程 L', '×e<sup>gL</sup>，再 ×e<sup>−2αL</sup>', '#b06a00'),
             (540, '④ 打 M₁', '×R₁（R₁ < 1）', '#b06a00')]
    b += card(30, 316, 155, 62, '#e8edf7', 10)
    b += t(42, 339, '① 去程 L', 11.5, '#1f3c88', weight='700')
    b += esup(42, 360, '×e', 'gL', '（净增益）', 10.5, '#5f6368')
    b += card(200, 316, 155, 62, '#e8edf7', 10)
    b += t(212, 339, '② 打 M₂', 11.5, '#1f3c88', weight='700')
    b += t(212, 360, '×R₂（R₂ < 1）', 10.5, '#5f6368')
    b += card(370, 316, 155, 62, '#e8edf7', 10)
    b += t(382, 339, '③ 回程 L', 11.5, '#b06a00', weight='700')
    b += esup(382, 360, '×e', 'gL', '，再 ', 10.5, '#5f6368')
    b += esup(430, 360, '×e', '−2αL', '', 10.5, '#5f6368')
    b += card(540, 316, 155, 62, '#e8edf7', 10)
    b += t(552, 339, '④ 打 M₁', 11.5, '#b06a00', weight='700')
    b += t(552, 360, '×R₁（R₁ < 1）', 10.5, '#5f6368')

    b += card(20, 396, 680, 104)
    b += esup(40, 424, 'K = R₁R₂·e', '2(g−α)L', ' ≥ 1　⟺　g ≥ α + (1/2L)·ln[1/(R₁R₂)]', 13, '#b06a00', weight='700')
    b += t(40, 448, '这条不等式的临界值就是阈值增益系数 g_th：往返一趟刚好不赔不赚。', 11.5)
    b += t(40, 472, 'K = 1 只是临界点：能维持已有的光、不能增长，初始无光则始终无光；K < 1 逐趟衰减，几次往返就熄灭。', 11.5, '#5f6368')
    return wrap(b, '往返一趟的收支账本：去程放大、反射损失、回程放大、再反射损失，总因子 K 必须大于 1')


# ---------------------------------------------------------------- 14.6.4 筛 vs 生
def fig_filter():
    b = head('普通光源"筛"，激光"生"', '"单色 + 准直"有两条路：一条是扔掉不要的，一条是只让要的长起来')
    b += card(20, 88, 332, 324) + card(368, 88, 332, 324)
    b += t(186, 114, '普通光源 + 滤光片 + 透镜', 12.5, '#1f3c88', 'middle', '700')
    b += t(534, 114, '激光：增益介质 + 谐振腔', 12.5, '#b06a00', 'middle', '700')

    b += '<circle cx="56" cy="176" r="14" fill="#b06a00" opacity="0.75"/>\n'
    for ang in (-60, -30, 0, 30, 60):
        b += line(56, 176, 56 + 34 * math.cos(math.radians(ang)), 176 + 34 * math.sin(math.radians(ang)), '#b06a00', 1.2, None, 0.55)
    b += t(56, 212, '白光', 10.5, '#5f6368', 'middle')
    b += '<rect x="126" y="144" width="15" height="64" rx="3" fill="#1f3c88" opacity="0.35"/>\n'
    b += t(134, 136, '滤光片', 10.5, '#5f6368', 'middle')
    b += '<ellipse cx="210" cy="176" rx="9" ry="30" fill="#b06a00" opacity="0.45"/>\n'
    b += t(210, 136, '透镜', 10.5, '#5f6368', 'middle')
    for dy in (-10, 0, 10):
        b += path('M226,%d L300,%d' % (176 + dy, 176 + dy * 1.5), '#1f3c88', 1.4, marker='arB')
    b += t(300, 128, '出射', 10.5, '#5f6368', 'middle')
    b += path('M134,226 L134,270', '#5f6368', 1.4, marker='arG')
    b += t(146, 248, '绝大部分波长被挡掉（白扔）', 10.5, '#5f6368')
    b += t(40, 318, '"筛"：先造出一大堆，再扔掉不要的', 11.5, '#1c1c1e', weight='700')
    b += t(40, 342, '结果：谱线窄了一点、方向收了一点，', 11)
    b += t(40, 360, '但能量几乎全丢，且不能放大——', 11)
    b += t(40, 378, '出射仍是"窄带 + 有点发散"。', 11)

    b += mirror(386, 150, 96, 10) + mirror(646, 150, 96, 10)
    b += '<rect x="492" y="150" width="70" height="96" rx="8" fill="#0f766e" opacity="0.22"/>\n'
    b += t(527, 206, '增益', 10.5, '#0f766e', 'middle', '700')
    b += t(527, 222, '介质', 10.5, '#0f766e', 'middle', '700')
    b += path('M406,172 L634,172', '#1f3c88', 1.6, marker='arB')
    b += path('M634,224 L406,224', '#b06a00', 1.6, marker='arA')
    b += path('M656,180 L706,180', '#0f766e', 1.8, marker='arT')
    b += t(672, 168, '输出', 10.5, '#0f766e', 'middle')
    b += t(527, 138, '只有 2L = qλ 的波长站得住', 10.5, '#5f6368', 'middle')
    b += t(390, 318, '"生"：只让对得上的那一个长起来', 11.5, '#1c1c1e', weight='700')
    b += t(390, 342, '腔一遍遍挑：不满足 2L = qλ 的直接走掉；', 11)
    b += t(390, 360, '留下来的每趟都被放大一次，越走越强。', 11)
    b += t(390, 378, '结果：窄带 + 小发散角 + 可放大。', 11)

    b += card(20, 428, 680, 72)
    b += t(40, 456, '分界线不在"光有多纯"，而在"有没有反馈回路"。', 13, '#b06a00', weight='700')
    b += t(40, 480, '普通光是减法的筛：光只走一趟，没有累积；激光是加法的生：光来回跑，每趟都赚一点。', 12)
    return wrap(b, '普通光源经滤光片与透镜是减法的筛选，激光靠增益介质与谐振腔是加法的生长')


# ---------------------------------------------------------------- 15.9.2 焦深
def fig_focus():
    b = head('聚焦之后：焦斑能"细"多长一段', '腰斑 w₀′ 只在两倍瑞利长度之内基本不变；这段长度就是焦深')
    b += card(20, 88, 680, 300)

    zx, zy, dz, w0 = 360, 300, 62, 22
    b += '<rect x="%d" y="178" width="%d" height="204" fill="#e8edf7" opacity="0.9"/>\n' % (zx - dz, 2 * dz)
    b += t(zx, 168, '焦深 = 2×瑞利长度', 11.5, '#1f3c88', 'middle', '700')
    for s in (-1, 1):
        b += line(zx + s * dz, 184, zx + s * dz, 396, '#1f3c88', 1, '5 4', 0.8)

    for s in (-1, 1):
        pts = []
        for k in range(0, 41):
            u = -4.0 + k * 0.2
            pts.append('%.1f,%.1f' % (zx + u * dz, zy + s * w0 * math.sqrt(1 + u * u)))
        b += path('M' + ' L'.join(pts), '#1f3c88', 2.2)

    b += line(80, zy, 656, zy, '#c9d2e6', 1.4)
    b += t(660, 316, 'z →', 11.5, '#1c1c1e')
    b += t(zx - 12, zy - 34, 'w₀′', 12, '#b06a00', 'end', '700')
    b += path('M%d,354 L%d,354' % (zx, zx + dz), '#b06a00', 1.2, marker='arA')
    b += path('M%d,354 L%d,354' % (zx, zx - dz), '#b06a00', 1.2, marker='arA')
    b += t(zx + dz // 2, 378, '瑞利长度', 10.5, '#b06a00', 'middle')
    b += t(zx - dz // 2, 378, '瑞利长度', 10.5, '#b06a00', 'middle')
    b += t(700, 148, '远处：θ ≈ λ/(πw₀′)', 10.5, '#0f766e', 'end')

    b += card(20, 404, 680, 96)
    b += t(40, 430, '由 15.7.2：走一个瑞利长度光斑面积翻倍。向两边各走一段，"面积不到两倍"的区间就是焦深。', 12.5, '#b06a00', weight='700')
    b += t(40, 453, 'DOF = 2πw₀′²/λ，也可写成 2λf²/(πwₗ²)，即 (15-23)(15-24)。', 11.5)
    b += t(40, 476, '焦斑与焦深是跷跷板：焦距减半，光斑减半而焦深只剩四分之一 —— 精密加工必须配自动对焦。', 11.5, '#5f6368')
    return wrap(b, '高斯光束聚焦后的双曲线包络、腰斑、瑞利长度与焦深范围')


# ---------------------------------------------------------------- 16.6.1 四类损耗
def fig_loss():
    b = head('腔里的损耗：哪些是"白扔的"，哪些是"故意漏的"', '四类来源：几何偏折、衍射、透射、吸收散射；只有透射那一项是有用的输出')

    items = [
        (20, 88, '几何偏折损耗', '白扔', '#5f6368',
         ['光线往返时横向一点点跑偏，', '最后走出镜面；稳定腔里很小，', '非稳腔里它是主要损耗。'], 'geo'),
        (372, 88, '衍射损耗', '白扔', '#5f6368',
         ['镜面尺寸有限，边缘的光被', '切掉一块；菲涅耳数 N 越小，', '边缘占比越大，漏得越多。'], 'diff'),
        (20, 246, '透射损耗', '有用', '#0f766e',
         ['输出镜故意留的透过率 T：', '光从这里射出去，就是输出；', '调 T 是在输出与阈值间做交易。'], 'trans'),
        (372, 246, '吸收与散射', '白扔', '#5f6368',
         ['镜面镀膜不理想、介质不纯，', '颗粒把光散射到腔外；', '只能靠工艺压下去。'], 'abs'),
    ]
    for x, y, name, tag, tagc, lines_, icon in items:
        b += card(x, y, 328, 146)
        tc = '#0f766e' if tag == '有用' else '#b06a00'
        b += t(x + 18, y + 30, name, 13, tc, weight='700')
        b += '<rect x="%d" y="%d" width="46" height="20" rx="9" fill="%s" opacity="0.14"/>\n' % (x + 264, y + 15, tagc)
        b += t(x + 287, y + 29, tag, 10.5, tagc, 'middle', '700')
        for i, ln in enumerate(lines_):
            b += t(x + 18, y + 60 + i * 22, ln, 11, '#1c1c1e')
        # 右侧小图标
        ix, iy = x + 218, y + 52
        if icon == 'geo':
            b += mirror(ix + 8, iy, 78, 7) + mirror(ix + 82, iy + 6, 78, 7)
            b += path('M%d,%d L%d,%d L%d,%d L%d,%d' % (ix + 16, iy + 18, ix + 90, iy + 30, ix + 16, iy + 44, ix + 86, iy + 62),
                      '#b06a00', 1.4, marker='arA')
        elif icon == 'diff':
            b += mirror(ix + 10, iy, 86, 7)
            for dy in (-30, -12, 6):
                b += path('M%d,%d L%d,%d' % (ix + 17, iy + 14, ix + 96, iy + 44 + dy), '#b06a00', 1.2, '5 4', 0.85)
        elif icon == 'trans':
            b += mirror(ix + 40, iy, 86, 7)
            b += path('M%d,%d L%d,%d' % (ix + 6, iy + 44, ix + 36, iy + 44), '#1f3c88', 1.6, marker='arB')
            b += path('M%d,%d L%d,%d' % (ix + 50, iy + 44, ix + 98, iy + 44), '#0f766e', 1.8, marker='arT')
        else:
            b += mirror(ix + 10, iy, 86, 7)
            for cx_, cy_ in ((ix + 46, iy + 26), (ix + 66, iy + 44), (ix + 58, iy + 66), (ix + 84, iy + 24)):
                b += '<circle cx="%d" cy="%d" r="3" fill="#5f6368" opacity="0.55"/>\n' % (cx_, cy_)
            b += path('M%d,%d L%d,%d' % (ix + 30, iy + 52, ix + 90, iy + 18), '#5f6368', 1.1, '4 3', 0.7)
            b += path('M%d,%d L%d,%d' % (ix + 30, iy + 60, ix + 80, iy + 86), '#5f6368', 1.1, '4 3', 0.7)

    b += card(20, 406, 680, 94)
    b += t(40, 434, '四类损耗合起来就是单程损耗率 δ（或损耗系数 α）；阈值里出现的是 (α + T/2L) 两项。', 12.5, '#b06a00', weight='700')
    b += t(40, 458, 'α 都是白扔的，越小人越舒服；T 是故意漏的，漏多了阈值抬高、漏少了输出取不出来（最佳值见 18.7）。', 11.5)
    b += t(40, 480, '衍射损耗与 N 的关系见 16.6.3：N ≫ 1 时边缘影响可忽略，N ≪ 1 时腔的横向约束基本失效。', 11.5, '#5f6368')
    return wrap(b, '谐振腔四类损耗：几何偏折、衍射、透射输出与吸收散射，其中透射是有用输出')


# ---------------------------------------------------------------- 16.6.4 模式体积
def fig_volume():
    b = head('模式体积：腔里那根"光管"有多粗', '腔的几何体积是 πa²L，真正有光的只是一根细管，截面远小于镜面')
    b += card(20, 88, 680, 240)

    m1, m2, cy, a = 124, 602, 200, 96
    b += mirror(116, cy - a, 2 * a, 10) + mirror(602, cy - a, 2 * a, 10)
    b += t(121, cy - a - 10, 'a', 11.5, '#5f6368', 'middle')
    b += t(607, cy - a - 10, 'a', 11.5, '#5f6368', 'middle')

    zx = (m1 + m2) // 2
    dzr, w0 = zx - m1, 16
    up, lo = [], []
    for k in range(0, 61):
        u = -1.0 + k * (2.0 / 60)
        up.append('%.1f,%.1f' % (zx + u * dzr, cy - w0 * math.sqrt(1 + u * u)))
        lo.append('%.1f,%.1f' % (zx + u * dzr, cy + w0 * math.sqrt(1 + u * u)))
    b += path('M' + ' L'.join(up) + ' L' + ' L'.join(reversed(lo)) + ' Z', '#1f3c88', 1.4, fill='#1f3c88', op=0.15)
    b += t(zx + 26, cy - 2, 'w₀', 12, '#1f3c88', 'start', '700')
    b += t(zx + 26, cy + 24, '光管', 11, '#5f6368')

    b += path('M%d,316 L%d,316' % (126, 602), '#b06a00', 1.2, marker='arA')
    b += path('M%d,316 L%d,316' % (602, 126), '#b06a00', 1.2, marker='arA')
    b += t(364, 308, '腔长 L', 11, '#b06a00', 'middle')

    b += card(20, 344, 680, 156)
    b += t(40, 372, '有效模式体积：把模场截面 ∫πw²(z)dz 沿轴积起来；共焦腔 ≈ πw₀²L，对称腔多一项 L³/12zR²。', 12.5, '#b06a00', weight='700')
    b += t(40, 397, '镜面积 πa² 与管截面 πw₀² 差上一两个量级：几何体积里只有很小一部分真正有光。', 11.5)
    b += t(40, 421, '同样的腔内功率，模式体积越小光强越大：饱和更厉害、阈值更低，但也更容易烧坏元件。', 11.5)
    b += t(40, 445, '量级：w₀² ∝ λL ⇒ 模式体积 ∝ λL²，腔长加倍模式体积涨 4 倍；共焦腔算例见 16.6.4（约 110 mm³）。', 11, '#5f6368')
    return wrap(b, '腔内的光管与模式体积：两面大镜子之间只有一根细管真正有光')


# ---------------------------------------------------------------- 18.8 频率牵引
def fig_pulling():
    b = head('频率牵引：腔说"在这里"，原子说"再往中间点"', '实际振荡频率 ν 两边都不站，偏向增益更大的谱线中心 ν₀')
    b += card(20, 88, 680, 292)

    axy, x0, x1 = 340, 70, 660
    c0, hw, peak = 380, 55, 190
    for i in range(-4, 5):
        xm = c0 + i * 62
        if x0 + 12 < xm < x1 - 12:
            b += line(xm, axy, xm, 250, '#1f3c88', 1.6, None, 0.45)
    pts = []
    for k in range(0, 121):
        x = x0 + k * (x1 - x0) / 120.0
        pts.append('%.1f,%.1f' % (x, axy - peak / (1 + ((x - c0) / hw) ** 2)))
    b += path('M' + ' L'.join(pts), '#b06a00', 2.0)
    b += line(x0, axy, x1, axy, '#c9d2e6', 1.4)
    b += t(656, 362, '频率 ν →', 11, '#1c1c1e', 'end')
    b += line(c0, axy, c0, 146, '#b06a00', 1, '5 4', 0.75)
    b += t(c0, 138, '原子：ν₀（增益最大）', 11, '#b06a00', 'middle')

    b += t(c0 + 62 + 6, 234, 'νq', 11.5, '#1f3c88', 'start', '700')

    xact = c0 + 62 - 18
    b += line(xact, axy, xact, 200, '#0f766e', 1.8)
    b += path('M%d,306 L%d,306' % (c0 + 62, xact + 1), '#0f766e', 1.4, marker='arT')
    b += t(c0 + 62 + 8, 302, 'δ', 10.5, '#0f766e', 'start', '700')
    b += t(c0 + 62 + 22, 302, '（示意放大）', 9.5, '#5f6368')

    b += line(80, 118, 108, 118, '#0f766e', 1.8)
    b += t(114, 122, 'ν：实际振荡频率，被从 νq 拉向 ν₀', 10.5, '#0f766e')
    b += line(80, 144, 108, 144, '#1f3c88', 1.6, None, 0.5)
    b += t(114, 148, 'νq 等：无源腔纵模，等间隔 c/2L（梳子）', 10.5, '#1f3c88')

    b += card(20, 396, 680, 104)
    b += t(40, 424, 'ν = νq + (ν₀ − νq)·Δν腔/(Δν腔 + Δν原子)：谁的频率宽度小，谁说话算数。', 12.5, '#b06a00', weight='700')
    b += t(40, 448, '无源腔宽度 Δν腔 是 MHz 级、原子线宽 Δν原子 是 GHz 级 ⇒ 大多数激光器由腔定频率，只被原子拉一点点。', 11.5)
    b += t(40, 472, '两个极限：Δν腔 ≪ Δν原子 ⇒ ν ≈ νq；Δν原子 ≪ Δν腔 ⇒ ν ≈ ν₀。', 11, '#5f6368')
    return wrap(b, '频率牵引：腔纵模与原子增益曲线共同决定实际振荡频率，ν 被拉向谱线中心')


FIGS = {'fig-14-baby-exp.svg': fig_exp(),
        'fig-14-baby-roundtrip.svg': fig_roundtrip(),
        'fig-14-baby-filter.svg': fig_filter(),
        'fig-15-baby-focus.svg': fig_focus(),
        'fig-16-baby-loss.svg': fig_loss(),
        'fig-16-baby-volume.svg': fig_volume(),
        'fig-18-baby-pulling.svg': fig_pulling()}

for name, s in FIGS.items():
    with io.open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(s)
print('written:', len(FIGS))
