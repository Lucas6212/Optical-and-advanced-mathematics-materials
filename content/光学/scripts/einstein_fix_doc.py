# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup8")

# 1) 17 章符号表压缩写法修正
p17 = os.path.join(P, "17-光场与物质的相互作用-保姆级版.md")
s = io.open(p17, encoding="utf-8").read()
old = "| 受激辐射、爱因斯坦受激吸收系数 |"
assert s.count(old) == 1
s = s.replace(old, "| 爱因斯坦受激辐射系数、爱因斯坦受激吸收系数 |")
shutil.copyfile(p17, os.path.join(BAK, "17-光场与物质的相互作用-保姆级版.md.bak8e"))
io.open(p17, "w", encoding="utf-8", newline="\n").write(s)

# 2) 修订说明：加 k 组行 + 明细
doc = os.path.join(P, "术语与符号统一-修订说明.md")
d = io.open(doc, encoding="utf-8").read()
shutil.copyfile(doc, os.path.join(BAK, "术语与符号统一-修订说明.md.bak8e"))

old_h = "## 一、十组术语/符号：改什么、改成什么"
assert d.count(old_h) == 1
d = d.replace(old_h, "## 一、十一组术语/符号：改什么、改成什么")

old_row = "| j | 寿命符号混用"
assert d.count(old_row) == 1
i0 = d.index(old_row)
i1 = d.index("\n", i0)
row_j = d[i0:i1]
new_row = row_j + ("\n| k | $A_{21}$、$B_{21}$、$B_{12}$ 的名称写作“自发辐射系数／受激辐射系数／受激吸收系数”，部分处只写“爱因斯坦系数” | "
 "爱因斯坦自发辐射系数 $A_{21}$／爱因斯坦受激辐射系数 $B_{21}$／爱因斯坦受激吸收系数 $B_{12}$（族名“爱因斯坦系数”保留） | "
 "第 14、17 章共 17 处，另含 14.1.2 两处“爱因斯坦系数”特指改明 |")
d = d.replace(row_j, new_row)

anchor = "待议三处：第 6 章波列时长 $\\tau$、第 5 章内透射率 $\\tau=e^{-\\alpha l}$ 与光学厚度 $\\tau_{\\text{蓝}}$、第 18 章“存钱罐”例子里的通用 $\\tau$。"
assert d.count(anchor) == 1
d = d.replace(anchor, anchor + "\n"
 "- **爱因斯坦系数名称标准化（2026-11-21）**：三个系数一律冠以“爱因斯坦”——$A_{21}$ 称**爱因斯坦自发辐射系数**、$B_{21}$ 称**爱因斯坦受激辐射系数**、$B_{12}$ 称**爱因斯坦受激吸收系数**；"
 "“爱因斯坦系数”只作为三者的**族名**保留（如“三个爱因斯坦系数只有两个独立”“爱因斯坦系数关系”）。"
 "落地：第 14 章 10 处、第 17 章 7 处（含符号表“人话”列、正文读法、小结、习题）全部改名；14.1.2 两条定义框里泛称“爱因斯坦系数 $A_{21}$／$B_{21}$”改明为具体名称；"
 "17.0.8 符号表里压缩写法“受激辐射、受激吸收系数”拆成两个全称。公式、符号 $A_{21}$／$B_{21}$／$B_{12}$ 与数值一律未动。")

io.open(doc, "w", encoding="utf-8", newline="\n").write(d)
print("ok")
