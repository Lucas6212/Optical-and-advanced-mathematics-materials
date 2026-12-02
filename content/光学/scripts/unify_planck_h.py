# -*- utf-8 -*-
import io, os, re

ROOT = r"E:\快速传输\839-波动光学与激光原理"
SKIP = {"术语与符号统一-修订说明.md", "_保姆级教材编写标准.md", "物理光学_全本术语与符号.md", "未命名.md"}

files = [f for f in os.listdir(ROOT) if f.endswith(".md") and f not in SKIP]
n_h = n_name = 0
for f in files:
    p = os.path.join(ROOT, f)
    s = io.open(p, encoding="utf-8").read()
    o = s
    s = s.replace(r"6.63\times10^{-34}", r"6.626\times10^{-34}")
    c = o.count(r"6.63\times10^{-34}")
    n_h += c
    k = s.count("普朗克常量")
    s = s.replace("普朗克常量", "普朗克常数")
    n_name += k
    if s != o:
        io.open(p, "w", encoding="utf-8").write(s)
print("h 6.63->6.626:", n_h, " 普朗克常量->常数:", n_name)

# 定点修两处随 h 变化的中间数值
fixes = [
    ("18-连续激光器的运行特性-保姆级版.md",
     r"\frac{1.989\times10^{-25}}{1.064\times10^{-6}}",
     r"\frac{1.988\times10^{-25}}{1.064\times10^{-6}}"),
    ("18-连续激光器的运行特性-保姆级版.md",
     "先算系数 $1.989/1.064=1.869$",
     "先算系数 $1.988/1.064=1.868$"),
]
for f, a, b in fixes:
    p = os.path.join(ROOT, f)
    s = io.open(p, encoding="utf-8").read()
    assert a in s, (f, a)
    s = s.replace(a, b)
    io.open(p, "w", encoding="utf-8").write(s)
    print("fixed:", f, "->", b[:40])

p = os.path.join(ROOT, "17-光场与物质的相互作用-保姆级版.md")
s = io.open(p, encoding="utf-8").read()
print("3.62 出现次数:", s.count(r"3.62\times10^{-19}"))
s = s.replace(r"3.62\times10^{-19}", r"3.61\times10^{-19}")
io.open(p, "w", encoding="utf-8").write(s)

# 复核：残留 6.63
for f in files:
    s = io.open(os.path.join(ROOT, f), encoding="utf-8").read()
    if "6.63" in s:
        print("残留 6.63:", f, [l.strip()[:70] for l in s.split("\n") if "6.63" in l])
