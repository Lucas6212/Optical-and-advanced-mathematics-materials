import io, shutil

src = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
shutil.copyfile(src, 'E:/快速传输/839-波动光学与激光原理/scripts/_backup34_5.md')
t = io.open(src, encoding='utf-8').read()

anchor = '注意：先算 $g_1g_2$，再**开方**，再取 $\\arccos$；顺序颠倒是最常见的抄错。'
assert t.count(anchor) == 1, t.count(anchor)

block = ('''
**简并的普遍判据（记这一条就够）**：把两把梳子的间隔比写出来——

$$\\frac{\\Delta\\nu_{\\text{横}}}{\\Delta\\nu_{\\text{纵}}}=\\frac{\\arccos\\sqrt{g_1g_2}}{\\pi}=p$$

其中 $\\Delta\\nu_{\\text{纵}}=c/(2L)$，$\\Delta\\nu_{\\text{横}}$ 就是上面那条式子。**$p$ 是有理数，就存在纵-横交叉简并；$p$ 是无理数，交叉简并就解除。** 理由是：$p=a/b$（$a$、$b$ 互质）时，每 $b$ 个横模间隔恰好等于 $a$ 个纵模间隔，两族梳齿必然在某处咬上——对应 $q_1-q_2=a$、$\\Delta M=b$。

**有理比不等于整数比**：稳定区里 $g_1g_2\\in[0,1]$，$p$ 只在 $[0,\\,1/2]$ 取值，这一段里的有理比既有 $2:1$（共焦腔，$p=1/2$）、$3:1$（$g_1g_2=0.25$，$p=1/3$）这类整数比，也有 $5:2$（$p=2/5$）这类非整数比，**都简并**，只是齿撞得稀密不同。前面数字例那个 $g_1g_2=0.20$ 给出 $p\\approx0.3524$，是无理数，齿才全错开。

**还有一层调不掉的简并**：频率只通过 $M=m+n+1$ 依赖横模序数，所以 $M$ 相同的模——$\\mathrm{TEM}_{02}$、$\\mathrm{TEM}_{11}$、$\\mathrm{TEM}_{20}$（都是 $M=3$）——在**任何**腔里都严格同频。这叫**横向简并**，来自厄米—高斯谱只认 $m+n$ 的对称性，调 $g_1g_2$ 消不掉；要破坏方形对称（例如引入像散、改用圆形镜）才能分开。所以本节说"一般腔不简并"，准确意思是**纵-横交叉简并解除**，不是"所有模的频率互不相同"。
''')

t = t.replace(anchor, anchor + block)
io.open(src, 'w', encoding='utf-8').write(t)

bad = [hex(ord(c)) for c in t if ord(c) < 32 and c not in '\n\t']
print('control:', set(bad))
print('ok')
