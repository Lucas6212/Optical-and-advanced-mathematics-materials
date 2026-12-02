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

# 开篇提问
sub(u"> 1. 你知道 $10^{-3}\\ \\mathrm{cm^{-1}}$ 和 $1\\ \\mathrm{m^{-1}}$ 哪个大吗？",
    u"> 1. 你知道 $10^{-3}\\ \\mathrm{cm^{-1}}$（即 $0.1\\ \\mathrm{m^{-1}}$）和 $1\\ \\mathrm{m^{-1}}$ 哪个大吗？")

# 章首符号表
line_replace(u"| $g$ | 念\"基\" | 增益系数：光每走 1 cm",
             u"| $g$ | 念\"基\" | 增益系数：光每走 $1\\ \\mathrm m$，强度按 $e$ 的几次方涨 | $\\mathrm{m^{-1}}$ | 一般认为取自英文 *gain*（增益）的首字母 | 第 1 部分 |")
line_replace(u"| $g_0$ | 念\"基零\" | 小信号增益",
             u"| $g_0$ | 念\"基零\" | 小信号增益系数：光还很弱、还没压反转时的增益 | $\\mathrm{m^{-1}}$ | 下标 0 表示\"零光强\"这个基准状态 | 第 2 部分 |")
line_replace(u"| $g_{\\text{th}}$ | 念\"基 · th\" | 阈值增益",
             u"| $g_{\\text{th}}$ | 念\"基 · th\" | 阈值增益系数：刚好抵掉损耗的那个增益值 | $\\mathrm{m^{-1}}$ | th 是英文 *threshold*（阈值）的缩写 | 第 5 部分 |")
line_replace(u"| $\\sigma$ | 念\"西格玛\" |",
             u"| $\\sigma$ | 念\"西格玛\" | 受激辐射截面：一个原子给光子的\"有效靶面积\" | $\\mathrm{m^{2}}$ | 希腊字母 sigma，物理学传统上用 $\\sigma$ 表示\"截面\" | 第 2 部分 |")
line_replace(u"| $\\Delta N$ | 念\"德尔塔 N\" |",
             u"| $\\Delta N$ | 念\"德尔塔 N\" | 反转粒子数密度：上能级比下能级每立方米多多少个原子 | $\\mathrm{m^{-3}}$ | $\\Delta$ 是希腊字母 delta，读\"德尔塔\"，表示\"差值、变化量\" | 第 2 部分 |")
line_replace(u"| $l$ | 念\"艾勒\" | 增益介质的长度",
             u"| $l$ | 念\"艾勒\" | 增益介质的长度 | $\\mathrm m$ | 一般认为取自英文 *length*（长度）的首字母传统 | 第 0 部分 |")
line_replace(u"| $\\Delta N_{\\text{th}}$ | 念\"德尔塔 N · th\"",
             u"| $\\Delta N_{\\text{th}}$ | 念\"德尔塔 N · th\" | 阈值反转粒子数密度：刚够起振的反转 | $\\mathrm{m^{-3}}$ | 同上 | 第 5 部分 |")

sub(u"> **必记三条**：① $P=IA$（功率 = 光强 × 面积）；② \"导数为零\"就是\"稳态\"；③ 增益 $g$ 用 $\\mathrm{cm^{-1}}$ 时，长度必须用 cm。",
    u"> **必记三条**：① $P=IA$（功率 = 光强 × 面积）；② \"导数为零\"就是\"稳态\"；③ 增益 $g$、长度 $l$、截面 $\\sigma$、粒子数密度 $\\Delta N$ 一律用米制（$\\mathrm{m^{-1}}$、$\\mathrm m$、$\\mathrm{m^{2}}$、$\\mathrm{m^{-3}}$）。")

# 18.0.2
sub(u"## 18.0.2　增益系数 $g$：光每走 1 cm 涨多少",
    u"## 18.0.2　增益系数 $g$：光每走 $1\\ \\mathrm m$ 涨多少")
sub(u"- $g$（念\"基\"，一般认为取自英文 *gain* \"增益\"）叫**增益系数**，单位 $\\mathrm{cm^{-1}}$ 或 $\\mathrm{m^{-1}}$；",
    u"- $g$（念\"基\"，一般认为取自英文 *gain* \"增益\"）叫**增益系数**，单位 $\\mathrm{m^{-1}}$；")
sub(u"- 它读作\"每走 1 cm（或 1 m），强度相对涨多少\"；",
    u"- 它读作\"每走 $1\\ \\mathrm m$，强度相对涨多少\"；")
sub(u"$g=5.6\\times10^{-3}\\ \\mathrm{cm^{-1}}$，介质长 $l=10\\ \\mathrm{cm}$：",
    u"$g=0.56\\ \\mathrm{m^{-1}}$，介质长 $l=0.10\\ \\mathrm m$：")
sub(u"$$gl=5.6\\times10^{-3}\\times10=5.6\\times10^{-2}=0.056$$",
    u"$$gl=0.56\\times0.10=5.6\\times10^{-2}=0.056$$")
sub(u"也就是走完 10 cm，光强变成原来的 $1.058$ 倍",
    u"也就是走完 $0.10\\ \\mathrm m$，光强变成原来的 $1.058$ 倍")
sub(u"**读法提醒**：$g=5.6\\times10^{-3}\\ \\mathrm{cm^{-1}}$ 听起来小得可怜，但\"每厘米涨 0.56%\"积累 10 cm，就有 5.8%。",
    u"**读法提醒**：$g=0.56\\ \\mathrm{m^{-1}}$ 听起来小得可怜，但\"每米涨 56%\"积累 $0.10\\ \\mathrm m$，就有 5.8%。")
sub(u"增益系数：每厘米强度相对涨多少 | $\\mathrm{cm^{-1}}$ |",
    u"增益系数：每米强度相对涨多少 | $\\mathrm{m^{-1}}$ |", 2)
line_replace(u"| $z$ | 念\"贼\" | 光走过的距离（坐标）",
             u"| $z$ | 念\"贼\" | 光走过的距离（坐标） | $\\mathrm m$ |")
line_replace(u"| $l$ | 艾勒 | 增益介质的全长",
             u"| $l$ | 艾勒 | 增益介质的全长 | $\\mathrm m$ |")
sub(u"> 若 $g=2.0\\times10^{-2}\\ \\mathrm{cm^{-1}}$、$l=20\\ \\mathrm{cm}$，单程增益 $gl$ 是多少？光强变成原来的几倍？（提示：$e^{0.4}\\approx1.49$）",
    u"> 若 $g=2.0\\ \\mathrm{m^{-1}}$、$l=0.20\\ \\mathrm m$，单程增益 $gl$ 是多少？光强变成原来的几倍？（提示：$e^{0.4}\\approx1.49$）")

# 第 5 部分前的符号表 l
line_replace(u"| $l$ | 艾勒 | 介质长度（单程）",
             u"| $l$ | 艾勒 | 介质长度（单程） | $\\mathrm m$ |")

# 阈值反转例子
sub(u"阈值时需要的反转粒子数密度是 $2.2\\times10^{9}\\ \\mathrm{cm^{-3}}$，泵浦体积约 $3\\ \\mathrm{cm^3}$",
    u"阈值时需要的反转粒子数密度是 $2.2\\times10^{15}\\ \\mathrm{m^{-3}}$，泵浦体积约 $3.0\\times10^{-6}\\ \\mathrm{m^{3}}$")
sub(u"$$R=\\frac{2.2\\times10^{9}}{30\\times10^{-9}}\\approx7.3\\times10^{16}\\ \\mathrm{cm^{-3}\\,s^{-1}}$$",
    u"$$R=\\frac{2.2\\times10^{15}}{30\\times10^{-9}}\\approx7.3\\times10^{22}\\ \\mathrm{m^{-3}\\,s^{-1}}$$")

io.open(p, "w", encoding="utf-8").write(s)
print("18 章 A 段完成")
