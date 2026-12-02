# -*- utf-8 -*-
import io, os, re
ROOT = r"E:\快速传输\839-波动光学与激光原理"
SKIP = {"术语与符号统一-修订说明.md", "_保姆级教材编写标准.md", "物理光学_全本术语与符号.md", "未命名.md"}
pats = [u"总粒子数密度", u"粒子数密度总数", u"总数", u"总原子", u"一共", u"N_{\\text{tot}}", u"N_{tot}", u"粒子数总量", u"总量"]
files = [f for f in sorted(os.listdir(ROOT)) if f.endswith(".md") and f not in SKIP]
for f in files:
    lines = io.open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n")
    for i, ln in enumerate(lines, 1):
        for p in pats:
            if p in ln:
                t = ln.strip()
                print(f[:3], i, "|", t[:150])
                break
