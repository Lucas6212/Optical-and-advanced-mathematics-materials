# -*- utf-8 -*-
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"
pats = ["\\mathcal{A}", "\\mathcal{A}(\\delta)", "$A(\\delta)$", "\\mathscr{A}"]
tot = {p: 0 for p in pats}
for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本") or f == "未命名.md":
        continue
    s = io.open(os.path.join(P, f), encoding="utf-8").read()
    for p in pats:
        n = s.count(p)
        if n:
            tot[p] += n
            print(f, p, n)
print("TOTAL", tot)
