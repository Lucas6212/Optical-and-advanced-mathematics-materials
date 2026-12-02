# -*- coding: utf-8 -*-
import io, os, shutil
P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup"); os.makedirs(BAK, exist_ok=True)

def edit(name, pairs):
    f = os.path.join(P, name)
    with io.open(f, encoding="utf-8") as h:
        t = h.read()
    b = os.path.join(BAK, name + ".bak")
    if not os.path.exists(b):
        shutil.copyfile(f, b)
    for old, new in pairs:
        if old not in t:
            raise SystemExit("[MISS] %s :: %s" % (name, old[:90]))
        t = t.replace(old, new)
    with io.open(f, "w", encoding="utf-8", newline="\n") as h:
        h.write(t)
    print("OK", name)

edit("10-衍射的基本理论-保姆级版.md", [
 ("**相位差换算**：相位差 $\\Delta\\varphi$ 与光程差（走的距离差）$\\Delta L$ 的关系是：",
  "**相位差换算**：相位差 $\\delta$ 与光程差 $\\Delta$（光走的路程折算到真空中的长度差）的关系是："),
 ("$$\\Delta\\varphi=\\frac{2\\pi}{\\lambda}\\,\\Delta L$$",
  "$$\\delta=\\frac{2\\pi}{\\lambda}\\,\\Delta$$"),
 ("$$\\Delta\\varphi_{\\max}=\\frac{ka^{2}}{2z}=\\frac{\\pi a^{2}}{\\lambda z}$$",
  "$$\\delta_{\\max}=\\frac{ka^{2}}{2z}=\\frac{\\pi a^{2}}{\\lambda z}$$"),
])

edit("06-干涉的基本原理-保姆级版.md", [
 ("> | $\\Delta\\varphi_0$ | 初相位差（出发时的相位差） |",
  "> | $\\delta_0$ | 初相位差（两束光在出发点处的相位差） |"),
 ("初相位差为 $\\Delta\\varphi_0$。那么任意时刻的相位差是",
  "初相位差为 $\\delta_0$。那么任意时刻的相位差是"),
 ("$$\\delta(t)=(\\omega_2-\\omega_1)t+\\Delta\\varphi_0$$",
  "$$\\delta(t)=(\\omega_2-\\omega_1)t+\\delta_0$$"),
 ("$$\\cos\\delta(t)=\\cos\\big[2\\pi(\\nu_2-\\nu_1)t+\\Delta\\varphi_0\\big]$$",
  "$$\\cos\\delta(t)=\\cos\\big[2\\pi(\\nu_2-\\nu_1)t+\\delta_0\\big]$$"),
])

edit("00-目录.md", [
 ("相位差 $\\delta$，光程差 $\\Delta$；",
  "相位差 $\\delta$，光程差 $\\Delta$；干涉级次 $m$（单缝衍射暗纹序号记 $k$）；精细度 $\\mathcal{F}_{\\mathrm{fin}}$、精细度系数 $F$；相位差半宽度 $\\Delta\\delta$、波长半宽度 $\\Delta\\lambda$；"),
])
