# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
doc = os.path.join(P, "术语与符号统一-修订说明.md")
shutil.copyfile(doc, os.path.join(P, "scripts", "_backup8", "术语与符号统一-修订说明.md.bak8c"))

s = io.open(doc, encoding="utf-8").read()

# 1) 标题“九组” -> “十组”
old_h = "## 一、九组术语/符号：改什么、改成什么"
assert s.count(old_h) == 1
s = s.replace(old_h, "## 一、十组术语/符号：改什么、改成什么")

# 2) 表格加 j 行
old_row = "| i | 线宽 $\\Delta\\nu$（含自然／碰撞／多普勒／均匀／总／无源腔等限定说法） | 频率宽度 $\\Delta\\nu$ | 第 6、17、18、19 章等共 238 处，实际改写约 190 处 |"
assert s.count(old_row) == 1
new_row = old_row + ("\n| j | 寿命符号混用：$\\tau$、$\\tau_s$、$\\tau_{\\text{自发}}$ 都指一物 | "
                     "自发辐射寿命 $\\tau_{sp}$／第 $n$ 个能级 $\\tau_n$（如 $\\tau_2$）／泛指上能级 $\\tau_u$／泛指下能级 $\\tau_l$ | "
                     "第 14、17、19 章共 61 处 |")
s = s.replace(old_row, new_row)

# 3) 明细加一条
anchor = "全书定义数 162→163。"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n"
 "- **寿命符号统一（2026-11-21）**：按“这是谁的寿命”分四种记法——自发辐射寿命 $\\tau_{sp}=1/A_{21}$；第 $n$ 个能级的寿命 $\\tau_n$（如 $\\tau_2$ 上能级、$\\tau_1$ 下能级）；泛指上能级 $\\tau_u$、泛指下能级 $\\tau_l$。"
 "第 14 章：$\\tau_{\\text{自发}}\\to\\tau_{sp}$（1 处），其余 11 处 $\\tau\\to\\tau_u$，符号表补 $\\tau_{sp}$、$\\tau_l$ 两行并把“寿命”一行改成“上能级寿命（泛指）”；"
 "第 17 章：$\\tau_s\\to\\tau_{sp}$（19 处）、自然加宽语境的裸 $\\tau\\to\\tau_{sp}$（合计 41 处），“下标 s 来自 spontaneous”改“下标 sp 取自 spontaneous”、读法列 tau s→tau sp，并修掉 17.2.2 把 $2\\pi\\tau$ 误写成 $2\\pi\\rho$ 的笔误；"
 "第 19 章：$\\tau_s\\to\\tau_{sp}$（8 处）＋频率宽度行的 $\\tau\\to\\tau_{sp}$。未动：$\\tau_2$、$\\tau_1$、$\\tau_{10}$、$\\tau_{32}$（能级／跃迁下标，符合 $\\tau_n$）、$\\tau_{nr}$、$\\tau_{\\text{eff}}$、$\\tau_R$（光子寿命）、$\\tau_c$（相干时间／碰撞间隔），以及 $I_s=h\\nu/(\\sigma\\tau_2)$ 里的全部 $\\tau_2$。"
 "待议三处：第 6 章波列时长 $\\tau$、第 5 章内透射率 $\\tau=e^{-\\alpha l}$ 与光学厚度 $\\tau_{\\text{蓝}}$、第 18 章“存钱罐”例子里的通用 $\\tau$。")

io.open(doc, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
