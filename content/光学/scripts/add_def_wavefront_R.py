# -*- coding: utf-8 -*-
"""15.7.1 补 "定义：波前曲率半径" callout（放在 (15-14) 之后）。"""
import io, json, os

base = 'E:/快速传输/839-波动光学与激光原理'
md = os.path.join(base, '15-光线矩阵与高斯光束-保姆级版.md')
s = io.open(md, encoding='utf-8').read()

anchor = '**第三，$z_R$ 是谁**（原文 (15-15)）：'
box = (
    '> [!info] 定义：波前曲率半径（radius of curvature of the wavefront）\n'
    '> **一句话定位**：高斯光束在某一截面上，等相位面"相当于多大一个球面"——那个等效球面的半径，记 $R(z)$，单位 $\\mathrm m$。\n'
    '> 严格说，近轴高斯光束的等相位面不是球面，只是**接近球面**；在近轴近似下取二阶近似，它等同于半径 '
    '$R(z)=z\\left[1+(z_R/z)^2\\right]$ 的球面。所以 $R$ 是"等效球面"的半径，并不意味着腰心真有一个点光源。\n'
    '> 三条要点：\n'
    '> ① 腰处 $z=0$：$R\\to\\infty$，等相位面是**平面**（可看作"半径无穷大的球面"）；\n'
    '> ② $z=z_R$：$R=2z_R$ 取**最小值**，等相位面最弯——最弯的地方不在远处，而在瑞利长度附近；\n'
    '> ③ $z\\gg z_R$：$R\\approx z$，曲率中心回到腰心，看起来就像从腰心发出的球面波。\n'
    '> 符号：$z$ 从腰算起、沿 $+z$ 方向为正；$R>0$ 是扩散的波前（球心在光束上游），$R<0$ 是会聚的波前，$R=\\infty$ 是平面波前。'
    '它与光斑半径 $w(z)$ 一起装进 $q$ 参数（见 15.8.1）：$\\dfrac{1}{q}=\\dfrac{1}{R}-\\mathrm i\\dfrac{\\lambda}{\\pi w^{2}}$。\n'
    '> **不要读成**：不是"光传播了多远"（那是 $z$），不是"光斑半径"（那是 $w$），也不是 15.3.4 里球面镜的曲率半径 $R$'
    '（那是元件的属性，本节是光束的属性，同名不同义）。\n\n'
)
assert anchor in s
s = s.replace(anchor, box + anchor, 1)
io.open(md, 'w', encoding='utf-8').write(s)

# 台账登记
reg = os.path.join(base, 'scripts', '_defs', 'registry.json')
d = json.load(io.open(reg, encoding='utf-8'))
d['波前曲率半径'] = '15-光线矩阵与高斯光束-保姆级版.md'
io.open(reg, 'w', encoding='utf-8', newline='\n').write(json.dumps(d, ensure_ascii=False, indent=2))
print('ok, registry', len(d))
