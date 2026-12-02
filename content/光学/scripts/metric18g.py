# -*- utf-8 -*-
import io, re
p = r"E:\快速传输\839-波动光学与激光原理\18-连续激光器的运行特性-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

def sub(old, new, cnt=1):
    global s
    c = s.count(old)
    assert c == cnt, (old[:45], c)
    s = s.replace(old, new)

sub(u"- $g$（念\"基\"，增益系数，单位 $\\mathrm{cm^{-1}}$）：工作时实际每厘米涨多少；\n- $g_{\\text{th}}$（念\"基 · th\"，下标 th 取自英文 *threshold* \"阈值\"，单位 $\\mathrm{cm^{-1}}$）：刚好补上损耗的增益。",
    u"- $g$（念\"基\"，增益系数，单位 $\\mathrm{m^{-1}}$）：工作时实际每米涨多少；\n- $g_{\\text{th}}$（念\"基 · th\"，下标 th 取自英文 *threshold* \"阈值\"，单位 $\\mathrm{m^{-1}}$）：刚好补上损耗的增益。")
sub(u"| $g_{\\text{th}}$ | 基 · th | 阈值增益系数：刚好抵掉损耗的增益 | $\\mathrm{cm^{-1}}$ |",
    u"| $g_{\\text{th}}$ | 基 · th | 阈值增益系数：刚好抵掉损耗的增益 | $\\mathrm{m^{-1}}$ |")
sub(u"| $\\Delta N$ | 德尔塔 N | 反转粒子数密度 | $\\mathrm{cm^{-3}}$ |",
    u"| $\\Delta N$ | 德尔塔 N | 反转粒子数密度 | $\\mathrm{m^{-3}}$ |")

io.open(p, "w", encoding="utf-8").write(s)

# 报告其余“每厘米/每立方厘米”措辞
L = s.split("\n")
for i, ln in enumerate(L, 1):
    if u"每厘米" in ln or u"每立方厘米" in ln or u"每平方厘米" in ln:
        print(i, ln)
