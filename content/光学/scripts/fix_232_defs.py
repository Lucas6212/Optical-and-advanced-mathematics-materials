# -*- utf-8 -*-
"""2.3.2 表：修正波长、波数的严格定义；补频率、相速度的直观定义。"""
import io, os

P = r"E:\快速传输\839-波动光学与激光原理"
fn = "02-数学与物理预备-保姆级版.md"

rows = {
"| 波长（空间族）": r'''| 波长（空间族） | $\lambda$ | **严格定义**：**同一时刻**、沿传播方向相邻两个同相位点（如波峰到波峰）之间的距离，满足 $\lambda=\dfrac{v}{\nu}=vT=\dfrac{2\pi}{k}=\dfrac{2\pi v}{\omega}$。<br>**直观理解**：空间快照上“一个完整波形”有多长。 | $\mathrm{m}$ |''',
"| 波数（空间族）": r'''| 波数（空间族） | $k$ | **严格定义**：相位对空间坐标的变化率，$k=\dfrac{\mathrm{d}\phi}{\mathrm{d}x}=\dfrac{2\pi}{\lambda}$，满足 $k=\dfrac{\omega}{v}=\dfrac{2\pi\nu}{v}$。<br>**直观理解**：每走 1 米，相位转过多少弧度（“空间角频率”）。 | $\mathrm{rad/m}$ |''',
"| 频率（时间族）": r'''| 频率（时间族） | $\nu$ | **严格定义**：单位时间内完成的完整振动次数（每完成一次相位转 $2\pi$），$\nu=\dfrac{1}{T}=\dfrac{\omega}{2\pi}=\dfrac{v}{\lambda}$。<br>**直观理解**：数一数每秒振动几次；它由光源决定，跨介质**不变**。 | $\mathrm{Hz}$ |''',
"| 相速度（桥）": r'''| 相速度（桥） | $v$（也写 $v_p$） | **严格定义**：等相位面（波峰）沿传播方向推进的速度，$v=v_p=\lambda\nu=\dfrac{\lambda}{T}=\dfrac{\omega}{k}=\dfrac{2\pi\nu}{k}$。<br>**直观理解**：盯住一个波峰看它跑多快——波形整体平移的快慢；它也是跨族换算的**唯一桥梁**。 | $\mathrm{m/s}$ |''',
}

with io.open(os.path.join(P, fn), encoding="utf-8") as h:
    lines = h.read().split("\n")

for i, s in enumerate(lines):
    for key, new in rows.items():
        if s.startswith(key) and "| $" in s:
            lines[i] = new
            print("改:", key, "行", i + 1)
            break

with io.open(os.path.join(P, fn), "w", encoding="utf-8", newline="\n") as h:
    h.write("\n".join(lines))
