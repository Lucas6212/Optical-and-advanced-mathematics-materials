# -*- utf-8 -*-
import io, os

P = r"E:\快速传输\839-波动光学与激光原理"
keys = ["衍射极限", "衍射反比律", "衍射极限倍数", "光学极限", "极限角", "衍射极限角"]
for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本") or f == "未命名.md":
        continue
    L = io.open(os.path.join(P, f), encoding="utf-8").read().split("\n")
    for i, s in enumerate(L):
        for k in keys:
            if k in s:
                print("[%s] %s %d | %s" % (k, f, i + 1, s[:200]))
                break
