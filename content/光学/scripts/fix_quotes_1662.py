# -*- coding: utf-8 -*-
import io
P = r"E:\快速传输\839-波动光学与激光原理\16-光学谐振腔-保姆级版.md"
LQ, RQ, DQ = chr(0x201C), chr(0x201D), chr(0x22)
lines = io.open(P, encoding="utf-8").read().split("\n")
targets = [1244, 1251, 1253, 1257, 1265, 1279, 1280, 1298]   # 1-indexed
for n in targets:
    idx = n - 1
    assert LQ in lines[idx], n
    lines[idx] = lines[idx].replace(LQ, DQ).replace(RQ, DQ)
out = "\n".join(lines)
io.open(P, "w", encoding="utf-8", newline="\n").write(out)
print("剩余弯引号行:", [i + 1 for i, ln in enumerate(out.split("\n")) if LQ in ln or RQ in ln])
