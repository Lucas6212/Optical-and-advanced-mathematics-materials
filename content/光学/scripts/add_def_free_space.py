# -*- coding: utf-8 -*-
"""15.3.2 开头补「定义：自由空间」；登记 registry。"""
import io, json, os, shutil

P = 'E:/快速传输/839-波动光学与激光原理/'
p = P + '15-光线矩阵与高斯光束-保姆级版.md'
bak = P + 'scripts/_backup21/15-光线矩阵与高斯光束-保姆级版.md'
os.makedirs(P + 'scripts/_backup21', exist_ok=True)
if not os.path.exists(bak):
    shutil.copy(p, bak)

s = io.open(p, encoding='utf-8').read()
anchor = '## 15.3.2　自由空间：只走一段路\n\n光在均匀介质中直线前进距离 $d$。'
box = '''## 15.3.2　自由空间：只走一段路

> [!info] 定义：自由空间（free space）
> 一段**没有界面、没有光学元件、折射率处处相同**（均匀、各向同性）的空间。光在其中沿直线传播：方向不变（$\\theta_2=\\theta_1$），高度按角度累积（近轴下 $y_2=y_1+d\\,\\theta_1$，严格为 $y_1+d\\tan\\theta_1$）。对应的矩阵是 $M_T=\\begin{pmatrix}1&d\\\\0&1\\end{pmatrix}$（原文 15-3），$\\det M_T=1$：无损耗、不改变方向，只把"斜"兑换成"偏"。
> - **"自由空间"不等于"真空"**：真空只是 $n=1$ 的特例。均匀玻璃内部、两镜之间的空气腔、光纤里一小段均匀段，都算自由空间。本书除特别说明外取 $n=1$（空气）；若在折射率为 $n$ 的介质中、且角度在介质内量，标准做法是把几何路程 $d$ 换成折合路程 $d/n$（839 不涉及）。
> - **"自由空间"也不等于"没有光"**：它说的是这段路上没有东西拦、没有东西掰，光照样在传播。
> - **矩阵形式依赖近轴近似**：$y_2=y_1+d\\tan\\theta_1$ 里的 $\\tan\\theta$ 换成 $\\theta$ 才成为一次式，才装得进矩阵；$\\theta$ 一大，$(1\\ d;0\\ 1)$ 就不再准确（这条"线性是硬要求"见 15.3.1）。

光在均匀介质中直线前进距离 $d$。'''
if anchor not in s:
    raise SystemExit('anchor not found')
s = s.replace(anchor, box, 1)
io.open(p, 'w', encoding='utf-8').write(s)

rp = P + 'scripts/_defs/registry.json'
reg = json.load(io.open(rp, encoding='utf-8'))
reg['自由空间'] = '15-光线矩阵与高斯光束-保姆级版.md'
io.open(rp, 'w', encoding='utf-8').write(json.dumps(reg, ensure_ascii=False, indent=2, sort_keys=True))
print('ok, entries:', len(reg))
