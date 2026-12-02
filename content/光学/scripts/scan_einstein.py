# -*- utf-8 -*-
import io, os

P = r"E:\快速传输\839-波动光学与激光原理"
keys = ["爱因斯坦自发辐射系数", "爱因斯坦受激吸收系数", "爱因斯坦受激辐射系数",
        "自发辐射系数", "受激吸收系数", "受激辐射系数", "爱因斯坦系数"]
for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本") or f == "未命名.md":
        continue
    s = io.open(os.path.join(P, f), encoding="utf-8").read()
    c = {k: s.count(k) for k in keys}
    c = {k: v for k, v in c.items() if v}
    if c:
        print(f, c)
