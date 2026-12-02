# -*- utf-8 -*-
import io, os, re, collections

ROOT = r"E:\快速传输\839-波动光学与激光原理"
pat = re.compile(r"([\u4e00-\u9fa5]{1,3}/[\u4e00-\u9fa5A-Za-z]{1,6})")
cnt = collections.Counter()
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md"):
        continue
    s = io.open(os.path.join(ROOT, f), encoding="utf-8").read()
    for m in pat.finditer(s):
        cnt[(f, m.group(1))] += 1
for (f, t), n in sorted(cnt.items(), key=lambda x: -x[1])[:30]:
    print(n, "|", f[:14], "|", t)
