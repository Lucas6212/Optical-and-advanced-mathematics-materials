# -*- coding: utf-8 -*-
import io
P = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
lines = io.open(P, encoding="utf-8").read().split("\n")

j = [i for i, ln in enumerate(lines) if ln.startswith("## 三、定义 callout")]
assert len(j) == 1
j = j[0]
last = j - 1
while lines[last] == "":
    last -= 1
assert lines[last].startswith("- **"), lines[last][:40]

entry = (
    "- **复述：把 16.0.7 的三档表原样搬到 16.6.3（2026-11-26）**：用户澄清上一轮的意图是\"把这张表复制到 16.6.3\"。"
    "做法：16.6.3 原有\"**物理读法**：\"下三条 bullet（$N_{\\mathrm F}\\gg1$／$\\sim1$／$\\ll1$ 各一句），"
    "改成同一张三列表（列头\"档位／半波带与衍射表现／对谐振腔意味着什么\"），引导句写"
    "\"（与 16.0.7 是同一张表，此处按推导结果再看一遍）\"；表后仍接图 16-16 与数字例子，位置不变。"
    "顺带修两处与该表口径不一致的表述：① 16.6.3 数字例子原写\"$N_{\\mathrm F}\\approx3$ 属于\"小\"\"，"
    "按表应属**中档**（$N_{\\mathrm F}\\sim1$），已改；② 同节及习题解答里两处裸 $N$"
    "（\"若要求 $N\\ge50$\"、$a=\\sqrt{N\\lambda L}$）统一改为 $N_{\\mathrm F}$。"
    "定义块仍 184、图号仍 16-1～16-17；数学完整性 0 异常、编号检查 16 章 0 异常；"
    "备份 `scripts/_backup38_1.md`；脚本 `scripts/copy_tiers_to_1663.py`。"
)
lines.insert(last + 1, entry)

out = "\n".join(lines)
io.open(P, "w", encoding="utf-8", newline="\n").write(out)
print("控制字符:", [k + 1 for k, ch in enumerate(out) if ord(ch) < 32 and ch not in "\n\t"])
