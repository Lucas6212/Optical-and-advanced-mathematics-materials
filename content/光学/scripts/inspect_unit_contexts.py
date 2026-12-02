# -*- utf-8 -*-
import io, os, re

ROOT = r"E:\快速传输\839-波动光学与激光原理"
toks = ["m/s", "m/rad", "线/mm", "kW/m²", "J/m³", "C/m³", "A/m²"]
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md"):
        continue
    s = io.open(os.path.join(ROOT, f), encoding="utf-8").read()
    for t in toks:
        for m in re.finditer(re.escape(t), s):
            ctx = s[max(0, m.start() - 45):m.end() + 20].replace("\n", "⏎")
            print(f[:6], "|", t, "|", ctx)
