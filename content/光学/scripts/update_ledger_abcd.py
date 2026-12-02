import io

p = 'E:/快速传输/839-波动光学与激光原理/术语与符号统一-修订说明.md'
s = io.open(p, encoding='utf-8').read()

new = ('- **正名：16.3.3 的 $\\lambda_{1,2}$ 定为「往返矩阵本征值」（往返 ABCD 矩阵本征值）（2026-11-25）**：'
       '原稿在 16.3.2／16.3.3 一律只说"本征值"，与 16.2.1 已正名的「往返复本征值」$\\gamma$ 撞名——'
       '稳定区的 $\\lambda$ 也是复数，读者很容易以为两者是同一个量。现按用户裁定：'
       '全称**往返矩阵本征值**（round-trip matrix eigenvalue），首见处括注"即往返 ABCD 矩阵的本征值"；'
       '16.3.3 一句话之后新增「定义：往返矩阵本征值」框（183 条），三段：是什么（$M_{\\rm rt}=\\begin{pmatrix}A&B\\\\C&D\\end{pmatrix}$ 的两个本征值，'
       '即 $M_{\\rm rt}(y,\\theta)^{\\mathrm T}=\\lambda(y,\\theta)^{\\mathrm T}$ 的解）、怎么求（$\\det M_{\\rm rt}=1$ 给积为 1、迹给 $\\lambda_1+\\lambda_2=A+D=2(2g_1g_2-1)$）、'
       '别与 $\\gamma$ 混（$\\gamma$ 是**场** $\\tilde E(x,y)$ 的本征值、管"场活不活与频率"，$\\lambda$ 是**光线矩阵**的本征值、管"光线跑不跑"）。'
       '同步改动：16.3.2 首次提到本征值处加括注并指回 16.3.3；16.3.3 第一步写作"设往返矩阵本征值（ABCD 本征值）"；符号表 $\\lambda_{1,2}$ 行给出全名与"模为 1 即有界"；'
       '章末「本章新词」在"往返相移"之后增一行（含"与 $\\gamma$ 不是同一个量"）。定义块 182→**183**，`registry.json` 新增「往返矩阵本征值」（201→202）。'
       '术语分工同时确认：$\\gamma$＝往返复本征值（场），$\\lambda_{1,2}$＝往返矩阵本征值（光线），两者共享同一个迹 $2g_1g_2-1$，但辐角不同——'
       '前者 $2kL-2(m+n+1)\\psi$（谐振条件 $\\arg\\gamma=2\\pi q$，给 16.4.4 的频率），后者 $\\pm2\\psi$（只含几何相移，$\\psi=\\arccos\\sqrt{g_1g_2}$）。'
       '脚本 `scripts/name_abcd_eigenvalue.py`。\n')

anchor = '- **补示意图：16.3.1 碗深三情形'
i = s.find(anchor)
assert i > 0
s = s[:i] + new + s[i:]
io.open(p, 'w', encoding='utf-8').write(s)
print('ledger updated')
