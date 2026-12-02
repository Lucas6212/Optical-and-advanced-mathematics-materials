import io, json

p = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

# ① 16.3.2 首次提到本征值处加括注
a = ('只由它的两个**本征值**决定——而本征值之和正好是迹 $A+D$，之积是行列式 $1$。')
b = ('只由它的两个**往返矩阵本征值**（往返 ABCD 矩阵的本征值，定义见 16.3.3）决定——'
     '而这两个本征值之和正好是迹 $A+D$，之积是行列式 $1$。')
assert t.count(a) == 1
t = t.replace(a, b)

# ② 16.3.3 一句话之后插入定义框
a = ('**一句话**：往返矩阵的本征值如果是一对"模等于 1"的共轭复数，$M^n$ 只做有界振荡——稳定；'
     '如果有一个本征值的绝对值大于 1，$M^n$ 指数增长——不稳定。')
b = a + '\n\n' + (
 '> [!info] 定义：往返矩阵本征值（round-trip matrix eigenvalue）\n'
 '> **是什么**：往返矩阵 $M_{\\rm rt}=\\begin{pmatrix}A&B\\\\C&D\\end{pmatrix}$ 的两个本征值 $\\lambda_{1,2}$，'
 '即满足 $M_{\\rm rt}\\begin{pmatrix}y\\\\\\theta\\end{pmatrix}=\\lambda\\begin{pmatrix}y\\\\\\theta\\end{pmatrix}$ 的那两个数；'
 '也叫**往返 ABCD 矩阵的本征值**（$A,B,C,D$ 就是 $M_{\\rm rt}$ 的四个元素）。\n'
 '> **怎么求**：$\\det M_{\\rm rt}=1$ 给 $\\lambda_1\\lambda_2=1$，迹给 $\\lambda_1+\\lambda_2=A+D=2(2g_1g_2-1)$，'
 '故 $\\lambda_{1,2}=\\dfrac{A+D}{2}\\pm\\sqrt{\\left(\\dfrac{A+D}{2}\\right)^2-1}$。\n'
 '> **别与 $\\gamma$ 混**：$\\gamma$ 是**场** $\\tilde E(x,y)$ 的本征值（16.2.1），$\\lambda$ 是**光线矩阵**的本征值——'
 '前者管"场活不活、在什么频率活"，后者管"光线跑不跑"。')
assert t.count(a) == 1
t = t.replace(a, b)

# ③ 第一步：本征值前加全名
a = '**第一步：本征值满足的方程。** 设本征值为 $\\lambda_{1,2}$。'
b = '**第一步：本征值满足的方程。** 设往返矩阵本征值（ABCD 本征值）为 $\\lambda_{1,2}$。'
assert t.count(a) == 1
t = t.replace(a, b)

# ④ 符号表
a = '| $\\lambda_{1,2}$ | 念"lambda 一二" | 往返矩阵的两个本征值 | 无量纲 |'
b = ('| $\\lambda_{1,2}$ | 念"lambda 一二" | **往返矩阵本征值**（ABCD 本征值）：$M_{\\rm rt}$ 的两个本征值；'
     '模为 1 即光线有界摆动 | 无量纲 |')
assert t.count(a) == 1
t = t.replace(a, b)

# ⑤ 章末新词表
a = '| 往返相移 $\\arg\\gamma$ | 本征值的相位：一周积累多少，谐振条件 $\\arg\\gamma=2\\pi q$ | 第 2 部分 |'
b = (a + '\n| 往返矩阵本征值 $\\lambda_{1,2}$ | 往返 ABCD 矩阵的两个本征值：模为 1 则光线有界摆动，'
     '模大于 1 则越跑越远（与场本征值 $\\gamma$ 不是同一个量） | 第 3 部分 |')
assert t.count(a) == 1
t = t.replace(a, b)

io.open(p, 'w', encoding='utf-8').write(t)
print('md updated')

# ⑥ registry 登记
rp = 'E:/快速传输/839-波动光学与激光原理/scripts/_defs/registry.json'
d = json.load(io.open(rp, encoding='utf-8'))
d['往返矩阵本征值'] = '16-光学谐振腔-保姆级版.md'
io.open(rp, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True))
print('registry entries =', len(d))
