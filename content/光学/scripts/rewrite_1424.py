# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
f = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
L = io.open(f, encoding="utf-8").read().split("\n")

# 14.2.3：保留用户“能量在前”的写法，只补一个空格
k1 = 389
assert L[k1].startswith("**一句话**：处在 $E_2$ 的原子，如果被一个能量恰为")
L[k1] = L[k1].replace("$\\nu=(E_2-E_1)/h$的外来光子", "$\\nu=(E_2-E_1)/h$ 的外来光子")

# 14.2.4：同样写法
k2 = 414
assert L[k2].startswith("**一句话**：处在 $E_1$ 的原子吸收一个 $h\\nu$ 的光子")
L[k2] = ("**一句话**：处在 $E_1$ 的原子吸收一个能量恰为 $E_2-E_1=h\\nu$，即频率恰为 $\\nu=(E_2-E_1)/h$ 的光子，被抬到 $E_2$；"
         "光子消失，光的能量被**消耗**。")

shutil.copyfile(f, os.path.join(P, "scripts", "_backup8", os.path.basename(f) + ".bak8g"))
io.open(f, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print(L[k1])
print(L[k2])
