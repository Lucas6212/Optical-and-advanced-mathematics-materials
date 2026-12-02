# -*- utf-8 -*-
import io, os
ROOT = r"E:\快速传输\839-波动光学与激光原理"
p = ROOT + "\\14-激光概述与产生机理-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

old = u"""下面把 $K=1$ 这个临界点写成增益的判据：$K\\ge1$ 等价于

移项、整理：
"""
new = u"""下面把 $K=1$ 这个临界点写成增益的判据：$K\\ge1$ 等价于

$$\\ln(R_1R_2)+2(g-\\alpha)L\\ge0$$

移项、整理：
"""
assert s.count(old) == 1
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8").write(s)
print("修复了对数式")

# 全书扫“K≥1 / K \ge 1”之类表述
import re
pat = re.compile(u"K\\s*(?:\\\\ge|≥|>=)\\s*1")
SKIP = {"术语与符号统一-修订说明.md", "_保姆级教材编写标准.md", "物理光学_全本术语与符号.md", "未命名.md"}
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md") or f in SKIP:
        continue
    for i, ln in enumerate(io.open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n"), 1):
        if pat.search(ln):
            print(f[:3], i, "|", ln.strip()[:140])
