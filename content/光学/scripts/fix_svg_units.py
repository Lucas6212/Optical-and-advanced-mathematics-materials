# -*- utf-8 -*-
import io, os, re, shutil, sys
sys.path.insert(0, r"E:\快速传输\839-波动光学与激光原理\scripts")
import unit_notation_all as U

FIG = r"E:\快速传输\839-波动光学与激光原理\figures"
BAK = r"E:\快速传输\839-波动光学与激光原理\scripts\_backup9\figures"
os.makedirs(BAK, exist_ok=True)

changed, n_total = [], 0
for f in sorted(os.listdir(FIG)):
    if not f.endswith(".svg"):
        continue
    p = os.path.join(FIG, f)
    s = io.open(p, encoding="utf-8").read()

    def rep(m):
        global n_total
        tok = m.group(0)
        new = U.frac_to_power_text(tok)
        if not new or new == tok:
            return tok
        n_total += 1
        return new

    s2 = U.PLAIN.sub(rep, s)
    if s2 != s:
        shutil.copyfile(p, os.path.join(BAK, f))
        io.open(p, "w", encoding="utf-8", newline="\n").write(s2)
        changed.append(f)

print("svg changed:", len(changed), "labels:", n_total)
for f in changed:
    print(" ", f)
