# -*- coding: utf-8 -*-
"""在 15.0.6 插入双曲线示意图，并把该章已有图注 15-1…15-5 顺延为 15-2…15-6。"""
import io, shutil, os

p = 'E:/快速传输/839-波动光学与激光原理/15-光线矩阵与高斯光束-保姆级版.md'
bak = 'E:/快速传输/839-波动光学与激光原理/scripts/_backup18/15-光线矩阵与高斯光束-保姆级版.md'
if not os.path.exists(bak):
    shutil.copy(p, bak)

txt = io.open(p, encoding='utf-8').read()

# 1) 先倒序顺延旧图号（先改大的，避免连环覆盖）
for old, new in ((5, 6), (4, 5), (3, 4), (2, 3), (1, 2)):
    src = '*图 15-%d　' % old
    dst = '*图 15-%d　' % new
    if src not in txt:
        print('未命中旧图号', old)
    txt = txt.replace(src, dst)

# 2) 插入新图（放在原文 15-16 标准方程之后、数字例子之前）
anchor = '**数字例子**：取 $w_0=0.5\\ \\mathrm{mm}$、$z_R=1.24\\ \\mathrm{m}$，算三个点：'
fig = '''![[fig-15-baby-hyperbola.svg|700]]

*图 15-1　光束外形为什么是"喇叭口"。蓝色上下包络是双曲线的两支：腰处 $w=w_0$ 最细，$z=z_R$ 处 $w=\\sqrt2w_0$（光斑面积翻倍）；琥珀色虚线是远场渐近线 $w=w_0\\lvert z\\rvert/z_R$，其斜率正是半发散角 $\\theta$。两头贴直线、中间圆滑过渡，所以既不是两段直线（腰处会成尖点），也不是抛物线。*

'''
if anchor not in txt:
    print('锚点未命中')
txt = txt.replace(anchor, fig + anchor, 1)

io.open(p, 'w', encoding='utf-8').write(txt)

# 复核
import re
print('图注现状:')
for m in re.finditer(r'\*图 15-\d　', txt):
    print('  ', m.group(0))
print('嵌入图数:', txt.count('![['))
