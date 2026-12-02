# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
s = io.open(p, encoding="utf-8").read()
anchor = u"- **第 2 章**：2.3.2 节六量表改为"
assert anchor in s
bullet = (u"- **补名称说明：比尔-朗伯定律的别名（2026-11-22）**：5.8.1 原只写“比尔-朗伯定律”，"
          u"文献里同一件事还有朗伯-比尔定律、比尔定律、布格定律、布格-朗伯-比尔定律、吸收定律／朗伯吸收定律、朗伯-布格定律等叫法。"
          u"在该节公式后补 `[!note]` 框：别名对照表 + 三人分工（Bouguer 1729 几何级数衰减、Lambert 1760 与厚度成正比、Beer 1852 与浓度成正比）、"
          u"溶液形式 $I=I_0\\mathrm e^{-\\varepsilon cl}$ 与吸光度 $A=\\varepsilon cl$，并声明本书口径一律用“比尔-朗伯定律”、不另设术语。定义条数不变（171）。\n")
s = s.replace(anchor, bullet + anchor, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("ok")
