# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup7")
os.makedirs(BAK, exist_ok=True)

f9 = os.path.join(P, "09-多光束干涉与F-P干涉仪-保姆级版.md")
f19 = os.path.join(P, "19-附录-公式速查与模拟卷.md")
doc = os.path.join(P, "术语与符号统一-修订说明.md")

R = []  # (file, old, new)

# ---- 1. 艾里函数符号 A(delta) -> T(delta)，并改写定义为“透射率函数” ----
R.append((f9,
 "> 对无吸收、平面平行、两侧介质相同的 F-P 标准具，**艾里函数**定义为透射光归一化强度随相邻两束相位差 $\\delta$ 的函数：\n"
 "> $$\\mathcal{A}(\\delta)\\equiv\\frac{I_t}{I_i}=",
 "> 对无吸收、平面平行、两侧介质相同的 F-P 标准具，**艾里函数** $T(\\delta)$ 定义为**透射率随相邻两束相位差 $\\delta$ 变化的函数**（正入射时它就等于归一化透射光强 $I_t/I_i$）：\n"
 "> $$T(\\delta)\\equiv\\frac{I_t}{I_i}="))

R.append((f9,
 "> - **周期** $2\\pi$：峰在 $\\delta=2m\\pi$ 处，峰高 $1$；谷在 $\\delta=(2m+1)\\pi$ 处，谷深 $\\dfrac{1}{1+F}$。",
 "> - **周期** $2\\pi$：峰在 $\\delta=2m\\pi$ 处，峰值 $T_{\\max}=1$；谷在 $\\delta=(2m+1)\\pi$ 处，谷深 $\\dfrac{1}{1+F}$。\n"
 "> - **符号**：旧写法 $\\mathcal{A}(\\delta)$ 已停用，全书统一记 $T(\\delta)$。无吸收、正入射时它与 5.4.1 定义的透射率 $T$ 是同一个量；有吸收时只是峰值 $T_{\\max}<1$，形状和宽度不变。"))

# ---- 2. 图 9-2 图注 ----
R.append((f9,
 "*图 9-2　相位差半宽度 $\\Delta\\delta$ 的定义。把透射峰降到峰值一半（虚线）",
 "*图 9-2　相位差半宽度 $\\Delta\\delta$ 的定义。把透射光强 $I_t$ 降到峰值一半（虚线；纵轴换成透射率 $T$ 量法完全一样）"))

# ---- 3. 先认符号 ----
R.append((f9,
 "意思是：把透射峰降到峰值一半时，$\\delta$ 总共偏离峰值多少（左右两边合起来）。",
 "意思是：把透射光强（或透射率）降到峰值一半时，$\\delta$ 总共偏离峰值多少（左右两边合起来）。"))

# ---- 4. 相位差半宽度定义 ----
R.append((f9,
 "> 对艾里透射峰，**相位差半宽度** $\\Delta\\delta$ 定义为：峰两侧透射强度降到峰值一半的两个相位点之间的相位差总宽度（全宽），即\n"
 "> $$\\Delta\\delta=\\left|\\delta_{+}-\\delta_{-}\\right|,\\qquad \\frac{I_t(\\delta_{\\pm})}{I_i}=\\frac{1}{2}\\cdot\\frac{I_t(\\text{峰顶})}{I_i}$$",
 "> 对艾里透射峰，**相位差半宽度** $\\Delta\\delta$ 定义为：峰两侧**透射光强** $I_t$ 降到峰值 $I_{t,\\max}$ 一半的两个相位点之间的相位差总宽度（全宽），即\n"
 "> $$\\Delta\\delta=\\left|\\delta_{+}-\\delta_{-}\\right|,\\qquad I_t(\\delta_{\\pm})=\\frac{1}{2}I_{t,\\max}$$"))

R.append((f9,
 "> 单位是弧度（rad）。$F\\gg1$ 时 $\\Delta\\delta\\approx4/\\sqrt F$。它描述\"这个峰在相位轴上有多宽\"；单侧只走一半，即 $\\Delta\\delta/2$。",
 "> 单位是弧度（rad）。$F\\gg1$ 时 $\\Delta\\delta\\approx4/\\sqrt F$。它描述“这个峰在相位轴上有多宽”；单侧只走一半，即 $\\Delta\\delta/2$。\n"
 "> **换成别的刻度，宽度不变**：$I_t$、透射率 $T$、艾里函数 $T(\\delta)$ 三者只差一个常数倍（正入射、无吸收时 $T(\\delta)=I_t/I_i$，峰值 $T_{\\max}=1$），“降到峰值一半”落在同一对相位点上，所以用哪个量去量，$\\Delta\\delta$ 都一样。"))

R.append((f9,
 "**第一步：令艾里函数等于 $1/2$。**",
 "**第一步：令 $T(\\delta)$ 等于 $1/2$（即艾里函数降到峰值一半）。**"))

# ---- 5. 波长半宽度定义 ----
R.append((f9,
 "> 对艾里透射峰，**波长半宽度** $\\Delta\\lambda$ 定义为：峰两侧透射强度降到峰值一半的两个波长点之间的波长差（全宽），单位与波长相同（常用 nm）。它与相位差半宽度 $\\Delta\\delta$ 描述同一个峰在两种坐标轴上的宽度，换算关系为\n"
 "> $$\\Delta\\lambda=\\frac{\\Delta\\delta}{2\\pi}\\,\\Delta\\lambda_{\\mathrm{FSR}}=\\frac{\\Delta\\lambda_{\\mathrm{FSR}}}{\\mathcal{F}_{\\mathrm{fin}}}$$",
 "> 对艾里透射峰，**波长半宽度** $\\Delta\\lambda$ 定义为：峰两侧**透射光强** $I_t$ 降到峰值 $I_{t,\\max}$ 一半的两个波长点之间的波长差（全宽），单位与波长相同（常用 nm）。它与相位差半宽度 $\\Delta\\delta$ 描述同一个峰在两种坐标轴上的宽度，换算关系为\n"
 "> $$\\Delta\\lambda=\\frac{\\Delta\\delta}{2\\pi}\\,\\Delta\\lambda_{\\mathrm{FSR}}=\\frac{\\Delta\\lambda_{\\mathrm{FSR}}}{\\mathcal{F}_{\\mathrm{fin}}}$$\n"
 "> **同样可换刻度**：用透射率 $T$ 或艾里函数 $T(\\lambda)$ 去量，半高点位置不变，$\\Delta\\lambda$ 也不变。"))

# ---- 6. 小结与名词表 ----
R.append((f9,
 "得到**艾里函数** $I_t/I_i=1/(1+F\\sin^{2}\\frac{\\delta}{2})$",
 "得到**艾里函数** $T(\\delta)=\\dfrac{I_t}{I_i}=1/(1+F\\sin^{2}\\frac{\\delta}{2})$"))

R.append((f9,
 "| 艾里函数 | 描述透射光强随相位差怎么变的那个式子：$1/(1+F\\sin^{2}\\frac{\\delta}{2})$ | 9.2 节 |",
 "| 艾里函数 $T(\\delta)$ | 透射率随相位差怎么变的那个式子：$T(\\delta)=1/(1+F\\sin^{2}\\frac{\\delta}{2})$；正入射时等于 $I_t/I_i$，无吸收时峰值 $T_{\\max}=1$ | 9.2 节 |"))

# ---- 7. 附录 ----
R.append((f19,
 "| **多光束反射光强（艾里函数）** |",
 "| **多光束干涉（艾里函数 $T(\\delta)$）** |"))

# ---- 8. 修订说明 ----
R.append((doc,
 "全书定义数 160→161。",
 "全书定义数 160→161。\n"
 "- **艾里函数改符号、半宽度改量法（2026-11-21）**：艾里函数旧符号 $\\mathcal{A}(\\delta)$ 停用，全书统一记 $T(\\delta)$——它本来就是标准具的透射率函数，正入射、无吸收时 $T(\\delta)=I_t/I_i$、峰值 $T_{\\max}=1$。9 章“相位差半宽度”“波长半宽度”两条定义改为“**峰两侧透射光强 $I_t$ 降到峰值 $I_{t,\\max}$ 一半**的两个点之间的总宽度”，并注明：换成透射率 $T$ 或艾里函数 $T(\\delta)$／$T(\\lambda)$ 去量，只差一个常数倍，半高点同一对，$\\Delta\\delta$、$\\Delta\\lambda$ 不变。"))

files = {}
for path, old, new in R:
    if path not in files:
        files[path] = io.open(path, encoding="utf-8").read()
    n = files[path].count(old)
    assert n == 1, (os.path.basename(path), n, old[:60])
    files[path] = files[path].replace(old, new)

for path, s in files.items():
    shutil.copyfile(path, os.path.join(BAK, os.path.basename(path) + ".bak7"))
    io.open(path, "w", encoding="utf-8", newline="\n").write(s)
    print("改", os.path.basename(path))

print("done")
