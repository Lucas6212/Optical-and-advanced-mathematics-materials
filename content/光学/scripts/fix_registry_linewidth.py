# -*- utf-8 -*-
import io, json

p = r"E:\快速传输\839-波动光学与激光原理\scripts\_defs\registry.json"
r = json.load(io.open(p, encoding="utf-8"))
r["频率宽度"] = r.get("线宽", "(已存在)")
r.pop("线宽", None)
r.pop("线宽`", None)
json.dump(r, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(r), r["频率宽度"])
