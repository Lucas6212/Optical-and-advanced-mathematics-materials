# -*- coding: utf-8 -*-
"""15.3.4 插入球面镜 f=R/2 示意图（图 15-5），原图 15-5…15-8 顺延为 15-6…15-9。"""
import io, os, re, shutil

p = 'E:/快速传输/839-波动光学与激光原理/15-光线矩阵与高斯光束-保姆级版.md'
bak = 'E:/快速传输/839-波动光学与激光原理/scripts/_backup22/15-光线矩阵与高斯光束-保姆级版.md'
os.makedirs('E:/快速传输/839-波动光学与激光原理/scripts/_backup22', exist_ok=True)
if not os.path.exists(bak):
    shutil.copy(p, bak)

txt = io.open(p, encoding='utf-8').read()
for old in (8, 7, 6, 5):
    src = '*图 15-%d　' % old
    if src not in txt:
        print('未命中', old)
    txt = txt.replace(src, '*图 15-%d　' % (old + 1))

anchor = '**数字验证**：$R=0.40\\ \\mathrm{m}$（凹面镜）'
fig = '''![[fig-15-baby-mirror.svg|700]]

*图 15-5　球面镜的焦距为什么是 $R/2$。平行光在高度 $y$ 处打到凹面镜，该点的法线（虚线，指向曲率中心 $C$）与光轴成 $\\alpha\\approx y/R$；入射光与法线成 $\\alpha$，反射光与法线也成 $\\alpha$，因此反射光相对原方向共偏 $2\\alpha$。它穿过光轴的位置距镜面 $y/(2\\alpha)=R/2$，这就是焦点 $F$；对应的矩阵左下角为 $-2/R$，与 $f=R/2$ 的薄透镜完全相同。下图同时标出 $R$（镜面到 $C$）与 $R/2$（镜面到 $F$）两个长度。*

''' + anchor
if anchor not in txt:
    raise SystemExit('anchor not found')
txt = txt.replace(anchor, fig, 1)
io.open(p, 'w', encoding='utf-8').write(txt)

for m in re.finditer(r'\*图 15-\d　[^\n]{0,14}', txt):
    print('  ', m.group(0))
