# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
f14 = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
shutil.copyfile(f14, os.path.join(P, "scripts", "_backup8", os.path.basename(f14) + ".bak8k"))

L = io.open(f14, encoding="utf-8").read().split("\n")
i = next(k for k, l in enumerate(L) if l.startswith("它们之间不是独立的。1917 年爱因斯坦"))

block = [
    "三个系数各是什么、什么单位，先把定义钉死（三个都只与这对能级和频率有关，是**原子本身的属性**，不随外界光强变）：",
    "",
    "> [!info] 定义：爱因斯坦自发辐射系数（$A_{21}$）",
    "> 一个处在 $E_2$ 的原子，**单位时间内自发跃迁到 $E_1$（并放出一个 $h\\nu=E_2-E_1$ 的光子）的概率**，记 $A_{21}$，"
    "单位 $\\mathrm{s^{-1}}$（“每秒多少次”）。它只管“自己掉”，与外界光场无关——$\\rho(\\nu)=0$ 也照样发生。"
    "宏观速率：$\\left.\\dfrac{\\mathrm dN_2}{\\mathrm dt}\\right|_{\\text{自发}}=-A_{21}N_2$；反过来 $A_{21}=1/\\tau_{sp}$，"
    "$\\tau_{sp}$ 是自发辐射寿命。",
    "",
    "> [!info] 定义：爱因斯坦受激辐射系数（$B_{21}$）",
    "> 在光谱能量密度为 $\\rho(\\nu)$ 的光场里，一个处在 $E_2$ 的原子，**单位时间内被诱导跃迁到 $E_1$ 并再放出一个同频光子的概率**，"
    "按光场强弱折算成 $B_{21}\\rho(\\nu)$（单位 $\\mathrm{s^{-1}}$），比例系数就是 $B_{21}$，单位 $\\mathrm{m^3\\,J^{-1}\\,s^{-2}}$。"
    "宏观速率：$\\left.\\dfrac{\\mathrm dN_2}{\\mathrm dt}\\right|_{\\text{受激}}=-B_{21}\\rho(\\nu)N_2$。它是“被劝着掉”的本领，"
    "大小由 $A_{21}$ 和频率按 $B_{21}=\\dfrac{A_{21}c^{3}}{8\\pi h\\nu^{3}}$ 绑死（见 14.3.3）。",
    "",
    "> [!info] 定义：爱因斯坦受激吸收系数（$B_{12}$）",
    "> 在光谱能量密度为 $\\rho(\\nu)$ 的光场里，一个处在 $E_1$ 的原子，**单位时间内吸收一个 $h\\nu=E_2-E_1$ 的光子、跃迁到 $E_2$ 的概率**，"
    "同样按光场强弱写成 $B_{12}\\rho(\\nu)$（单位 $\\mathrm{s^{-1}}$），比例系数就是 $B_{12}$，单位与 $B_{21}$ 相同。"
    "宏观速率：$\\left.\\dfrac{\\mathrm dN_2}{\\mathrm dt}\\right|_{\\text{吸收}}=+B_{12}\\rho(\\nu)N_1$（下能级少了这么多）。"
    "简并度相同时 $B_{12}=B_{21}$，一般情况下 $g_1B_{12}=g_2B_{21}$。",
    "",
]
L[i:i] = block
io.open(f14, "w", encoding="utf-8", newline="\n").write("\n".join(L))

for k in range(i - 1, i + 20):
    print(k + 1, "|", L[k][:100])
