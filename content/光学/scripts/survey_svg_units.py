# -*- utf-8 -*-
import io, os, re, collections, sys
sys.path.insert(0, r"E:\快速传输\839-波动光学与激光原理\scripts")
import unit_notation_all as U

FIG = r"E:\快速传输\839-波动光学与激光原理\figures"
cnt = collections.Counter()
for f in sorted(os.listdir(FIG)):
    if not f.endswith(".svg"):
        continue
    s = io.open(os.path.join(FIG, f), encoding="utf-8").read()
    for m in U.PLAIN.finditer(s):
        cnt[(f, m.group(0))] += 1
print("svg 内单位商式:", sum(cnt.values()))
for (f, t), n in cnt.most_common(40):
    print(n, "|", f, "|", t)
