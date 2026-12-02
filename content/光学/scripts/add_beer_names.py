# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\05-界面反射折射与吸收色散散射-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

anchor = u'其中 $l$ 是光在介质中走过的距离，$\\alpha$ 叫**吸收系数**（单位 $\\mathrm{m^{-1}}$）。它的含义是"每走单位长度，光强衰减到原来的 $e^{-\\alpha}$"。\n'
assert s.count(anchor) == 1

note = u"""
> [!note] 它还有一堆别的名字
> 这个定律没有唯一叫法，不同领域、不同年代的文献各叫各的，**指的都是同一个东西** $I=I_0\\mathrm e^{-\\alpha l}$：
> | 见到的写法 | 谁爱这么叫 |
> |---|---|
> | **比尔-朗伯定律**（Beer–Lambert law） | 通用叫法，本教材统一用这个（先提 Beer 后提 Lambert 的也不少） |
> | **朗伯-比尔定律**（Lambert–Beer law） | 分析化学、光谱分析的标准叫法，顺序反过来而已 |
> | **比尔定律**（Beer's law） | 工程、大气遥感、遥感反演的简写；也有写"布格定律"（Bouguer's law）的 |
> | **布格-朗伯-比尔定律**（Bouguer–Lambert–Beer law） | 讲究优先权的写法，把最早那一位也挂上 |
> | **吸收定律**、**朗伯吸收定律** | 老教材、光学手册里的泛称 |
> | **朗伯-布格定律**（Lambert–Bouguer law） | 大气光学里专指"消光随路径长度指数衰减"的那一半（只管厚度，不管浓度） |
> **三个人的分工**（名字顺序乱的根源）：布格（Pierre Bouguer，1729）最早量出"按几何级数衰减"；朗伯（Johann Heinrich Lambert，1760）把它写成与厚度成正比；比尔（August Beer，1852）补上"还与吸光物质浓度成正比"。所以完整形式其实是两个变量——$I=I_0\\mathrm e^{-\\alpha l}$（厚度 $l$）与溶液里的 $I=I_0\\mathrm e^{-\\varepsilon c l}$（浓度 $c$，$\\varepsilon$ 叫摩尔吸光系数，取常用对数就是吸光度 $A=\\varepsilon cl$）。
> **本书口径**：一律写"比尔-朗伯定律"，看到上面任何一个别名都当同一个定律，不另设术语；$\\alpha$ 仍叫**吸收系数**（溶液里的 $\\varepsilon c$ 才是"吸收系数"的另一种参数化，别混）。
"""
s = s.replace(anchor, anchor + note, 1)
io.open(p, "w", encoding="utf-8").write(s)

L = s.split("\n")
i = [k for k, x in enumerate(L) if u"它还有一堆别的名字" in x][0]
for k in range(i - 2, i + 16):
    print(L[k][:200])
