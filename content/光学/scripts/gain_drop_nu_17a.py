# -*- utf-8 -*-
import io, re
p = r"E:\快速传输\839-波动光学与激光原理\17-光场与物质的相互作用-保姆级版.md"
s = io.open(p, encoding="utf-8").read()
L = s.split("\n")

def sub(old, new, cnt=1):
    global s
    c = s.count(old)
    assert c == cnt, (old[:40], c)
    s = s.replace(old, new)

def row_replace(prefix, new_row):
    global s
    L2 = s.split("\n")
    hit = None
    for k, ln in enumerate(L2):
        if ln.startswith(prefix):
            hit = k
            break
    assert hit is not None, prefix
    L2[hit] = new_row
    s = "\n".join(L2)

# --- 符号表 ---
sub(u"它与后面增益 $G$ 的大写只是约定不同",
    u"与第 6 部分的增益系数 $g$ 同形不同义（$g(\\nu)$ 带自变量，单位 $\\mathrm{Hz^{-1}}$）")
row_replace(u'| $G(\\nu)$ | 念"大写 G nu"',
            u'| $g$ | 念"g" | **增益系数**：光每走 $1\\ \\mathrm m$ 被放大的比例 | $\\mathrm{m^{-1}}$ | 英语 gain（增益）的首字母 | 17.0.6 |')

# --- 指数增长 ---
sub(u"$I(z)=I(0)e^{Gz}$", u"$I(z)=I(0)e^{gz}$")
sub(u"$e^{+Gz}$", u"$e^{+gz}$")

# --- 误解五 ---
sub(u"> [!danger] 误解五：$g(\\nu)$ 和 $G(\\nu)$ 是一回事",
    u"> [!danger] 误解五：线型函数 $g(\\nu)$ 和增益系数 $g$ 是一回事")
sub(u"> 错。小写 $g(\\nu)$ 是**线型函数**（$\\mathrm{Hz^{-1}}$，管\"谱线形状\"）；大写 $G(\\nu)$ 是第 6 部分的**增益系数**（$\\mathrm{cm^{-1}}$，管\"光被放大多少\"）。两者形状相同，物理含义与单位完全不同，只差大小写最容易看串。",
    u"> 错。$g(\\nu)$ 是**线型函数**（$\\mathrm{Hz^{-1}}$，管\"谱线形状\"）；$g$ 是第 6 部分的**增益系数**（$\\mathrm{m^{-1}}$，管\"光被放大多少\"）。两者形状相同，物理含义与单位完全不同——**看单位就能分开**，带 $\\mathrm{Hz^{-1}}$ 的是线型，带 $\\mathrm{m^{-1}}$ 的是增益。")

# --- 饱和公式 ---
sub(u"② 均匀饱和 $G=G_0/(1+I/I_s)$，非均匀饱和 $G=G_0/\\sqrt{1+I/I_s}$",
    u"② 均匀饱和 $g=g_0/(1+I/I_s)$，非均匀饱和 $g=g_0/\\sqrt{1+I/I_s}$")
row_replace(u"| $G_0(\\nu)$ |",
            u"| $g_0$ | 基零 | **小信号增益系数**（光很弱、反转未被压低时的增益） | $\\mathrm{m^{-1}}$ |")
sub(u"测出小信号增益谱 $G_0(\\nu)$（形状与谱线相同）",
    u"测出小信号增益谱 $g_0$（随频率变化，形状与谱线相同）")
sub(u"$$G(\\nu)=\\frac{G_0(\\nu)}{1+I/I_s}$$",
    u"$$g=\\frac{g_0}{1+I/I_s}\\qquad\\text{（对每个频率各自成立，}g_0\\text{取该频率处的小信号值）}$$")
sub(u"$G=G_0/2$", u"$g=g_0/2$")
sub(u"$$G=\\frac{G_0}{\\sqrt{1+I/I_s}}$$", u"$$g=\\frac{g_0}{\\sqrt{1+I/I_s}}$$")
sub(u"| 均匀加宽 | $G_0/2$", u"| 均匀加宽 | $g_0/2$")
sub(u"| 非均匀加宽，孔外 | 约 $G_0$", u"| 非均匀加宽，孔外 | 约 $g_0$")
sub(u"| 非均匀加宽，孔内 | 局部约 $G_0/2$", u"| 非均匀加宽，孔内 | 局部约 $g_0/2$")
sub(u"| 非均匀加宽，整条积分 | $G_0/\\sqrt2$", u"| 非均匀加宽，整条积分 | $g_0/\\sqrt2$")
row_replace(u"| $G(\\nu)$ | G nu | 强光下的增益系数",
            u"| $g$ | 基 | 强光下的增益系数（该频率处的值） | $\\mathrm{m^{-1}}$ |")

# --- 第 6 部分 ---
sub(u"把 $\\tau_2$、$I_s$、$G(\\nu)$ 三个量串成一条链",
    u"把 $\\tau_2$、$I_s$、$g$ 三个量串成一条链")
sub(u"③ $G(\\nu)=\\sigma(\\nu)\\Delta N$，形状与线型相同",
    u"③ $g=\\sigma(\\nu)\\Delta N$，形状与线型相同")
sub(u"$$G(\\nu)=\\sigma(\\nu)\\,\\Delta N=\\frac{\\lambda^2}{8\\pi\\tau_2}\\,g(\\nu)\\,\\Delta N \\qquad (17\\text{-}23)$$",
    u"$$g=\\sigma(\\nu)\\,\\Delta N=\\frac{\\lambda^{2}}{8\\pi\\tau_2}\\,g(\\nu)\\,\\Delta N \\qquad (17\\text{-}23)$$")
sub(u"得到 $G(\\nu)$（增益系数，$\\mathrm{cm^{-1}}$ 或 $\\mathrm{m^{-1}}$）",
    u"得到 $g$（增益系数，$\\mathrm{m^{-1}}$）")
sub(u"**为什么可以这样乘**：$G=\\sigma\\Delta N$ 是", u"**为什么可以这样乘**：$g=\\sigma(\\nu)\\Delta N$ 是")
sub(u"而 $\\sigma\\propto g$（第 4 部分 (17-12)）", u"而 $\\sigma(\\nu)\\propto g(\\nu)$（第 4 部分 (17-12)）")
sub(u"G_0\\ \\longrightarrow\\ G_{\\text{th}}", u"g_0\\ \\longrightarrow\\ g_{\\text{th}}")
sub(u"→ 小信号增益 → 阈值增益（由腔损耗定）→ 阈值反转",
    u"→ 小信号增益系数 → 阈值增益系数（由腔损耗定）→ 阈值反转")
sub(u"**单程增益**：光走长度 $l$ 后，$I(l)=I(0)e^{Gl}$，$Gl$ 叫**单程增益**（无量纲）。$Gl\\ll1$ 时 $e^{Gl}-1\\approx Gl$",
    u"**单程增益**：光走长度 $l$ 后，$I(l)=I(0)e^{gl}$，$gl$ 叫**单程增益**（无量纲）。$gl\\ll1$ 时 $e^{gl}-1\\approx gl$")
row_replace(u"| $G(\\nu)$ | G nu | 增益系数（每厘米放大比例）",
            u"| $g$ | 基 | **增益系数**：光每走 $1\\ \\mathrm m$ 的放大比例 | $\\mathrm{m^{-1}}$ |")
row_replace(u"| $G_0$ | G 零", u"| $g_0$ | 基零 | **小信号增益系数** | $\\mathrm{m^{-1}}$ |")
row_replace(u"| $G_{\\text{th}}$ | G th", u"| $g_{\\text{th}}$ | 基 · th | **阈值增益系数** | $\\mathrm{m^{-1}}$ |")
row_replace(u"| $l$ | ell | 增益介质长度", u"| $l$ | ell | 增益介质长度 | $\\mathrm m$ |")
sub(u"（答：$G\\propto\\sigma\\propto g$，差一个由反转数与材料常数组成的比例因子）",
    u"（答：$g\\propto\\sigma(\\nu)\\propto g(\\nu)$，差一个由反转数与材料常数组成的比例因子）")

io.open(p, "w", encoding="utf-8").write(s)
print("第一批完成")
