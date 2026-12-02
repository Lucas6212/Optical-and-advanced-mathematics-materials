# -*- coding: utf-8 -*-
"""在 15.1.3 插入纵向包络示意图（图 15-2），并把原图 15-2…15-6 顺延为 15-3…15-7。"""
import io, os, re, shutil

p = 'E:/快速传输/839-波动光学与激光原理/15-光线矩阵与高斯光束-保姆级版.md'
bak = 'E:/快速传输/839-波动光学与激光原理/scripts/_backup19/15-光线矩阵与高斯光束-保姆级版.md'
os.makedirs('E:/快速传输/839-波动光学与激光原理/scripts/_backup19', exist_ok=True)
if not os.path.exists(bak):
    shutil.copy(p, bak)

txt = io.open(p, encoding='utf-8').read()

for old in (6, 5, 4, 3, 2):
    src = '*图 15-%d　' % old
    if src not in txt:
        print('未命中旧图号', old)
    txt = txt.replace(src, '*图 15-%d　' % (old + 1))

anchor = '**先给一张数值表建立体感**（第 7 部分会算）：'
fig = '''![[fig-15-baby-envelope.svg|700]]

*图 15-2　正确的图像：高斯型横截面 + 双曲线包络。横向看，光斑中心最亮、向边缘按 $e^{-2}$ 平滑衰减，光强降到中心值的 $13.5\\%$ 处才记为边界——所以"边"是约定，不是硬边；纵向看，包络是一条双曲线：腰处 $w_0$ 最细，一个 $z_R$ 之内只涨到 $\\sqrt2$ 倍，再往外贴着两条直线（斜率即半发散角 $\\theta$）张开。图中竖直箭头标出的 $w(z)$，就是"光斑半径"这个说法的确切含义：包络线到光轴的距离。*

'''
if anchor not in txt:
    raise SystemExit('anchor not found')
txt = txt.replace(anchor, fig + anchor, 1)
io.open(p, 'w', encoding='utf-8').write(txt)

print('图注:')
for m in re.finditer(r'\*图 15-\d　[^\n]{0,14}', txt):
    print('  ', m.group(0))
print('嵌图:', txt.count('![['))
