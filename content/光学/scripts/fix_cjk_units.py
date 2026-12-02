# -*- utf-8 -*-
import io, os, re

ROOT = r"E:\快速传输\839-波动光学与激光原理"
SUBS = [
    ("米/秒", "米·秒⁻¹"),
    ("伏/米", "伏·米⁻¹"),
    ("线/mm", "线·mm⁻¹"),
    ("线/毫米", "线·毫米⁻¹"),
]
cnt = {}
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md"):
        continue
    p = os.path.join(ROOT, f)
    s = io.open(p, encoding="utf-8").read()
    s2 = s
    for a, b in SUBS:
        n = s2.count(a)
        if n:
            cnt[a] = cnt.get(a, 0) + n
            s2 = s2.replace(a, b)
    if s2 != s:
        io.open(p, "w", encoding="utf-8", newline="\n").write(s2)
print(cnt)
