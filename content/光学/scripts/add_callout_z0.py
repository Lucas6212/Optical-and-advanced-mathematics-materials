# -*- coding: utf-8 -*-
"""15.7.1 末尾补 "概念：腰的位置 z0 怎么求" callout。"""
import io, os

base = 'E:/快速传输/839-波动光学与激光原理'
md = os.path.join(base, '15-光线矩阵与高斯光束-保姆级版.md')
s = io.open(md, encoding='utf-8').read()

anchor = '## 15.7.2　$z_R$ 的物理意义'
box = (
    '> [!info] 概念：腰的位置 $z_0$ 怎么求\n'
    '> **它解决什么问题**：前面一直假定腰在 $z=0$；实际光束的腰落在任意位置，不先把它定位，$w(z)$、$R(z)$、$q$ 就没有统一的坐标原点。\n'
    '> **一般式**：把 $z$ 换成 $z-z_0$（腰在 $z_0$ 处）：\n'
    '> $$w(z)=w_0\\sqrt{1+\\left(\\frac{z-z_0}{z_R}\\right)^2},\\qquad '
    'R(z)=(z-z_0)\\left[1+\\left(\\frac{z_R}{z-z_0}\\right)^2\\right]$$\n'
    '> **三种求法**（按"手里已知几个量"来选）：\n'
    '> ① **单点反解**（已知 $w_0$，或由 $\\lambda$、$\\theta$ 得 $z_R=\\pi w_0^{2}/\\lambda$）：'
    '$z_0=z\\mp z_R\\sqrt{w^{2}/w_0^{2}-1}$——测点在腰下游取"$-$"，在腰上游取"$+$"。\n'
    '> ② **三点拟合**（不预设任何参数）：令 $u=w^{2}$，拟合 $u=pz^{2}+qz+r$，则 '
    '$z_0=-\\dfrac{q}{2p}$、$w_0=\\sqrt{r-\\dfrac{q^{2}}{4p}}$、$z_R=\\dfrac{w_0}{\\sqrt p}$。\n'
    '> ③ **$q$ 参数**（过元件之后最省事）：$q(z)=z-z_0+\\mathrm i\\,z_R$，故 $z_0=z-\\operatorname{Re}q(z)$；'
    '过系统后令 $\\operatorname{Re}q\'=0$，解出的 $z$ 就是新腰位置，解出 $z_0<0$ 则腰在参考面上游（虚腰）。\n'
    '> **当心欠定**：只有两个测点、又不预设 $w_0$ 或 $z_R$ 时，是"3 个未知、2 个方程"，解不出 $z_0$；'
    '须取三点（第 ② 条），或两点配已知的 $w_0$／$z_R$（第 ① 条）。\n'
    '> **它干什么用**：例题 15-3 的第三步用的就是第 ③ 条；实验上测腰斑位置用第 ①、② 条。\n\n'
)
assert anchor in s
s = s.replace(anchor, box + anchor, 1)
io.open(md, 'w', encoding='utf-8').write(s)
print('ok')
