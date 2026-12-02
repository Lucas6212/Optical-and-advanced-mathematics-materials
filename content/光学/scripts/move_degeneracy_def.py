# -*- utf-8 -*-
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"
f14 = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
L = io.open(f14, encoding="utf-8").read().split("\n")

# 取出定义框块（从 > [!info] 定义：简并度 开始，直到连续 "> " 行结束）
start = next(i for i, l in enumerate(L) if l.startswith("> [!info] 定义：简并度"))
end = start
while end + 1 < len(L) and L[end + 1].startswith(">"):
    end += 1
block = L[start:end + 1]
# 连同它前后的空行一起删掉
del L[start:end + 1]
while start - 1 >= 0 and L[start - 1].strip() == "" and start < len(L) and L[start].strip() == "":
    del L[start]
    break

# 插到 "**若两个能级简并度相同**" 之前
k = next(i for i, l in enumerate(L) if l.startswith("**若两个能级简并度相同**"))
k = k - 1 if L[k - 1].strip() == "" else k
L[k:k] = block + [""]

io.open(f14, "w", encoding="utf-8", newline="\n").write("\n".join(L))

for i in range(max(0, k - 6), k + 10):
    print(i + 1, "|", L[i])
print("TABLE ROW:")
print([l for l in L if l.startswith("| $g_1$、$g_2$")])
