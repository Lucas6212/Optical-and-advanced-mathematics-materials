# -*- coding: utf-8 -*-
"""检查并修复：定义块被插到章标题（# 第 N 章）之前的情况。"""
import io, os, glob, re

P = r"E:\快速传输\839-波动光学与激光原理"

def load(fn):
    with io.open(os.path.join(P, fn), encoding="utf-8") as h:
        return h.read().split("\n")

def save(fn, lines):
    with io.open(os.path.join(P, fn), "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(lines))

for f in sorted(glob.glob(os.path.join(P, "*.md"))):
    name = os.path.basename(f)
    if not re.match(r"^(0[0-9][A-Z]?|1[0-9])-", name):
        continue
    lines = load(name)
    h1 = next((i for i, s in enumerate(lines) if s.startswith("# 第")), None)
    if h1 is None:
        continue
    bad = [i for i, s in enumerate(lines) if s.strip().startswith("> [!info] 定义：") and i < h1]
    if not bad:
        continue
    print("%s: 块在章标题前 -> 行 %s" % (name, [b + 1 for b in bad]))
    # 取出块
    i = bad[0]
    j = i
    while j < len(lines) and lines[j].lstrip().startswith(">"):
        j += 1
    block = lines[i:j]
    title = block[0].strip().replace("> [!info] 定义：", "")
    # 删除块及其后空行
    rest = lines[:i] + lines[j:]
    while i < len(rest) and rest[i].strip() == "":
        i += 1
    rest = rest[:i] + rest[i:]
    # 找正文中该术语的第一次出现（跳过 frontmatter 与标题行、表格行）
    key = re.split(r"（|\(", title)[0].strip()
    pos = None
    fm_end = 1
    if rest[0].strip() == "---":
        for k in range(1, len(rest)):
            if rest[k].strip() == "---":
                fm_end = k
                break
    for k in range(fm_end, len(rest)):
        s = rest[k]
        if s.startswith("#") or s.lstrip().startswith("|") or s.lstrip().startswith(">"):
            continue
        if key in s:
            pos = k
            break
    if pos is None:
        print("   术语未找到，插在章标题后：", key)
        pos = next(k for k, s in enumerate(rest) if s.startswith("# 第"))
        # 放到标题后第一个空行之后
        p = pos + 1
        while p < len(rest) and rest[p].strip() == "":
            p += 1
        rest[p:p] = [""] + block
        save(name, rest)
        continue
    e = pos
    while e + 1 < len(rest) and rest[e + 1].strip() != "" and not rest[e + 1].startswith("#"):
        e += 1
    rest[e + 1:e + 1] = [""] + block
    save(name, rest)
    print("   已移到正文首现段落后：", key)
