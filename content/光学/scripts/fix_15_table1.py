# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\15-光线矩阵与高斯光束-保姆级版.md"
s = io.open(p, encoding="utf-8").read()
L = s.split("\n")

rows = ["> | 符号 | 读法 | 人话 | 单位 |", "> |---|---|---|---|",
r"> | $w_0$ | double-u 零 | **腰斑半径**：光束最细处的半径 | $\mathrm m$ |",
r"> | $z_R$ | z 阿尔 | **瑞利长度**：光束“差不多细”的那一段长度 | $\mathrm m$ |",
r"> | $\lambda$ | 兰姆达 | 波长 | $\mathrm m$ |",
r"> | $\theta$ | 西塔 | 半发散角 | $\mathrm{rad}$ |",
r"> | $w(z)$ | w 括号 z | 离腰 $z$ 处的光斑半径 | $\mathrm m$ |",
r"> | $r$ | 阿尔 | 离光轴的横向距离（radial，径向） | $\mathrm m$ |"]

idx = None
for k, ln in enumerate(L):
    if ln.startswith(u"> $w_0$（腰斑半径，读"):
        idx = k
        break
assert idx is not None
print("原始行：", L[idx][:80])
L[idx:idx + 1] = rows
io.open(p, "w", encoding="utf-8").write("\n".join(L))
print("已替换")
