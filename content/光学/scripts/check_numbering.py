# -*- coding: utf-8 -*-
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"
NUM = r"\d{1,2}\.\d{1,2}(?:\.\d{1,2})?"

for ch in range(14, 19):
    fn = [f for f in os.listdir(P) if f.startswith("%d-" % ch) and f.endswith(".md")][0]
    lines = io.open(os.path.join(P, fn), encoding="utf-8").read().split("\n")
    bad_head, bad_ref = [], []
    for i, s in enumerate(lines):
        if re.match(r"^#{2,4} ", s):
            m = re.match(r"^#{2,4} (" + NUM + r")", s)
            if m and m.group(1).split(".")[0] != str(ch):
                bad_head.append((i + 1, s))
        elif "节" in s:
            for m in re.finditer(r"(?<![\d.])(" + NUM + r")(\s*[、，]\s*(" + NUM + r"))?(\s*节)", s):
                if m.group(1).split(".")[0] != str(ch):
                    bad_ref.append((i + 1, m.group(0), s.strip()[:60]))
                    break
    print("== %s  标题异常 %d  引用异常 %d" % (fn, len(bad_head), len(bad_ref)))
    for b in bad_head[:5]:
        print("   标题:", b)
    for b in bad_ref[:8]:
        print("   引用:", b)
