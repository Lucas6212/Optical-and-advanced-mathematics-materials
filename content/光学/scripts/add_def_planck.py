# -*- utf-8 -*-
import io, json

p = r"E:\快速传输\839-波动光学与激光原理\scripts\_defs\registry.json"
d = json.load(io.open(p, encoding="utf-8"))
d["普朗克-爱因斯坦关系式"] = "04-平面光波与光的传播-保姆级版.md"
io.open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, sort_keys=True))
print("registry entries:", len(d))
print(d["普朗克-爱因斯坦关系式"])
