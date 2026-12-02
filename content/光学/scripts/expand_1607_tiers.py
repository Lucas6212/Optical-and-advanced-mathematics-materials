# -*- coding: utf-8 -*-
import io, shutil, re

P = r"E:\快速传输\839-波动光学与激光原理\16-光学谐振腔-保姆级版.md"
BK = r"E:\快速传输\839-波动光学与激光原理\scripts\_backup37_1.md"
shutil.copyfile(P, BK)
print("备份:", BK)

lines = io.open(P, encoding="utf-8").read().split("\n")

# 用词：挡位 -> 档位（仅表头一处；"遮挡"不动）
hits = [i for i, ln in enumerate(lines) if "挡位" in ln]
assert len(hits) == 1, hits
lines[hits[0]] = lines[hits[0]].replace("挡位", "档位")

# 定位“三档一眼看懂”表：表头行 + 连续以 | 开头的行
h = [i for i, ln in enumerate(lines) if ln.startswith("**结论（本章反复用）：三档一眼看懂**")]
assert len(h) == 1, h
i = h[0]
assert lines[i + 1] == "" and lines[i + 2].startswith("|"), lines[i + 1:i + 3]
end = i + 2
while end + 1 < len(lines) and lines[end + 1].startswith("|"):
    end += 1
assert lines[end].startswith("| $N_{\\mathrm F}\\ll1$"), lines[end][:20]

detail = r"""**逐档细说**：

**大档（$N_{\mathrm F}\gg1$）**：镜面能截住成千上万个半波带。边缘光线比中心光线多走的 $\Delta=a^{2}/(2L)$，折算成相位是 $2\pi N_{\mathrm F}$——带数越多，这"多出来的零头"相比整圈相位就越微不足道。边缘效应被摊薄到镜缘极薄的一圈里，光在腔内怎么走、落在哪，几乎与自由空间无异：**沿直线传播、照镜面反射**这套几何光学做法，只有在这一档才名正言顺。衍射损耗按 $1/N_{\mathrm F}$ 往下掉，$N_{\mathrm F}=100$ 时已在百分之一量级，谈阈值时可以忽略；模场也近似与镜面大小无关，就是"镜面无限大"那个厄米-高斯解——想选横模，光靠把镜子做大没用，得另想办法。

**中档（$N_{\mathrm F}\sim1$）**：镜面只截住一两个半波带，恰好落在菲涅耳衍射（近场衍射）的地盘上。这时孔径的二次相位因子不能丢：光斑边缘冒出明暗环，轴上光强随 $N_{\mathrm F}$ 一个个越过整数而"亮—暗—亮—暗"地振荡（第 10 章半波带法数格子，数的正是这件事）。模式不再是干净的厄米-高斯——模场被"抹"得很宽，镜缘挂着一圈亮环，损耗以百分之几十计。工程上遇到这一档，出路只有一条：把镜面半径加大或缩短腔长，让 $N_{\mathrm F}$ 推到几十以上。

**小档（$N_{\mathrm F}\ll1$）**：镜面连一个半波带都截不住——从镜面中心量到边缘，连第一个半波长的台阶都没走完。它对应夫琅禾费衍射（远场衍射）：孔径的二次相位可以整个丢掉，衍射图样退化成功率谱的傅里叶变换，中心亮斑的角半径 $\lambda/a$ 远大于镜面张角 $a/L$。换句话说，光"看不清"镜面有多大，一出镜就散开，大量能量越过镜缘——腔对横向的基本约束已经失效，谈不上形成稳定横模。

**为什么偏要拿"半波带"当尺子**：腔的横向约束强不强，说到底取决于"镜面相对光有多大"。直接用 $a$ 不行（毫米对微米，差三个量级），用立体角也不行；半波带数把 $a^{2}$、$\lambda$、$L$ 压成一个无量纲数 $a^{2}/(\lambda L)$，量的正是"镜缘的光相对中心差了几个反相台阶"——差 0 个台阶，边缘与中心同相、等于一个完整波带，约束最强；差整台阶，每往外一圈就反相一次、越往外越相互抵消。

**和 10 章的近场／远场判据是同一件事**：$N_{\mathrm F}\ll1$ 等价于 $L\gg a^{2}/\lambda$，正是第 10 章的远场条件 $z\gg a^{2}/\lambda$；$N_{\mathrm F}$ 只是把那条判据改写成"数半波带个数"，更便于与腔的几何（镜半径、腔长）挂钩。

**三个档位长什么样**：本节数字例 $a=1.0\ \mathrm{mm}$、$L=0.50\ \mathrm{m}$、$\lambda=632.8\ \mathrm{nm}$ 给 $N_{\mathrm F}\approx3.2$，落在**中档**；镜半径加到 $4.0\ \mathrm{mm}$ 得 $N_{\mathrm F}\approx50.6$，进**大档**（损耗降到约 $2\%$）；波长换成 $10.6\ \mathrm{\mu m}$ 的红外光，同一台腔只剩 $N_{\mathrm F}\approx0.19$，掉进**小档**。三组数正好一行一档，完整算式与损耗表放在 16.6.3——本节先给全景，那一节用勾股定理再推一遍、把这张表复述一次并落到数值上。"""

lines[end + 1:end + 1] = [""] + detail.split("\n")

out = "\n".join(lines)
io.open(P, "w", encoding="utf-8", newline="\n").write(out)

bad = [i + 1 for i, ch in enumerate(out) if ord(ch) < 32 and ch not in "\n\t"]
print("控制字符:", len(bad), bad[:5])
print("挡位残留:", out.count("挡位"), "| 档位:", out.count("档位"))
print("定义块数:", len(re.findall(r"[!info] [^：]*定义[^：]*：", out)))
print("图号:", re.findall(r"^\*图 16-(\d+)　", out, flags=re.M))
