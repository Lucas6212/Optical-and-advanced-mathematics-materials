# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
s = io.open(p, encoding="utf-8").read()
anchor = u"- **第 2 章**：2.3.2 节六量表改为"
assert anchor in s
bullet = (u"- **补符号 $g_{\\text{th}}$ 与第 5 部分符号清单改列表式（2026-11-22）**："
          u"14 章此前只在 239 行与 14.5.4 用到 $g_{\\text{th}}$，符号表与逐个符号都没有它。现在补三处："
          u"① 第 5 部分“本节符号清单”由一行连排改为逐项列表（$I$／$I_0$／$z$／$g$／$g_{\\text{th}}$／$\\alpha$／$R_1,R_2$／$L$／$K$／$\\sigma$／$\\Delta N$ 共 11 项，补入原先漏掉的 $I_0$ 与 $K$）；"
          u"② (14-10) 后一句点名“**阈值增益系数** $g_{\\text{th}}$”：下标 th 取自 *threshold*，为刚好抵掉往返损耗所需的 $g$，不是另一类物理量，并注明 18 章单程形式 $g_{\\text{th}}=(a_i+T/2)/l$ 是同一量的不同记法；"
          u"③ 符号表“其余符号”在 $z$ 行后加 $g_{\\text{th}}$ 行（$\\mathrm{m^{-1}}$／14.5.4）。"
          u"定义条数不变（171）。\n")
s = s.replace(anchor, bullet + anchor, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("ok")
