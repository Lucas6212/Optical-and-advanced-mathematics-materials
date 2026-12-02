# -*- coding: utf-8 -*-
import io, os
P = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
LQ, RQ, DQ = chr(0x201C), chr(0x201D), chr(0x22)
lines = io.open(P, encoding="utf-8").read().split("\n")
assert lines[177].startswith("- **扩写：16.6.2")
lines[177] = lines[177].replace(LQ, DQ).replace(RQ, DQ)
out = "\n".join(lines)
io.open(P, "w", encoding="utf-8", newline="\n").write(out)
print("该行弯引号:", out.split("\n")[177].count(LQ) + out.split("\n")[177].count(RQ))

for f in ("_tmp_quote_audit.py", "_tmp_curly_lines.py"):
    p = os.path.join(r"E:\快速传输\839-波动光学与激光原理\scripts", f)
    if os.path.exists(p):
        os.remove(p)
        print("removed", f)
