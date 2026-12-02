# -*- utf-8 -*-
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup8")
os.makedirs(BAK, exist_ok=True)

f14 = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
f19 = os.path.join(P, "19-附录-公式速查与模拟卷.md")

# ---------- 术语：光谱能量密度 ----------
s = io.open(f14, encoding="utf-8").read()
old_ent = "| $\\rho(\\nu)$ | 辐射能量密度 "
assert s.count(old_ent) == 1
s = s.replace(old_ent, "| $\\rho(\\nu)$ | 光谱能量密度（spectral energy density） ")
old2 = "速率正比于上能级原子数 **和** 入射光的能量密度："
assert s.count(old2) == 1
s = s.replace(old2, "速率正比于上能级原子数 **和** 入射光的光谱能量密度：")
old3 = "才能维持高的单色能量密度"
assert s.count(old3) == 1
s = s.replace(old3, "才能维持高的光谱能量密度")
old4 = "才能维持这样的能量密度"
assert s.count(old4) == 1
s = s.replace(old4, "才能维持这样的光谱能量密度")
io.open(f14, "w", encoding="utf-8", newline="\n").write(s)

s19 = io.open(f19, encoding="utf-8").read()
old5 = "| 热平衡、单色能量密度 |"
assert s19.count(old5) == 1
s19 = s19.replace(old5, "| 热平衡、光谱能量密度 |")
io.open(f19, "w", encoding="utf-8", newline="\n").write(s19)

# ---------- 两条定义框补全 ----------
L = io.open(f14, encoding="utf-8").read().split("\n")
k = next(i for i, s in enumerate(L) if s.startswith("> [!info] 定义：自发辐射"))
L[k + 1] = ("> 处于激发态 $E_2$ 的原子**在没有外来光场（$\\rho(\\nu)=0$）时**仍会自发跃迁到 $E_1$，"
            "放出一个能量 $h\\nu=E_2-E_1$（频率 $\\nu=(E_2-E_1)/h$）的光子。速率 "
            "$\\left.\\dfrac{\\mathrm dN_2}{\\mathrm dt}\\right|_{\\text{自发}}=-A_{21}N_2$，"
            "$A_{21}$ 叫爱因斯坦自发辐射系数，$A_{21}=1/\\tau_{sp}$。各原子的发光时刻、方向、相位、偏振都随机，"
            "故自发辐射光**非相干**：它是普通光源（灯丝、LED）的机制，也是激光里的噪声与损耗（决定阈值）。"
            "能量条件与受激过程一样，必须与能级差匹配（共振，见 14.2.1）。")

k2 = next(i for i, s in enumerate(L) if s.startswith("> [!info] 定义：受激辐射"))
L[k2 + 1] = ("> 激发态原子在**入射光子**的诱导下跃迁到 $E_1$，并**额外**放出一个光子，净效果“一进二出”。"
             "条件两条：① 入射光子能量恰为 $h\\nu=E_2-E_1$（共振）；② 必须真有入射光，$\\rho(\\nu)>0$——"
             "$\\rho(\\nu)=0$ 时就只剩自发辐射。速率 "
             "$\\left.\\dfrac{\\mathrm dN_2}{\\mathrm dt}\\right|_{\\text{受激}}=-B_{21}\\rho(\\nu)N_2$，"
             "$B_{21}$ 叫爱因斯坦受激辐射系数，$\\rho(\\nu)$ 是光谱能量密度。新光子与入射光子的频率、相位、方向、偏振完全相同，"
             "所以这是**相干放大**——激光的核心正在于此。")

shutil.copyfile(f14, os.path.join(BAK, os.path.basename(f14) + ".bak8h"))
io.open(f14, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("ok")
