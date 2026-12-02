# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
s = io.open(p, encoding="utf-8").read()

anchor = u"- **第 2 章**：2.3.2 节六量表改为"
assert anchor in s

bullet = (
u"- **统一：粒子数 → 粒子数密度、反转粒子数 → 反转粒子数密度（2026-11-22）**："
u"$N_1,N_2$ 一直是**数密度**（$\\mathrm{m^{-3}}$，可由 $g=\\sigma\\Delta N$ 的单位链 $\\mathrm{m^{2}\\cdot m^{-3}=m^{-1}}$ 自检），"
u"但全书常简称“粒子数”，符号表人话栏还写“原子个数（每立方米）”，容易被读成纯计数（“一共几个”）。"
u"统一为：$N$（$N_1,N_2,N_i,N_{\\text{tot}}$）一律称**粒子数密度**，$\\Delta N$、$\\Delta N_0$、$\\Delta N_{\\text{th}}$ 一律称**反转粒子数密度**；"
u"含义统一写成“每立方米有多少个原子（不是‘一共几个’）”，需要时补 $N=N_{\\text{tot}}/V$ 的换算。"
u"落地：14 章 19 处、17 章 40 处、18 章 20 处、19 章 8 处，共 87 处（其中“反转粒子数”32 处）。"
u"**术语“粒子数反转”（population inversion）保持原名不改**（它是现象名，不是量名），"
u"定义框标题、第 4 部分大标题、自检题与小结里的 10 处均原样保留。定义条数不变（171）。\n"
)
s = s.replace(anchor, bullet + anchor, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("ok")
# 复核残留
for f in ["14-激光概述与产生机理-保姆级版.md", "17-光场与物质的相互作用-保姆级版.md", "18-连续激光器的运行特性-保姆级版.md", "19-附录-公式速查与模拟卷.md"]:
    t = io.open(r"E:\快速传输\839-波动光学与激光原理" + "\\" + f, encoding="utf-8").read()
    import re
    left = [m.group(0) for m in re.finditer(u"反?粒子数(?![密反])", t)]
    print(f, "残留裸“粒子数”:", len(left))
