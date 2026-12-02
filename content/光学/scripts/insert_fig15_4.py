# -*- coding: utf-8 -*-
"""15.3.3 插入薄透镜出射角示意图（图 15-4），并把原图 15-4…15-7 顺延为 15-5…15-8。"""
import io, os, re, shutil

p = 'E:/快速传输/839-波动光学与激光原理/15-光线矩阵与高斯光束-保姆级版.md'
bak = 'E:/快速传输/839-波动光学与激光原理/scripts/_backup21/15-光线矩阵与高斯光束-保姆级版.md'
if not os.path.exists(bak):
    shutil.copy(p, bak)

txt = io.open(p, encoding='utf-8').read()

for old in (7, 6, 5, 4):
    src = '*图 15-%d　' % old
    if src not in txt:
        print('未命中', old)
    txt = txt.replace(src, '*图 15-%d　' % (old + 1))

anchor = '''**为什么能简单叠加**：近轴下斯涅尔定律本身是线性的'''
fig = '''![[fig-15-baby-lens-angle.svg|700]]

*图 15-4　薄透镜的出射角是两部分的叠加。上：入射光平行于光轴（$\\theta_1=0$）时，从高度 $y_1$ 射入的光线出射后必过焦点 $F$，偏转角为 $-y_1/f$（高度越高、掰得越狠）。下：入射光自带倾角 $\\theta_1$ 时，这部分倾斜原样保留（虚线是"没有透镜时它本来会走的方向"），再叠加 $-y_1/f$，两条线之间的夹角就是 $\\theta_2=\\theta_1-y_1/f$。*

''' + anchor
if anchor not in txt:
    raise SystemExit('anchor not found')
txt = txt.replace(anchor, fig, 1)
io.open(p, 'w', encoding='utf-8').write(txt)

print('图注:')
for m in re.finditer(r'\*图 15-\d　[^\n]{0,12}', txt):
    print('  ', m.group(0))
