# -*- coding: utf-8 -*-
"""统一 839 教材的术语/符号：干涉级次 k->m，体例对齐。
- 干涉级次统一 m；单缝衍射暗纹序号保留 k（缺级场合记 k'）
- d/a 的整数/最简分子统一 p（避免与干涉级次 m 撞符号）
- 19 章 N_eff -> F_fin(\\mathcal{F}_{\\mathrm{fin}})、条纹半宽 -> 相位差半宽度 Δδ
- 10 章 相位差 Δφ -> δ、光程差 ΔL -> Δ
"""
import io, os, re, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup")
os.makedirs(BAK, exist_ok=True)

def load(name):
    with io.open(os.path.join(P, name), encoding="utf-8") as f:
        return f.read().split("\n")

def save(name, lines):
    src = os.path.join(P, name)
    dst = os.path.join(BAK, name + ".bak")
    if not os.path.exists(dst):
        shutil.copyfile(src, dst)
    with io.open(src, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))

PH = {"\\mathbf{k}": "\x01", "k'": "\x02", "k_B": "\x03", "\\kappa": "\x04"}

def conv_order(s):
    for k, v in PH.items():
        s = s.replace(k, v)
    s = re.sub(r"(?<![A-Za-z\\])k(?![A-Za-z'’])", "m", s)
    for k, v in PH.items():
        s = s.replace(v, k)
    return s

def apply(name, rules):
    """rules: list of (old,new) applied to whole text; assert each old appears."""
    text = "\n".join(load(name))
    for old, new in rules:
        if old not in text:
            raise SystemExit("[MISS] %s :: %s" % (name, old[:80]))
        text = text.replace(old, new)
    save(name, text.split("\n"))
    print("OK", name, len(rules))


# ---------- 08 章：全书 k 均为干涉级次 ----------
def fix08():
    lines = load("08-分振幅干涉与光学薄膜-保姆级版.md")
    n = 0
    for i, s in enumerate(lines):
        if "波数" in s or "2\\pi/\\lambda" in s or "\\mathbf{k}" in s:
            continue
        t = conv_order(s)
        if t != s:
            n += 1
            lines[i] = t
    # 符号表读法
    for i, s in enumerate(lines):
        if s.startswith("> | $m$ | 凯 |"):
            lines[i] = s.replace("$m$ | 凯", "$m$ | 艾姆")
    save("08-分振幅干涉与光学薄膜-保姆级版.md", lines)
    print("OK 08 lines changed:", n)


# ---------- 11 章：仅双缝/多缝区转换，单缝区保留 k ----------
def fix11():
    lines = load("11-夫琅禾费衍射-保姆级版.md")
    ranges = list(range(540, 621)) + list(range(725, 761)) + list(range(925, 941))
    for i in list(range(945, 961)):
        if "单缝" not in lines[i-1]:
            ranges.append(i)
    for i in list(range(990, 1001)):
        ranges.append(i)
    n = 0
    for ln in ranges:
        s = lines[ln-1]
        if "波数" in s or "\\mathbf{k}" in s:
            continue
        t = conv_order(s)
        if t != s:
            n += 1
            lines[ln-1] = t
    for i, s in enumerate(lines):
        # 表：级次一行拆成 衍射暗纹 k 与 干涉级次 m 两行
        if s.strip() == "| $m$ | 级次 | 暗纹级次/主极大级次（整数） | 个 |":
            lines[i] = ("| $k$ | 开 | 单缝衍射暗纹的序号（整数，$k\\ne0$） | 个 |\n"
                        "| $m$ | 艾姆 | 干涉级次：双缝/多缝主极大的整数（$m=0,\\pm1,\\pm2,\\cdots$）；缺级判断也用它 | 个 |")
    save("11-夫琅禾费衍射-保姆级版.md", lines)
    print("OK 11 lines changed:", n)


# ---------- 12 章 ----------
def fix12():
    lines = load("12-衍射光栅与泰伯效应-保姆级版.md")
    n = 0
    for i, s in enumerate(lines):
        if "2\\pi/\\lambda" in s or "波数" in s or "\\mathbf{k}" in s:
            continue
        t = conv_order(s)
        if t != s:
            n += 1
            lines[i] = t
    save("12-衍射光栅与泰伯效应-保姆级版.md", lines)
    print("OK 12 lines changed:", n)


fix08()
fix11()
fix12()

# ---------- 12 章：d/a 整数改用 p；F-P 分辨本领写法 ----------
apply("12-衍射光栅与泰伯效应-保姆级版.md", [
    ("> 当 $\\dfrac{d}{a}$ 为整数 $m$ 时，第 $m=\\pm m,\\pm2m,\\pm3m,\\cdots$ 级缺级。例如 $\\dfrac{d}{a}=3$，则 $m=\\pm3,\\pm6,\\pm9\\cdots$ 缺级；$\\dfrac{d}{a}=4$，则 $m=\\pm4,\\pm8\\cdots$ 缺级。",
     "> 当 $\\dfrac{d}{a}$ 为整数 $p$ 时，第 $m=\\pm p,\\pm2p,\\pm3p,\\cdots$ 级缺级。例如 $\\dfrac{d}{a}=3$，则 $m=\\pm3,\\pm6,\\pm9\\cdots$ 缺级；$\\dfrac{d}{a}=4$，则 $m=\\pm4,\\pm8\\cdots$ 缺级。"),
    ("> 若 $\\dfrac{d}{a}$ 不是整数而是分数（如 $\\dfrac{d}{a}=\\dfrac{5}{2}$），则 $m=\\pm5,\\pm10\\cdots$ 缺级——判断时把 $\\dfrac{d}{a}$ 写成最简分数 $\\dfrac{m}{k'}$，取 $m$ 的整数倍即可。",
     "> 若 $\\dfrac{d}{a}$ 不是整数而是分数（如 $\\dfrac{d}{a}=\\dfrac{5}{2}$），则 $m=\\pm5,\\pm10\\cdots$ 缺级——判断时把 $\\dfrac{d}{a}$ 写成最简分数 $\\dfrac{p}{q}$，取分子 $p$ 的整数倍即可。"),
    ("$R=mN$ 形式一模一样，区别只在\"谁的 $N$\"：光栅的 $N$ 是刻线数，F-P 的 $N$ 是精细度。",
     "$R=m\\mathcal{F}_{\\mathrm{fin}}$ 形式一模一样，区别只在\"谁的 $N$\"：光栅的 $N$ 是刻线数，F-P 的 $\\mathcal{F}_{\\mathrm{fin}}$ 是精细度。"),
])

# ---------- 11 章：d/a 整数 p、极小序号 j ----------
apply("11-夫琅禾费衍射-保姆级版.md", [
    ("当 $d/a$ 是整数 $m$ 时，$m=mk'$：第 $m=\\pm m,\\pm2m,\\pm3m,\\cdots$ 级整级消失——这就是**缺级**。",
     "当 $d/a$ 是整数 $p$ 时，$m=pk'$：第 $m=\\pm p,\\pm2p,\\pm3p,\\cdots$ 级整级消失——这就是**缺级**。"),
])

# ---------- 09 章：级次记号、附录式 ----------
apply("09-多光束干涉与F-P干涉仪-保姆级版.md", [
    ("- $k$：干涉级次的另一种写法（原文档用 $k$，本章正文用 $m$，是同一个东西）。",
     "- 干涉级次一律记 $m$（全书统一）。旧稿里写作 $k$ 的地方已全部改过来，阅读旧笔记时请自行换算；衍射暗纹序号仍记 $k$（缺级场合记 $k'$）。"),
    ("这与光栅的 $R_{\\mathrm{res}}=k N_{\\text{line}}$",
     "这与光栅的 $R_{\\mathrm{res}}=m N_{\\text{line}}$"),
    ("$\\lambda=2nd/k=$", "$\\lambda=2nd/m=$"),
    ("（取 $k=1$）", "（取 $m=1$）"),
    ("（$k=1$ 时 FSR 就是整个自由区）", "（$m=1$ 时 FSR 就是整个自由区）"),
])

# ---------- 10 章：Δφ -> δ，ΔL -> Δ ----------
def fix10():
    lines = load("10-衍射的基本理论-保姆级版.md")
    n = 0
    for i, s in enumerate(lines):
        t = s.replace("\\Delta\\varphi", "\\delta").replace("\\Delta L", "\\Delta ")
        t = re.sub(r"\\Delta\s?L", "\\\\Delta", t)
        if t != s:
            n += 1
            lines[i] = t
    save("10-衍射的基本理论-保姆级版.md", lines)
    print("OK 10 lines changed:", n)

fix10()
