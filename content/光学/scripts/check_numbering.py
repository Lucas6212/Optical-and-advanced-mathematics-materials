# -*- coding: utf-8 -*-
"""章号 / 节号自检。

标题异常：14–18 章里出现的小节标题，章号与所属文件不符（多半是复制粘贴残留）。
引用异常：正文里的“X.Y 节”在全教材所有章节标题中都查不到（真错号）；
          查得到就是合法的跨章引用，不再报。
"""
import io, os, re

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUM = r"\d{1,2}\.\d{1,2}(?:\.\d{1,2})?"
HEAD = re.compile(r"^#{2,4} (" + NUM + r")")
REF = re.compile(r"(?<![\d.])(" + NUM + r")(\s*[、，]\s*(" + NUM + r"))?(\s*节)")

# 1) 先收集全教材真实存在的节号
exist = set()
for f in sorted(os.listdir(P)):
    if not f.endswith(".md"):
        continue
    with io.open(os.path.join(P, f), encoding="utf-8") as fh:
        for s in fh:
            if s.startswith("#"):
                m = HEAD.match(s)
                if m:
                    exist.add(m.group(1))

# 2) 逐章检查
for ch in range(14, 19):
    fn = [f for f in os.listdir(P) if f.startswith("%d-" % ch) and f.endswith(".md")][0]
    lines = io.open(os.path.join(P, fn), encoding="utf-8").read().split("\n")
    bad_head, bad_ref = [], []
    for i, s in enumerate(lines):
        if re.match(r"^#{2,4} ", s):
            m = HEAD.match(s)
            if m and m.group(1).split(".")[0] != str(ch):
                bad_head.append((i + 1, s))
        elif "节" in s:
            for m in REF.finditer(s):
                ids = [m.group(1)] + ([m.group(3)] if m.group(3) else [])
                miss = [x for x in ids if x not in exist]
                if miss:
                    bad_ref.append((i + 1, m.group(0), "不存在: " + "、".join(miss),
                                    s.strip()[:60]))
                    break
    print("== %s  标题异常 %d  引用异常 %d" % (fn, len(bad_head), len(bad_ref)))
    for b in bad_head[:5]:
        print("   标题:", b)
    for b in bad_ref[:8]:
        print("   引用:", b)
print("\n已收录节号 %d 个" % len(exist))
