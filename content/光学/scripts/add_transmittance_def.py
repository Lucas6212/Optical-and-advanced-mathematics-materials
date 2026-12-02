# -*- utf-8 -*-
import io, json

P = r"E:\快速传输\839-波动光学与激光原理"
p5 = P + r"\05-界面反射折射与吸收色散散射-保姆级版.md"
s = io.open(p5, encoding="utf-8").read()

# 1) 定义框插在式 (5-7) 之后、"透射率要小心一点"之前
anchor = "$$R=|r|^{2} \\qquad (5\\text{-}7)$$\n\n**透射率**要小心一点。"
assert anchor in s
callout = "$$R=|r|^{2} \\qquad (5\\text{-}7)$$\n\n" + "\n".join([
    "> [!info] 定义：透射率（transmittance，$T$）",
    "> 透射光功率与入射光功率之比，$T=\\dfrac{P_t}{P_i}$（无量纲）。界面两侧介质不同（$n$ 变了）、斜入射时截面积又按余弦投影，所以 $T$ 不能简单写成 $|t|^{2}$，而是 $T=\\dfrac{n_2\\cos\\theta_2}{n_1\\cos\\theta_1}|t|^{2}$；正入射时 $T=\\dfrac{n_2}{n_1}t^{2}$。介质无吸收时 $R+T=1$，有吸收则 $R+T<1$（差值被介质吸收，见 5.8 节）。",
    "",
    "**为什么不能直接写 $T=|t|^2$**：光强是 $I=\\frac{1}{2}n\\varepsilon_0cE_0^{2}$，穿过界面时",
])
s = s.replace(anchor, callout, 1)

# 2) 术语统一：振幅量叫"系数"，能量量叫"率"
pairs = [
    ("s/p 偏振的振幅透射率（透射振幅÷入射振幅）", "s/p 偏振的透射系数（透射振幅÷入射振幅）"),
    ("s/p 的振幅透射率（透射振幅÷入射振幅）", "s/p 的透射系数（透射振幅÷入射振幅）"),
    ("振幅透射率 $t=E_t/E_i$；透射率 $T=I_t/I_i$", "透射系数 $t=E_t/E_i$；透射率 $T=I_t/I_i$"),
    ("定义振幅反射率 $r$ 与振幅透射率 $t$", "定义反射系数 $r$ 与透射系数 $t$"),
    ("但能量透射率 $T=\\dfrac{4n_1n_2}{(n_1+n_2)^2}<1$", "但透射率 $T=\\dfrac{4n_1n_2}{(n_1+n_2)^2}<1$"),
    ("**$t$ 就是能量透射率**：错。", "**$t$ 就是透射率**：错。"),
    ("但能量透射率 $T=\\dfrac{n_2}{n_1}t^{2}<1$", "但透射率 $T=\\dfrac{n_2}{n_1}t^{2}<1$"),
]
for a, b in pairs:
    assert a in s, a
    s = s.replace(a, b)
io.open(p5, "w", encoding="utf-8", newline="\n").write(s)

# 3) 第 9 章同样的"振幅透射率"
p9 = P + r"\09-多光束干涉与F-P干涉仪-保姆级版.md"
s9 = io.open(p9, encoding="utf-8").read()
s9 = s9.replace("的**振幅透射率**", "的**透射系数**").replace("$t$：振幅透射率", "$t$：透射系数")
io.open(p9, "w", encoding="utf-8", newline="\n").write(s9)

# 4) 台账
preg = P + r"\scripts\_defs\registry.json"
r = json.load(io.open(preg, encoding="utf-8"))
r["透射率"] = "05-界面反射折射与吸收色散散射-保姆级版.md"
json.dump(r, io.open(preg, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# 5) 修订说明：清单 11→12
pdoc = P + r"\术语与符号统一-修订说明.md"
sd = io.open(pdoc, encoding="utf-8").read()
a = "| 05 | 11 | 菲涅耳公式、反射系数、透射系数、全反射、布儒斯特角、反射率、临界角、倏逝波、半波损失、吸收系数、瑞利散射 |"
assert a in sd
sd = sd.replace(a, "| 05 | 12 | 菲涅耳公式、反射系数、透射系数、全反射、布儒斯特角、反射率、透射率（transmittance，$T$）、临界角、倏逝波、半波损失、吸收系数、瑞利散射 |", 1)

anchor2 = "- **第 6 章**：干涉孔径统一 $\\beta$；"
new = ("- **补定义：透射率（2026-11-21）**：第 5 章原只有\"透射系数 $t$\"（振幅比）与\"反射率 $R$\"两条定义框，"
       "\"透射率 $T$\"用了 25 处却没定义。在 5.4.1 式 (5-8) 前补定义框，写清\"功率比 + $n$ 因子 + 截面积余弦 + $R+T=1$ 只在无吸收时成立\"；"
       "同时统一口径：振幅量一律叫\"系数\"（振幅反射率→反射系数、振幅透射率→透射系数），能量量一律叫\"率\"（能量透射率→透射率）。全书定义数 160→161。\n")
assert anchor2 in sd
sd = sd.replace(anchor2, new + anchor2, 1)
io.open(pdoc, "w", encoding="utf-8", newline="\n").write(sd)
print("ok")
