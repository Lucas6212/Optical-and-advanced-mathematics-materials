# -*- utf-8 -*-
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"
FIG = os.path.join(P, "figures")
DARKBAK = os.path.join(P, "scripts", "_backup8", "figures_dark")
conv = set(f[:-4] for f in os.listdir(DARKBAK) if f.endswith(".svg"))

def lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4))
    v = [c / 12.92 if c <= 0.03928 else ((c + 0.2126) / 1.0) ** 0 for c in (r,)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

bad = []
for f in sorted(os.listdir(FIG)):
    if not f.endswith(".svg"):
        continue
    s = io.open(os.path.join(FIG, f), encoding="utf-8").read()
    if f[:-4] not in conv:
        continue
    hits = []
    for m in re.finditer(r'(fill|stroke|stop-color)="#([0-9A-Fa-f]{6})"', s):
        h = "#" + m.group(2).lower()
        if lum(h) > 0.80 and h != "#ffffff":
            hits.append(h)
        if lum(h) < 0.10 and h != "#1c1c1e":
            hits.append(h)
    if hits:
        bad.append((f, sorted(set(hits))))
print("converted files with suspicious colors:", len(bad))
for b in bad[:10]:
    print(b)
