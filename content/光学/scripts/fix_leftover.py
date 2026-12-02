# -*- coding: utf-8 -*-
import io, os, shutil, re
P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup")

def edit(fn, pairs, only_lines_with=None):
    f = os.path.join(P, fn)
    with io.open(f, encoding="utf-8") as h:
        t = h.read()
    b = os.path.join(BAK, fn + ".bak")
    if not os.path.exists(b):
        shutil.copyfile(f, b)
    lines = t.split("\n")
    n = 0
    for i, s in enumerate(lines):
        o = s
        for a, c in pairs:
            s = s.replace(a, c)
        if s != o:
            lines[i] = s; n += 1
    with io.open(f, "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(lines))
    print("OK", fn, "lines:", n)

edit("09-多光束干涉与F-P干涉仪-保姆级版.md", [
    ("2nd\\cos\\theta_2=k\\lambda", "2nd\\cos\\theta_2=m\\lambda"),
    ("2nd\\cos\\theta=k\\lambda", "2nd\\cos\\theta=m\\lambda"),
    ("第 $k$ 级", "第 $m$ 级"),
    ("$k+7$", "$m+7$"),
])

edit("19-附录-公式速查与模拟卷.md", [
    ("明纹 $\\Delta=k\\lambda$", "明纹 $\\Delta=m\\lambda$"),
 ("暗纹 $\\Delta=\\left(k+\\dfrac12\\right)\\lambda$", "暗纹 $\\Delta=\\left(m+\\dfrac12\\right)\\lambda$"),
    ("$k=0,\\pm1,\\pm2,\\dots$", "$m=0,\\pm1,\\pm2,\\dots$"),
    ("（$k=0$）", "（$m=0$）"),
    ("2n_fh=\\left(k+\\dfrac12\\right)\\lambda_0$（$k=0$ 时", "2n_fh=\\left(m+\\dfrac12\\right)\\lambda_0$（$m=0$ 时"),
    ("$\\Delta=k\\lambda_0$", "$\\Delta=m\\lambda_0$"),
    ("| **光栅方程** | $d(\\sin\\theta\\pm\\sin\\theta_0)=k\\lambda$；正入射 $d\\sin\\theta=k\\lambda$ | $d$ 为光栅常数，$k=0,\\pm1,\\pm2,\\dots$ |",
     "| **光栅方程** | $d(\\sin\\theta\\pm\\sin\\theta_0)=m\\lambda$；正入射 $d\\sin\\theta=m\\lambda$ | $d$ 为光栅常数，$m=0,\\pm1,\\pm2,\\dots$ |"),
    ("| **缺级** | $\\dfrac{d}{a}=\\dfrac{k}{k'}$，即 $k=\\dfrac{d}{a}k'$ 级缺 | $a$ 为单缝宽，$d$ 为光栅常数 | 缺级是\"干涉主极大恰好落在单缝衍射暗纹上\"，不是所有 $k$ 都能出现 |",
     "| **缺级** | $\\dfrac{d}{a}=\\dfrac{m}{k'}$，即 $m=\\dfrac{d}{a}k'$ 为整数时缺级 | $a$ 为单缝宽，$d$ 为光栅常数 | 缺级是\"干涉主极大恰好落在单缝衍射暗纹上\"，不是所有 $m$ 都能出现 |"),
    ("> $$k\\lambda\\le L_c=\\frac{\\lambda^2}{\\Delta\\lambda}\\ \\Rightarrow\\ k\\le\\frac{\\lambda}{\\Delta\\lambda}=\\frac{600}{10}=60$$",
     "> $$m\\lambda\\le L_c=\\frac{\\lambda^2}{\\Delta\\lambda}\\ \\Rightarrow\\ m\\le\\frac{\\lambda}{\\Delta\\lambda}=\\frac{600}{10}=60$$"),
    ("> （2）由 $d\\sin\\theta=k\\lambda$ 且 $\\sin\\theta\\le1$：", "> （2）由 $d\\sin\\theta=m\\lambda$ 且 $\\sin\\theta\\le1$："),
    ("> $$k\\le\\frac{d}{\\lambda}=\\frac{2.0\\times10^{-6}}{600\\times10^{-9}}=3.33\\ \\Rightarrow\\ k_{\\max}=3$$",
     "> $$m\\le\\frac{d}{\\lambda}=\\frac{2.0\\times10^{-6}}{600\\times10^{-9}}=3.33\\ \\Rightarrow\\ m_{\\max}=3$$"),
    ("$d\\sin\\theta=k\\lambda$、$\\tan\\theta_B", "$d\\sin\\theta=m\\lambda$、$\\tan\\theta_B"),
])
