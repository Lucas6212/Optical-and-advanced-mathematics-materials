# -*- utf-8 -*-
"""把 2.3.2 表剩余两行也写成紧凑格式，保持整表一致。"""
import io

p = r"E:\快速传输\839-波动光学与激光原理\02-数学与物理预备-保姆级版.md"
L = io.open(p, encoding="utf-8").read().split("\n")

R = {
"| 周期（时间族）": r'''| 周期（时间族） | $T$ | **严格定义**：同一地点相位重复一次（转过 $2\pi$）所需的时间，$T=\dfrac{1}{\nu}=\dfrac{2\pi}{\omega}=\dfrac{\lambda}{v}$。<br>**直观理解**：时间曲线上“一个完整周期”有多久。 | $\mathrm{s}$ |''',
"| 角频率（时间族）": r'''| 角频率（时间族） | $\omega$ | **严格定义**：单位时间内相位转过的弧度数，$\omega=2\pi\nu=\dfrac{2\pi}{T}=kv=\dfrac{2\pi v}{\lambda}$。<br>**直观理解**：时间家族的“角版本”——把“每秒次数”换成“每秒弧度”。 | $\mathrm{rad/s}$ |''',
}
for i, s in enumerate(L):
    for k, v in R.items():
        if s.startswith(k) and "| $" in s and "  |" in s:
            L[i] = v
            print("紧凑化:", k)

io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(L))
