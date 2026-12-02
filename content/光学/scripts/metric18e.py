# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\18-连续激光器的运行特性-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

def sub(old, new, cnt=1):
    global s
    c = s.count(old)
    assert c == cnt, (old[:45], c)
    s = s.replace(old, new)

sub(u"$\\sigma=2.8\\times10^{-19}\\ \\mathrm{cm^2}$、$\\tau_2=230\\ \\mathrm{\\mu s}",
    u"$\\sigma=2.8\\times10^{-23}\\ \\mathrm{m^{2}}$、$\\tau_2=230\\ \\mathrm{\\mu s}")
sub(u"**单位换算（必做）**：$0.20\\ \\mathrm{m^{-1}}=0.20\\times10^{-2}\\ \\mathrm{cm^{-1}}=2.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$。",
    u"**单位已统一**：$g_{\\text{th}}$ 直接就是 $\\mathrm{m^{-1}}$，$\\sigma$ 用 $\\mathrm{m^{2}}$，$\\Delta N_{\\text{th}}$ 用 $\\mathrm{m^{-3}}$，全程不需要换算。")
sub(u"$$\\Delta N_{\\text{th}}=\\frac{g_{\\text{th}}}{\\sigma}=\\frac{2.0\\times10^{-3}\\ \\mathrm{cm^{-1}}}{2.8\\times10^{-19}\\ \\mathrm{cm^2}}\\approx7.1\\times10^{15}\\ \\mathrm{cm^{-3}}$$",
    u"$$\\Delta N_{\\text{th}}=\\frac{g_{\\text{th}}}{\\sigma}=\\frac{0.20\\ \\mathrm{m^{-1}}}{2.8\\times10^{-23}\\ \\mathrm{m^{2}}}\\approx7.1\\times10^{21}\\ \\mathrm{m^{-3}}$$")
sub(u"把 $\\Delta N_{\\text{th}}$ 换成 $\\mathrm{m^{-3}}$（乘 $10^{6}$）：$7.1\\times10^{15}\\ \\mathrm{cm^{-3}}=7.1\\times10^{21}\\ \\mathrm{m^{-3}}$。",
    u"$\\Delta N_{\\text{th}}$ 已经是 $\\mathrm{m^{-3}}$，可直接代入。（感受一下量级：它相当于每立方厘米 $7.1\\times10^{15}$ 个反转原子。）")
sub(u"$$g_{\\text{th}}=\\frac{0.01+0.04/2}{0.10}=\\frac{0.03}{0.10}=0.30\\ \\mathrm{m^{-1}}=3.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$$",
    u"$$g_{\\text{th}}=\\frac{0.01+0.04/2}{0.10}=\\frac{0.03}{0.10}=0.30\\ \\mathrm{m^{-1}}$$")
sub(u"$$\\Delta N_{\\text{th}}=\\frac{3.0\\times10^{-3}}{2.8\\times10^{-19}}\\approx1.1\\times10^{16}\\ \\mathrm{cm^{-3}}$$",
    u"$$\\Delta N_{\\text{th}}=\\frac{0.30}{2.8\\times10^{-23}}\\approx1.1\\times10^{22}\\ \\mathrm{m^{-3}}$$")

sub(u"| $g_{\\text{th}}=(a_i+T/2)/l$ | $6.7\\times10^{-4}\\ \\mathrm{cm^{-1}}$ | $a_i=0.01$、$T=0.02$、$l=30\\ \\mathrm{cm}$ |\n| $\\Delta N_{\\text{th}}=g_{\\text{th}}/\\sigma$ | $2.2\\times10^{9}\\ \\mathrm{cm^{-3}}$ | $\\sigma=3.0\\times10^{-13}\\ \\mathrm{cm^2}$ |\n| $P_{p,\\text{th}}=h\\nu V\\Delta N_{\\text{th}}/(\\eta_q\\tau_2)$ | $\\approx0.069\\ \\mathrm W$ | $V=3.0\\ \\mathrm{cm^3}$、$\\tau_2=30\\ \\mathrm{ns}$ |",
    u"| $g_{\\text{th}}=(a_i+T/2)/l$ | $6.7\\times10^{-2}\\ \\mathrm{m^{-1}}$ | $a_i=0.01$、$T=0.02$、$l=0.30\\ \\mathrm m$ |\n| $\\Delta N_{\\text{th}}=g_{\\text{th}}/\\sigma$ | $2.2\\times10^{15}\\ \\mathrm{m^{-3}}$ | $\\sigma=3.0\\times10^{-17}\\ \\mathrm{m^{2}}$ |\n| $P_{p,\\text{th}}=h\\nu V\\Delta N_{\\text{th}}/(\\eta_q\\tau_2)$ | $\\approx0.069\\ \\mathrm W$ | $V=3.0\\times10^{-6}\\ \\mathrm{m^{3}}$、$\\tau_2=30\\ \\mathrm{ns}$ |")

sub(u"> $a_i$ 是**单程损耗率**（无量纲），不是 $\\mathrm{cm^{-1}}$ 的系数。若题目给的是 $\\mathrm{cm^{-1}}$ 的损耗系数，要先乘 $l$ 换成单程损耗率，再代 (18-7)。",
    u"> $a_i$ 是**单程损耗率**（无量纲），不是以 $\\mathrm{m^{-1}}$ 计的损耗系数。若题目给的是按长度计的损耗系数（$\\mathrm{m^{-1}}$ 或 $\\mathrm{cm^{-1}}$），要先乘 $l$ 换成单程损耗率，再代 (18-7)。")
sub(u"> $g$ 用 $\\mathrm{cm^{-1}}$ 时 $l$ 必须用 cm；$g$ 用 $\\mathrm{m^{-1}}$ 时 $l$ 用 m。本节 $g_{\\text{th}}=0.20\\ \\mathrm{m^{-1}}$ 若误记成 $0.20\\ \\mathrm{cm^{-1}}$，会差 100 倍。",
    u"> 本章一律米制：$g$ 用 $\\mathrm{m^{-1}}$、$l$ 用 $\\mathrm m$、$\\sigma$ 用 $\\mathrm{m^{2}}$。本节 $g_{\\text{th}}=0.20\\ \\mathrm{m^{-1}}$ 若误记成 $0.20\\ \\mathrm{cm^{-1}}$ 去代，会差 100 倍。")

sub(u"| $l$ | 艾勒 | 增益介质长度（单程） | $\\mathrm m$ 或 $\\mathrm{cm}$ |",
    u"| $l$ | 艾勒 | 增益介质长度（单程） | $\\mathrm m$ |")
sub(u"| $g_{\\text{th}}$ | 基 · th | 阈值增益系数 | $\\mathrm{cm^{-1}}$ |",
    u"| $g_{\\text{th}}$ | 基 · th | 阈值增益系数 | $\\mathrm{m^{-1}}$ |")
sub(u"| $\\Delta N_{\\text{th}}$ | 德尔塔 N · th | 阈值反转粒子数密度 | $\\mathrm{cm^{-3}}$ |",
    u"| $\\Delta N_{\\text{th}}$ | 德尔塔 N · th | 阈值反转粒子数密度 | $\\mathrm{m^{-3}}$ |")

io.open(p, "w", encoding="utf-8").write(s)
print("18 章 E 段完成")
