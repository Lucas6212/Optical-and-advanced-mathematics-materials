# -*- utf-8 -*-
import io, os, collections

P = r"E:\快速传输\839-波动光学与激光原理"
PATS = [r"\Delta\nu_N", r"\Delta\nu_c", r"\Delta\nu_D", r"\Delta\nu_H",
        r"\Delta\nu_h", r"\Delta\nu_a", r"\Delta\nu"]


def counts(d, suffix):
    c = collections.Counter()
    for f in sorted(os.listdir(d)):
        if not f.endswith(suffix):
            continue
        s = io.open(os.path.join(d, f), encoding="utf-8").read()
        for k in PATS:
            c[k] += s.count(k)
    return c


cur = counts(P, ".md")
print("== 与 _backup5（改名前）对比 ==")
old = counts(os.path.join(P, "scripts", "_backup5"), ".bak5")
for k in PATS:
    print(k, "当前", cur[k], "原", old[k], "差", cur[k] - old[k])
