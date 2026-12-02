# -*- utf-8 -*-
import io, os, json

P = r"E:\快速传输\839-波动光学与激光原理"
for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本") or f == "未命名.md":
        continue
    L = io.open(os.path.join(P, f), encoding="utf-8").read().split("\n")
    for i, s in enumerate(L):
        if "共振" in s:
            print("%s %d | %s" % (f, i + 1, s[:200]))
d = json.load(io.open(os.path.join(P, "scripts", "_defs", "registry.json"), encoding="utf-8"))
print("registry 共振?", [k for k in d if "共振" in k])
