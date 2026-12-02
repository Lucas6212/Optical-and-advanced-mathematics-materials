# -*- utf-8 -*-
import io

f = r"E:\快速传输\839-波动光学与激光原理\09-多光束干涉与F-P干涉仪-保姆级版.md"
L = io.open(f, encoding="utf-8").read().split("\n")
for i in range(255, 300):
    print(i + 1, "|", L[i])
print("---- 425-445 ----")
for i in range(424, 452):
    print(i + 1, "|", L[i])
print("---- 570-590 ----")
for i in range(570, 592):
    print(i + 1, "|", L[i])
