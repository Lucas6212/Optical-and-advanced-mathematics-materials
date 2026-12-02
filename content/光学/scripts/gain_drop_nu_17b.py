# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\17-光场与物质的相互作用-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

def sub(old, new, cnt=1):
    global s
    c = s.count(old)
    assert c == cnt, (old[:45], c)
    s = s.replace(old, new)

def row_replace(prefix, new_row):
    global s
    L = s.split("\n")
    hit = None
    for k, ln in enumerate(L):
        if ln.startswith(prefix):
            hit = k
            break
    assert hit is not None, prefix
    L[hit] = new_row
    s = "\n".join(L)

sub(u"长度 $l=10\\ \\mathrm{cm}$，反转 $\\Delta N=2.0\\times10^{16}\\ \\mathrm{cm^{-3}}$，截面 $\\sigma=2.8\\times10^{-19}\\ \\mathrm{cm^2}$；**氦氖管**：长度 $l=30\\ \\mathrm{cm}$，阈值附近反转约 $\\Delta N=2.2\\times10^{9}\\ \\mathrm{cm^{-3}}$，截面 $\\sigma=3.0\\times10^{-13}\\ \\mathrm{cm^2}$。",
    u"长度 $l=0.10\\ \\mathrm m$，反转 $\\Delta N=2.0\\times10^{22}\\ \\mathrm{m^{-3}}$，截面 $\\sigma=2.8\\times10^{-23}\\ \\mathrm{m^{2}}$；**氦氖管**：长度 $l=0.30\\ \\mathrm m$，阈值附近反转约 $\\Delta N=2.2\\times10^{15}\\ \\mathrm{m^{-3}}$，截面 $\\sigma=3.0\\times10^{-17}\\ \\mathrm{m^{2}}$。")
sub(u"（单位要配套：$\\mathrm{cm^2}\\times\\mathrm{cm^{-3}}=\\mathrm{cm^{-1}}$）",
    u"（单位要配套：$\\mathrm{m^{2}}\\times\\mathrm{m^{-3}}=\\mathrm{m^{-1}}$）")
sub(u"$$G=\\sigma\\Delta N=2.8\\times10^{-19}\\times2.0\\times10^{16}=5.6\\times10^{-3}\\ \\mathrm{cm^{-1}}$$",
    u"$$g=\\sigma\\Delta N=2.8\\times10^{-23}\\times2.0\\times10^{22}=0.56\\ \\mathrm{m^{-1}}$$")
sub(u"$$Gl=5.6\\times10^{-3}\\times10=5.6\\times10^{-2}=0.056$$",
    u"$$gl=0.56\\times0.10=5.6\\times10^{-2}=0.056$$")
sub(u"$$G=3.0\\times10^{-13}\\times2.2\\times10^{9}=6.6\\times10^{-4}\\ \\mathrm{cm^{-1}}$$",
    u"$$g=3.0\\times10^{-17}\\times2.2\\times10^{15}=6.6\\times10^{-2}\\ \\mathrm{m^{-1}}$$")
sub(u"$$Gl=6.6\\times10^{-4}\\times30=1.98\\times10^{-2}\\approx0.020$$",
    u"$$gl=6.6\\times10^{-2}\\times0.30=1.98\\times10^{-2}\\approx0.020$$")

row_replace(u"| 截面 $\\sigma$ |", u"| 截面 $\\sigma$ | $2.8\\times10^{-23}\\ \\mathrm{m^{2}}$ | $3.0\\times10^{-17}\\ \\mathrm{m^{2}}$ |")
row_replace(u"| 反转 $\\Delta N$ |", u"| 反转 $\\Delta N$ | $2.0\\times10^{22}\\ \\mathrm{m^{-3}}$ | $2.2\\times10^{15}\\ \\mathrm{m^{-3}}$ |")
row_replace(u"| 增益 $G=\\sigma\\Delta N$ |", u"| 增益 $g=\\sigma\\Delta N$ | $0.56\\ \\mathrm{m^{-1}}$ | $6.6\\times10^{-2}\\ \\mathrm{m^{-1}}$ |")
row_replace(u"| 单程增益 $Gl$ |", u"| 单程增益 $gl$ | $0.056$ | $0.020$ |")

sub(u"（$3.0\\times10^{-13}$ 对 $2.8\\times10^{-19}$）", u"（$3.0\\times10^{-17}$ 对 $2.8\\times10^{-23}$）")

sub(u"**量级检验**：气体 $G\\sim10^{-3}\\ \\mathrm{cm^{-1}}$、固体 $G\\sim10^{-2}\\ \\mathrm{cm^{-1}}$；$Gl$ 在 $10^{-2}$ 量级",
    u"**量级检验**：气体 $g\\sim10^{-1}\\ \\mathrm{m^{-1}}$、固体 $g\\sim1\\ \\mathrm{m^{-1}}$；$gl$ 在 $10^{-2}$ 量级")

row_replace(u"| $\\Delta N$ | 德尔塔 N | 反转粒子数密度", u"| $\\Delta N$ | 德尔塔 N | 反转粒子数密度 | $\\mathrm{m^{-3}}$ |")
row_replace(u"| $Gl$ | G 乘 l", u"| $gl$ | 基乘 l | 单程增益（无量纲） | 无量纲 |")
row_replace(u"| $e^{Gl}$ | e 的 G l 次方", u"| $e^{gl}$ | e 的 gl 次方 | 单程放大倍数 | 无量纲 |")

sub(u"截面虽大但 $G$ 仍小，只能靠加长介质让 $Gl$ 够大",
    u"截面虽大但 $g$ 仍小，只能靠加长介质让 $gl$ 够大")

sub(u"> [!danger] 误解二：$G$ 与单程增益 $Gl$ 是一回事",
    u"> [!danger] 误解二：增益系数 $g$ 与单程增益 $gl$ 是一回事")
sub(u"> 错。$G$ 的单位是 $\\mathrm{cm^{-1}}$（每厘米放大比例），$Gl$ 无量纲（走完全长的指数增益）。题干给\"单程增益 $5.6\\%$\"，指的是 $Gl=0.056$，不是 $G=5.6\\%$。",
    u"> 错。$g$ 的单位是 $\\mathrm{m^{-1}}$（每米放大比例），$gl$ 无量纲（走完全长的指数增益）。题干给\"单程增益 $5.6\\%$\"，指的是 $gl=0.056$，不是 $g=5.6\\%$。")

sub(u"> [!danger] 误解三：$g(\\nu)$ 与 $G(\\nu)$ 混用",
    u"> [!danger] 误解三：线型函数 $g(\\nu)$ 与增益系数 $g$ 混用")
sub(u"> 错。$g$ 是线型（$\\mathrm{Hz^{-1}}$），$G$ 是增益（$\\mathrm{cm^{-1}}$）。$G=\\sigma\\Delta N$ 才是增益；只写 $g$ 的题问的是\"谱线形状\"。",
    u"> 错。带自变量的 $g(\\nu)$ 是线型（$\\mathrm{Hz^{-1}}$），不带自变量的 $g$ 是增益（$\\mathrm{m^{-1}}$）。$g=\\sigma(\\nu)\\Delta N$ 才是增益；只问\"谱线形状\"时用的是 $g(\\nu)$。")

sub(u"> 错。$G=\\sigma\\Delta N$ 里的 $\\Delta N$ 本身会被光压下去",
    u"> 错。$g=\\sigma\\Delta N$ 里的 $\\Delta N$ 本身会被光压下去")
sub(u"才能把这个 $G$ 当常数（小信号增益）", u"才能把这个 $g$ 当常数（小信号增益）")

sub(u"> 1. 为什么 $G=\\sigma\\Delta N$？那个\"面积\"是什么？", u"> 1. 为什么 $g=\\sigma\\Delta N$？那个\"面积\"是什么？")
sub(u"> 3. 单程增益 $Gl$ 与增益系数 $G$ 差在哪？", u"> 3. 单程增益 $gl$ 与增益系数 $g$ 差在哪？")

sub(u"增益 $G(\\nu)=\\sigma(\\nu)\\Delta N$ 就跟着下降", u"增益 $g=\\sigma(\\nu)\\Delta N$ 就跟着下降")
sub(u"$\\Delta\\nu\\to g(\\nu_0)\\to\\sigma(\\nu_0)\\to G_0\\to G_{\\text{th}}\\to\\Delta N_{\\text{th}}$",
    u"$\\Delta\\nu\\to g(\\nu_0)\\to\\sigma(\\nu_0)\\to g_0\\to g_{\\text{th}}\\to\\Delta N_{\\text{th}}$", 1)
sub(u"$\\Delta\\nu\\to g(\\nu_0)\\to\\sigma\\to G_0\\to G_{\\text{th}}\\to\\Delta N_{\\text{th}}$",
    u"$\\Delta\\nu\\to g(\\nu_0)\\to\\sigma\\to g_0\\to g_{\\text{th}}\\to\\Delta N_{\\text{th}}$", 1)
sub(u"阈值增益 $G_{\\text{th}}$ 由腔的损耗决定", u"阈值增益系数 $g_{\\text{th}}$ 由腔的损耗决定")

io.open(p, "w", encoding="utf-8").write(s)
print("第二批完成")
