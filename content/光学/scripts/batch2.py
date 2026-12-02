# -*- coding: utf-8 -*-
import defs_lib

B = {}

B["03-光的电磁理论-保姆级版.md"] = [
 ("散度", r"""描述矢量场"有没有源头"的微分运算：$\nabla\cdot\mathbf E=\lim_{V\to0}\dfrac{1}{V}\displaystyle\oint_S\mathbf E\cdot\mathrm d\mathbf S$，即单位体积净穿出的通量。散度为正表示该点是"源"，为负表示"汇"，为零表示场线只是路过。电场的散度 $\nabla\cdot\mathbf D=\rho_{\text{自由}}$ 就是高斯定律的微分形式。"""),
 ("旋度", r"""描述矢量场"有没有涡旋"的微分运算：$\nabla\times\mathbf E$ 的分量是单位面积环流的极限，方向按右手定则。旋度不为零说明场线闭合成环。法拉第定律的微分形式 $\nabla\times\mathbf E=-\dfrac{\partial\mathbf B}{\partial t}$ 说明"磁通变化处电场有旋"。"""),
 ("梯度", r"""标量场变化最快的方向与快慢，$\nabla\varphi$ 指向 $\varphi$ 增大最快的方向，模等于该方向的方向导数。静电场是电势的负梯度：$\mathbf E=-\nabla\varphi$——这解释了"电场线垂直于等势面、由高电势指向低电势"。$\mathrm{rad/m}$ 量级。"""),
 ("麦克斯韦方程组", r"""描述宏观电磁场运动的四个基本方程（真空/介质统一写法）：$\nabla\cdot\mathbf D=\rho_{\text{自由}}$、$\nabla\cdot\mathbf B=0$、$\nabla\times\mathbf E=-\dfrac{\partial\mathbf B}{\partial t}$、$\nabla\times\mathbf H=\mathbf J_{\text{自由}}+\dfrac{\partial\mathbf D}{\partial t}$。前两条是"规矩"（场的通量由电荷决定、磁无源），后两条是"引擎"（变化的磁场生电场、变化的电场与电流生磁场），后两条联立即得电磁波。"""),
 ("物质方程", r"""联系场量与介质响应的本构关系：$\mathbf D=\varepsilon\mathbf E$、$\mathbf B=\mu\mathbf H$、$\mathbf J=\sigma\mathbf E$（线性各向同性介质）。它把四个场量两两绑定，使麦克斯韦方程组在介质中封闭可解；$\varepsilon,\mu,\sigma$ 是介质的三个宏观参数。"""),
 ("波动方程", r"""描述扰动以波的形式传播的二阶偏微分方程：$\nabla^{2}\mathbf E=\dfrac{1}{v^{2}}\dfrac{\partial^{2}\mathbf E}{\partial t^{2}}$，磁场同形。它由麦克斯韦方程组联立消元得到，表明电场/磁场的空间弯曲与时间加速度成正比；其解就是以速度 $v=1/\sqrt{\varepsilon\mu}$ 传播的波。"""),
 ("平面波", r"""等相位面为平面的波：$\mathbf E(\mathbf r,t)=\mathbf E_0\mathrm e^{\mathrm i(\mathbf k\cdot\mathbf r-\omega t)}$。$\mathbf k$ 为波矢（垂直等相位面），$\omega$ 为角频率。它是波动方程在均匀介质中的基本解，也是实际光束在远场/局部的最佳近似。"""),
 ("横波性", r"""电磁波的基本性质：电场与磁场都垂直于传播方向，$\mathbf E\perp\mathbf k$、$\mathbf B\perp\mathbf k$。它由 $\nabla\cdot\mathbf E=0$（无自由电荷）与 $\nabla\cdot\mathbf B=0$ 直接得出，是光具有偏振现象的根本原因。"""),
 ("坡印廷矢量", r"""电磁能流密度矢量：$\mathbf S=\mathbf E\times\mathbf H$，单位 $\mathrm{W/m^2}$，方向即能量流动方向、大小为单位时间穿过单位垂直面积的能量。对平面波 $\mathbf S$ 沿 $\mathbf k$；取时间平均得光强 $I=\langle S\rangle=\tfrac12 E_0H_0$。"""),
 ("能量密度", r"""单位体积内储存的电磁能量：$u=\dfrac{1}{2}(\mathbf E\cdot\mathbf D+\mathbf B\cdot\mathbf H)$，单位 $\mathrm{J/m^3}$。对平面波电场与磁场各占一半，$u=\varepsilon E^{2}$；能量以 $v$ 传播，故 $S=uv$。"""),
 ("边界条件", r"""场量在两种介质分界面上必须满足的关系（无自由面电荷、面电流时）：法向 $\mathbf D$、$\mathbf B$ 连续；切向 $\mathbf E$、$\mathbf H$ 连续。它们由高斯定理与安培/法拉第定律的"盒管法""圈管法"得出，是解反射折射问题的出发点，也是第 5 章菲涅耳公式的来源。"""),
]

B["04-平面光波与光的传播-保姆级版.md"] = [
 ("波矢", r"""把"往哪传"和"波有多密"装进一个矢量的量：$\mathbf k$，方向为传播方向，大小 $|\mathbf k|=\dfrac{2\pi}{\lambda}=\dfrac{n\omega}{c}$，单位 $\mathrm{rad/m}$。场的空间变化只通过 $\mathbf k\cdot\mathbf r$ 出现，因此等相位面垂直于 $\mathbf k$。"""),
 ("偏振", r"""光矢量（电场 $\mathbf E$）振动方向相对于传播方向的不对称性质。因为电磁波是横波，$\mathbf E$ 可在垂直于 $\mathbf k$ 的平面内取不同方向；这些方向的分布规律（固定、随机、旋转）就构成不同的偏振态。"""),
 ("线偏振光", r"""电场矢量始终沿一条固定直线振动的光（也叫平面偏振光）。可用 $\mathbf E=\mathbf E_0\cos(kz-\omega t)$ 表示，$\mathbf E_0$ 方向固定；经过偏振片后自然光即变成线偏振光，马吕斯定律 $I=I_0\cos^{2}\alpha$ 描述其通过检偏器的强度。"""),
 ("自然光", r"""由大量独立发光粒子发出、各方向振动随机且无固定相位关系的光。其偏振度为零，可分解为两个等强度、互不相干的垂直分量；通过偏振片后强度减半，再转 90° 则全灭——这是判断自然光的实验特征。"""),
 ("球面波", r"""等相位面为同心球面的波，点光源发出的即为球面波：$\tilde E=\dfrac{A}{r}\mathrm e^{\mathrm i(kr-\omega t)}$。振幅按 $1/r$ 衰减（能量按 $1/r^{2}$ 摊开），相位随 $r$ 线性增加。"""),
 ("傍轴近似", r"""光线与光轴夹角很小（$\theta\ll1\ \mathrm{rad}$）时的近似：$\sin\theta\approx\tan\theta\approx\theta$、$\cos\theta\approx1-\theta^{2}/2$，且 $r=\sqrt{x^{2}+y^{2}+z^{2}}\approx z+\dfrac{x^{2}+y^{2}}{2z}$。它把球面波近似成"平面波 + 二次相位"，是高斯光束与衍射理论的基础。"""),
 ("二次相位因子", r"""球面波在傍轴近似下多出来的相位：$\exp\left[\mathrm i\dfrac{k(x^{2}+y^{2})}{2z}\right]$。它描述"离轴点比轴上点多走/少走"的那一小段路程，是球面波与平面波的唯一差别，也是菲涅耳衍射积分与透镜相位变换的核心因子。"""),
 ("叠加原理", r"""线性介质中，几列波在同一点引起的扰动等于各自单独引起扰动的矢量和：$\mathbf E=\mathbf E_1+\mathbf E_2$。注意叠加的是振幅而不是强度——强度要"先加再平方"，$I=|\tilde E_1+\tilde E_2|^{2}$，这正是干涉项 $\cos\delta$ 的来源。"""),
 ("相干条件", r"""两束光能产生稳定干涉图样必须同时满足：①频率相同；②相位差恒定（同源分束或有固定锁相关系）；③振动方向不互相垂直（有平行分量）。三者缺一，干涉项的时间平均为零，只剩强度相加。"""),
 ("拍", r"""两列频率接近、振幅相同的波叠加时，合振动频率取平均、振幅（包络）以差值频率缓慢起伏的现象。合强度起伏频率（拍频）为 $\nu_{\text{拍}}=|\nu_1-\nu_2|$，因为强度按振幅平方变化，故强度起伏是差频的两倍。"""),
 ("相速度", r"""等相位面向前推进的速度，$v_p=\dfrac{\omega}{k}=\dfrac{c}{n}$，单位 $\mathrm{m/s}$。它描述"某一个波峰走多快"，单色平面波只有相速度；在色散介质中不同波长有不同 $v_p$。"""),
 ("群速度", r"""波包（能量、信息）整体移动的速度，$v_g=\dfrac{\mathrm d\omega}{\mathrm dk}=v_p-\lambda\dfrac{\mathrm d v_p}{\mathrm d\lambda}$，单位 $\mathrm{m/s}$。真空中 $v_g=v_p=c$；色散介质中二者分家，脉冲展宽正由此而来。"""),
 ("色散", r"""介质折射率随波长（频率）变化的现象：$n=n(\lambda)$。正常色散中 $n$ 随波长增大而减小（紫光折射率大、偏折多），反常色散相反（发生在吸收带附近）。色散使不同波长分开（棱镜分光），也使波包展宽（群速度色散）。"""),
]

defs_lib.run(B)
