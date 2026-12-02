# -*- coding: utf-8 -*-
import io, shutil, re

P = r"E:\快速传输\839-波动光学与激光原理\16-光学谐振腔-保姆级版.md"
BK = r"E:\快速传输\839-波动光学与激光原理\scripts\_backup38_1.md"
shutil.copyfile(P, BK)
print("备份:", BK)

lines = io.open(P, encoding="utf-8").read().split("\n")

# ---- 1) 把 16.6.3 的三条 bullet 换成与 16.0.7 相同的那张三档表 ----
h = [i for i, ln in enumerate(lines) if ln.startswith("**物理读法**")]
assert len(h) == 1, h
i = h[0]
assert lines[i + 1] == "", repr(lines[i + 1])
assert lines[i + 2].startswith("- $N_{\\mathrm F}\\gg1$"), lines[i + 2]
assert lines[i + 4].startswith("- $N_{\\mathrm F}\\ll1$"), lines[i + 4]
assert lines[i + 5] == "", repr(lines[i + 5])

new_block = [
    "**物理读法（与 16.0.7 是同一张表，此处按推导结果再看一遍）**：",
    "",
    "| 档位 | 半波带与衍射表现 | 对谐振腔意味着什么 |",
    "|---|---|---|",
    "| $N_{\\mathrm F}\\gg1$（大菲涅耳数） | 半波带极多，衍射效应可以忽略，光可以当作沿直线传播——几何光学就够用 | 衍射损耗极小（量级约 $1/N_{\\mathrm F}$） |",
    "| $N_{\\mathrm F}\\sim1$（中等） | 衍射效应明显，属**菲涅耳衍射（近场衍射）**区域；光斑边缘出现明显明暗条纹 | 损耗大（约百分之几十），模场被\"抹\"得很宽 |",
    "| $N_{\\mathrm F}\\ll1$（小菲涅耳数） | 属**夫琅禾费衍射（远场衍射）**区域；光束发散极其严重 | 能量大量漏出腔外，腔对光的横向约束基本失效 |",
]
lines[i:i + 5] = new_block

s = "\n".join(lines)

# ---- 2) 顺带改两处与本表不一致的表述（裸 N、档位称呼） ----
old_a = "$N_{\\mathrm F}\\approx3$ 属于\"小\"：只截住三个半波带"
assert s.count(old_a) == 1, s.count(old_a)
s = s.replace(old_a, "$N_{\\mathrm F}\\approx3$ 属于**中档**（$N_{\\mathrm F}\\sim1$）：只截住三个半波带")

assert s.count("若要求 $N\\ge50$") == 1
s = s.replace("若要求 $N\\ge50$", "若要求 $N_{\\mathrm F}\\ge50$")
n_sqrt = s.count("\\sqrt{N\\lambda L}")
assert n_sqrt >= 1, n_sqrt
s = s.replace("\\sqrt{N\\lambda L}", "\\sqrt{N_{\\mathrm F}\\lambda L}")

io.open(P, "w", encoding="utf-8", newline="\n").write(s)

print("控制字符:", [k + 1 for k, ch in enumerate(s) if ord(ch) < 32 and ch not in "\n\t"])
print("档位表数量:", s.count("| 档位 | 半波带与衍射表现 | 对谐振腔意味着什么 |"))
print("图号:", re.findall(r"^\*图 16-(\d+)　", s, flags=re.M))
