# -*- utf-8 -*-
"""补漏：允许宏体内再嵌一层花括号（如 W/m^{2}），并处理 \\mathrm A/m 这种无花括号写法"""
import io, os, re, sys
sys.path.insert(0, r"E:\快速传输\839-波动光学与激光原理\scripts")
import unit_notation_all as U

ROOT = r"E:\快速传输\839-波动光学与激光原理"
MACRO2 = re.compile(r"\\(mathrm|text|si|unit|textrm)\{((?:[^{}]|\{[^{}]*\})*)\}")
MACRO_NB = re.compile(r"\\(mathrm)\s+([A-Za-z]+(?:/[A-Za-z0-9^]+))")

total = 0
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md"):
        continue  # noqa
    p = os.path.join(ROOT, f)
    if not f.endswith(".md"):
        continue
    s = io.open(p, encoding="utf-8").read()

    def rep(m):
        body = m.group(2)
        if "/" not in body:
            return m.group(0)
        flat = body.replace("{", "").replace("}", "")
        new = U.to_power_tex(flat)
        if new is None:
            return m.group(0)
        return "\\%s{%s}" % (m.group(1), new)

    s2 = MACRO2.sub(rep, s)

    def rep2(m):
        return "\\mathrm{%s}" % U.to_power_tex(m.group(2))

    s3 = MACRO_NB.sub(rep2, s2)
    if s3 != s:
        io.open(p, "w", encoding="utf-8", newline="\n").write(s3)
        total += 1

print("files changed:", total)
