# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
f = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
L = io.open(f, encoding="utf-8").read().split("\n")

k = next(i for i, s in enumerate(L) if s.startswith("**一句话**：处在 $E_2$ 的原子，如果被一个能量恰为"))
L[k] = ("**一句话**：处在 $E_2$ 的原子，如果被一个频率恰为 $\\nu=(E_2-E_1)/h$（即光子能量恰为 $E_2-E_1=h\\nu$）的外来光子\u201c撞\u201d上，"
        "会被**劝着**掉到 $E_1$，并**额外**放出一个光子。")

shutil.copyfile(f, os.path.join(P, "scripts", "_backup8", os.path.basename(f) + ".bak8f"))
io.open(f, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print(L[k])
