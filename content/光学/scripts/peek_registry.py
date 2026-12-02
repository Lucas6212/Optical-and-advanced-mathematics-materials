# -*- utf-8 -*-
import io, json

p = r"E:\快速传输\839-波动光学与激光原理\scripts\_defs\registry.json"
d = json.load(io.open(p, encoding="utf-8"))
print(type(d), len(d))
items = list(d.items())[:5]
print(items)
print("衍射极限" in d, "艾里函数" in d)
for k in ("艾里函数", "相位差半宽度", "波长半宽度"):
    if k in d:
        print(k, "->", d[k])

doc = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
L = io.open(doc, encoding="utf-8").read().split("\n")
for i, s in enumerate(L):
    if s.strip().startswith("| 11 |"):
        print("DOC", i + 1, "|", s)
