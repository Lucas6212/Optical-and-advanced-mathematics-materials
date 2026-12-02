# -*- coding: utf-8 -*-
import io, os, shutil
P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup"); os.makedirs(BAK, exist_ok=True)

DEFS = {
"08-分振幅干涉与光学薄膜-保姆级版.md": [
 ("## 8.0.2　亮暗判据（复习）",
"""> [!info] 定义：干涉级次（order of interference）
> 干涉场上某一点对应的整数 $m$，由该点两束光的**光程差**与波长的比值给出：明纹满足 $\\Delta=m\\lambda_0$，暗纹满足 $\\Delta=(m+\\tfrac12)\\lambda_0$，其中的整数就是干涉级次。$m$ 相同的点连成同一条纹；$m$ 越大，表示两束光的相对延迟越大（不是"越亮"）。
> **符号约定**：全书干涉级次一律记 $m$（双缝/多缝主极大、薄膜、牛顿环、迈克尔逊、F-P 全同）；单缝衍射暗纹的序号另记 $k$，缺级场合记 $k'$，两者不要混用。"""),
],

"11-夫琅禾费衍射-保姆级版.md": [
 ("记法：**$d$ 管\"多密\"，$a$ 管\"多宽\"。** $d$ 变大，条纹挤近；$a$ 变大，包络收窄。",
"""> [!info] 定义：干涉级次（$m$）
> 双缝（多缝）干涉中，主极大方向由 $d\\sin\\theta=m\\lambda$ 给出，其中的整数 $m$ 称为该主极大的**干涉级次**：$m=0$ 是零级（在 $\\theta=0$ 的正前方），$m=\\pm1,\\pm2,\\cdots$ 是两侧的一级、二级……。级次只标记"第几套亮纹"，不表示亮度大小（亮度由单缝衍射包络 $\\left(\\sin u/u\\right)^2$ 决定）。
> **符号约定**：干涉级次记 $m$；单缝衍射暗纹的序号记 $k$（暗纹条件 $a\\sin\\theta=k\\lambda$，$k\\ne0$），缺级场合记作 $k'$。"""),
 ("当 $d/a$ 是整数 $p$ 时，$m=pk'$：第 $m=\\pm p,\\pm2p,\\pm3p,\\cdots$ 级整级消失——这就是**缺级**。",
"""> [!info] 定义：缺级（missing order）
> 当某个方向上**干涉主极大**（$d\\sin\\theta=m\\lambda$）与**单缝衍射暗纹**（$a\\sin\\theta=k'\\lambda$，$k'\\ne0$）同时成立时，干涉本来该亮的地方被衍射包络压到零，这一级主极大在屏上完全消失，称为缺级。
> 判据：由两式相除得 $m=k'\\dfrac{d}{a}$。若 $\\dfrac{d}{a}=\\dfrac{p}{q}$ 为最简分数，则 $k'$ 取 $q$ 的整数倍时 $m$ 才是整数，即**缺掉的级次是 $p$ 的整数倍**（$m=\\pm p,\\pm2p,\\cdots$）。符号：$m$ 为干涉级次，$k'$ 为衍射暗纹序号，$p/q$ 为 $d/a$ 的最简分数。"""),
],

"12-衍射光栅与泰伯效应-保姆级版.md": [
 ("$$d\\sin\\theta=m\\lambda,\\qquad m=0,\\pm1,\\pm2,\\cdots \\qquad (12\\text{-}1)$$",
"""> [!info] 定义：光栅方程与干涉级次
> 平行光垂直入射到光栅上时，相邻两缝到衍射角 $\\theta$ 方向的光程差为 $d\\sin\\theta$；当它等于波长的整数倍时，各缝在该方向的振动同相，出现主极大：$d\\sin\\theta=m\\lambda$（$m=0,\\pm1,\\pm2,\\cdots$），此式称为**光栅方程**。其中的整数 $m$ 称为该主极大的**干涉级次**（也叫光谱级次）。
> 斜入射时推广为 $d(\\sin\\theta\\pm\\sin\\theta_0)=m\\lambda$（符号由衍射光与入射光是否在法线同侧决定）。级次上限由 $|\\sin\\theta|\\le1$ 给出：$|m|\\le d/\\lambda$，掠射（$\\theta=90^\\circ$）实际观察不到，故可取的最大整数为 $m_{\\max}=\\left\\lfloor d/\\lambda\\right\\rfloor$（整除时减 1）。符号约定：干涉级次记 $m$，单缝暗纹序号记 $k'$。"""),
 ("> [!info] 概念：缺级", "> [!info] 定义：缺级"),
],

"06-干涉的基本原理-保姆级版.md": [
 ("> **一句话记忆**：装置千变万化，要算的永远只有 $\\Delta$ 这一个量；条纹形状是它的\"副产物\"。",
"""> [!info] 定义：光程差（$\\Delta$）与相位差（$\\delta$）
> **光程差** $\\Delta$：两束光各自所走的几何路径按介质折射率加权后的长度之差，$\\Delta=\\sum_i n_i r_i$（单位 $\\mathrm{m}$）。它只由几何布置与介质决定，与时间无关，是干涉问题的"主变量"。
> **相位差** $\\delta$：空间同一点处两束光振动相位之差，$\\delta=\\dfrac{2\\pi}{\\lambda_0}\\Delta+\\delta_0$（单位 $\\mathrm{rad}$），$\\lambda_0$ 为真空波长，$\\delta_0$ 为光源处的初相位差（有半波损失时取 $\\pi$）。
> 两者一一对应但量纲不同：$\\Delta$ 用长度量，$\\delta$ 用角度量。**符号约定**：全書光程差一律记 $\\Delta$，相位差一律记 $\\delta$；答题时必须写清用的是哪一个，$\"\\delta=2\\pi\\Delta/\\lambda\"$ 与 $\"\\Delta=2\\pi\\delta/\\lambda\"$ 写反是常见失分点。"""),
 ("**$d_c$ 的意思是**：双缝间距必须小于 $d_c$，双缝才\"看得见同一个相干波面\"，才能产生条纹。",
"""> [!info] 定义：干涉孔径（interference aperture，$\\beta$）
> 空间相干性分析中，产生干涉的两个次光源（双缝的两条缝）对扩展光源中心所张的角，$\\beta=\\dfrac{d}{l}$（$d$ 为双缝间距，$l$ 为光源到双缝平面的距离，单位 $\\mathrm{rad}$）。它衡量"光源上不同点看这两条缝时视角差有多大"，$\\beta$ 越大，各源点在屏上产生的条纹错开越多、对比度越低。
> 条纹刚好完全消失的上限 $\\beta_{\\max}=\\dfrac{\\lambda_0}{b}$（$b$ 为光源宽度）称为**最大干涉孔径**，等价条件为 $b\\le\\dfrac{\\lambda_0 l}{d}=b_c$（光源临界宽度）。
> **符号约定**：全书记 $\\beta$；部分旧教材把它叫"相干孔径角"并记 $\\alpha$，与棱镜顶角、楔角的 $\\alpha$ 撞车，本书不再使用。"""),
],

"17-光场与物质的相互作用-保姆级版.md": [
 ("$\\Delta\\nu$ 的正式名字叫**半高全宽**（英文缩写 FWHM）：在峰值一半的高度上量出来的频率宽度。为什么用\"一半高度\"而不用\"到零\"？因为谱线的尾巴拖得很长，从峰量到\"零\"根本量不出一个确定的数；而\"半高\"位置清楚、可重复。",
"""$\\Delta\\nu$ 的正式名字叫**线宽**（linewidth）：在峰值一半的高度上量出来的频率宽度（英文缩写 FWHM，即"半高全宽"，那是它的**测量口径**，不是本书的术语）。为什么用"一半高度"而不用"到零"？因为谱线的尾巴拖得很长，从峰量到"零"根本量不出一个确定的数；而"半高"位置清楚、可重复。

> [!info] 定义：线宽（linewidth，$\\Delta\\nu$）
> 谱线强度由峰值 $I_{\\max}$ 降到 $I_{\\max}/2$ 时，左右两个频率之间的差值，记 $\\Delta\\nu$（单位 $\\mathrm{Hz}$）。它描述**谱线（频率域）**的宽窄，由发光粒子的寿命、碰撞、多普勒效应等决定。
> 对应的波长宽度为 $\\Delta\\lambda=\\dfrac{\\lambda^2}{c}\\Delta\\nu$（近中心波长处）。
> **术语边界**：本书中"半高全宽（FWHM）"只作为测量口径的说明保留；"相位差半宽度 $\\Delta\\delta$""波长半宽度 $\\Delta\\lambda$"专指**干涉条纹**的宽度（见第 9 章），二者不要混用。"""),
],
}

for fn, items in DEFS.items():
    f = os.path.join(P, fn)
    with io.open(f, encoding="utf-8") as h:
        t = h.read()
    b = os.path.join(BAK, fn + ".bak")
    if not os.path.exists(b):
        shutil.copyfile(f, b)
    for anchor, block in items:
        if t.count(anchor) != 1:
            raise SystemExit("[ANCHOR %d] %s :: %s" % (t.count(anchor), fn, anchor[:60]))
        t = t.replace(anchor, anchor + "\n\n" + block)
    with io.open(f, "w", encoding="utf-8", newline="\n") as h:
        h.write(t)
    print("OK", fn, len(items))
