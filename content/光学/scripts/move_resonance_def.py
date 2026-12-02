# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
f = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
L = io.open(f, encoding="utf-8").read().split("\n")

# 取出错位的 callout 块（含其后空行）
i0 = next(i for i, s in enumerate(L) if s.startswith("> [!info] 定义：共振"))
i1 = i0
while L[i1].startswith(">") or L[i1] == "":
    i1 += 1
block = L[i0:i1]
assert block[-1] == "", block[-1]
del L[i0:i1]

# 插到“生活类比”之后
k = next(i for i, s in enumerate(L) if s.startswith("**生活类比**：一把钥匙开一把锁"))
assert L[k + 1] == ""
L[k + 2:k + 2] = block

shutil.copyfile(f, os.path.join(P, "scripts", "_backup7", os.path.basename(f) + ".bak7d"))
io.open(f, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("moved", len(block), "lines")
