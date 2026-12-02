# -*- utf-8 -*-
import io, os

P = r"E:\快速传输\839-波动光学与激光原理"
for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本"):
        continue
    L = io.open(os.path.join(P, f), encoding="utf-8").read().split("\n")
    for i, s in enumerate(L):
        if "峰值一半" in s or "峰值的一半" in s:
            print(f, i + 1, "|", s[:230])
print("=== mathcal A 残留 ===")
for f in sorted(os.listdir(P)):
    if not f.endswith(".md"):
        continue
    s = io.open(os.path.join(P, f), encoding="utf-8").read()
    if "\\mathcal{A}" in s:
        print(f, s.count("\\mathcal{A}"))
