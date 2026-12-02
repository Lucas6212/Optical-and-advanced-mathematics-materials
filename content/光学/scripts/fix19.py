# -*- coding: utf-8 -*-
import io, os, shutil
P = r"E:\快速传输\839-波动光学与激光原理"
N = "19-附录-公式速查与模拟卷.md"
BAK = os.path.join(P, "scripts", "_backup"); os.makedirs(BAK, exist_ok=True)
f = os.path.join(P, N)
with io.open(f, encoding="utf-8") as h:
    t = h.read()
if not os.path.exists(os.path.join(BAK, N + ".bak")):
    shutil.copyfile(f, os.path.join(BAK, N + ".bak"))

pairs = [
 # 牛顿环级次
 ("| 牛顿环半径 | $r_k$ | $\\mathrm{m}$ | 第 $k$ 级暗环 $r_k=\\sqrt{kR\\lambda}$ |",
  "| 牛顿环半径 | $r_m$ | $\\mathrm{m}$ | 第 $m$ 级暗环 $r_m=\\sqrt{mR\\lambda}$ |"),
 # A.2 精细度一行拆两行
 ("| 精细度 | $N_{\\mathrm{eff}}$、$F$ | 无量纲 | $F=\\dfrac{4R}{(1-R)^2}$，$N_{\\mathrm{eff}}=\\dfrac{\\pi\\sqrt{F}}{2}$ |",
  "| 精细度系数 | $F$ | 无量纲 | $F=\\dfrac{4R}{(1-R)^2}$，衡量条纹有多尖 |\n"
  "| 精细度 | $\\mathcal{F}_{\\mathrm{fin}}$ | 无量纲 | $\\mathcal{F}_{\\mathrm{fin}}=\\dfrac{\\pi\\sqrt{F}}{2}=\\dfrac{\\pi\\sqrt{R}}{1-R}$，条纹细锐程度的度量 |"),
 # 级次一行
 ("| 衍射级次 | $k$ | 整数 | 明纹级次；光栅方程 $d\\sin\\theta=k\\lambda$ |",
  "| 干涉级次 | $m$ | 整数 | 多缝/光栅主极大、薄膜与 F-P 的级次；光栅方程 $d\\sin\\theta=m\\lambda$（单缝衍射暗纹的序号另记 $k$） |"),
 ("光栅 $R=kN$；望远镜 $\\delta\\theta=1.22\\lambda/D$", "光栅 $R=mN$；望远镜 $\\delta\\theta=1.22\\lambda/D$"),
 # 薄膜答题步骤
 ("代入明纹 $\\Delta=k\\lambda$ 或暗纹 $\\Delta=(k+\\frac12)\\lambda$ 求解。",
  "代入明纹 $\\Delta=m\\lambda$ 或暗纹 $\\Delta=(m+\\frac12)\\lambda$ 求解。"),
 # 表 C-3c 三行
 ("| **精细度（条纹细度）** | $N_{\\mathrm{eff}}=\\dfrac{\\pi\\sqrt{F}}{2}=\\dfrac{\\pi\\sqrt{R}}{1-R}$ | 定义：相邻条纹间隔 / 条纹半宽 | 有的书定义成 $2\\pi\\sqrt F$ 的倒数形式，注意比对 |",
  "| **精细度** | $\\mathcal{F}_{\\mathrm{fin}}=\\dfrac{\\pi\\sqrt{F}}{2}=\\dfrac{\\pi\\sqrt{R}}{1-R}$ | 定义：相邻条纹间隔 / 相位差半宽度 | 有的书定义成 $2\\pi\\sqrt F$ 的倒数形式，注意比对；旧符号 $N_{\\mathrm{eff}}$ 已统一为 $\\mathcal{F}_{\\mathrm{fin}}$ |"),
 ("| 条纹半宽 | $\\Delta\\delta_{1/2}=\\dfrac{2\\pi}{N_{\\mathrm{eff}}}$ | 相位半宽 | 与 $N_{\\mathrm{eff}}$ 成反比 |",
  "| 相位差半宽度 | $\\Delta\\delta=\\dfrac{2\\pi}{\\mathcal{F}_{\\mathrm{fin}}}$ | 相位差由峰值降到一半所跨的宽度 | 与 $\\mathcal{F}_{\\mathrm{fin}}$ 成反比；旧符号 $\\delta_{1/2}$ 已废止 |"),
 ("| **F-P 分辨本领** | $R=\\dfrac{\\lambda}{\\Delta\\lambda}=k\\,N_{\\mathrm{eff}}$，$k=\\dfrac{2nh}{\\lambda}$ 为干涉级 | 可分辨的最小波长差 | 级次 $k$ 很大（$h$ 为 cm 量级），所以 $R$ 可达 $10^6$ |",
  "| **F-P 分辨本领** | $R=\\dfrac{\\lambda}{\\Delta\\lambda}=m\\,\\mathcal{F}_{\\mathrm{fin}}$，$m=\\dfrac{2nh}{\\lambda}$ 为干涉级 | 可分辨的最小波长差 | 级次 $m$ 很大（$h$ 为 cm 量级），所以 $R$ 可达 $10^6$ |"),
 ("透射峰满足 $2nh\\cos\\theta_2=k\\lambda$", "透射峰满足 $2nh\\cos\\theta_2=m\\lambda$"),
 ("> - **F-P 看精细度**：$N_{\\mathrm{eff}}=\\pi\\sqrt R/(1-R)$", "> - **F-P 看精细度**：$\\mathcal{F}_{\\mathrm{fin}}=\\pi\\sqrt R/(1-R)$"),
 # 角色散 / 色分辨 / 最高级次 / 干涉级次
 ("| **角色散** | $D_\\theta=\\dfrac{\\mathrm{d}\\theta}{\\mathrm{d}\\lambda}=\\dfrac{k}{d\\cos\\theta}$",
  "| **角色散** | $D_\\theta=\\dfrac{\\mathrm{d}\\theta}{\\mathrm{d}\\lambda}=\\dfrac{m}{d\\cos\\theta}$"),
 ("| **色分辨本领** | $R=\\dfrac{\\lambda}{\\Delta\\lambda}=kN$ | $N$ 为**参与衍射的总缝数**（照明区域内的） | 只提高级次 $k$ 或增加 $N$ 都能提高 $R$",
  "| **色分辨本领** | $R=\\dfrac{\\lambda}{\\Delta\\lambda}=mN$ | $N$ 为**参与衍射的总缝数**（照明区域内的） | 只提高级次 $m$ 或增加 $N$ 都能提高 $R$"),
 ("（2）求能观察到的最高级次 $k_{\\max}$；", "（2）求能观察到的最高级次 $m_{\\max}$；"),
 ("> 最高级次 $k_{\\max}=60$", "> 最高级次 $m_{\\max}=60$"),
 ("（2）求干涉级次 $k$、自由光谱范围", "（2）求干涉级次 $m$、自由光谱范围"),
 ("（1）求精细度系数 $F$ 与精细度 $N_{\\mathrm{eff}}$；", "（1）求精细度系数 $F$ 与精细度 $\\mathcal{F}_{\\mathrm{fin}}$；"),
 ("R=kN_{\\mathrm{eff}}", "R=m\\mathcal{F}_{\\mathrm{fin}}"),
 # 频率域线宽：保留 FWHM 作为测量定义，术语改称谱线半宽度
 ("| 这是**半高全宽**；$\\propto\\sqrt T$",
  "| 这是**谱线半宽度**（按半高全宽 FWHM 定义测量）；$\\propto\\sqrt T$"),
]
for old, new in pairs:
    if old not in t:
        raise SystemExit("[MISS] " + old[:90])
    t = t.replace(old, new)

t = t.replace("$N_{\\mathrm{eff}}$", "$\\mathcal{F}_{\\mathrm{fin}}$")
t = t.replace("N_{\\mathrm{eff}}", "\\mathcal{F}_{\\mathrm{fin}}")
t = t.replace("条纹半宽", "相位差半宽度").replace("相位半宽", "相位差半宽度")
with io.open(f, "w", encoding="utf-8", newline="\n") as h:
    h.write(t)
print("19 done")
