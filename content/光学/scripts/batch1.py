# -*- coding: utf-8 -*-
import defs_lib

B = {}

B["00A-电磁学基础-保姆级版.md"] = [
 ("电荷", r"""物质的一种基本属性：同种电荷相斥、异种电荷相吸。电荷量 $q$ 是量子化的，基本单元为元电荷 $e=1.60\times10^{-19}\ \mathrm{C}$；宏观带电体可视为连续分布，且电荷守恒——只能转移、不能创生或消灭。"""),
 ("场", r"""物理量在空间每一点都有取值的一种描述方式：标量场每点给一个数（如温度、电势），矢量场每点给一个带方向的箭头（如电场、磁场）。场的观点取代"超距作用"，作用是逐点、以有限速度传播的；光就是电磁场在空间的传播。"""),
 ("电场", r"""定义为单位正电荷在该点所受的力，$\mathbf E=\dfrac{\mathbf F}{q_0}$，单位 $\mathrm{V/m}$，方向取正电荷受力方向。它是矢量场，服从叠加原理；由电荷（及其随时间的变化）激发。"""),
 ("电通量", r"""电场穿过一个曲面 $S$ 的通量 $\Phi_E=\displaystyle\int_S\mathbf E\cdot\mathrm d\mathbf S$，单位 $\mathrm{V\cdot m}$。直观上就是"垂直穿过该面的电场线条数"，穿出为正、穿入为负。"""),
 ("高斯定理", r"""静电场的基本定理：任意闭合面 $S$ 上穿出的电通量正比于面内净电荷，$\displaystyle\oint_S\mathbf E\cdot\mathrm d\mathbf S=\dfrac{q_{\text{内}}}{\varepsilon_0}$。它说明电场线起于正电荷、止于负电荷；通量只由内部电荷决定，与面的形状、大小及外部电荷无关。"""),
 ("电势", r"""单位正电荷从该点移到电势零点时电场力所做的功，$U(\mathbf r)=\dfrac{W}{q}$（也记 $\varphi$），单位 $\mathrm{V}$。它是标量，可代数叠加；两点电势之差即电压。电势零点可任选，电场强度才是有绝对意义的量。"""),
 ("电流", r"""单位时间内通过某截面的电荷量，$I=\dfrac{\mathrm dq}{\mathrm dt}$，单位 $\mathrm A$。描述"电荷定向流动的总体量"；把电流摊到截面上得到电流密度 $\mathbf J$（$\mathrm{A/m^2}$），$I=\int\mathbf J\cdot\mathrm d\mathbf S$，它才是逐点的量。"""),
 ("介电常数", r"""介质在电场中被极化的响应系数：$\mathbf D=\varepsilon\mathbf E$，$\varepsilon=\varepsilon_r\varepsilon_0$，其中 $\varepsilon_0=8.85\times10^{-12}\ \mathrm{F/m}$ 为真空介电常数、$\varepsilon_r$ 为相对介电常数（无量纲）。它使介质中的库仑场减弱为真空的 $1/\varepsilon_r$，也是折射率 $n=\sqrt{\varepsilon_r\mu_r}$ 的来源。"""),
 ("电位移", r"""为绕开极化电荷而引入的辅助矢量场，$\mathbf D=\varepsilon_0\mathbf E+\mathbf P$（线性介质 $\mathbf D=\varepsilon\mathbf E$），单位 $\mathrm{C/m^2}$。它的通量只认自由电荷：$\displaystyle\oint_S\mathbf D\cdot\mathrm d\mathbf S=q_{\text{自由,内}}$，因此在介质问题中可以不知道极化电荷而直接求场。"""),
 ("磁感应强度", r"""描述磁场对运动电荷作用力的矢量，$\mathbf F=q\mathbf v\times\mathbf B$，单位 $\mathrm T$（特斯拉）。它是"真正作用于电荷"的磁矢量，磁感线闭合（无源），穿过任意闭合面的磁通量为零。"""),
 ("磁场强度", r"""扣掉介质磁化贡献后的辅助磁矢量，$\mathbf H=\dfrac{\mathbf B}{\mu_0}-\mathbf M$（线性介质 $\mathbf B=\mu\mathbf H$），单位 $\mathrm{A/m}$。它的环路积分只认自由电流，用于在磁介质中绕开磁化电流。"""),
 ("安培环路定理", r"""磁场的基本定理：磁感应强度沿任意闭合回路的环流正比于穿过该回路的电流，真空中 $\displaystyle\oint_L\mathbf B\cdot\mathrm d\mathbf l=\mu_0 I_{\text{穿过}}$；介质中用 $\mathbf H$ 写成 $\oint_L\mathbf H\cdot\mathrm d\mathbf l=I_{\text{自由,穿过}}$。它说明磁场由电流激发，且环流只与穿过回路的净电流有关。"""),
 ("磁通量", r"""磁感应强度穿过曲面 $S$ 的通量 $\Phi_B=\displaystyle\int_S\mathbf B\cdot\mathrm d\mathbf S$，单位 $\mathrm{Wb}$（韦伯）。直观是"穿过该面的磁感线条数"；由于不存在磁单极，任意闭合面的磁通量恒为零（磁感线闭合）。"""),
 ("电磁感应", r"""磁通量变化在回路中激起感应电动势的现象，法拉第定律 $\mathcal E=-\dfrac{\mathrm d\Phi_B}{\mathrm dt}$（多匝时 $-\dfrac{\mathrm d(N\Phi_B)}{\mathrm dt}$）。负号即楞次定律：感应电流总要阻碍磁通量的变化。它是发电机、变压器、涡流与电磁波辐射的共同基础。"""),
 ("位移电流", r"""麦克斯韦为修补安培定理而引入的"等效电流"：$I_d=\varepsilon_0\dfrac{\mathrm d\Phi_E}{\mathrm dt}$（介质中按 $\varepsilon$ 计），即变化的电场也像电流一样激发磁场。补全后的安培–麦克斯韦定律为 $\displaystyle\oint_L\mathbf B\cdot\mathrm d\mathbf l=\mu_0(I+I_d)$；正是它使"电场变化→磁场→电场变化"能自持传播，从而预言电磁波。"""),
 ("电磁波", r"""电场与磁场相互激发、脱离场源在空间自持传播的横波，$\mathbf E\perp\mathbf B\perp$ 传播方向。真空中速度 $c=\dfrac{1}{\sqrt{\varepsilon_0\mu_0}}=2.998\times10^{8}\ \mathrm{m/s}$，介质中 $v=\dfrac{1}{\sqrt{\varepsilon\mu}}=\dfrac{c}{n}$。光就是波长约 $400\sim760\ \mathrm{nm}$ 的电磁波。"""),
]

B["01-绪论-保姆级版.md"] = [
 ("波动光学", r"""以麦克斯韦方程组为基础、把光当作电磁波来处理的分支：研究光的传播（直线传播、反射折射）、干涉、衍射、偏振，以及光在介质界面与各向异性介质中的行为。核心量是复振幅与相位差。"""),
 ("激光原理", r"""研究光与物质（原子能级）之间能量交换规律的分支：自发辐射、受激辐射与吸收三种基本过程，粒子数反转与增益，谐振腔选模，以及激光器的阈值、功率与线宽等运行特性。它回答"光如何被放大、如何被组织成相干光束"。"""),
]

B["02-数学与物理预备-保姆级版.md"] = [
 ("振幅", r"""简谐振动偏离平衡位置的最大值，$x=A\cos(\omega t+\varphi)$ 中的 $A$；单位与位移相同（长度用 $\mathrm m$，电场用 $\mathrm{V/m}$）。它决定振动的能量，光强正比于振幅平方。"""),
 ("周期", r"""振动完成一次完整循环所需的时间，$T=\dfrac{2\pi}{\omega}=\dfrac{1}{\nu}$，单位 $\mathrm s$。波的时间重复性由周期描述，空间重复性由波长描述，二者由 $v=\lambda\nu$ 联系。"""),
 ("频率", r"""单位时间内完成完整循环的次数，$\nu=\dfrac{1}{T}$，单位 $\mathrm{Hz}$。角频率 $\omega=2\pi\nu$。光的频率由光源决定，进入不同介质时频率不变（因而颜色不变），波长与速度按 $n$ 改变。"""),
 ("波长", r"""波在一个周期内沿传播方向前进的距离，即空间上相位相差 $2\pi$ 的两点间距：$\lambda=\dfrac{v}{\nu}=\dfrac{\lambda_0}{n}$，单位 $\mathrm m$。真空中波长 $\lambda_0$ 是光的"身份标签"（如 $632.8\ \mathrm{nm}$ 的氦氖光），介质中波长缩短为 $\lambda_0/n$。"""),
 ("波数", r"""单位长度内相位变化的弧度数，$k=\dfrac{2\pi}{\lambda}$，单位 $\mathrm{rad/m}$；三维中推广为波矢 $\mathbf k$，方向即传播方向、大小 $|\mathbf k|=2\pi/\lambda$。注意它与光谱学中的"波数" $\tilde\nu=1/\lambda$（$\mathrm{cm^{-1}}$）不是同一个量。"""),
 ("相位", r"""决定振动在循环中所处位置的角量，$\Phi=kx-\omega t+\varphi$（时间因子取 $\mathrm e^{-\mathrm i\omega t}$ 时），单位 $\mathrm{rad}$。"此刻走到周期的第几步"由相位给出；绝对相位不可测，可测的只有相位差与相位的变化率（即频率）。"""),
 ("光程", r"""光在介质中走过的几何路程按折射率折算成真空中的等效长度，$L=\displaystyle\sum_i n_i r_i$（连续介质 $L=\int n\,\mathrm ds$），单位 $\mathrm m$。同一时间内光程等于 $ct$，所以"光程相等"即"相位相等"，干涉问题一律先把几何路程换成分程再算相位差 $\delta=\dfrac{2\pi}{\lambda_0}L$。"""),
 ("复振幅", r"""把简谐波的振幅与初相位打包成一个复数 $\tilde E=A\mathrm e^{\mathrm i\varphi}$（时间因子 $\mathrm e^{-\mathrm i\omega t}$ 略去不写）。它使叠加由三角函数的和变成复数相加、光强变成 $I\propto|\tilde E|^2$，是全书最常用的记账方式；$\tilde E$ 的模是振幅、辐角是相位。"""),
 ("光强", r"""单位时间内垂直通过单位面积的光能量（辐照度），$I=\dfrac{1}{2}\sqrt{\dfrac{\varepsilon}{\mu}}E_0^2$，单位 $\mathrm{W/m^2}$。它正比于振幅平方：$I\propto A^2$；在复振幅表示下 $I\propto|\tilde E|^2$。两束光叠加时强度不直接相加，只有互不相干时才近似有 $I=I_1+I_2$。"""),
]

defs_lib.run(B)
