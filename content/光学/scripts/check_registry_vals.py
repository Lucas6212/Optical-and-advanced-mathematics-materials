# -*- utf-8 -*-
import io, json, collections

P = r"E:\快速传输\839-波动光学与激光原理"
r = json.load(io.open(P + r"\scripts\_defs\registry.json", encoding="utf-8"))
vals = collections.Counter(r.values())
print(vals.most_common(5))
print(r.get("频率宽度"), r.get("干涉级次"))
