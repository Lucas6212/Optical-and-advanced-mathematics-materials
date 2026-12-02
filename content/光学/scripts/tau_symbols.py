# -*- utf-8 -*-
import io, os, re, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup8")
os.makedirs(BAK, exist_ok=True)


def load(n):
    return io.open(os.path.join(P, n), encoding="utf-8").read()


def save(n, s):
    p = os.path.join(P, n)
    shutil.copyfile(p, os.path.join(BAK, n + ".bak8"))
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)


# ---------------- 14 章 ----------------
n14 = "14-激光概述与产生机理-保姆级版.md"
s = load(n14)
print("14 bare tau:", len(re.findall(r"\\tau(?!_)", s)), "tau_自发:", s.count("\\tau_{\\text{自发}}"))
s = s.replace("\\tau_{\\text{自发}}", "@@SP@@")
s = re.sub(r"\\tau(?!_)", "\\\\tau_{u}", s)
s = s.replace("@@SP@@", "\\tau_{sp}")
save(n14, s)

# ---------------- 17 章 ----------------
n17 = "17-光场与物质的相互作用-保姆级版.md"
s = load(n17)
print("17 tau_s:", s.count("\\tau_s"), "bare tau:", len(re.findall(r"\\tau(?!_)", s)))
s = s.replace("\\tau_s", "@@S@@")
s = re.sub(r"\\tau(?!_)", "\\\\tau_{sp}", s)
s = s.replace("@@S@@", "\\tau_{sp}")
s = s.replace("下标 s 来自 spontaneous", "下标 sp 取自 spontaneous")
s = s.replace("| tau s |", "| tau sp |")

# 两处“泛指能级”的 τ 恢复为裸 τ（不属于上/下能级专用含义）
rev1_old = "| $\\tau_{sp}$ | 念\"tau\" | 寿命：粒子在一个能级上平均能待多久 |"
rev1_new = "| $\\tau$ | 念\"tau\" | 寿命：粒子在一个能级上平均能待多久（泛指；上能级记 $\\tau_u$、下能级记 $\\tau_l$、自发放电寿命记 $\\tau_{sp}$） |"
assert s.count(rev1_old) == 1
s = s.replace(rev1_old, rev1_new)

rev2_old = "> $e^{-t/\\tau_{sp}}$ 像**桶底漏水**"
rev2_new = "> $e^{-t/\\tau}$ 像**桶底漏水**"
assert s.count(rev2_old) == 1
s = s.replace(rev2_old, rev2_new)
s = s.replace("每过 $\\tau_{sp}$ 这么久", "每过 $\\tau$ 这么久")
save(n17, s)

# ---------------- 19 附录 ----------------
n19 = "19-附录-公式速查与模拟卷.md"
s = load(n19)
print("19 tau_s:", s.count("\\tau_s"), "bare tau:", len(re.findall(r"\\tau(?!_)", s)))
s = s.replace("\\tau_s", "\\tau_{sp}")
s = s.replace("\\dfrac{1}{2\\pi\\tau}$ 量级", "\\dfrac{1}{2\\pi\\tau_{sp}}$ 量级")
save(n19, s)
print("done")
