# -*- utf-8 -*-
import io, os, re

ROOT = r"E:\快速传输\839-波动光学与激光原理"
UNIT = r"(?:kW|MW|GW|cm|mm|nm|µm|kg|mol|rad|Hz|Pa|sr|eV|m|s|g|J|W|V|A|C|F|H|N|S|K|T)"
math_pat = re.compile(r"\$\$.*?\$\$|\$[^$\n]*\$", re.S)
slash = re.compile(r"(?<![A-Za-z0-9])" + UNIT + r"/" + UNIT)
hits = []
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md"):
        continue
    s = io.open(os.path.join(ROOT, f), encoding="utf-8").read()
    for m in math_pat.finditer(s):
        seg = m.group(0)
        for mm in slash.finditer(seg):
            hits.append((f, mm.group(0), seg[:80].replace("\n", " ")))
print("数学段内（非宏）残留商式:", len(hits))
for h in hits[:25]:
    print(h)
