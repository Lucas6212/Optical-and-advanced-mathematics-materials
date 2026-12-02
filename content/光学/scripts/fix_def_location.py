# -*- coding: utf-8 -*-
"""把落在「本章导航」之前的定义块，移到首次讲授该术语的小节标题之前。"""
import io, os, glob, re

P = r"E:\快速传输\839-波动光学与激光原理"
KEYS = {
    "谱线加宽": ["线宽", "加宽"],
    "法布里-珀罗干涉仪": ["F-P", "法布里"],
    "双折射": ["双折射"],
    "寻常光与非常光": ["寻常光", "o 光", "o光"],
    "q参数": ["q参数", "q 参数", "复参数"],
    "ABCD定律": ["ABCD"],
}

for f in sorted(glob.glob(os.path.join(P, "*.md"))):
    name = os.path.basename(f)
    if not re.match(r"^(0[0-9][A-Z]?|1[0-9])-", name):
        continue
    with io.open(f, encoding="utf-8") as h:
        lines = h.read().split("\n")
    first_sec = next((k for k, s in enumerate(lines) if s.startswith("## ")), None)
    if first_sec is None:
        continue
    i = 0
    while i < first_sec:
        s = lines[i].strip()
        if s.startswith("> [!info] 定义："):
            title = s.replace("> [!info] 定义：", "").strip()
            j = i + 1
            while j < len(lines) and lines[j].lstrip().startswith(">") and not re.match(r">\s\[!", lines[j].lstrip()):
                j += 1
            keys = KEYS.get(title) or [re.split(r"（|\(", title)[0]]
            target = None
            for k in range(first_sec, len(lines)):
                if lines[k].startswith("## ") and any(x in lines[k] for x in keys):
                    target = k
                    break
            if target is None:
                print("  未定位小节:", name, title)
                i = j
                continue
            block = lines[i:j]
            del lines[i:j]
            target -= len(block)
            if target > 0 and lines[target - 1].strip() != "":
                lines[target:target] = [""]
                target += 1
            lines[target:target] = block + [""]
            print("  移入小节:", name, title, "->", lines[target + len(block) + 1][:30])
            i = j
            continue
        i += 1
    with io.open(f, "w", encoding="utf-8", newline="\n") as h:
        h.write(re.sub(r"\n{3,}", "\n\n", "\n".join(lines)))
