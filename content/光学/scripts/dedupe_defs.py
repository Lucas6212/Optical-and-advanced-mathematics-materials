# -*- coding: utf-8 -*-
"""删除重复的『定义：X』callout 块（同名只保留第一处）。"""
import io, os, glob, re, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup")
os.makedirs(BAK, exist_ok=True)

for f in sorted(glob.glob(os.path.join(P, "*.md"))):
    name = os.path.basename(f)
    with io.open(f, encoding="utf-8") as h:
        lines = h.read().split("\n")
    seen = {}
    out, i, removed = [], 0, 0
    while i < len(lines):
        s = lines[i]
        m = re.search(r"\[!info\] 定义：(.+)$", s)
        if m and s.startswith(">"):
            t = m.group(1).strip()
            # 收集整块
            j = i
            while j < len(lines) and lines[j].startswith(">"):
                j += 1
            if t in seen:
                removed += 1
                i = j
                # 吃掉紧随的空行（保留结构）
                while i < len(lines) and lines[i].strip() == "":
                    i += 1
                # 保证前面有一个空行
                if out and out[-1].strip() != "":
                    out.append("")
                continue
            seen[t] = i
            out.extend(lines[i:j])
            i = j
            continue
        out.append(s); i += 1
    if removed:
        b = os.path.join(BAK, name + ".bak")
        if not os.path.exists(b):
            shutil.copyfile(f, b)
        with io.open(f, "w", encoding="utf-8", newline="\n") as h:
            h.write("\n".join(out))
        print("%s  删除重复 %d" % (name, removed))
print("done")
