# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\14-激光概述与产生机理-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

# 1) 第 5 部分“本节符号清单”改列表式
old1 = r"""> [!note] 本节符号清单
> $I$（光强，$\mathrm{W\cdot m^{-2}}$）、$z$（传播方向坐标，$\mathrm m$）、$g$（增益系数，$\mathrm{m^{-1}}$）、$\alpha$（损耗系数，$\mathrm{m^{-1}}$）、$R_1,R_2$（镜反射率）、$L$（腔长，$\mathrm m$）、$\sigma$（受激辐射截面，$\mathrm{m^2}$）、$\Delta N$（反转粒子数密度，$\mathrm{m^{-3}}$）。
"""
new1 = r"""> [!note] 本节符号清单
> - $I$：光强，$\mathrm{W\cdot m^{-2}}$；$I_0$：刚进入介质时的光强，同一单位；
> - $z$：沿传播方向的坐标，$\mathrm m$；光沿 $+z$ 走时即为走过的距离；
> - $g$：**增益系数**，$\mathrm{m^{-1}}$，$g>0$ 放大、$g<0$ 吸收；
> - $g_{\text{th}}$：**阈值增益系数**，$\mathrm{m^{-1}}$，刚好抵掉往返损耗的增益值（14.5.4）；
> - $\alpha$：**损耗系数**，$\mathrm{m^{-1}}$，含吸收、散射等全部腔内损耗；
> - $R_1$、$R_2$：两镜反射率，无量纲（$0<R<1$，$1$ 为全反射）；
> - $L$：腔长（两镜间距），$\mathrm m$；
> - $K$：往返一次后的光强因子，无量纲，$K=R_1R_2\mathrm e^{2(g-\alpha)L}$；
> - $\sigma$：受激辐射截面，$\mathrm{m^2}$；
> - $\Delta N$：反转粒子数密度，$\mathrm{m^{-3}}$。
"""
assert s.count(old1) == 1, "符号清单未命中"
s = s.replace(old1, new1)

# 2) (14-10) 后：点名阈值增益系数
old2 = r"""式中等号对应阈值 $g_{\text{th}}$（此时 $K=1$）；实际振荡要求 $g$ 略大于 $g_{\text{th}}$。因此阈值公式惯用 $\ge$，而起振判断应写 $>$。
"""
new2 = r"""式中等号对应的就是**阈值增益系数** $g_{\text{th}}$（下标 th 取自英文 *threshold*，即阈值；此时 $K=1$）：它是刚好抵掉往返损耗（腔内吸收、散射与两镜漏光）所需的增益系数，单位 $\mathrm{m^{-1}}$；它并非另一类物理量，只是 $g$ 在阈值上的取值。实际振荡要求 $g$ 略大于 $g_{\text{th}}$，因此阈值公式惯用 $\ge$，而起振判断应写 $>$。（18 章改用单程形式 $g_{\text{th}}=\dfrac{a_i+T/2}{l}$，两者是同一量的不同记法。）
"""
assert s.count(old2) == 1, "阈值句未命中"
s = s.replace(old2, new2)

# 3) 符号表“其余符号”：在 $z$ 行后插入 $g_{\text{th}}$ 行（按行定位，避免对齐空格差异）
L = s.split("\n")
idx = None
for k, ln in enumerate(L):
    if ln.startswith("| $z$") and u"念“贼”" in ln:
        idx = k
        break
assert idx is not None, "z 行未找到"
L.insert(idx + 1, r"| $g_{\text{th}}$ | 念“基 · th”                        | 阈值增益系数：刚好抵掉往返损耗的增益值（th 取自 threshold）                    | $\mathrm{m^{-1}}$                        | 14.5.4 |")
s = "\n".join(L)

io.open(p, "w", encoding="utf-8").write(s)

L = s.split("\n")
print("\n".join(L[798:814]))
print("----- 符号表 -----")
for k in range(58, 66):
    print(k + 1, L[k][:160])
print("----- 阈值句 -----")
k = [j for j, x in enumerate(L) if u"阈值增益系数** $g_{\\text{th}}$" in x][0]
print(k + 1, L[k][:400])
