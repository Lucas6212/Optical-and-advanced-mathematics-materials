import io, re, shutil

src = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
shutil.copyfile(src, 'E:/快速传输/839-波动光学与激光原理/scripts/_backup33_1.md')

t = io.open(src, encoding='utf-8').read()

# 1) 先核对现状：图 16-1..16-14 各出现一次，且按顺序
nums = [int(m) for m in re.findall(r'^\*图 16-(\d+)　', t, flags=re.M)]
assert nums == list(range(1, 15)), nums

# 2) 14..2 依次后移两位
for n in range(14, 1, -1):
    old = '*图 16-%d　' % n
    new = '*图 16-%d　' % (n + 2)
    assert t.count(old) == 1, (n, t.count(old))
    t = t.replace(old, new)

nums2 = [int(m) for m in re.findall(r'^\*图 16-(\d+)　', t, flags=re.M)]
assert nums2 == [1] + list(range(4, 17)), nums2

# 3) 在图 16-1 图注后插入正文段 + 两张新图
anchor_note = '*图 16-1　'
i = t.index(anchor_note)
j = t.index('\n', i)
block = '''

**怎么由 $g$ 反算镜形**：把 $g_i=1-\\dfrac{L}{R_i}$ 移项解出来，得 $R_i=\\dfrac{L}{1-g_i}$。所以 $R/L$ 完全由单个 $g$ 决定：$g>1$ 时分母 $1-g<0$，$R$ 为负，是**凸面镜**；$g=1$ 时分母为零，$R=\\infty$，是**平面镜**；$g<1$ 时 $R>0$，是**凹面镜**，而且 $g$ 从 $1$ 往下减，$R/L$ 由大变小，碗越来越深。记住分工：**单个 $g$ 管形状，乘积 $g_1g_2$ 管稳不稳。**

![[fig-16-baby-gshapes.svg|700]]

*图 16-2　$g$ 从大于 $1$ 一路减到小于 $-1$，右镜的形状怎么变。$g>1$ 时 $R<0$，镜子是凸的——曲率中心跑到镜后去了；$g=1$ 时 $R=\\infty$，就是平面镜；$g$ 从 $1$ 往下减，$R/L$ 由 $2$ 降到 $1$、$\\tfrac{2}{3}$、$\\tfrac{1}{2}$，一直到 $0.29$，碗越来越深。$g=0$（即 $R=L$）时曲率中心 $C$ 正好落在对面镜的顶点、焦点 $F$ 却在腔心；$g=-1$（即 $R=L/2$）时 $C$ 退到腔心；$g<-1$ 时 $C$ 继续朝右镜自己那边挪，几乎贴住镜面。左镜一律画成平面镜作参照，镜面弯曲为看清已放大（真实弧高只有毫米级）。*

![[fig-16-baby-gRcurve.svg|700]]

*图 16-3　把 $g$ 反解回 $R$：$R/L=1/(1-g)$ 是一条双曲线。上半支 $R>0$ 全是凹面镜，下半支 $R<0$ 全是凸面镜，竖直虚线 $g=1$ 是渐近线（$R=\\infty$，平面镜）——曲线钻进这条线就说明镜子越变越平，越过它就翻成凸的。四个黑点给出常用换算：$g=-1\\to R/L=0.5$、$g=0\\to1$、$g=0.5\\to2$、$g=1.5\\to-2$。*
'''
t = t[:j] + block + t[j:]

io.open(src, 'w', encoding='utf-8').write(t)

nums3 = [int(m) for m in re.findall(r'^\*图 16-(\d+)　', t, flags=re.M)]
print('captions:', nums3)
emb = re.findall(r'!\[\[(fig-16-[^\]|]+)', t)
print('embeds:', emb)
print('len', len(t))
