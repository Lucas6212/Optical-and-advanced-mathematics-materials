# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup8")


def load(n):
    return io.open(os.path.join(P, n), encoding="utf-8").read()


def save(n, s):
    p = os.path.join(P, n)
    shutil.copyfile(p, os.path.join(BAK, n + ".bak8b"))
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)


# 17 章：错字、笔误 2piρ
n17 = "17-光场与物质的相互作用-保姆级版.md"
s = load(n17)
assert s.count("自发放电寿命") == 1
s = s.replace("自发放电寿命", "自发辐射寿命")
assert s.count("$2\\pi\\rho$ 而不是") == 1
s = s.replace("$2\\pi\\rho$ 而不是", "$2\\pi\\tau_{sp}$ 而不是")
save(n17, s)

# 14 章：符号表补 τ_sp 行，并把 τ_u 的解释写清
n14 = "14-激光概述与产生机理-保姆级版.md"
s = load(n14)
old = "| $\\tau_{u}$ | 寿命 | 上能级平均能待多久，$\\tau_{u}=1/A_{21}$ | $\\mathrm s$ | 14.2.2 |"
assert s.count(old) == 1
new = ("| $\\tau_{u}$ | 上能级寿命（泛指） | 上能级平均能待多久；只算自发辐射时 $\\tau_{u}=\\tau_{sp}=1/A_{21}$ | $\\mathrm s$ | 14.2.2 |\n"
       "| $\\tau_{sp}$ | 自发辐射寿命 | 只算自发辐射这条通道时的寿命，$\\tau_{sp}=1/A_{21}$；下标 sp 取自 spontaneous | $\\mathrm s$ | 14.2.2 |\n"
       "| $\\tau_{l}$ | 下能级寿命（泛指） | 下能级平均能待多久 | $\\mathrm s$ | 14.2.2 |")
s = s.replace(old, new)
save(n14, s)
print("ok")
