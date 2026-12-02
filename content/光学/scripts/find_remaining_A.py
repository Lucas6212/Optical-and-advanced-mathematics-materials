# -*- utf-8 -*-
import io

f = r"E:\快速传输\839-波动光学与激光原理\09-多光束干涉与F-P干涉仪-保姆级版.md"
L = io.open(f, encoding="utf-8").read().split("\n")
for i, s in enumerate(L):
    if "mathcal{A}" in s:
        print(i + 1, "|", s)
