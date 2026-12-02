# -*- coding: utf-8 -*-
import io, os, shutil

root = 'E:/快速传输/839-波动光学与激光原理/figures'
bak = 'E:/快速传输/839-波动光学与激光原理/scripts/_backup18/figures'
if not os.path.isdir(bak):
    os.makedirs(bak, exist_ok=True)

REPL = {
    'fig-04-01.svg': [
        ('平面波：波面是一组互相平行的平面，k 垂直于波面',
         '平面波：等相位面是一组互相平行的平面，k 垂直于等相位面'),
        ('↓ 波面（等相位面）', '↓ 等相位面'),
        ('同一波面上各点相位相同；相邻波面的间距就是一个波长 λ',
         '同一等相位面上各点相位相同；相邻等相位面的间距就是一个波长 λ'),
    ],
    'fig-04-03.svg': [
        ('球面波与傍轴近似：远处的波面看起来几乎是平的',
         '球面波与傍轴近似：远处的等相位面几乎是平的'),
        ('这一段波面', '这一段等相位面'),
        ('球面波源于点光源 S：波面是同心球面，振幅随距离按 1/r 衰减',
         '球面波源于点光源 S：等相位面是同心球面，振幅随距离按 1/r 衰减'),
    ],
    'fig-10-03.svg': [
        ('>波面 Σ</text>', '>等相位面 Σ</text>'),
    ],
    'fig-15-03.svg': [
        ('>高斯光束：双曲线包络 + 球面波前</text>', '>高斯光束：双曲线包络 + 球面等相位面</text>'),
        ('>平面波前</text>', '>平面等相位面</text>'),
        ('红线 = 波前（腰处为平面，远处为球面）', '红线 = 等相位面（腰处为平面，远处为球面）'),
        ('>波前</text>', '>等相位面</text>'),
    ],
    'fig-15-baby-gauss.svg': [
        ('腰处：最细，波前是平面（R 无穷大）', '腰处：最细，等相位面是平面（R 无穷大）'),
        ('越远越粗，波前越接近', '越远越粗，等相位面越接近'),
        ('几乎不变粗，波前近似平面', '几乎不变粗，等相位面近似平面'),
        ('√2 w₀，波前最弯', '√2 w₀，等相位面最弯'),
    ],
    'fig-15-baby-q.svg': [
        ('>波前有多弯</text>', '>等相位面有多弯</text>'),
    ],
    'fig-16-05.svg': [
        ('球面波前', '球面等相位面'),
    ],
}

for fn, pairs in REPL.items():
    p = os.path.join(root, fn)
    txt = io.open(p, encoding='utf-8').read()
    if not os.path.exists(os.path.join(bak, fn)):
        shutil.copy(p, os.path.join(bak, fn))
    n = 0
    for old, new in pairs:
        c = txt.count(old)
        if c == 0:
            print('  !! 未命中', fn, old[:24])
        txt = txt.replace(old, new)
        n += c
    io.open(p, 'w', encoding='utf-8').write(txt)
    print('%-24s 替换 %d 处' % (fn, n))

print('\n=== 复核：图内残留')
for fn in sorted(os.listdir(root)):
    if not fn.endswith('.svg'):
        continue
    t = io.open(os.path.join(root, fn), encoding='utf-8').read()
    if '波前' in t or '波面' in t:
        import re
        bits = re.findall(r'[^<>]{0,8}(?:波前|波面)[^<>]{0,8}', t)
        print(fn, '波前', t.count('波前'), '波面', t.count('波面'), bits[:4])
