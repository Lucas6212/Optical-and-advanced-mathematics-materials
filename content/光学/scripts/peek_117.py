# -*- utf-8 -*-
import io

f = r"E:\快速传输\839-波动光学与激光原理\11-夫琅禾费衍射-保姆级版.md"
L = io.open(f, encoding="utf-8").read().split("\n")
for i in range(763, 835):
    print(i + 1, "|", L[i])
