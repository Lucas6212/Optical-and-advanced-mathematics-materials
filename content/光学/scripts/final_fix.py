# -*- coding: utf-8 -*-
import io, os, glob, re, shutil
import defs_lib as L

P = L.P

def insert_after(fn, anchor, title, text):
    f = os.path.join(P, fn)
    with io.open(f, encoding="utf-8") as h:
        lines = h.read().split("\n")
    idx = None
    for i, s in enumerate(lines):
        if anchor in s:
            idx = i; break
    if idx is None:
        print("   MISS " + title); return
    j = idx
    while j + 1 < len(lines) and lines[j + 1].strip() != "":
        j += 1
    block = ["", "> [!info] 定义：%s" % title] + ["> " + x if x else ">" for x in text.split("\n")] + [""]
    lines[j + 1:j + 1] = block
    with io.open(f, "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(lines))
    print("   OK " + title)

insert_after("13-光的偏振与晶体光学器件-保姆级版.md", "[!info] 仪器档案：波片与偏振棱镜", "四分之一波片",
    r"""使 o、e 两分量产生 $\pi/2$（光程差 $\lambda/4$）相位延迟的波片，厚度 $d=\dfrac{\lambda}{4|n_e-n_o|}$。它与光轴成 $45^\circ$ 放置时把线偏振光变为圆偏振光、把圆偏振变为线偏振；是偏振检验、隔离器与相位补偿的常用元件。""")

# 归并多余空行（3 个以上连续空行压成 1 个空行）
for f in sorted(glob.glob(os.path.join(P, "*.md"))):
    with io.open(f, encoding="utf-8") as h:
        t = h.read()
    t2 = re.sub(r"\n{3,}", "\n\n", t)
    if t2 != t:
        s = t.count("\n") - t2.count("\n")
        with io.open(f, "w", encoding="utf-8", newline="\n") as h:
            h.write(t2)
        print("压缩空行 %s (-%d)" % (os.path.basename(f), s))
