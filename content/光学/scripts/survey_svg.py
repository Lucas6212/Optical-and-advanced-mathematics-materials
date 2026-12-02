# -*- utf-8 -*-
import io, os, re, collections

P = r"E:\快速传输\839-波动光学与激光原理\figures"
fs = [f for f in os.listdir(P) if f.endswith(".svg")]
print("svg count", len(fs))
c = collections.Counter()
bgs = collections.Counter()
for f in fs:
    s = io.open(os.path.join(P, f), encoding="utf-8").read()
    for m in re.findall(r'fill="#([0-9a-fA-F]{3,8})"', s):
        c["#" + m.lower()] += 1
    m = re.search(r'<rect[^>]*fill="#([0-9a-fA-F]{3,8})"', s)
    bgs["#" + (m.group(1).lower() if m else "none")] += 1
print("bg fills:", bgs.most_common(10))
print("colors:", c.most_common(25))
