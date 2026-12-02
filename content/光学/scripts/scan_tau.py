# -*- utf-8 -*-
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"
pat = re.compile(r"\\tau")
for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本") or f == "未命名.md":
        continue
    L = io.open(os.path.join(P, f), encoding="utf-8").read().split("\n")
    hits = [(i, s) for i, s in enumerate(L) if pat.search(s)]
    if hits:
        print("=== %s (%d) ===" % (f, len(hits)))
        for i, s in hits:
            print("  %d | %s" % (i + 1, s[:210]))
