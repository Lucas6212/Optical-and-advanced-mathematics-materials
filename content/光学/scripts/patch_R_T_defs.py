# -*- utf-8 -*-
import io, shutil, os

P = r"E:\快速传输\839-波动光学与激光原理"
f = os.path.join(P, "05-界面反射折射与吸收色散散射-保姆级版.md")
shutil.copyfile(f, os.path.join(P, "scripts", "_backup6", "05-界面反射折射与吸收色散散射-保姆级版.md.bak6b"))
s = io.open(f, encoding="utf-8").read()

oldR = ("> [!info] 定义：反射率\n"
        "> 反射光功率与入射光功率之比，$R=\\dfrac{I_r}{I_i}=|r|^{2}$（无量纲）。无吸收时与透射率满足 $R+T=1$；正入射时 $R=\\left(\\dfrac{n_1-n_2}{n_1+n_2}\\right)^{2}$。")
newR = ("> [!info] 定义：反射率（reflectance，$R$）\n"
        "> 反射光功率与入射光功率之比，$R=\\dfrac{P_r}{P_i}$（无量纲）。反射波和入射波都在同一介质（$n_1$）里，光束截面积相同，所以 $R$ 与光强比完全一致：$R=\\dfrac{I_r}{I_i}=|r|^{2}$；正入射时 $R=\\left(\\dfrac{n_1-n_2}{n_1+n_2}\\right)^{2}$。介质无吸收时 $R+T=1$。")

oldT = ("> [!info] 定义：透射率（transmittance，$T$）\n"
        "> 透射光功率与入射光功率之比，$T=\\dfrac{P_t}{P_i}$（无量纲）。界面两侧介质不同（$n$ 变了）、斜入射时截面积又按余弦投影，所以 $T$ 不能简单写成 $|t|^{2}$，而是 $T=\\dfrac{n_2\\cos\\theta_2}{n_1\\cos\\theta_1}|t|^{2}$；正入射时 $T=\\dfrac{n_2}{n_1}t^{2}$。介质无吸收时 $R+T=1$，有吸收则 $R+T<1$（差值被介质吸收，见 5.8 节）。")
newT = ("> [!info] 定义：透射率（transmittance，$T$）\n"
        "> 透射光功率与入射光功率之比，$T=\\dfrac{P_t}{P_i}$（无量纲）。它**不等于**光强比 $I_t/I_i$：光穿过界面进了另一种介质（$n$ 变了），斜入射时光束截面积还按余弦投影，所以 $T=\\dfrac{I_t}{I_i}\\cdot\\dfrac{\\cos\\theta_2}{\\cos\\theta_1}$。写成振幅就是 $T=\\dfrac{n_2\\cos\\theta_2}{n_1\\cos\\theta_1}|t|^{2}$，正入射（$\\theta_1=\\theta_2=0$）才退化为 $T=\\dfrac{n_2}{n_1}t^{2}=\\dfrac{I_t}{I_i}$。介质无吸收时 $R+T=1$，有吸收则 $R+T<1$（差值被介质吸收，见 5.8 节）。")

assert s.count(oldR) == 1 and s.count(oldT) == 1
s = s.replace(oldR, newR).replace(oldT, newT)
io.open(f, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
