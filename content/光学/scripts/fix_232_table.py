# -*- coding: utf-8 -*-
"""2.3.2 六量表：把「定义」与「直观理解」并为同一栏，每格先严格定义、再直观理解。"""
import io, os

P = r"E:\快速传输\839-波动光学与激光原理"
fn = "02-数学与物理预备-保姆级版.md"
with io.open(os.path.join(P, fn), encoding="utf-8") as h:
    lines = h.read().split("\n")

start = next(i for i, s in enumerate(lines) if s.startswith("**一张总表"))
end = next(i for i, s in enumerate(lines) if s.startswith("**记忆框架：两族"))

rows = [
r'''**一张总表（每个量给两个定义：先**严格定义**（考试要写的那一句，含全部关系式），再**直观理解**（用来记和估的）；括号里是它属于哪一族）**：''',
"",
"| 量 | 符号 | 定义：严格 + 直观 | 单位 |",
"| --- | --- | --- | --- |",
r'''| 波长（空间族） | $\lambda$ | **严格定义**：相邻两个同相位点（如波峰到波峰）之间的距离，满足 $\lambda=\dfrac{v}{\nu}=vT=\dfrac{2\pi}{k}=\dfrac{2\pi v}{\omega}$。<br>**直观理解**：空间快照上“一个完整波形”有多长。 | $\mathrm{m}$ |''',
r'''| 波数（空间族） | $k$ | **严格定义**：单位长度内相位的变化量，$k=\dfrac{2\pi}{\lambda}$，满足 $k=\dfrac{\omega}{v}=\dfrac{2\pi\nu}{v}$。<br>**直观理解**：每走 1 米，相位转过多少弧度（“空间角频率”）。 | $\mathrm{rad/m}$ |''',
r'''| 周期（时间族） | $T$ | **严格定义**：同一地点相位重复一次（转过 $2\pi$）所需的时间，$T=\dfrac{1}{\nu}=\dfrac{2\pi}{\omega}=\dfrac{\lambda}{v}$。<br>**直观理解**：时间曲线上“一个完整周期”有多久。 | $\mathrm{s}$ |''',
r'''| 频率（时间族） | $\nu$ | **严格定义**：单位时间内相位重复的次数（每重复一次转过 $2\pi$），$\nu=\dfrac{1}{T}=\dfrac{\omega}{2\pi}=\dfrac{v}{\lambda}$。<br>**直观理解**：每秒振动几次；由光源决定，跨介质**不变**。 | $\mathrm{Hz}$ |''',
r'''| 角频率（时间族） | $\omega$ | **严格定义**：单位时间内相位转过的弧度数，$\omega=2\pi\nu=\dfrac{2\pi}{T}=kv=\dfrac{2\pi v}{\lambda}$。<br>**直观理解**：时间家族的“角版本”——把“每秒次数”换成“每秒弧度”。 | $\mathrm{rad/s}$ |''',
r'''| 相速度（桥） | $v$（也写 $v_p$） | **严格定义**：等相位面（波峰）沿传播方向推进的速度，$v=v_p=\lambda\nu=\dfrac{\lambda}{T}=\dfrac{\omega}{k}=\dfrac{2\pi\nu}{k}$。<br>**直观理解**：跨族换算的**唯一桥梁**——波形整体平移的快慢。 | $\mathrm{m/s}$ |''',
"",
r'''**读表顺序**：先读严格定义（一句话说清“它是什么量”，关系式全在里面），再读直观理解（一句话说清“怎么记、怎么估”）。两个定义不重复也不冲突，是同一件事的“考试版”与“人话版”。''',
"",
]

lines[start:end] = rows
with io.open(os.path.join(P, fn), "w", encoding="utf-8", newline="\n") as h:
    h.write("\n".join(lines))
print("replaced", start + 1, "->", end)
