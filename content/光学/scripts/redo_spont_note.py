# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
f = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
L = io.open(f, encoding="utf-8").read().split("\n")


def cut(start_marker, end_marker=None):
    i0 = next(i for i, s in enumerate(L) if s.startswith(start_marker))
    i1 = i0
    while L[i1] != "":
        i1 += 1
    del L[i0:i1 + 1]  # 含结尾空行


cut("**解出来是什么样**")
cut("> [!warning] 别把 (14-1) 当成完整方程")

k = next(i for i, s in enumerate(L) if s.startswith("- $A_{21}$：**每个原子**每秒自发掉下来的概率"))
assert L[k + 1] == ""
L[k + 2:k + 2] = ["**读成一句话**：$N_2$ 对时间的导数就等于 $-A_{21}N_2$——单位时间内上能级少掉的原子数 $=$ 每个原子的漏出概率乘以现有原子数。", ""]

shutil.copyfile(f, os.path.join(P, "scripts", "_backup7", os.path.basename(f) + ".bak7f"))
io.open(f, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("ok")
