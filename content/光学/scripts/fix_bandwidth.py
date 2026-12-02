# -*- coding: utf-8 -*-
"""给裸词「带宽」补限定词：光学滤波/干涉语境→波长带宽；探测器语境→频率带宽。"""
import io, os, re, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup2")
os.makedirs(BAK, exist_ok=True)

def load(n):
    with io.open(os.path.join(P, n), encoding="utf-8") as h:
        return h.read()

def save(n, t):
    shutil.copyfile(os.path.join(P, n), os.path.join(BAK, n + ".bak2"))
    with io.open(os.path.join(P, n), "w", encoding="utf-8", newline="\n") as h:
        h.write(t)

# 1) 第 9 章：全部裸「带宽」→ 波长带宽（已在「波长」「增益」前的跳过）
n = "09-多光束干涉与F-P干涉仪-保姆级版.md"
t = load(n)
t2, cnt = re.subn(r"(?<!波长)(?<!增益)带宽", "波长带宽", t)
save(n, t2)
print(n, "替换", cnt)

# 2) 第 6 章：探测器带宽 → 频率带宽
n = "06-干涉的基本原理-保姆级版.md"
t = load(n)
pairs = [
    ("快速探测器（带宽 $>\\lvert\\Delta\\nu\\rvert$）", "快速探测器（频率带宽 $>\\lvert\\Delta\\nu\\rvert$）"),
    ("需 $\\mathrm{GHz}$ 带宽才能测", "需 $\\mathrm{GHz}$ 级的频率带宽才能测"),
]
c = 0
for a, b in pairs:
    if a in t:
        t = t.replace(a, b); c += 1
    else:
        print("  未命中:", a)
save(n, t)
print(n, "替换", c)

# 3) 第 8 章：增透膜的带宽
n = "08-分振幅干涉与光学薄膜-保姆级版.md"
t = load(n)
t2, c = re.subn(r"增透膜的带宽与角度", "增透膜的波长带宽与角度", t)
save(n, t2)
print(n, "替换", c)

# 4) 第 19 章：F-P 滤光片那一行的裸「带宽」
n = "19-附录-公式速查与模拟卷.md"
t = load(n)
t2, c = re.subn(r"决定不重叠的带宽", "决定可用的波长带宽", t)
save(n, t2)
print(n, "替换", c)

# 复核：仍有无限定词的裸「带宽」（排除 禁带宽度/彩带宽度/带宽度）
print("\n复核残留：")
for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or not re.match(r"^(0[0-9][A-Z]?|1[0-9])-", f):
        continue
    with io.open(os.path.join(P, f), encoding="utf-8") as h:
        for i, s in enumerate(h, 1):
            for m in re.finditer(r"带宽", s):
                pre = s[max(0, m.start() - 4):m.start()]
                if not (pre.endswith("波长") or pre.endswith("增益") or pre.endswith("频率") or pre.endswith("光谱")):
                    print("  %s:%d  %s" % (f, i, s.strip()[:70]))
