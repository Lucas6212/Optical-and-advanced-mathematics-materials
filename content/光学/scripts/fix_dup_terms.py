# -*- coding: utf-8 -*-
"""去掉重复/残缺的定义块：干涉级次只留第 8 章，缺级只留第 11 章，光栅方程单独成条。"""
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"

def load(fn):
    with io.open(os.path.join(P, fn), encoding="utf-8") as h:
        return h.read().split("\n")

def save(fn, lines):
    with io.open(os.path.join(P, fn), "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(lines))

def drop_block(lines, title):
    """删除标题为 title 的整块（含尾部空行）。"""
    n = 0
    i = 0
    out = []
    while i < len(lines):
        if lines[i].strip() == "> [!info] 定义：" + title:
            j = i
            while j < len(lines) and lines[j].lstrip().startswith(">"):
                j += 1
            i = j
            while i < len(lines) and lines[i].strip() == "":
                i += 1
            if out and out[-1].strip() != "":
                out.append("")
            n += 1
            continue
        out.append(lines[i]); i += 1
    return out, n

# 11 章：删掉重复的干涉级次定义
l, n = drop_block(load("11-夫琅禾费衍射-保姆级版.md"), "干涉级次（$m$）")
save("11-夫琅禾费衍射-保姆级版.md", l); print("11 删 干涉级次:", n)

# 12 章：删空块「缺级（missing order）」与重复的「缺级」，光栅方程单独成条
l = load("12-衍射光栅与泰伯效应-保姆级版.md")
out, i, n1, n2 = [], 0, 0, 0
while i < len(l):
    s = l[i].strip()
    if s == "> [!info] 定义：缺级（missing order）":
        i += 1
        while i < len(l) and l[i].strip() == "":
            i += 1
        n1 += 1
        continue
    if s == "> [!info] 定义：缺级":
        j = i
        while j < len(l) and l[j].lstrip().startswith(">"):
            j += 1
        i = j
        while i < len(l) and l[i].strip() == "":
            i += 1
        if out and out[-1].strip() != "":
            out.append("")
        n2 += 1
        continue
    if s == "> [!info] 定义：光栅方程与干涉级次":
        out.append("> [!info] 定义：光栅方程")
        i += 1
        continue
    out.append(l[i]); i += 1
save("12-衍射光栅与泰伯效应-保姆级版.md", out)
print("12 删空块:", n1, "删重复缺级:", n2)

# 全库扫残：标题行后紧跟空行/另一标题的
for fn in sorted(os.listdir(P)):
    if not fn.endswith(".md"):
        continue
    l = load(fn)
    bad = []
    for k, s in enumerate(l):
        if s.strip().startswith("> [!info] 定义："):
            nxt = l[k + 1].strip() if k + 1 < len(l) else ""
            if nxt == "" or nxt.startswith("> [!info] 定义："):
                bad.append((k, s.strip()))
    if bad:
        print(" 残块", fn, bad)
