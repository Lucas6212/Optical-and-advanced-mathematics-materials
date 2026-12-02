# -*- utf-8 -*-
"""单位幂指数化：\mathrm{A/B} → \mathrm{A\cdot B^{-1}}，逐文件写回"""
import io, os, re, sys
sys.path.insert(0, r"E:\快速传输\839-波动光学与激光原理\scripts")
import unit_notation_all as U

ROOT = r"E:\快速传输\839-波动光学与激光原理"
total, files_done = 0, 0
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md"):
        continue
    p = os.path.join(ROOT, f)
    s = io.open(p, encoding="utf-8").read()

    def rep(m):
        body = m.group(2)
        if "/" not in body:
            return m.group(0)
        new = U.to_power_tex(body)
        if new is None or new == body:
            return m.group(0)
        return "\\%s{%s}" % (m.group(1), new)

    s2 = U.MACRO.sub(rep, s)
    if s2 != s:
        io.open(p, "w", encoding="utf-8", newline="\n").write(s2)
        total += s2.count("^{-")
        files_done += 1
print("files rewritten:", files_done)
