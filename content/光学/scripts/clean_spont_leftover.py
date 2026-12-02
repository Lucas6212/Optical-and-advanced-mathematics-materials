# -*- utf-8 -*-
import io, os

P = r"E:\快速传输\839-波动光学与激光原理"
f = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
L = io.open(f, encoding="utf-8").read().split("\n")

i = next(k for k, s in enumerate(L) if s.startswith("$$N_2(t)=N_2(0)"))
assert L[i + 2].startswith("所以“寿命 $\\tau$”")
del L[i:i + 4]  # 公式 + 空行 + 段落 + 空行

io.open(f, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("ok")
