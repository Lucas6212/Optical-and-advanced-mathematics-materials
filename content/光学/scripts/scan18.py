# -*- utf-8 -*-
import io, os, re
ROOT = r"E:\快速传输\839-波动光学与激光原理"
f = "18-连续激光器的运行特性-保姆级版.md"
L = io.open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n")
pat = re.compile(r"\d[\d\.]*\s*(?:\\times10\^\{[-\d]+\}|×10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹-]+)?\s*\\mathrm\{cm\^")
n = 0
for i, ln in enumerate(L, 1):
    if pat.search(ln):
        n += 1
        print(i, "|", ln.strip()[:200])
print("18 章 数字+cm 行（含表格）:", n)
