# -*- coding: utf-8 -*-
import io, os
P = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
lines = io.open(P, encoding="utf-8").read().split("\n")

j = [i for i, ln in enumerate(lines) if ln.startswith("## 三、定义 callout")]
assert len(j) == 1
j = j[0]
assert lines[j - 1].startswith("- **"), lines[j - 1][:40]
last = j - 1
while lines[last] == "":
    last -= 1
assert lines[last].startswith("- **"), lines[last][:40]

entry = (
    "- **扩写：16.0.7 三档判据的详细说明（2026-11-26）**：用户贴出该节\"三档一眼看懂\"表"
    "（贴来的版本已被 HTML 转义损坏，如 $N_{\\mathrm F}$ 写成 `N\\_{&#92;mathrm F}`），"
    "要求\"把 16.0.7 的详细介绍\"。该节此前只有一张三行表、没有任何解释，补六段\"逐档细说\"："
    "① **大档**——边缘光线多走的那点折成相位是 $2\\pi N_{\\mathrm F}$，带数越多零头越不算事，"
    "边缘效应摊薄到镜缘极薄一圈，几何光学作图法才名正言顺；损耗按 $1/N_{\\mathrm F}$ 掉，"
    "$N_{\\mathrm F}=100$ 时已百分之一量级；模场近似\"镜面无限大\"的厄米-高斯解，想选横模靠放大镜子没用。"
    "② **中档**——镜面只截一两个带，二次相位因子不能丢，镜缘出明暗环、轴上光强随 $N_{\\mathrm F}$ "
    "跨整数\"亮—暗—亮—暗\"振荡（回指第 10 章半波带法），模场被抹宽、损耗百分之几十，"
    "出路是加大镜面或缩短腔长。③ **小档**——一个半波带都截不住，对应夫琅禾费（远场），"
    "亮斑角半径 $\\lambda/a$ 大于镜面张角 $a/L$，光\"看不清\"镜面、大量能量越镜缘，横向约束失效。"
    "④ 补\"为什么拿半波带当尺子\"（$a$ 与 $\\lambda$ 差三个量级，半波带数把 $a^{2}$、$\\lambda$、$L$ "
    "压成一个无量纲数，量的是镜缘相对中心差几个反相台阶）。⑤ 补与第 10 章判据的等价关系"
    "（$N_{\\mathrm F}\\ll1\\iff L\\gg a^{2}/\\lambda$）。⑥ 补三档实例对照（本例 3.2 在中档、"
    "把镜面做大进大档、换 $10.6\\ \\mathrm{\\mu m}$ 跌到 0.19 入小档），并点明数值与损耗表放在 16.6.3"
    "（该节原有的三档 bullet 即所要求的\"复述\"）。另把表头\"挡位\"改为\"档位\"（\"遮挡\"等无关词不动）。"
    "未新增符号与定义框（仍 184 条）、图号仍 16-1～16-17；数学完整性 0 异常；"
    "备份 `scripts/_backup37_1.md`；脚本 `scripts/expand_1607_tiers.py`、`scripts/tighten_1607_tiers.py`。"
)
lines.insert(last + 1, entry)

out = "\n".join(lines)
io.open(P, "w", encoding="utf-8", newline="\n").write(out)
print("控制字符:", [k + 1 for k, ch in enumerate(out) if ord(ch) < 32 and ch not in "\n\t"])

tmp = r"E:\快速传输\839-波动光学与激光原理\scripts\_tmp_dang.py"
if os.path.exists(tmp):
    os.remove(tmp)
    print("removed _tmp_dang.py")
print("行数:", len(out.split("\n")))
