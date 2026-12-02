# -*- utf-8 -*-
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"
n = 0
for f in sorted(os.listdir(P)):
    if not f.endswith(".md"):
        continue
    L = io.open(os.path.join(P, f), encoding="utf-8").read().split("\n")
    for i, s in enumerate(L):
        if "频率宽度" in s and "\\Delta\\nu" in s:
            n += 1
            if n <= 10:
                print(f[:12], i + 1, "|", s[:130])
print("带符号的频率宽度行数", n)
