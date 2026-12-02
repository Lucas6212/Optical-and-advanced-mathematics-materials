# -*- utf-8 -*-
import io

P = r"E:\快速传输\839-波动光学与激光原理"
for name, a, b in (("11-夫琅禾费衍射-保姆级版.md", 786, 800),
                   ("14-激光概述与产生机理-保姆级版.md", 279, 283),
                   ("15-光线矩阵与高斯光束-保姆级版.md", 946, 954),
                   ("15-光线矩阵与高斯光束-保姆级版.md", 929, 931)):
    L = io.open(P + "\\" + name, encoding="utf-8").read().split("\n")
    print("==== %s %d-%d ====" % (name, a + 1, b))
    for i in range(a, b):
        print(i + 1, "|", L[i])
