# -*- coding: utf-8 -*-
import io

p = 'figures/fig-15-baby-collimate.svg'
t = io.open(p, encoding='utf-8').read()
t = t.replace('w₀″', 'w₀′').replace('θ″', 'θ′')
io.open(p, 'w', encoding='utf-8').write(t)
print('svg primes fixed', t.count('w₀′'), t.count('θ′'))

p2 = '15-光线矩阵与高斯光束-保姆级版.md'
m = io.open(p2, encoding='utf-8').read()
anchor = '**结果**：光束从 $0.20\\ \\mathrm{mm}$ 扩到 $0.50\\ \\mathrm{mm}$，发散角从 $1.01\\ \\mathrm{mrad}$ 降到 $0.40\\ \\mathrm{mrad}$，好了 $2.5$ 倍。**这就是"扩束准直"：先把光束放大，再让它走远**。'
block = anchor + '''

![[fig-15-baby-collimate.svg|700]]

*图 15-13　准直：把束腰放大。束腰放在透镜前焦面（距透镜 $f$），出射束腰落在后焦面上，半径放大到 $w_0'\\approx\\lambda f/(\\pi w_0)$；发散角由 $\\lambda/(\\pi w_0)$ 降到 $w_0/f$，缩小 $z_R/f$ 倍。两个束腰之间相距 $2f$，两边各标一个 $f$。*'''
assert m.count(anchor) == 1, m.count(anchor)
m = m.replace(anchor, block)
io.open(p2, 'w', encoding='utf-8').write(m)
print('md inserted')
