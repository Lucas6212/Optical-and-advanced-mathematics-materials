# -*- utf-8 -*-
import io, os

FIG = r"E:\快速传输\839-波动光学与激光原理\figures"
f = os.path.join(FIG, "fig-18-baby-saturation.svg")
s = io.open(f, encoding="utf-8").read()
n = s.count("g·g⁻¹0")
s = s.replace("g·g⁻¹0", "g/g₀")
io.open(f, "w", encoding="utf-8", newline="\n").write(s)
print("reverted:", n)

# md 文件里也查一遍
for fn in sorted(os.listdir(r"E:\快速传输\839-波动光学与激光原理")):
    if not fn.endswith(".md"):
        continue
    p = os.path.join(r"E:\快速传输\839-波动光学与激光原理", fn)
    t = io.open(p, encoding="utf-8").read()
    if "g·g⁻¹" in t:
        print("md hit:", fn, t.count("g·g⁻¹"))
