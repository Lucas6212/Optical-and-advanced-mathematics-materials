# -*- utf-8 -*-
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
math = re.compile(r"\$\$.*?\$\$|\$[^$\n]*\$", re.S)
bad = []
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md"):
        continue
    s = io.open(os.path.join(ROOT, f), encoding="utf-8").read()
    for m in math.finditer(s):
        seg = m.group(0)
        if seg.count("{") != seg.count("}"):
            bad.append((f, "brace", seg[:90].replace("\n", " ")))
        if "·" in seg or "⁻" in seg:
            bad.append((f, "unicode", seg[:90].replace("\n", " ")))
print("异常:", len(bad))
for b in bad[:15]:
    print(b)
