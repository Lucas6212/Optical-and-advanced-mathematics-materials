# -*- utf-8 -*-
import io, os

ROOT = r"E:\快速传输\839-波动光学与激光原理"
p = os.path.join(ROOT, "术语与符号统一-修订说明.md")
s = io.open(p, encoding="utf-8").read()

s = s.replace("## 一、十二组术语/符号：改什么、改成什么",
              "## 一、十三组术语/符号：改什么、改成什么")

anchor = "| l | $\\rho(\\nu)$"
i = s.find(anchor)
assert i > 0
j = s.find("\n", i)
row_m = ("\n| m | 单位用商式：`F/m`、`W/m²`、`J·s/m³`、`W/(m²·Hz)` | 幂指数（乘积）式："
         "`F·m⁻¹`、`W·m⁻²`、`J·s·m⁻³`、`W·m⁻²·Hz⁻¹` | 全书 20 章正文 + 附录，共 370 处数学宏 + 56 处纯文本 + 22 处中文单位名 |")
s = s[:j] + row_m + s[j:]

anchor2 = "- **补定义：三个爱因斯坦系数（2026-11-22）**"
bullet = ("- **单位写法统一：商式 → 幂指数式（2026-11-22）**：按用户要求，全教材单位一律写成幂指数乘积形式，不再用斜杠商式。"
          "数学段内把 `\\mathrm{A/B}` 一律改写为 `\\mathrm{A\\cdot B^{-1}}`（含复合分母、带括号分母、`^{2}` 嵌套写法），共 370 处；"
          "正文纯文本段把 `V/m`、`W/m²`、`rad/m`、`m/s`、`C/m³`、`A/m²`、`J/m³`、`kW/m²`、`m/rad` 等改为 `V·m⁻¹` 这类 Unicode 上标写法，共 56 处；"
          "中文单位名同步改（`米/秒`→`米·秒⁻¹`、`伏/米`→`伏·米⁻¹`、`线/mm`→`线·mm⁻¹`，共 22 处）。"
          "比值不是单位，原样保留斜杠（`$v=c/n$`、`$\\lambda/2$`、`$2\\pi m/N$`、`$g/g_0$`）。规则写入 `_保姆级教材编写标准.md` 5.10，复核脚本 `check_units_left.py`、`check_math_slash.py`。\n"
          "- **顺手修掉一处坏公式（2026-11-22）**：第 10 章有一处 `$$\\text{…``$$` 少一个右花括号，导致 KaTeX 报错，已补全。\n")
assert s.count(anchor2) == 1, "anchor2"
s = s.replace(anchor2, bullet + anchor2)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
