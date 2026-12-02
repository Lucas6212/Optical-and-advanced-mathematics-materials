# -*- utf-8 -*-
import io, json

p = r"E:\快速传输\839-波动光学与激光原理\scripts\_defs\registry.json"
d = json.load(io.open(p, encoding="utf-8"))
d["玻尔兹曼常数"] = "14-激光概述与产生机理-保姆级版.md"
io.open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, sort_keys=True))
print("registry entries:", len(d))
