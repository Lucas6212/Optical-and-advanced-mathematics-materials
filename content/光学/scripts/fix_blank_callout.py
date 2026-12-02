# -*- type: utf-8 -*-
"""修补：定义块不得紧贴在其它 Callout 前后，且不得夹在章标题与「怎么用」摘要之间。"""
import io, os, glob, re

P = r"E:\快速传输\839-波动光学与激光原理"

def load(fn):
    with io.open(os.path.join(P, fn), encoding="utf-8") as h:
        return h.read().split("\n")

def save(fn, ls):
    with io.open(os.path.join(P, fn), "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(ls))

for f in sorted(glob.glob(os.path.join(P, "*.md"))):
    name = os.path.basename(f)
    if not re.match(r"^(0[0-9][A-Z]?|1[0-9])-", name):
        continue
    lines = load(name)
    changed = False

    # 1) 保证块后有空行、块前有空行
    i, guard = 0, 0
    while i < len(lines) and guard < 400:
        guard += 1
        if lines[i].strip().startswith("> [!info] 定义："):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith(">"):
                j += 1
            if j < len(lines) and lines[j].strip() != "":
                lines.insert(j, "")
                changed = True
            if i > 0 and lines[i - 1].strip() != "":
                lines.insert(i, "")
                changed = True
                i += 1
            i = j + 1
            continue
        i += 1

    # 2) 夹在章标题与摘要 Callout 之间的块，移到摘要之后
    h1 = next((k for k, s in enumerate(lines) if s.startswith("# 第")), None)
    ab = next((k for k, s in enumerate(lines) if s.lstrip().startswith("> [!abstract]")), None)
    if h1 is not None and ab is not None and ab > h1:
        end = ab
        while end + 1 < len(lines) and lines[end + 1].lstrip().startswith(">"):
            end += 1
        blocks = []
        k = h1
        while k < ab:
            if lines[k].strip().startswith("> [!info] 定义："):
                j = k
                while j < len(lines) and lines[j].lstrip().startswith(">"):
                    j += 1
                blocks.append(lines[k:j])
                del lines[k:j]
                ab -= (j - k); end -= (j - k)
                continue
            k += 1
        if blocks:
            ins = []
            for b in blocks:
                ins += [""] + b
            lines[end + 1:end + 1] = ins
            changed = True

    if changed:
        save(name, lines)
        print("修补", name)
