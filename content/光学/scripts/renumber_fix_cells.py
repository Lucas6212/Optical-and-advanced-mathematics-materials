# -*- utf-8 -*-
"""第 16 章符号表：末列「词源；0.1」里的节号补章前缀。"""
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"
for ch in range(14, 19):
    fn = [f for f in os.listdir(P) if f.startswith("%d-" % ch) and f.endswith(".md")][0]
    L = io.open(os.path.join(P, fn), encoding="utf-8").read().split("\n")
    header, n = "", 0
    for i, s in enumerate(L):
        if s.startswith("|") and (i == 0 or not L[i - 1].startswith("|")):
            header = s
        if not s.startswith("|"):
            header = ""
            continue
        if "首次出现" in header or "第一次出现" in header:
            if "部分" in s:
                continue
            m = re.search(r"；(\d{1,2}\.\d{1,2})\s*$", s.rstrip().rstrip("|"))
            if m and m.group(1).split(".")[0] != str(ch):
                s2 = s[:m.start(1)] + "%d.%s" % (ch, m.group(1)) + s[m.end(1):]
                L[i] = s2
                n += 1
    io.open(os.path.join(P, fn), "w", encoding="utf-8", newline="\n").write("\n".join(L))
    if n:
        print(fn, "补前缀", n)
