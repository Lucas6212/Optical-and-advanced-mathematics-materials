# -*- coding: utf-8 -*-
import io
P = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
lines = io.open(P, encoding="utf-8").read().split("\n")
assert lines[176].startswith("- **补「定义：离散与连续」"), lines[176][:40]
assert lines[177] == "", repr(lines[177])

entry = (
    "- **扩写：16.6.2 光子寿命的推导（2026-11-25）**：读者问 "
    "$\\frac{1}{\\tau_R}=\\frac{2\\delta}{2L/c}=\\frac{c\\delta}{L}$ 怎么推、没完全看懂。"
    "原稿只有“第一步／第二步／第三步”三句，且往返时间写成 $2L/c$（默认 $n\\approx1$），"
    "与定义框的 $L'=nL$ 对不齐。改写为“第 0 步～第 3 步 + 三个容易卡住的点”："
    "① 第 0 步先把损耗比例换成指数形式 $(1-\\delta)^2\\approx e^{-2\\delta}$，"
    "说明为什么必须换（只有指数才能与按时间连续衰减的 $e^{-t/\\tau_R}$ 对齐），"
    "并给出小损耗近似的误差 $\\ln(1-\\delta)\\approx-\\delta-\\delta^{2}/2$，$\\delta=1\\%$ 时只差 $0.5\\%$；"
    "② 第 1 步往返时间改用光学腔长 $\\Delta t_{\\text{往返}}=2L'/c=2nL/c$，空气腔退回 $2L/c$；"
    "③ 第 2 步把“每往返掉多少”换成“每秒掉多少”——往返次数 $N=ct/(2L')$，连乘得 "
    "$e^{-2\\delta N}=e^{-(c\\delta/L')t}$，点明这步的实质就是“每趟损耗 ÷ 每趟时间”，"
    "并做量纲核对 $\\mathrm{s^{-1}}$；④ 第 3 步与 $e^{-t/\\tau_R}$ 对齐，读出 "
    "$\\tau_R=L'/(c\\delta)=nL/(c\\delta)$。另加三点提醒（两个 $2$ 约掉不是巧合——单程量配单程时间必然成立；"
    "$1/\\tau_R$ 就是 $\\mathrm dU/\\mathrm dt=-U/\\tau_R$ 的比例系数；功率留存率与光子数留存率同指数，因功率正比于光子数）。"
    "**口径统一**：(16-13) 由 $\\tau_R=\\frac{L}{c\\delta}$ 改为 $\\tau_R=\\frac{L'}{c\\delta}=\\frac{nL}{c\\delta}$，"
    "与定义框、19 章附录“$\\tau_R=L'/(c\\delta_{\\text{腔}})$”一致；“一句话”与推导里的 $2L/c$ 一并改为 $2L'/c$；"
    "数字例子注明“腔内为空气，$n\\approx1$”；本节符号清单增 $L'$ 一行（光学腔长 $L'=nL$）。"
    "定义块仍 183，数学完整性 0 异常；备份 `scripts/_backup35_1.md`；脚本 `scripts/expand_taur_derivation.py`。"
)
lines.insert(177, entry)
out = "\n".join(lines)
io.open(P, "w", encoding="utf-8", newline="\n").write(out)
bad = [(i + 1, ord(ch)) for i, ch in enumerate(out) if ord(ch) < 32 and ch not in "\n\t"]
print("control chars:", bad)
print("行数:", len(out.split("\n")))
