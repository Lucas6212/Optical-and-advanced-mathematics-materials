# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

old_def = """> [!info] 定义：光学谐振腔（optical resonator，简称谐振腔、腔）
> 两面（或多面）反射镜按确定的几何关系围成的空间，光在其中往返传播、反复经过同一段增益介质；侧面不封闭，横向只靠镜面（或光阑）的有限尺寸限制，所以又叫**开腔**。
> 判据与量法：由 $L,R_1,R_2$ 算 $g_i=1-L/R_i$，稳定条件 $0\\le g_1g_2\\le1$；纵模间隔 $\\Delta\\nu=c/(2nL)$；衍射损耗用菲涅耳数 $N_{\\mathrm F}=a^2/(\\lambda L)$ 衡量。

"""
assert old_def in t, 'old definition block not found'
t = t.replace(old_def, '')

new_def = """> [!info] 定义：光学谐振腔（optical resonator，简称谐振腔、腔）
> **是什么**：两面（或多面）反射镜按固定几何关系围成的空间，光在其中往返传播，每走完一个来回回到同一横截面。因两镜面法线沿同一条直线（**共轴**）、侧面敞开只靠镜面尺寸限光，故属**开腔**（与之相对的是侧壁封闭的微波闭腔）。
> **判据**：由腔长 $L$ 与两镜曲率半径 $R_1,R_2$ 定 $g_i=1-L/R_i$——$0<g_1g_2<1$ 为稳定腔，$g_1g_2=0$ 或 $=1$ 为临界腔，$g_1g_2<0$ 或 $>1$ 为非稳腔；腔内能留下的是往返一周相位为 $2\\pi$ 整数倍的那些频率，$\\nu_q=q\\,c/(2nL)$（**纵模**），横向则只允许镜面截得住的少数几种场分布（**横模**）。
> **量法**：纵模间隔 $\\Delta\\nu=c/(2nL)$；横向约束的强弱用菲涅耳数 $N_{\\mathrm F}=a^2/(\\lambda L)$ 衡量，$N_{\\mathrm F}$ 越小衍射损耗越大。

"""

anchor = '> [!info] 仪器档案：光学谐振腔\n'
assert anchor in t
t = t.replace(anchor, new_def + anchor, 1)

old_one = '> **一句话**：两块反射镜构成的腔，给光提供反馈、选纵模/横模，是激光器的三要素之一。'
new_one = '> **定位**：激光器的三要素之一——用镜面提供反馈、选纵模与横模（严谨定义见上）。'
assert old_one in t
t = t.replace(old_one, new_one)

io.open(p, 'w', encoding='utf-8').write(t)
print('done')
