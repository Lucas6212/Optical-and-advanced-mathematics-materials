# -*- utf-8 -*-
import io, os, shutil, json

P = r"E:\快速传输\839-波动光学与激光原理"
f14 = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
shutil.copyfile(f14, os.path.join(P, "scripts", "_backup8", os.path.basename(f14) + ".bak8i"))

L = io.open(f14, encoding="utf-8").read().split("\n")

# 1) 替换第 552 行那句模糊解释
k = next(i for i, l in enumerate(L) if l.startswith("**简并度** $g_1,g_2$："))
L[k] = "**若两个能级简并度相同**（$g_1=g_2$，简并度是什么见下框），(14-6) 就退化成"

# 2) 在 $B_{12}=B_{21}$ 之后插入定义框
j = next(i for i, l in enumerate(L) if l.strip() == "$$B_{12}=B_{21}$$")
defn = [
    "> [!info] 定义：简并度（degeneracy，$g$）",
    "> 一个能级 $E_i$ 的简并度 $g_i$，是**能量完全相同、却是不同状态**的量子态的个数："
    "$g_i=$ 满足 $\\hat H|\\alpha\\rangle=E_i|\\alpha\\rangle$ 的独立状态 $|\\alpha\\rangle$ 的个数。"
    "一句话——**同一层楼 $E_i$ 上有 $g_i$ 个“车位”**；$g=1$ 叫**非简并**（只有一种状态），$g>1$ 叫**简并**。",
    "> **怎么用**：能级上的 $N_i$ 个原子是**平摊到这 $g_i$ 个状态**上的，每个状态平均 $N_i/g_i$ 个原子。",
    "> **具体例子**：氢原子 $n=2$ 只有 $E_2=-3.4\\ \\mathrm{eV}$ 这一个能量，却包含 $2s$（1 个状态）与 "
    "$2p$（$m_l=0,\\pm 1$ 共 3 个状态），所以 $g_2=4$；若把电子自旋“上/下”也算进去，每个状态再乘 2，得 $g_2=8$。",
    "> **进公式的两处**：① 玻尔兹曼分布是按**每个状态**写的，故 $\\dfrac{N_2}{N_1}=\\dfrac{g_2}{g_1}e^{-h\\nu/kT}$；"
    "② 反转判据比的是“每个状态的占据”，故 $\\dfrac{N_2}{g_2}>\\dfrac{N_1}{g_1}$，等价写法就是 $g_1B_{12}=g_2B_{21}$。",
]
L[j + 1:j + 1] = [""] + defn

# 3) 符号表"人话"列
for i, l in enumerate(L):
    if l.startswith("| $g_1$、$g_2$ | 简并度"):
        L[i] = ("| $g_1$、$g_2$ | 简并度        | 同一能量上有几个不同量子态（几个“车位”）；$g=1$ 叫非简并"
                "                                   | 无量纲                         | 14.3.3 |")
        break

io.open(f14, "w", encoding="utf-8", newline="\n").write("\n".join(L))

reg_p = os.path.join(P, "scripts", "_defs", "registry.json")
reg = json.load(io.open(reg_p, encoding="utf-8"))
reg["简并度"] = "14"
json.dump(reg, io.open(reg_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok, registry keys:", len(reg))
