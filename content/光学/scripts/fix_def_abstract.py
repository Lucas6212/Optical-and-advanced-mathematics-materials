# -*- coding: utf-8 -*-
"""若定义块紧接「[!abstract]」摘要块，则把定义块整体移到摘要块之后。"""
import io, os, glob, re

P = r"E:\快速传输\839-波动光学与激光原理"
for f in sorted(glob.glob(os.path.join(P, "*.md"))):
    name = os.path.basename(f)
    if not re.match(r"^(0[0-9][A-Z]?|1[0-9])-", name):
        continue
    with io.open(f, encoding="utf-8") as h:
        lines = h.read().split("\n")
    moved = 0
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("> [!info] 定义："):
            j = i + 1
            while j < len(lines) and lines[j].lstrip().startswith(">") and not re.match(r">\s\[!", lines[j].lstrip()):
                j += 1
            if j < len(lines) and lines[j].strip().startswith("> [!abstract]"):
                block = lines[i:j]
                del lines[i:j]
                e = i
                while e < len(lines) and lines[e].lstrip().startswith(">"):
                    e += 1
                lines[e:e] = [""] + block + [""]
                moved += 1
                i = e + len(block) + 2
                continue
            i = j
            continue
        i += 1
    if moved:
        with io.open(f, "w", encoding="utf-8", newline="\n") as h:
            h.write(re.sub(r"\n{3,}", "\n\n", "\n".join(lines)))
        print("移动", name, moved)
