# -*- coding: utf-8 -*-
import io, os, shutil, re
import defs_lib as L

P = L.P

def after_heading(fn, frag, title, text, reg):
    f = os.path.join(P, fn)
    with io.open(f, encoding="utf-8") as h:
        lines = h.read().split("\n")
    hi = None
    for i, s in enumerate(lines):
        if s.startswith("#") and frag in s:
            hi = i; break
    if hi is None:
        print("   MISS(heading) " + title); return reg
    j = hi + 1
    while j < len(lines) and lines[j].strip() == "":
        j += 1
    while j + 1 < len(lines) and lines[j + 1].strip() != "" and not lines[j + 1].startswith("#"):
        j += 1
    block = ["", "> [!info] 定义：%s" % title] + ["> " + x if x else ">" for x in text.split("\n")] + [""]
    lines[j + 1:j + 1] = block
    b = os.path.join(L.BAK, fn + ".bak")
    if not os.path.exists(b):
        shutil.copyfile(f, b)
    with io.open(f, "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(lines))
    reg[title] = fn
    print("   OK(heading) " + title)
    return reg

B = {}

B["05-界面反射折射与吸收色散散射-保姆级版.md"] = [
 ("菲涅耳公式", r"""由界面处切向场量连续导出的振幅关系式，分 s（垂直入射面）与 p（平行入射面）两组，给出反射、折射振幅与入射振幅之比：$r_s=\dfrac{n_1\cos\theta_1-n_2\cos\theta_2}{n_1\cos\theta_1+n_2\cos\theta_2}$、$r_p=\dfrac{n_2\cos\theta_1-n_1\cos\theta_2}{n_2\cos\theta_1+n_1\cos\theta_2}$ 等。反射率、布儒斯特角、全反射、半波损失的正负号全部由它给出。"""),
 ("反射系数", r"""反射波振幅与入射波振幅之比，$r=\dfrac{E_r}{E_i}$（无量纲，可正可负）。负号表示反射波相位跃变 $\pi$（即"半波损失"）；分 $r_s$、$r_p$ 两个分量，垂直入射时二者相同。"""),
 ("透射系数", r"""折射（透射）波振幅与入射波振幅之比，$t=\dfrac{E_t}{E_i}$（无量纲）。垂直入射时 $t=\dfrac{2n_1}{n_1+n_2}$，恒为正；斜入射时 s、p 分量不同。注意 $1+r=t$ 只在垂直入射成立，斜入射要用能流关系算 $R$、$T$。"""),
 ("反射率", r"""反射光功率与入射光功率之比，$R=\dfrac{I_r}{I_i}=|r|^{2}$（无量纲）。无吸收时与透射率满足 $R+T=1$；正入射时 $R=\left(\dfrac{n_1-n_2}{n_1+n_2}\right)^{2}$。"""),
 ("布儒斯特角", r"""使 p 分量反射率恰好为零的入射角，满足 $\tan\theta_B=\dfrac{n_2}{n_1}$（或称起偏角）。此时反射光只剩 s 分量，是**完全的线偏振光**，且反射光与折射光互相垂直。"""),
 ("全反射", r"""光从光密介质射向光疏介质、且入射角大于临界角时，折射波消失、入射能量全部返回光密介质的现象。此时反射率 $R=1$，但界 facing 面外仍有振幅按指数衰减的倏逝波；它是光纤与全反射棱镜的工作基础。"""),
 ("临界角", r"""发生全反射的最小入射角，$\sin\theta_c=\dfrac{n_2}{n_1}$（$n_1>n_2$），单位 $\mathrm{rad}$。它是折射角达到 $90^\circ$ 时的入射角；玻璃–空气约 $41.8^\circ$。"""),
 ("倏逝波", r"""全反射时透入光疏介质的表面波：振幅沿垂直界面方向按 $e^{-\kappa z}$ 指数衰减，不向外传送能量（能流沿界面方向），穿透深度按振幅定义约 $\delta_{\text{evan}}=1/\kappa=\dfrac{\lambda}{2\pi\sqrt{n_1^{2}\sin^{2}\theta_1-n_2^{2}}}$。它是受抑全反射、光纤耦合、近场光学的基础。"""),
 ("半波损失", r"""光从**光疏射向光密**界面反射时，反射波相位跃变 $\pi$，等效于光程增加 $\lambda/2$，称为半波损失；从光密射向光疏则无跃变。因此薄膜干涉必须判断两次反射"损失"了几次 $\pi$：0 或 2 次不加，1 次加 $\lambda/2$——这是明暗条件写对与否的关键。"""),
 ("吸收系数", r"""描述介质吸收强弱的参数 $\alpha$：光强沿传播方向按 $I=I_0\mathrm e^{-\alpha z}$ 衰减，$\alpha$ 单位 $\mathrm{m^{-1}}$。它由介质的虚折射率（消光系数 $\kappa$）决定，$\alpha=\dfrac{4\pi\kappa}{\lambda_0}$；穿透深度按光强定义为 $1/\alpha$。"""),
 ("瑞利散射", r"""线度远小于波长的粒子（分子、尘埃）对光的散射，强度 $I\propto\dfrac{1}{\lambda^{4}}$。它解释了天空呈蓝色（短波散射强）、落日偏红（长波穿透好）以及散射光的偏振性。"""),
]

B["06-干涉的基本原理-保姆级版.md"] = [
 ("干涉", r"""两束（或多束）满足相干条件的光在同一点叠加，合强度呈现稳定的强弱分布（明暗相间的条纹）的现象。它不是强度的简单相加，而是"先加振幅、再平方"，干涉项 $2\sqrt{I_1I_2}\cos\delta$ 给出强弱。"""),
 ("波列", r"""原子一次自发辐射发出的有限长波包，长度约等于相干长度、持续时间约等于相干时间。两个波列之间没有固定相位关系，因此只有当两束光的光程差小于波列长度（同一波列追上自己）时才能干涉。"""),
 ("相干长度", r"""仍能保持确定相位关系、可以产生干涉的最大光程差，$L_c=\dfrac{\lambda_0^{2}}{\Delta\lambda}=\dfrac{c}{\Delta\nu}$，单位 $\mathrm m$。它由谱线宽度决定：谱线越窄，相干长度越长（激光可达米甚至千米，白光只有几微米）。"""),
 ("相干时间", r"""光场相位保持可预测的最长时间，$\tau_c=\dfrac{L_c}{c}=\dfrac{1}{\Delta\nu}$，单位 $\mathrm s$。它是相干长度的时间版本，等于谱线宽度（频率）的倒数。"""),
 ("时间相干性", r"""描述**同一点**处、不同时刻光场相位关联程度的性质，由光源的单色性（谱线宽度）决定，用相干长度 $L_c$ 或相干时间 $\tau_c$ 度量。光程差超过 $L_c$，条纹消失。"""),
 ("空间相干性", r"""描述**同一时刻**波面上不同两点相位关联程度的性质，由光源的横向尺寸决定，用横向相干宽度 $d_c=\dfrac{\lambda_0 l}{b}$ 度量。双缝间距超过 $d_c$（等价于干涉孔径超过 $\beta_{\max}=\lambda_0/b$），条纹消失。"""),
 ("条纹可见度", r"""衡量条纹清晰程度的量，$V=\dfrac{I_{\max}-I_{\min}}{I_{\max}+I_{\min}}$（0～1，无量纲；也叫对比度）。$V=1$ 条纹最清晰，$V=0$ 条纹完全消失。它由两束光的强度比与相干程度共同决定：强度相等且完全相干时 $V=1$。"""),
 ("等光程差线", r"""屏（或空间）上光程差 $\Delta$ 相同的点连成的曲线。由于亮度只由 $\Delta$ 决定，条纹的形状就是等 $\Delta$ 线的形状——求条纹形状的问题因此化为"写出 $\Delta(x,y)$ 的等值线"。"""),
]

B["07-分波面干涉-保姆级版.md"] = [
 ("杨氏双缝干涉", r"""用两条很细的缝把同一波面分成两束，在屏上叠加形成等间距直条纹的经典实验。亮纹条件 $d\sin\theta=m\lambda$（$\Delta=m\lambda$），暗纹 $\Delta=(m+\tfrac12)\lambda$；屏上条纹间距 $\Delta x=\dfrac{D\lambda}{d}$。它是"分波面法"的原型，也是空间相干性概念的来源。"""),
 ("条纹间距", r"""相邻两条同亮度条纹之间的距离，双缝干涉中 $\Delta x=\dfrac{D\lambda}{d}$（$D$ 为缝屏距、$d$ 为缝间距），单位 $\mathrm m$。它与 $\lambda$、$D$ 成正比、与 $d$ 成反比；介质中 $\lambda=\lambda_0/n$，故条纹变密。"""),
 ("洛埃镜", r"""一种分波面装置：一条缝与其在平面镜中的虚像构成一对相干光源，直射光与反射光在屏上干涉。因反射发生在光疏到光密界面，**有半波损失**，所以接触处（镜面边缘）呈暗纹——这是半波损失最直接的实验证据。"""),
 ("菲涅耳双面镜", r"""由两块夹角接近 $180^\circ$ 的平面镜构成的分波面装置：同一缝的光经两镜反射后形成两个虚光源，屏上两束反射光干涉。两虚光源间距 $d=2r\sin\alpha\approx2r\alpha$（$r$ 为缝到交线距离、$\alpha$ 为两镜夹角之半），条纹间距仍按 $\Delta x=D\lambda/d$ 计算。"""),
 ("菲涅耳双棱镜", r"""由两个小顶角棱镜对接而成的分波面装置：缝光经上下两半分别偏折，形成两个虚光源（间距 $d=2a(n-1)\alpha$，$a$ 为缝到棱镜距离、$\alpha$ 为棱镜顶角），在屏上干涉。它把"分波面"做得紧凑稳定，是实验室常用装置。"""),
]

def run():
    reg = L.load_registry()
    for t in L.existing_terms():
        reg.setdefault(t, "(已存在)")
    for fn, items in B.items():
        reg = L.insert(fn, items, reg)
    # 三个因"未加粗"而漏掉的术语，用小节标题定位
    reg = after_heading("03-光的电磁理论-保姆级版.md", "配套：物质方程", "物质方程",
        r"""联系场量与介质响应的本构关系：$\mathbf D=\varepsilon\mathbf E$、$\mathbf B=\mu\mathbf H$、$\mathbf J=\sigma\mathbf E$（线性各向同性介质）。它把四个场量两两绑定，使麦克斯韦方程组在介质中封闭可解；$\varepsilon,\mu,\sigma$ 是介质的三个宏观参数。""", reg)
    reg = after_heading("03-光的电磁理论-保姆级版.md", "横波性", "横波性",
        r"""电磁波的基本性质：电场与磁场都垂直于传播方向，$\mathbf E\perp\mathbf k$、$\mathbf B\perp\mathbf k$。它由 $\nabla\cdot\mathbf E=0$（无自由电荷）与 $\nabla\cdot\mathbf B=0$ 直接得出，是光具有偏振现象的根本原因。""", reg)
    reg = after_heading("04-平面光波与光的传播-保姆级版.md", "条件①同频", "相干条件",
        r"""两束光能产生稳定干涉图样必须同时满足：①频率相同；②相位差恒定（同源分束或有固定锁相关系）；③振动方向不互相垂直（有平行分量）。三者缺一，干涉项的时间平均为零，只剩强度相加。""", reg)
    L.save_registry(reg)
    print("registry size:", len(reg))

run()
