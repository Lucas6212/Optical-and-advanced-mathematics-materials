# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\18-连续激光器的运行特性-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

def sub(old, new, cnt=1):
    global s
    c = s.count(old)
    assert c == cnt, (old[:45], c)
    s = s.replace(old, new)

def line_replace(prefix, new_line):
    global s
    L = s.split("\n")
    hits = [k for k, ln in enumerate(L) if ln.startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits))
    L[hits[0]] = new_line
    s = "\n".join(L)

sub(u"## 18.0.8　单位换算：本章一半的错都出在这里",
    u"## 18.0.8　单位统一：本章只用米制")
sub(u"**一句话人话**：本章公式里的\"厘米\"\"米\"\"平方厘米\"\"每厘米\"经常混着用，**代数字之前必须先把单位统一**。",
    u"**一句话人话**：本章公式里的长度、面积、体积、粒子数密度、增益系数一律用米制——$\\mathrm m$、$\\mathrm{m^{2}}$、$\\mathrm{m^{3}}$、$\\mathrm{m^{-3}}$、$\\mathrm{m^{-1}}$。旧资料或题目若给厘米制数字，**代数字之前先换成米制**，本章一半的错都出在这一步。")
sub(u"**必背的换算式**：", u"**换算式（备查，用于把旧资料里的厘米制数字换成米制）**：")
sub(u"**本章最常用的两个陷阱**：", u"**本章最常用的两个陷阱**（都出在\"没换成米制\"上）：")
sub(u"1. 增益用 $\\mathrm{cm^{-1}}$、长度却用 m → 差 100 倍。口诀：**\"增益厘米，长度厘米\"**。",
    u"1. 增益用 $\\mathrm{cm^{-1}}$、长度却用 $\\mathrm m$ → 差 100 倍。口诀：**\"增益米制，长度米制\"**。")
sub(u"2. 截面用 $\\mathrm{cm^2}$、反转用 $\\mathrm{m^{-3}}$ → 差 $10^{6}$ 倍。口诀：**\"截面平方厘米，粒子立方厘米\"**。",
    u"2. 截面用 $\\mathrm{cm^2}$、反转用 $\\mathrm{m^{-3}}$ → 差 $10^{6}$ 倍。口诀：**\"截面平方米，粒子每立方米\"**。")
sub(u"**数字例子**：$g=0.20\\ \\mathrm{m^{-1}}$，换成 $\\mathrm{cm^{-1}}$：\n\n$$0.20\\ \\mathrm{m^{-1}}=0.20\\times10^{-2}\\ \\mathrm{cm^{-1}}=2.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$$\n\n如果误把它当成 $0.20\\ \\mathrm{cm^{-1}}$，答案就大了 100 倍——这是第 5 部分例题里反复强调的同一个坑。",
    u"**数字例子**：旧资料给 $g=2.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$，换成米制：\n\n$$2.0\\times10^{-3}\\ \\mathrm{cm^{-1}}=2.0\\times10^{-3}\\times100\\ \\mathrm{m^{-1}}=0.20\\ \\mathrm{m^{-1}}$$\n\n换算前后是同一个增益，只换了单位。若把 $0.20\\ \\mathrm{m^{-1}}$ 直接当成 $0.20\\ \\mathrm{cm^{-1}}$ 去代，答案会差 100 倍——这是第 5 部分例题里反复强调的同一个坑。")
sub(u"> $3.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$ 等于多少 $\\mathrm{m^{-1}}$？$2.0\\ \\mathrm{mm^2}$ 等于多少 $\\mathrm{m^2}$？",
    u"> $0.30\\ \\mathrm{m^{-1}}$ 等于多少 $\\mathrm{cm^{-1}}$？$2.0\\ \\mathrm{mm^2}$ 等于多少 $\\mathrm{m^2}$？")

line_replace(u"| 小信号增益 $g_0$ |",
             u"| 小信号增益 $g_0$ | $\\sim0.1\\ \\mathrm{m^{-1}}$ | $\\sim1\\ \\mathrm{m^{-1}}$ | 固体比气体高约 10 倍 |")
sub(u"① 增益是不是 $10^{-3}\\sim10^{-2}\\ \\mathrm{cm^{-1}}$ 量级？",
    u"① 增益是不是 $0.1\\sim1\\ \\mathrm{m^{-1}}$ 量级？")
sub(u"> 某同学算出某 Nd:YAG 激光器的 $g_0=5.6\\ \\mathrm{cm^{-1}}$。",
    u"> 某同学算出某 Nd:YAG 激光器的 $g_0=5.6\\ \\mathrm{m^{-1}}$。")

io.open(p, "w", encoding="utf-8").write(s)
print("18 章 B 段完成")
