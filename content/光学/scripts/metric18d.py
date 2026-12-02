# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\18-连续激光器的运行特性-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

def sub(old, new, cnt=1):
    global s
    c = s.count(old)
    assert c == cnt, (old[:45], c)
    s = s.replace(old, new)

sub(u"- $\\Delta N$（念\"德尔塔 N\"，单位 $\\mathrm{cm^{-3}}$）：当前（有光时）的反转粒子数密度；\n- $\\Delta N_0$（单位 $\\mathrm{cm^{-3}}$）：小信号时的反转粒子数密度，即\"光没来时\"的基准值；",
    u"- $\\Delta N$（念\"德尔塔 N\"，单位 $\\mathrm{m^{-3}}$）：当前（有光时）的反转粒子数密度；\n- $\\Delta N_0$（单位 $\\mathrm{m^{-3}}$）：小信号时的反转粒子数密度，即\"光没来时\"的基准值；")
sub(u"单位核对：$\\mathrm{s^{-1}}\\times\\mathrm{cm^{-3}}=\\mathrm{cm^{-3}\\,s^{-1}}$，与左边一致。",
    u"单位核对：$\\mathrm{s^{-1}}\\times\\mathrm{m^{-3}}=\\mathrm{m^{-3}\\,s^{-1}}$，与左边一致。")
sub(u"取 Nd:YAG 的数：$g_0=5.6\\times10^{-3}\\ \\mathrm{cm^{-1}}$、$I_s=2.9\\ \\mathrm{kW\\cdot cm^{-2}}$。",
    u"取 Nd:YAG 的数：$g_0=0.56\\ \\mathrm{m^{-1}}$、$I_s=2.9\\ \\mathrm{kW\\cdot cm^{-2}}$。")
sub(u"| $I/I_s$ | 腔内光强 $I$（$\\mathrm{kW\\cdot cm^{-2}}$） | $g=g_0/(1+I/I_s)$（$\\mathrm{cm^{-1}}$） | 相对 $g_0$ |",
    u"| $I/I_s$ | 腔内光强 $I$（$\\mathrm{kW\\cdot cm^{-2}}$） | $g=g_0/(1+I/I_s)$（$\\mathrm{m^{-1}}$） | 相对 $g_0$ |")
sub(u"| $0$ | $0$ | $5.6\\times10^{-3}$ | $1$ |\n| $0.5$ | $1.45$ | $3.7\\times10^{-3}$ | $2/3$ |\n| $1$ | $2.9$ | $2.8\\times10^{-3}$ | $1/2$ |\n| $3$ | $8.7$ | $1.4\\times10^{-3}$ | $1/4$ |\n| $9$ | $26$ | $5.6\\times10^{-4}$ | $1/10$ |",
    u"| $0$ | $0$ | $0.56$ | $1$ |\n| $0.5$ | $1.45$ | $0.37$ | $2/3$ |\n| $1$ | $2.9$ | $0.28$ | $1/2$ |\n| $3$ | $8.7$ | $0.14$ | $1/4$ |\n| $9$ | $26$ | $0.056$ | $1/10$ |")
sub(u"| $\\Delta N$ | 德尔塔 N | 有光时的反转粒子数密度 | $\\mathrm{cm^{-3}}$ |\n| $\\Delta N_0$ | 德尔塔 N 零 | 小信号反转粒子数密度 | $\\mathrm{cm^{-3}}$ |",
    u"| $\\Delta N$ | 德尔塔 N | 有光时的反转粒子数密度 | $\\mathrm{m^{-3}}$ |\n| $\\Delta N_0$ | 德尔塔 N 零 | 小信号反转粒子数密度 | $\\mathrm{m^{-3}}$ |")
sub(u"| $g$ | 基 | 有光时的实际增益 | $\\mathrm{cm^{-1}}$ |",
    u"| $g$ | 基 | 有光时的实际增益系数 | $\\mathrm{m^{-1}}$ |")

# 第 4 部分两种饱和对比
sub(u"取 $g_0=0.02\\ \\mathrm{cm^{-1}}$、$I_s=2.0\\ \\mathrm{kW\\cdot cm^{-2}}$、$I=6.0\\ \\mathrm{kW\\cdot cm^{-2}}$（即 $I/I_s=3$）：",
    u"取 $g_0=2.0\\ \\mathrm{m^{-1}}$、$I_s=2.0\\ \\mathrm{kW\\cdot cm^{-2}}$、$I=6.0\\ \\mathrm{kW\\cdot cm^{-2}}$（即 $I/I_s=3$）：")
sub(u"- 均匀：$g=0.02/(1+3)=5.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$；",
    u"- 均匀：$g=2.0/(1+3)=0.50\\ \\mathrm{m^{-1}}$；")
sub(u"- 非均匀：$g=0.02/\\sqrt{1+3}=0.02/2=1.0\\times10^{-2}\\ \\mathrm{cm^{-1}}$。",
    u"- 非均匀：$g=2.0/\\sqrt{1+3}=2.0/2=1.0\\ \\mathrm{m^{-1}}$。")

io.open(p, "w", encoding="utf-8").write(s)
print("18 章 D 段完成")
