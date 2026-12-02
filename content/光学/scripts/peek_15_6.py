# -*- utf-8 -*-
import io

f = r"E:\快速传输\839-波动光学与激光原理\15-光线矩阵与高斯光束-保姆级版.md"
L = io.open(f, encoding="utf-8").read().split("\n")
for i in range(924, 975):
    print(i + 1, "|", L[i])
print("=== 14 章 271-290 ===")
f2 = r"E:\快速传输\839-波动光学与激光原理\14-激光概述与产生机理-保姆级版.md"
L2 = io.open(f2, encoding="utf-8").read().split("\n")
for i in range(270, 292):
    print(i + 1, "|", L2[i])
