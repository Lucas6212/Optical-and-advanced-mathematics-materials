# -*- utf-8 -*-
import io, os, re, sys
sys.path.insert(0, r"E:\快速传输\839-波动光学与激光原理\scripts")
import unit_notation_all as U

p = r"E:\快速传输\839-波动光学与激光原理\18-连续激光器的运行特性-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

def rep(m):
    body = m.group(2)
    if "/" not in body:
        return m.group(0)
    new = U.to_power_tex(body)
    if new is None or new == body:
        return m.group(0)
    return "\\%s{%s}" % (m.group(1), new)

s1 = U.MACRO.sub(rep, s)
print("after macro:", s1.count("W/m^2"), s1.count("W\\cdot m^{-2}"), s1 != s)

pieces = re.split(r"(\$\$.*?\$\$|\$[^$\n]*\$)", s1, flags=re.S)
print("pieces:", len(pieces))
s2 = "".join(pieces)
print("join same?", s2 == s1, "W/m^2:", s2.count("W/m^2"))
