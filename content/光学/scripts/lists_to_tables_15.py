# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\15-光线矩阵与高斯光束-保姆级版.md"
s = io.open(p, encoding="utf-8").read()
L = s.split("\n")

H = ["> | 符号 | 读法 | 人话 | 单位 |", "> |---|---|---|---|"]

tables = []

tables.append((u'$w_0$（腰斑半径，读"double-u 零"', H + [
r"> | $w_0$ | double-u 零 | **腰斑半径**：光束最细处的半径 | $\mathrm m$ |",
r"> | $z_R$ | z 阿尔 | **瑞利长度**：光束“差不多细”的那一段长度 | $\mathrm m$ |",
r"> | $\lambda$ | 兰姆达 | 波长 | $\mathrm m$ |",
r"> | $\theta$ | 西塔 | 半发散角 | $\mathrm{rad}$ |",
r"> | $w(z)$ | w 括号 z | 离腰 $z$ 处的光斑半径 | $\mathrm m$ |",
r"> | $r$ | 阿尔 | 离光轴的横向距离（radial，径向） | $\mathrm m$ |",
]))

tables.append((u'> $y$（高度，读"歪"', H + [
r"> | $y$ | 歪 | 高度：离光轴多远，主轴上方为正 | $\mathrm m$ |",
r"> | $\theta$ | 西塔 | 倾角：与光轴的夹角，向上倾斜为正 | $\mathrm{rad}$ |",
r"> | $z$ | 贼 | 沿光轴的坐标 | $\mathrm m$ |",
r"> | $d$ | 第 | 走过的距离 | $\mathrm m$ |",
r"> | 子午面 | — | 包含光轴的观察平面 | — |",
]))

tables.append((u'> $d$（距离，m）；$f$（焦距，读"艾弗"', H + [
r"> | $d$ | 第 | 距离 | $\mathrm m$ |",
r"> | $f$ | 艾弗 | 焦距（凸透镜为正、凹透镜为负） | $\mathrm m$ |",
r"> | $R$ | 阿尔 | 球面镜曲率半径（本书约定凹面镜 $R>0$） | $\mathrm m$ |",
r"> | $M$ | 艾姆 | 矩阵 | 无量纲 |",
r"> | $T$ | 替 | 平移矩阵（translation） | 无量纲 |",
r"> | $L$ | 艾勒 | 透镜矩阵（lens） | 无量纲 |",
r"> | $\det M$ | determinant | 行列式 | 无量纲 |",
r"> | $A,B,C,D$ | A、B、C、D | 四个矩阵元 | 无量纲 |",
]))

tables.append((u'> $M_1,M_2,M_3$（第 1、2、3 个元件', H + [
r"> | $M_1,M_2,M_3$ | 艾姆一、艾姆二、艾姆三 | 第 1、2、3 个元件的矩阵 | 无量纲 |",
r"> | $T$ | 替 | 平移矩阵 | 无量纲 |",
r"> | $L$ | 艾勒 | 透镜矩阵 | 无量纲 |",
r"> | $\mathbf r_0,\mathbf r_1,\mathbf r_2$ | 阿尔零、阿尔一、阿尔二 | 每一步之后的光线状态矢量 | $\mathrm m$ 与 $\mathrm{rad}$ |",
r"> | $d$ | 第 | 距离 | $\mathrm m$ |",
r"> | $f$ | 艾弗 | 焦距 | $\mathrm m$ |",
]))

tables.append((u"> $s$、$s'$（物距、像距", H + [
r"> | $s$、$s'$ | 艾斯、艾斯撇 | 物距、像距（都从透镜量起） | $\mathrm m$ |",
r"> | $f$ | 艾弗 | 焦距 | $\mathrm m$ |",
r"> | $\beta$ | 贝塔 | 横向放大率（像高÷物高） | 无量纲 |",
r"> | $A,B,C,D$ | A、B、C、D | 系统矩阵的四个元 | 无量纲 |",
r"> | $T(s)$、$L(f)$、$T(s')$ | 替括号 s、艾勒括号 f、替括号 s 撇 | 三段矩阵：走 $s$、过透镜、走 $s'$ | 无量纲 |",
]))

tables.append((u'> $w_0$（腰斑半径，m）；$E(r)$（振幅', H + [
r"> | $w_0$ | w 零 | 腰斑半径 | $\mathrm m$ |",
r"> | $E(r)$ | 伊括号 r | 振幅 | $\mathrm{V\cdot m^{-1}}$ |",
r"> | $I(r)$ | 艾括号 r | 光强 | $\mathrm{W\cdot m^{-2}}$ |",
r"> | $I_0$ | 艾零 | 轴心光强 | $\mathrm{W\cdot m^{-2}}$ |",
r"> | $r$ | 阿尔 | 离光轴距离 | $\mathrm m$ |",
r"> | $\lambda$ | 兰姆达 | 波长 | $\mathrm m$ |",
r"> | $D$ | 第 | **口径**（注意不是矩阵元） | $\mathrm m$ |",
r"> | $\theta_0$ | 西塔零 | 半发散角（原文 (15-12) 的记号） | $\mathrm{rad}$ |",
]))

tables.append((u'> $w(z)$（离腰 $z$ 处的光斑半径，m）；$w_0$（腰斑半径，m）', H + [
r"> | $w(z)$ | w 括号 z | 离腰 $z$ 处的光斑半径 | $\mathrm m$ |",
r"> | $w_0$ | w 零 | 腰斑半径 | $\mathrm m$ |",
r"> | $z$ | 贼 | 离腰的距离（腰处为 0） | $\mathrm m$ |",
r"> | $z_R$ | z 阿尔 | 瑞利长度 | $\mathrm m$ |",
r"> | $R(z)$ | 阿尔括号 z | 波前曲率半径（无穷大表示平面波） | $\mathrm m$ |",
r"> | $\lambda$ | 兰姆达 | 波长 | $\mathrm m$ |",
r"> | $\theta$ | 西塔 | 半发散角 | $\mathrm{rad}$ |",
]))

tables.append((u'> $q$（复曲率半径', H + [
r"> | $q$ | 扣 | 复曲率半径（词源不可考） | $\mathrm m$ |",
r"> | $R$ | 阿尔 | 波前曲率半径 | $\mathrm m$ |",
r"> | $w$ | 达不溜 | 光斑半径 | $\mathrm m$ |",
r"> | $i$ | 艾 | 虚数单位，$i^2=-1$ | 无量纲 |",
r"> | $\lambda$ | 兰姆达 | 波长 | $\mathrm m$ |",
r"> | $z_R$ | z 阿尔 | 瑞利长度 | $\mathrm m$ |",
r"> | $A,B,C,D$ | A、B、C、D | 系统矩阵的四个元 | 无量纲 |",
r"> | $\operatorname{Re}$、$\operatorname{Im}$ | Re、Im | 取实部、取虚部 | — |",
]))

tables.append((u"> $w_l$（光束", H + [
r"> | $w_l$ | w 艾尔（$l$ 取 lens 首字母） | 光束在透镜处的半径 | $\mathrm m$ |",
r"> | $w_0'$ | w 零撇 | 聚焦后的新腰斑半径 | $\mathrm m$ |",
r"> | $z_R'$ | z 阿尔撇 | 新光束的瑞利长度 | $\mathrm m$ |",
r"> | $\mathrm{DOF}$ | 迪-欧-艾弗 | 焦深 | $\mathrm m$ |",
r"> | $f$ | 艾弗 | 焦距 | $\mathrm m$ |",
r"> | $\lambda$ | 兰姆达 | 波长 | $\mathrm m$ |",
r"> | $\theta'$ | 西塔撇 | 准直后的半发散角 | $\mathrm{rad}$ |",
r"> | $z_{Rl}$ | z 阿尔 艾尔 | 入射光束在透镜处的瑞利长度 | $\mathrm m$ |",
]))

for marker, rows in tables:
    idx = None
    for k, ln in enumerate(L):
        if ln.startswith(marker):
            idx = k
            break
    if idx is None:
        print("未命中：", marker[:30])
        continue
    L[idx:idx + 1] = rows

L2 = L[:]
s2 = "\n".join(L2)
io.open(p, "w", encoding="utf-8").write(s2)
print("15 章 9 处清单已改为表格；行数", len(L2))
