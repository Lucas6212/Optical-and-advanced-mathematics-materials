import io

p = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

# 图号顺延：16-13..16-10 → 16-14..16-11
for a, b in [('*图 16-13　', '*图 16-14　'), ('*图 16-12　', '*图 16-13　'),
             ('*图 16-11　', '*图 16-12　'), ('*图 16-10　', '*图 16-11　')]:
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)

anchor = '镜面光斑直径约 $0.68\\ \\mathrm{mm}$，所以镜子直径做到 $2\\sim3\\ \\mathrm{mm}$ 就够——这就是小型氦氖激光器镜片很小的原因。'
assert t.count(anchor) == 1, t.count(anchor)

fig = (anchor + '\n'
       '\n![[fig-16-baby-symcav.svg|700]]\n'
       '\n*图 16-10　对称腔的几何。两面镜同为曲率半径 $R$、间距 $L$，束腰落在腔的正中央（$z=0$），两镜各距 $L/2$；'
       '光斑按 $w(z)=w_0\\sqrt{1+(z/z_R)^2}$ 向外张开，到 $\\lvert z\\rvert=z_R$ 处正好长到 $\\sqrt2\\,w_0$。'
       '本例 $g=0.5$（$L=0.50\\ \\mathrm m$、$R=1.0\\ \\mathrm m$）：$z_R=0.433\\ \\mathrm m$ 比半腔长 $0.25\\ \\mathrm m$ 还长，'
       '瑞利区早就伸到腔外，腔内只用到光斑最细的那一段——所以镜面光斑 $w_1=0.34\\ \\mathrm{mm}$ 只比束腰 $0.30\\ \\mathrm{mm}$ 大 15%，'
       '画在图上几乎一样粗。虚线是腔外按同一规律继续张开的部分（横向尺寸已放大，$z_R$ 与 $L$ 的比例是真实的）。'
       '下方三张卡就是原文 (16-11) 的三式与本节数值。*\n')
t = t.replace(anchor, fig)

io.open(p, 'w', encoding='utf-8').write(t)
print('done')
