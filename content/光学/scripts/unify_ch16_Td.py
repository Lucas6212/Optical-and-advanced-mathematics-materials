# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

subs = [
    ('走过的一段距离记作 $L$（来自 length，长度）。',
     '走过的一段距离记作 $d$（来自英文 distance，距离）。'),
    ('1. **自由走一段距离 $L$**：高度会增加 $L\\tan\\theta\\approx L\\theta$（近轴近似），角度不变。',
     '1. **自由走一段距离 $d$**：高度会增加 $d\\tan\\theta\\approx d\\theta$（近轴近似），角度不变。'),
    ('$$\\text{自由走过 }L:\\qquad y\'=y+L\\theta,\\qquad \\theta\'=\\theta$$',
     '$$\\text{自由走过 }d:\\qquad y\'=y+d\\theta,\\qquad \\theta\'=\\theta$$'),
    ('自由走 $L=0.5\\ \\mathrm{m}$：$y\'=1.0\\ \\mathrm{mm}+500\\ \\mathrm{mm}\\times0=1.0\\ \\mathrm{mm}$',
     '自由走 $d=0.5\\ \\mathrm{m}$：$y\'=1.0\\ \\mathrm{mm}+500\\ \\mathrm{mm}\\times0=1.0\\ \\mathrm{mm}$'),
    ('| $L$ | 念"L" | 走过的一段距离（本章就是腔长） | $\\mathrm m$ |',
     '| $d$ | 念"弟"（distance，距离） | 走过的一段距离；在腔内这一段就是腔长（$d=L$） | $\\mathrm m$ |\n| $L$ | 念"L" | 腔长：两面镜子之间的距离 | $\\mathrm m$ |'),
    ('自由走 $L=1\\ \\mathrm{m}$ 后高度是多少', '自由走 $d=1\\ \\mathrm{m}$ 后高度是多少'),
    ('$$T(L)=\\begin{pmatrix}1&L\\\\0&1\\end{pmatrix},\\qquad M_R=',
     '$$T(d)=\\begin{pmatrix}1&d\\\\0&1\\end{pmatrix},\\qquad M_R='),
    ('$$T(L)\\begin{pmatrix}y\\\\ \\theta\\end{pmatrix}=\\begin{pmatrix}y+L\\theta\\\\ \\theta\\end{pmatrix}$$',
     '$$T(d)\\begin{pmatrix}y\\\\ \\theta\\end{pmatrix}=\\begin{pmatrix}y+d\\theta\\\\ \\theta\\end{pmatrix}$$'),
    ('例如先自由走 $L$、再被镜反射：', '例如先自由走 $d$、再被镜反射：'),
    ('$$M_R\\,T(L)=\\begin{pmatrix}1&0\\\\-\\dfrac{2}{R}&1\\end{pmatrix}\\begin{pmatrix}1&L\\\\0&1\\end{pmatrix}=\\begin{pmatrix}1&L\\\\-\\dfrac{2}{R}&1-\\dfrac{2L}{R}\\end{pmatrix}$$',
     '$$M_R\\,T(d)=\\begin{pmatrix}1&0\\\\-\\dfrac{2}{R}&1\\end{pmatrix}\\begin{pmatrix}1&d\\\\0&1\\end{pmatrix}=\\begin{pmatrix}1&d\\\\-\\dfrac{2}{R}&1-\\dfrac{2d}{R}\\end{pmatrix}$$'),
    ('**数字例子**：$L=0.5\\ \\mathrm{m}$、$R=1.0\\ \\mathrm{m}$，\n\n$$M_R\\,T(L)=\\begin{pmatrix}1&0.5\\\\-2&1-1\\end{pmatrix}',
     '**数字例子**：$d=0.5\\ \\mathrm{m}$、$R=1.0\\ \\mathrm{m}$，\n\n$$M_R\\,T(d)=\\begin{pmatrix}1&0.5\\\\-2&1-1\\end{pmatrix}'),
    ('| $T(L)$ | 念"T 括号 L" | 自由走过距离 $L$ 的矩阵 | 无量纲 |',
     '| $T(d)$ | 念"T 括号 d" | 自由走过距离 $d$ 的矩阵 | 无量纲 |'),
    ('用"先走 $L$ 再反射"的例子说一遍。', '用"先走 $d$ 再反射"的例子说一遍。'),
    ('$$T(L)=\\begin{pmatrix}1&L\\\\0&1\\end{pmatrix}\\quad(\\text{自由走过 }L)',
     '$$T(d)=\\begin{pmatrix}1&d\\\\0&1\\end{pmatrix}\\quad(\\text{自由走过 }d)'),
    ('$$M_{\\rm rt}=M_{R_1}\\,T(L)\\,M_{R_2}\\,T(L)\\qquad\\text{原文 (16-4)}$$',
     '$$M_{\\rm rt}=M_{R_1}\\,T(d)\\,M_{R_2}\\,T(d)\\qquad(d=L)\\qquad\\text{原文 (16-4)}$$'),
    ('光从镜 1 出发，先走 $L$、再被镜 2 反射、再走回来 $L$、再被镜 1 反射。',
     '光从镜 1 出发，先走 $d=L$、再被镜 2 反射、再走回来 $d=L$、再被镜 1 反射。'),
]

for a, b in subs:
    n = t.count(a)
    print(n, '|', a[:44].replace('\n', ' '))
    if n == 1:
        t = t.replace(a, b)

io.open(p, 'w', encoding='utf-8').write(t)
print('left T(L):', t.count('T(L)'))
