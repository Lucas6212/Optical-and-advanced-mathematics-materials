# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
f14 = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
shutil.copyfile(f14, os.path.join(P, "scripts", "_backup8", os.path.basename(f14) + ".bak8j"))

L = io.open(f14, encoding="utf-8").read().split("\n")

def repl_line(pred, new, label):
    for i, l in enumerate(L):
        if pred(l):
            print(label, "->", i + 1)
            L[i] = new
            return
    raise SystemExit("not found: " + label)

repl_line(lambda l: l.startswith("# 第 3 部分　爱因斯坦系数"),
          "# 第 3 部分　爱因斯坦系数：两条关系，三个系数，其余两个系数可由一个已知系数得出",
          "title")

repl_line(lambda l: l.startswith("> **这一部分只解决**：三个系数为什么只有两个独立"),
          "> **这一部分只解决**：三个系数为什么只剩一个自由参数（两条关系把另外两个定死），以及“热平衡为什么不能放大”。",
          "overview")

repl_line(lambda l: l.startswith("**① 三个系数只有两个独立。**"),
          "**① 三个系数只剩一个自由参数。** 两条关系把另外两个定死：知道 $A_{21}$（由寿命测出），$B_{21}$、$B_{12}$ 就都能算出来，真正要测的只有寿命。",
          "point1")

repl_line(lambda l: l.startswith("> 1. 三个爱因斯坦系数为什么只有两个独立？"),
          "> 1. 三个爱因斯坦系数为什么只剩一个自由参数？那两条关系分别是什么？",
          "exercise")

repl_line(lambda l: l.startswith("| 爱因斯坦系数 | $A_{21},B_{21},B_{12}$，只有两个独立"),
          "| 爱因斯坦系数 | $A_{21},B_{21},B_{12}$，两条关系把另外两个定死 | 3 |",
          "summary-table")

io.open(f14, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("done")
