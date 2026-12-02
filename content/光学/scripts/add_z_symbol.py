# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\14-激光概述与产生机理-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

old_bullet = u"- $\\mathrm dI/\\mathrm dz$：光强每走 $1\\ \\mathrm m$ 增加多少；\n- $g$：**增益系数**"
new_bullet = u"- $\\mathrm dI/\\mathrm dz$：光强每走 $1\\ \\mathrm m$ 增加多少；\n- $z$：沿传播方向的坐标，单位 $\\mathrm m$；光沿 $+z$ 走时就是走过的距离；\n- $g$：**增益系数**"
assert s.count(old_bullet) == 1
s = s.replace(old_bullet, new_bullet)

old_row = u"| $g$         | 增益系数       | 光每走 $1\\ \\mathrm m$ 按 $e$ 的几次方变强                          | $\\mathrm{m^{-1}}$           | 14.5.1 |\n"
new_row = old_row + u"| $z$         | 念“贼”       | 沿传播方向的坐标；均匀介质里就是走过的距离                              | $\\mathrm{m}$                | 14.5.1 |\n"
assert s.count(old_row) == 1
s = s.replace(old_row, new_row)

io.open(p, "w", encoding="utf-8").write(s)
for i in (47, 59, 60, 61, 808, 809, 810, 811, 812):
    pass
L = s.split("\n")
print(L[58]); print(L[59]); print(L[60])
print("---")
print(L[807]); print(L[808]); print(L[809]); print(L[810]); print(L[811])
