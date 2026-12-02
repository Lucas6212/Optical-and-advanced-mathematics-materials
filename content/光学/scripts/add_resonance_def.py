# -*- utf-8 -*-
import io, os, json, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup7")
os.makedirs(BAK, exist_ok=True)

f14 = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
doc = os.path.join(P, "术语与符号统一-修订说明.md")

L = io.open(f14, encoding="utf-8").read().split("\n")
k = next(i for i, s in enumerate(L) if s.startswith("只有**能量恰好等于 $h\\nu$** 的光子"))
assert L[k + 1] == "" and L[k + 2].startswith("- 能量小了")

block = [
 "> [!info] 定义：共振（resonance）",
 "> **共振**：外部驱动（光的频率 $\\nu$）与系统的**固有频率**相匹配时，系统对它的响应（吸收、受激辐射、受迫振动幅度）取极大；两者频率越错开，响应越迅速变弱。这个“频率对上就强烈响应”的现象叫共振。",
 "> - **量子版（本章）**：$h\\nu=E_2-E_1$ 成立时受激吸收与受激辐射的概率最大；偏离多少，概率就按谱线形状（洛伦兹、高斯）掉多少，掉得快慢由**频率宽度** $\\Delta\\nu$ 管（定义见 6.6.1）。所以“恰好”不是零误差，而是一个 $\\Delta\\nu$ 量级的窗口。",
 "> - **经典版（第 5 章）**：把束缚电子看成受迫振子，驱动频率 $\\omega\\approx\\omega_0$（介质固有频率）时振幅最大——吸收最强、色散最反常（5.8 节）。",
 "> - **干涉版（第 9、16 章）**：往返相位差为 $2\\pi$ 整数倍（$2nd\\cos\\theta=m\\lambda$）、腔长满足驻波条件时，多次反射同相叠加、透射（腔内场）取极大，也叫共振，对应腔的共振频率。",
 "> - 三处是同一件事：**驱动与固有节律对上**。别混：共振问的是频率对不对得上，不是光多强——频率差得远，再亮也几乎不被吸收。",
 "",
]
L[k + 3:k + 3] = block
shutil.copyfile(f14, os.path.join(BAK, os.path.basename(f14) + ".bak7c"))
io.open(f14, "w", encoding="utf-8", newline="\n").write("\n".join(L))

rp = os.path.join(P, "scripts", "_defs", "registry.json")
shutil.copyfile(rp, rp + ".bak7b")
d = json.load(io.open(rp, encoding="utf-8"))
d["共振"] = "14-激光概述与产生机理-保姆级版.md"
io.open(rp, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1))

s = io.open(doc, encoding="utf-8").read()
old_row = "| 14 | 10 |"
assert s.count(old_row) == 1, s.count(old_row)
s = s.replace(old_row, "| 14 | 11 |")

anchor = "全书定义数 161→162。"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n"
 "- **补定义：共振（2026-11-21）**：全书“共振”用了 25 处（04 章反常色散、05 章吸收带、09 章 $2nd\\cos\\theta=m\\lambda$、14 章能级、16 章腔模、17/18 章烧孔）却无定义框。在 14.2.1 补“定义：共振”，写清“外部驱动频率与系统固有频率匹配时响应取极大”，并列三个版本（量子 $h\\nu=E_2-E_1$、经典受迫振子、干涉/腔模同相叠加）与一条辨析（共振比的是频率，不是光强）。全书定义数 162→163。")

io.open(doc, "w", encoding="utf-8", newline="\n").write(s)
print("done")
