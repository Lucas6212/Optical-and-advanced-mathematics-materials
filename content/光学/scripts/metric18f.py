# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\18-连续激光器的运行特性-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

def sub(old, new, cnt=1):
    global s
    c = s.count(old)
    assert c == cnt, (old[:45], c)
    s = s.replace(old, new)

# 例题 18-1 题目与思路
sub(u"增益介质长 $l=10\\ \\mathrm{cm}$，受激辐射截面 $\\sigma=2.8\\times10^{-19}\\ \\mathrm{cm^2}$，上能级寿命 $\\tau_2=230\\ \\mathrm{\\mu s}$，小信号反转粒子数密度 $\\Delta N_0=2.0\\times10^{16}\\ \\mathrm{cm^{-3}}$",
    u"增益介质长 $l=0.10\\ \\mathrm m$，受激辐射截面 $\\sigma=2.8\\times10^{-23}\\ \\mathrm{m^{2}}$，上能级寿命 $\\tau_2=230\\ \\mathrm{\\mu s}$，小信号反转粒子数密度 $\\Delta N_0=2.0\\times10^{22}\\ \\mathrm{m^{-3}}$")
sub(u"**所有长度统一用 cm、所有功率统一用 W**，可以避免中途换算。",
    u"**长度一律用 $\\mathrm m$、粒子数密度一律用 $\\mathrm{m^{-3}}$、功率一律用 $\\mathrm W$**，全程不换单位。")
sub(u"$$g_0=\\sigma\\Delta N_0=2.8\\times10^{-19}\\ \\mathrm{cm^2}\\times2.0\\times10^{16}\\ \\mathrm{cm^{-3}}=5.6\\times10^{-3}\\ \\mathrm{cm^{-1}}$$",
    u"$$g_0=\\sigma\\Delta N_0=2.8\\times10^{-23}\\ \\mathrm{m^{2}}\\times2.0\\times10^{22}\\ \\mathrm{m^{-3}}=0.56\\ \\mathrm{m^{-1}}$$")
sub(u"**为什么可以直接乘**：单位对得上，$\\mathrm{cm^2}\\times\\mathrm{cm^{-3}}=\\mathrm{cm^{-1}}$。若把 $\\Delta N_0$ 当成 $\\mathrm{m^{-3}}$ 直接乘，会差 $10^{6}$ 倍，所以代之前先看单位。",
    u"**为什么可以直接乘**：单位对得上，$\\mathrm{m^{2}}\\times\\mathrm{m^{-3}}=\\mathrm{m^{-1}}$。若把 $\\Delta N_0$ 误按 $\\mathrm{cm^{-3}}$ 的数值代入，会差 $10^{6}$ 倍，所以代之前先看单位。")
sub(u"**第 3 步：算 $I_s$。** 先把 $\\sigma$ 换成 $\\mathrm{m^2}$：$2.8\\times10^{-19}\\ \\mathrm{cm^2}=2.8\\times10^{-23}\\ \\mathrm{m^2}$。代原文 (17-13) 的形式：",
    u"**第 3 步：算 $I_s$。** $\\sigma=2.8\\times10^{-23}\\ \\mathrm{m^{2}}$ 已是米制，直接代原文 (17-13) 的形式：")
sub(u"**第 1 步：代 (18-7)。** 注意 $l=10\\ \\mathrm{cm}$，所以算出来的 $g_{\\text{th}}$ 单位就是 $\\mathrm{cm^{-1}}$：",
    u"**第 1 步：代 (18-7)。** 注意 $l=0.10\\ \\mathrm m$，所以算出来的 $g_{\\text{th}}$ 单位就是 $\\mathrm{m^{-1}}$：")
sub(u"$$g_{\\text{th}}=\\frac{a_i+T/2}{l}=\\frac{0.02+0.04/2}{10}=\\frac{0.02+0.02}{10}=\\frac{0.04}{10}=4.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$$",
    u"$$g_{\\text{th}}=\\frac{a_i+T/2}{l}=\\frac{0.02+0.04/2}{0.10}=\\frac{0.02+0.02}{0.10}=\\frac{0.04}{0.10}=0.40\\ \\mathrm{m^{-1}}$$")
sub(u"写成 $T$ 会得到 $6.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$，直接把\"能起振\"判成\"不能\"。",
    u"写成 $T$ 会得到 $0.60\\ \\mathrm{m^{-1}}$，直接把\"能起振\"判成\"不能\"。")
sub(u"$$g_0=5.6\\times10^{-3}\\ \\mathrm{cm^{-1}}>g_{\\text{th}}=4.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$$",
    u"$$g_0=0.56\\ \\mathrm{m^{-1}}>g_{\\text{th}}=0.40\\ \\mathrm{m^{-1}}$$")
sub(u"$$\\frac{g_0}{g_{\\text{th}}}=\\frac{5.6\\times10^{-3}}{4.0\\times10^{-3}}=1.4$$",
    u"$$\\frac{g_0}{g_{\\text{th}}}=\\frac{0.56}{0.40}=1.4$$")
sub(u"$$g_{\\text{th}}=\\frac{0.02+0.08/2}{10}=\\frac{0.02+0.04}{10}=6.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$$",
    u"$$g_{\\text{th}}=\\frac{0.02+0.08/2}{0.10}=\\frac{0.02+0.04}{0.10}=0.60\\ \\mathrm{m^{-1}}$$")
sub(u"$$g_{\\text{th}}=6.0\\times10^{-3}>g_0=5.6\\times10^{-3}$$",
    u"$$g_{\\text{th}}=0.60>g_0=0.56$$")
sub(u"> 1. **单位**：$g_0$ 与 $g_{\\text{th}}$ 都换算成 $\\mathrm{cm^{-1}}$ 再比较；",
    u"> 1. **单位**：$g_0$ 与 $g_{\\text{th}}$ 都用 $\\mathrm{m^{-1}}$ 再比较；")

# 例题 18-2
sub(u"增益介质长 $l=30\\ \\mathrm{cm}$，腔内单程内部损耗率 $a_i=0.01$，输出镜透过率 $T=0.02$，受激辐射截面 $\\sigma=3.0\\times10^{-13}\\ \\mathrm{cm^2}$，上能级寿命 $\\tau_2=30\\ \\mathrm{ns}$，放电管截面积 $0.10\\ \\mathrm{cm^2}$。",
    u"增益介质长 $l=0.30\\ \\mathrm m$，腔内单程内部损耗率 $a_i=0.01$，输出镜透过率 $T=0.02$，受激辐射截面 $\\sigma=3.0\\times10^{-17}\\ \\mathrm{m^{2}}$，上能级寿命 $\\tau_2=30\\ \\mathrm{ns}$，放电管截面积 $1.0\\times10^{-5}\\ \\mathrm{m^{2}}$。")
sub(u"**每一步都先用公式写出解析式，再代数字**，单位统一到 cm 制。",
    u"**每一步都先用公式写出解析式，再代数字**，单位统一到米制。")
sub(u"$$g_{\\text{th}}=\\frac{a_i+T/2}{l}=\\frac{0.01+0.02/2}{30}=\\frac{0.01+0.01}{30}=\\frac{0.02}{30}\\approx6.67\\times10^{-4}\\ \\mathrm{cm^{-1}}$$",
    u"$$g_{\\text{th}}=\\frac{a_i+T/2}{l}=\\frac{0.01+0.02/2}{0.30}=\\frac{0.01+0.01}{0.30}=\\frac{0.02}{0.30}\\approx6.67\\times10^{-2}\\ \\mathrm{m^{-1}}$$")
sub(u"**为什么答案这么小**：He-Ne 的腔很长（$30\\ \\mathrm{cm}$），同样的损耗摊到更长的介质上，每厘米只要很小的增益就够了。",
    u"**为什么答案这么小**：He-Ne 的腔很长（$0.30\\ \\mathrm m$），同样的损耗摊到更长的介质上，每米只要很小的增益就够了。")
sub(u"$$\\Delta N_{\\text{th}}=\\frac{g_{\\text{th}}}{\\sigma}=\\frac{6.67\\times10^{-4}\\ \\mathrm{cm^{-1}}}{3.0\\times10^{-13}\\ \\mathrm{cm^2}}$$",
    u"$$\\Delta N_{\\text{th}}=\\frac{g_{\\text{th}}}{\\sigma}=\\frac{6.67\\times10^{-2}\\ \\mathrm{m^{-1}}}{3.0\\times10^{-17}\\ \\mathrm{m^{2}}}$$")
sub(u"$$\\frac{6.67}{3.0}=2.22,\\qquad 10^{-4-(-13)}=10^{9}\\qquad\\Longrightarrow\\qquad \\Delta N_{\\text{th}}\\approx2.2\\times10^{9}\\ \\mathrm{cm^{-3}}$$",
    u"$$\\frac{6.67}{3.0}=2.22,\\qquad 10^{-2-(-17)}=10^{15}\\qquad\\Longrightarrow\\qquad \\Delta N_{\\text{th}}\\approx2.2\\times10^{15}\\ \\mathrm{m^{-3}}$$")
sub(u"**量级体会**：气体里总粒子数密度约 $10^{16}\\ \\mathrm{cm^{-3}}$，阈值反转只有它的约万分之一——所以 He-Ne 的增益只有 $10^{-3}\\ \\mathrm{cm^{-1}}$ 量级。",
    u"**量级体会**：气体里总粒子数密度约 $10^{22}\\ \\mathrm{m^{-3}}$，阈值反转只有它的约万分之一——所以 He-Ne 的增益只有 $0.1\\ \\mathrm{m^{-1}}$ 量级。")
sub(u"$$R_{\\text{th}}=\\frac{\\Delta N_{\\text{th}}}{\\tau_2}=\\frac{2.2\\times10^{9}}{30\\times10^{-9}}=\\frac{2.2}{30}\\times10^{17}\\approx7.3\\times10^{16}\\ \\mathrm{cm^{-3}\\,s^{-1}}$$",
    u"$$R_{\\text{th}}=\\frac{\\Delta N_{\\text{th}}}{\\tau_2}=\\frac{2.2\\times10^{15}}{30\\times10^{-9}}=\\frac{2.2}{30}\\times10^{23}\\approx7.3\\times10^{22}\\ \\mathrm{m^{-3}\\,s^{-1}}$$")
sub(u"$$p_{\\text{th}}=R_{\\text{th}}\\,h\\nu\\approx7.3\\times10^{16}\\times3.14\\times10^{-19}\\approx2.3\\times10^{-2}\\ \\mathrm{W\\cdot cm^{-3}}$$",
    u"$$p_{\\text{th}}=R_{\\text{th}}\\,h\\nu\\approx7.3\\times10^{22}\\times3.14\\times10^{-19}\\approx2.3\\times10^{4}\\ \\mathrm{W\\cdot m^{-3}}$$")
sub(u"$$V=l\\cdot A=30\\ \\mathrm{cm}\\times0.10\\ \\mathrm{cm^2}=3.0\\ \\mathrm{cm^3}$$",
    u"$$V=l\\cdot A=0.30\\ \\mathrm m\\times1.0\\times10^{-5}\\ \\mathrm{m^{2}}=3.0\\times10^{-6}\\ \\mathrm{m^{3}}$$")
sub(u"$$P_{p,\\text{th}}=p_{\\text{th}}V\\approx2.3\\times10^{-2}\\times3.0\\approx0.069\\ \\mathrm W=69\\ \\mathrm{mW}$$",
    u"$$P_{p,\\text{th}}=p_{\\text{th}}V\\approx2.3\\times10^{4}\\times3.0\\times10^{-6}\\approx0.069\\ \\mathrm W=69\\ \\mathrm{mW}$$")
sub(u"$$g_{\\text{th}}=\\frac{0.01+0.04/2}{30}=\\frac{0.01+0.02}{30}=1.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$$",
    u"$$g_{\\text{th}}=\\frac{0.01+0.04/2}{0.30}=\\frac{0.01+0.02}{0.30}=0.10\\ \\mathrm{m^{-1}}$$")
sub(u"比原来的 $6.67\\times10^{-4}$ 增大 $50\\%$。", u"比原来的 $6.67\\times10^{-2}$ 增大 $50\\%$。")
sub(u"$$\\Delta N_{\\text{th}}=\\frac{1.0\\times10^{-3}}{3.0\\times10^{-13}}\\approx3.3\\times10^{9}\\ \\mathrm{cm^{-3}}$$",
    u"$$\\Delta N_{\\text{th}}=\\frac{0.10}{3.0\\times10^{-17}}\\approx3.3\\times10^{15}\\ \\mathrm{m^{-3}}$$")
sub(u"> 1. **$a_i$ 是单程损耗率**，不是 $\\mathrm{cm^{-1}}$ 的损耗系数；题目若给 $\\mathrm{cm^{-1}}$，要先乘 $l$。\n> 2. **$T/2$ 与 $l$ 的单位**：$l=30\\ \\mathrm{cm}$，所以 $g_{\\text{th}}$ 直接是 $\\mathrm{cm^{-1}}$。",
    u"> 1. **$a_i$ 是单程损耗率**，不是以 $\\mathrm{m^{-1}}$ 计的损耗系数；题目若给按长度计的损耗系数（$\\mathrm{m^{-1}}$ 或 $\\mathrm{cm^{-1}}$），要先乘 $l$。\n> 2. **$T/2$ 与 $l$ 的单位**：$l=0.30\\ \\mathrm m$，所以 $g_{\\text{th}}$ 直接是 $\\mathrm{m^{-1}}$。")
sub(u"| 增益系数 $g$ | 光每走 1 cm 相对涨多少，单位 $\\mathrm{cm^{-1}}$ | 第 0、2 部分 |",
    u"| 增益系数 $g$ | 光每走 $1\\ \\mathrm m$ 相对涨多少，单位 $\\mathrm{m^{-1}}$ | 第 0、2 部分 |")

# 习题
sub(u"$\\sigma=2.5\\times10^{-19}\\ \\mathrm{cm^2}$，小信号反转粒子数密度 $\\Delta N_0=1.0\\times10^{16}\\ \\mathrm{cm^{-3}}$。求小信号增益系数；若增益介质长 $20\\ \\mathrm{cm}$，求单程增益（百分比）。",
    u"$\\sigma=2.5\\times10^{-23}\\ \\mathrm{m^{2}}$，小信号反转粒子数密度 $\\Delta N_0=1.0\\times10^{22}\\ \\mathrm{m^{-3}}$。求小信号增益系数；若增益介质长 $0.20\\ \\mathrm m$，求单程增益（百分比）。")
sub(u"2. 某均匀加宽激光器 $g_0=0.02\\ \\mathrm{cm^{-1}}$，",
    u"2. 某均匀加宽激光器 $g_0=2.0\\ \\mathrm{m^{-1}}$，")
sub(u"4. 某激光器腔长（增益长度）$l=10\\ \\mathrm{cm}$，单程内部损耗率 $a_i=0.03$，输出镜透过率 $T=0.06$，受激辐射截面 $\\sigma=2.5\\times10^{-19}\\ \\mathrm{cm^2}$。",
    u"4. 某激光器腔长（增益长度）$l=0.10\\ \\mathrm m$，单程内部损耗率 $a_i=0.03$，输出镜透过率 $T=0.06$，受激辐射截面 $\\sigma=2.5\\times10^{-23}\\ \\mathrm{m^{2}}$。")
sub(u"> 1. $g_0=2.5\\times10^{-19}\\times1.0\\times10^{16}=2.5\\times10^{-3}\\ \\mathrm{cm^{-1}}$；$g_0l=2.5\\times10^{-3}\\times20=0.05$，即 $5\\%$。",
    u"> 1. $g_0=2.5\\times10^{-23}\\times1.0\\times10^{22}=0.25\\ \\mathrm{m^{-1}}$；$g_0l=0.25\\times0.20=0.05$，即 $5\\%$。")
sub(u"> 2. $g=\\dfrac{0.02}{1+6.0/2.0}=\\dfrac{0.02}{4}=5.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$。",
    u"> 2. $g=\\dfrac{2.0}{1+6.0/2.0}=\\dfrac{2.0}{4}=0.50\\ \\mathrm{m^{-1}}$。")
sub(u"> 3. $g=\\dfrac{0.02}{\\sqrt{4}}=1.0\\times10^{-2}\\ \\mathrm{cm^{-1}}$。",
    u"> 3. $g=\\dfrac{2.0}{\\sqrt{4}}=1.0\\ \\mathrm{m^{-1}}$。")
sub(u"> 4. $g_{\\text{th}}=\\dfrac{0.03+0.06/2}{10}=\\dfrac{0.03+0.03}{10}=6.0\\times10^{-3}\\ \\mathrm{cm^{-1}}$；$\\Delta N_{\\text{th}}=\\dfrac{6.0\\times10^{-3}}{2.5\\times10^{-19}}=2.4\\times10^{16}\\ \\mathrm{cm^{-3}}$。",
    u"> 4. $g_{\\text{th}}=\\dfrac{0.03+0.06/2}{0.10}=\\dfrac{0.03+0.03}{0.10}=0.60\\ \\mathrm{m^{-1}}$；$\\Delta N_{\\text{th}}=\\dfrac{0.60}{2.5\\times10^{-23}}=2.4\\times10^{22}\\ \\mathrm{m^{-3}}$。")

io.open(p, "w", encoding="utf-8").write(s)
print("18 章 F 段完成")
