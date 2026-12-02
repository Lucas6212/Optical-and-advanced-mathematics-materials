# -*- coding: utf-8 -*-
import io, re, shutil, os

P = r"E:\快速传输\839-波动光学与激光原理\16-光学谐振腔-保姆级版.md"
BK = r"E:\快速传输\839-波动光学与激光原理\scripts\_backup35_1.md"

shutil.copyfile(P, BK)
print("backup ->", BK)

lines = io.open(P, encoding="utf-8").read().split("\n")

# ---- 断言：确认真实行位（1-indexed -> 0-indexed 减 1） ----
assert lines[1243].startswith("**一句话**"), lines[1243][:30]
assert "e^{-2\\delta}" in lines[1243], lines[1243]
assert "原文 (16-13)" in lines[1248], lines[1248]
assert "推导（每一步说为什么）" in lines[1250], lines[1250]
assert lines[1251] == "" and lines[1252].startswith("**第一步"), lines[1252]
assert lines[1258].startswith("**第三步"), lines[1258]
assert "数字例子" in lines[1262], lines[1262]
assert "tau_R" in lines[1274], lines[1274]

new_summary = (
    "**一句话**：若往返一次的功率留存率是 $e^{-2\\delta}$，往返时间是 $2L'/c$"
    "（$L'=nL$ 为光学腔长，腔内为空气时退回 $2L/c$），则腔内光子数按 $e^{-t/\\tau_R}$ 衰减"
    "——衰减率就是“每趟损耗 ÷ 每趟时间”；**光子寿命**"
)

new_formula = r"$$\tau_R=\frac{L'}{c\,\delta}=\frac{nL}{c\,\delta}\qquad\text{原文 (16-13)}$$"

new_block = r"""**推导（四步，每步都写到“为什么能这么做”）**：

**第 0 步：把“损耗比例”改写成“指数”形式。** 单程损耗 $\delta$ 是走一趟损失的比例，走完一趟剩 $1-\delta$；一个往返走两趟，剩 $(1-\delta)^2$。小损耗下 $1-\delta\approx e^{-\delta}$（由 $\ln(1-\delta)\approx-\delta$ 而来），于是往返一次的功率留存率可以写成

$$(1-\delta)^2\approx e^{-2\delta}$$

为什么要换成指数：只有指数形式才能和“按时间连续衰减的 $e^{-t/\tau_R}$”直接对齐（见第 2、3 步）。若 $\delta$ 不小，严格换算是 $-\ln(1-\delta)\approx\delta+\delta^{2}/2$，$\delta=1\%$ 时这个近似只差 $0.5\%$。

**第 1 步：一个往返有多少时间。** 光在一个往返里走 $2L$；腔内若有折射率 $n$ 的介质，光程是 $2nL=2L'$（$L'=nL$ 为光学腔长），用时

$$\Delta t_{\text{往返}}=\frac{2L'}{c}=\frac{2nL}{c}$$

空气腔 $n\approx1$ 时退回熟悉的 $2L/c$。

**第 2 步：“每往返掉多少”换成“每秒掉多少”。** 经过时间 $t$，往返次数 $N=\dfrac{t}{\Delta t_{\text{往返}}}=\dfrac{ct}{2L'}$，留存率是逐个往返连乘：

$$\left(e^{-2\delta}\right)^{N}=e^{-2\delta N}=e^{-2\delta\cdot\frac{ct}{2L'}}=e^{-\frac{c\delta}{L'}\,t}$$

这一步的实质就是除法：每个往返损失 $2\delta$、每个往返耗时 $2L'/c$，两者相除即每秒的衰减比例，两个 $2$ 自然约掉。量纲核对：$[\delta]$ 无量纲，除以秒得 $\mathrm{s^{-1}}$，正是衰减率的量纲。

**第 3 步：与 $e^{-t/\tau_R}$ 比对，读出 $\tau_R$。** 定义要求光子数按 $e^{-t/\tau_R}$ 衰减，把上一步的指数对齐：

$$\frac{1}{\tau_R}=\frac{2\delta}{2L'/c}=\frac{c\delta}{L'}\quad\Longrightarrow\quad\tau_R=\frac{L'}{c\delta}=\frac{nL}{c\delta}$$

取倒数即得原文 (16-13)；腔内为空气（$n\approx1$）时写作 $\tau_R=\dfrac{L}{c\delta}$。

**三个容易卡住的点**：

- **“两个 $2$ 约掉”不是巧合**：单程损耗 $\delta$ 配单程时间 $L'/c$、往返损耗 $2\delta$ 配往返时间 $2L'/c$，换哪一组算结果都一样，约掉是必然的。
- **为什么 $1/\tau_R$ 就叫“每秒衰减的比例”**：$\tau_R$ 的定义等价于微分方程 $\dfrac{\mathrm dU}{\mathrm dt}=-\dfrac{U}{\tau_R}$——任一时刻的损失速率都正比于当时还剩多少，比例系数正是 $1/\tau_R$，与“已经衰减了多久”无关。
- **功率留存率凭什么等于光子数留存率**：同一频率下功率正比于光子数（按 $h\nu$ 折算），二者衰减指数相同，所以可以直接拿光子数说 $\tau_R$。"""

new_example_marker = "（腔内为空气，$n\\approx1$）"
old_example_tail = "、$\\nu=4.74\\times10^{14}\\ \\mathrm{Hz}$。"
new_example_tail = "、$\\nu=4.74\\times10^{14}\\ \\mathrm{Hz}$" + new_example_marker + "。"

new_symbol_row = "| $L'$     | 念“L 撇”              | 光学腔长 $L'=nL$（$n$ 为腔内介质折射率） | $\\mathrm m$             |"

assert lines[1262].count(old_example_tail) == 1, lines[1262]
lines[1262] = lines[1262].replace(old_example_tail, new_example_tail)

# 从后往前改，避免行位漂移
lines[1274:1275] = [lines[1274], new_symbol_row]          # 符号表插 $L'$ 行
lines[1250:1259] = new_block.split("\n")                  # 推导段整体替换
lines[1248] = new_formula
lines[1243] = new_summary

out = "\n".join(lines)
io.open(P, "w", encoding="utf-8", newline="\n").write(out)

# ---- 复核 ----
bad = [(i + 1, ch) for i, ch in enumerate(out) if ord(ch) < 32 and ch not in "\n\t"]
print("control chars:", len(bad))
print("tau_R 推导出现次数:", out.count("\\Delta t_{\\text{往返}}"))
print("(16-13) 出现次数:", out.count("原文 (16-13)"))
print("总行数:", len(out.split("\n")))
print("图号:", re.findall(r"^\*图 16-(\d+)　", out, flags=re.M))
