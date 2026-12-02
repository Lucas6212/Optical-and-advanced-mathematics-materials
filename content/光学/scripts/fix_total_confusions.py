# -*- utf-8 -*-
import io
ROOT = r"E:\快速传输\839-波动光学与激光原理"

# 1) 18 章 1080：ΔN_th·V 是“个数”，不是密度
p18 = ROOT + "\\18-连续激光器的运行特性-保姆级版.md"
s = io.open(p18, encoding="utf-8").read()
old = u'整体：$\\Delta N_{\\text{th}}V$ 是要补齐的"总粒子数密度"，除以 $\\tau_2$ 是"每秒要补多少"，乘 $h\\nu_p$ 换成能量，除 $\\eta_q$ 打上效率折扣。'
new = (u'整体：$\\Delta N_{\\text{th}}V$ 是**要补齐的粒子总数**（密度乘体积，单位是“个”，不再带 $\\mathrm{m^{-3}}$），'
       u'除以 $\\tau_2$ 是“每秒要补多少个”，乘 $h\\nu_p$ 换成焦耳，除 $\\eta_q$ 打上效率折扣。')
print("18-1080 命中", s.count(old))
s = s.replace(old, new)
io.open(p18, "w", encoding="utf-8").write(s)

# 2) 17 章两处“总数”应为“总粒子数密度”
p17 = ROOT + "\\17-光场与物质的相互作用-保姆级版.md"
t = io.open(p17, encoding="utf-8").read()
old2 = u'粒子数密度分别为 $N_1$、$N_2$，总数 $N=N_1+N_2$ 守恒。'
new2 = u'粒子数密度分别为 $N_1$、$N_2$，总粒子数密度 $N=N_1+N_2$ 守恒。'
old3 = u'**为什么是一半**：总数守恒且 $N_2=N_1$，两者各占一半；'
new3 = u'**为什么是一半**：总粒子数密度守恒且 $N_2=N_1$，两者各占一半；'
print("17-1444 命中", t.count(old2), " 17-1981 命中", t.count(old3))
t = t.replace(old2, new2).replace(old3, new3)
io.open(p17, "w", encoding="utf-8").write(t)
print("done")
