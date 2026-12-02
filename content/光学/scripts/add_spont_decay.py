# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
f = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
L = io.open(f, encoding="utf-8").read().split("\n")

# A. 指数衰减解 + 寿命的含义，插在“寿命”两条 bullet 之后
k = next(i for i, s in enumerate(L) if s.startswith("- 激光上能级往往是**亚稳态**"))
assert L[k + 1] == "" and L[k + 2].startswith("> [!info] 定义：亚稳态"), L[k + 2]
blockA = [
 "**解出来是什么样**：只考虑自发辐射时，$\\mathrm dN_2/\\mathrm dt=-A_{21}N_2$ 的解是**指数衰减**：",
 "",
 "$$N_2(t)=N_2(0)\\,e^{-t/\\tau},\\qquad \\tau=\\frac{1}{A_{21}}$$",
 "",
 "所以“寿命 $\tau$”不是“到点全掉光”，而是**剩到原来的 $1/e\\approx37\\%$ 所需的时间**（半衰期 $t_{1/2}=\\tau\\ln 2\\approx0.69\\tau$）。上能级有 $10^{8}$ 个原子、$\tau=10^{-8}\\ \\mathrm s$，过一个 $\tau$ 还剩约 $3.7\\times10^{7}$ 个。",
 "",
]
L[k + 2:k + 2] = blockA

# B. 完整速率方程提醒，插在 14.2.5 之前
k2 = next(i for i, s in enumerate(L) if s.startswith("## 14.2.5"))
blockB = [
 "> [!warning] 别把 (14-1) 当成完整方程",
 "> 式里的竖线和“自发”下标表示**只算这一项**。把三条通道全写上，上能级的变化是",
 "> $$\\frac{\\mathrm dN_2}{\\mathrm dt}=-A_{21}N_2-B_{21}\\rho(\\nu)N_2+B_{12}\\rho(\\nu)N_1$$",
 "> 前两项让 $N_2$ 减少（自发辐射、受激辐射），第三项让 $N_2$ 增加（受激吸收把原子从 $E_1$ 抬上来）。再加上泵浦项就是 14.3 的速率方程，也正是 14.2.5“为什么必须反转”的数学来源。",
 "",
]
L[k2:k2] = blockB

shutil.copyfile(f, os.path.join(P, "scripts", "_backup7", os.path.basename(f) + ".bak7e"))
io.open(f, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("ok")
