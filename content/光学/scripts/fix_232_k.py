# -*- utf-8 -*-
"""波数严格定义改为用户指定措辞。"""
import io

p = r"E:\快速传输\839-波动光学与激光原理\02-数学与物理预备-保姆级版.md"
L = io.open(p, encoding="utf-8").read().split("\n")

new = r'''| 波数（空间族） | $k$ | **严格定义**：单位长度内，光波相位的变化率，$k=\dfrac{2\pi}{\lambda}$，满足 $k=\dfrac{\omega}{v}=\dfrac{2\pi\nu}{v}$。<br>**直观理解**：每走 1 米，相位转过多少弧度（“空间角频率”）。 | $\mathrm{rad/m}$ |'''

for i, s in enumerate(L):
    if s.startswith("| 波数（空间族）") and "| $" in s:
        L[i] = new
        print("改行", i + 1)
        break

io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(L))
