# -*- utf-8 -*-
import io, json

P = r"E:\快速传输\839-波动光学与激光原理"

# ---------- 1) 第 6 章：把定义框 + 配图插到 6.6.1 末尾 ----------
p6 = P + r"\06-干涉的基本原理-保姆级版.md"
s6 = io.open(p6, encoding="utf-8").read()

cap6 = "*图 6-4　相干长度与波列。上：光程差小于波列长度，两段波列有重叠，相位关系确定，能看见条纹；下：光程差超过波列长度，两段波列完全错开，来自不同波列，条纹消失。*"
block = cap6 + "\n\n" + "\n".join([
    "> [!info] 定义：频率宽度（linewidth，$\\Delta\\nu$）",
    "> 谱线强度由峰值 $I_{\\max}$ 降到 $I_{\\max}/2$ 时，左右两个频率之间的整个跨度，记 $\\Delta\\nu$（单位 $\\mathrm{Hz}$）。它描述**谱线（频率域）**的宽窄，由发光粒子的寿命、碰撞、多普勒效应等决定；对应的波长宽度为 $\\Delta\\lambda=\\dfrac{\\lambda^{2}}{c}\\Delta\\nu$（近中心波长处）。",
    "> **术语边界**：本书中\"半高全宽（FWHM）\"只作为测量口径的说明保留；\"相位差半宽度 $\\Delta\\delta$\"\"波长半宽度 $\\Delta\\lambda$\"专指**干涉条纹**的宽度（见第 9 章），二者不要混用。",
    "",
    "![[fig-06-04b.svg|620]]",
    "",
    "*图 6-4b　频率宽度的定义。谱线从峰值 $I_{\\max}$ 降到 $I_{\\max}/2$（灰色虚线），左右两条竖线（$\\nu_0\\pm\\Delta\\nu/2$）之间的整段频率跨度就是 $\\Delta\\nu$（蓝：洛伦兹型；红虚线：高斯型，两者取相同的 $\\Delta\\nu$ 作比较）。量的是整段，不是 $\\Delta\\nu/2$，也不是\"量到零\"的底宽。*",
])
assert cap6 in s6
s6 = s6.replace(cap6, block, 1)
s6 = s6.replace(
    "设谱线的**频率宽度**为 $\\Delta\\nu$（谱线强度降到峰值一半时两侧频率的整个跨度，定义见 17.1.1；不是它的一半）",
    "设谱线的**频率宽度**为 $\\Delta\\nu$（定义见 6.6.1；峰值一半处的整个跨度，不是它的一半）",
)
io.open(p6, "w", encoding="utf-8", newline="\n").write(s6)

# ---------- 2) 第 17 章：删掉定义框，改为指向 6.6.1 ----------
p17 = P + r"\17-光场与物质的相互作用-保姆级版.md"
s17 = io.open(p17, encoding="utf-8").read()

old139 = "$\\Delta\\nu$ 叫**频率宽度**（linewidth）：把强度降到峰值一半时，左右两侧频率之间的整个跨度（英文缩写 FWHM，即\"半高全宽\"，那是它的**测量口径**，不是本书的术语）。"
new139 = "$\\Delta\\nu$ 就是第 6.6.1 节定义过的**频率宽度**（linewidth）：量法照旧——把强度降到峰值一半，读左右两侧频率之间的整个跨度（FWHM 只是它的**测量口径**，不是本书的术语）。"
assert old139 in s17
s17 = s17.replace(old139, new139, 1)

callout17 = "\n".join([
    "> [!info] 定义：频率宽度（linewidth，$\\Delta\\nu$）",
    "> 谱线强度由峰值 $I_{\\max}$ 降到 $I_{\\max}/2$ 时，左右两个频率之间的差值，记 $\\Delta\\nu$（单位 $\\mathrm{Hz}$）。它描述**谱线（频率域）**的宽窄，由发光粒子的寿命、碰撞、多普勒效应等决定。",
    "> 对应的波长宽度为 $\\Delta\\lambda=\\dfrac{\\lambda^2}{c}\\Delta\\nu$（近中心波长处）。",
    "> **术语边界**：本书中\"半高全宽（FWHM）\"只作为测量口径的说明保留；\"相位差半宽度 $\\Delta\\delta$\"\"波长半宽度 $\\Delta\\lambda$\"专指**干涉条纹**的宽度（见第 9 章），二者不要混用。",
    "",
])
assert callout17 in s17
s17 = s17.replace(callout17, "", 1)

# 符号表出处：定义位置改为 6.6.1
s17 = s17.replace("| 频率宽度 | 谱线强度降到峰值一半时，两侧频率差多宽 | 17.1.1 节 |",
                  "| 频率宽度 | 谱线强度降到峰值一半时，两侧频率差多宽 | 6.6.1 节 |")
io.open(p17, "w", encoding="utf-8", newline="\n").write(s17)

# ---------- 3) 术语台账：定义所在文件 ----------
preg = P + r"\scripts\_defs\registry.json"
r = json.load(io.open(preg, encoding="utf-8"))
r["频率宽度"] = "06-干涉的基本原理-保姆级版.md"
json.dump(r, io.open(preg, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------- 4) 修订说明：清单与条目 ----------
pdoc = P + r"\术语与符号统一-修订说明.md"
sd = io.open(pdoc, encoding="utf-8").read()
a6 = "| 06 | 9 | 波列、干涉、光程差（$\\Delta$）与相位差（$\\delta$）、条纹对比度（可见度）、相干时间、相干长度、时间相干性、空间相干性、干涉孔径（interference aperture，$\\beta$） |"
assert a6 in sd
sd = sd.replace(a6, a6[:-2] + "、频率宽度（linewidth，$\\Delta\\nu$） |", 1)
sd = sd.replace("| 06 | 9 |", "| 06 | 10 |", 1)

a17 = "| 17 | 10 | 线型函数、频率宽度（linewidth，$\\Delta\\nu$）、谱线加宽"
assert a17 in sd
sd = sd.replace(a17, "| 17 | 9 | 线型函数、谱线加宽", 1)

anchor = "- **术语改称：线宽 → 频率宽度（2026-11-21）**"
new = ("- **定义框迁移：频率宽度（2026-11-21）**：$\"$频率宽度（linewidth，$\Delta\nu$）$\"$ 的定义 callout 由 17.1.1 移到 **6.6.1**"
       "（全书第一次真正用到 $\Delta\nu$ 的地方），并配白底图 `figures/fig-06-04b.svg`（图 6-4b）；17.1.1 改为\"见 6.6.1 定义\"的复述，符号表出处列同步改。全书定义仍为 160 条、每条只出现一次。\n")
assert anchor in sd
sd = sd.replace(anchor, new + anchor, 1)
io.open(pdoc, "w", encoding="utf-8", newline="\n").write(sd)
print("ok")
