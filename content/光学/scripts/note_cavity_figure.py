# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
s = io.open(p, encoding="utf-8").read()
anchor = u"- **第 2 章**：2.3.2 节六量表改为"
assert anchor in s
bullet = (u"- **重绘图 14-3（`figures/fig-14-baby-cavity.svg`，2026-11-22）**：原图问题——腔内往返线用了近白色 `#F5F7FA`（白底上看不见，白箭头同理）；"
          u"泵浦箭头末端扎在介质角上、看不出“泵浦进介质”；没有起振判据，三者的职责要靠正文推。"
          u"重绘为 760×540 白底版：① 腔轴水平，M₁ 全反（带斜线阴影，$R_1\\approx1$）、M₂ 输出（虚线，$R_2<1$）分列两端；"
          u"② 增益介质居中（$g>0$、$\\Delta N>0$），两条往返箭头一右一左地穿过介质，标“往返放大（正反馈）”；"
          u"③ 泵浦源置下方，三支橙色箭头垂直射入介质，左侧注明“把原子从 E₁ 抬到 E₂，使 $N_2/g_2>N_1/g_1$”；"
          u"④ 右侧三支蓝箭头穿出 M₂ 表示输出；⑤ 顶部判据框 $K=R_1R_2\\mathrm e^{2(g-\\alpha)L}>1\\Leftrightarrow g>g_{\\text{th}}$；"
          u"⑥ 底部三张职责卡（泵浦给能量／介质给增益／腔给反馈与选模），各附一句判据。图注同步改写，点明 $\\Delta N$ 的简并度口径与阈值对应关系。\n")
s = s.replace(anchor, bullet + anchor, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("ok")
