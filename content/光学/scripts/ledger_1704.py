# -*- coding: utf-8 -*-
"""在修订台账「二、」末尾追加 17.0.4 的纠错条目。"""
import io, os

ROOT = r"E:\快速传输\839-波动光学与激光原理"
P = os.path.join(ROOT, "术语与符号统一-修订说明.md")

text = io.open(P, encoding="utf-8").read()
lines = text.split("\n")

hits = [i for i, l in enumerate(lines) if l.startswith('- **修复：16 章的同步冲突（2026-12-01）**')]
assert len(hits) == 1, hits
idx = hits[0]

entry = r'''- **纠错：17.0.4 高斯与洛伦兹的峰高顺序说反了（2026-12-02）**：原“为什么两个峰高不一样”一段有两处错。① 说洛伦兹“峰必须更高一点（$2/\pi\approx0.637$ 倍频率宽度倒数）”、高斯“峰矮一点（$0.939$ 倍频率宽度倒数）”，与自己给出的数字矛盾——同宽（同 FWHM）时 $0.939>0.637$，**高斯峰更高、洛伦兹峰更矮**，差 $0.939/0.637\approx1.47$ 倍（恰为 $\sqrt{\pi\ln2}$）；② “两者‘峰 × 宽’都约为 $1$”把 $0.637$ 也算作约等于 $1$（偏低 36%）。改法：该段拆成两段——先讲面积账（洛伦兹半高宽内只占 $50\%$，可对 $\frac{1}{x^2+a^2}$ 在 $\pm a$ 上积分直接验；高斯占 $76\%$，即 $\mathrm{erf}(\sqrt{\ln2})$），再单列“注意顺序与直觉相反”，点明“尖顶”只指洛伦兹顶部窄、两翼拖得远，不代表峰高，并归到一句“尾巴胖—峰必矮、尾巴瘦—峰才高”。同轮另补三处：① (17-9) 之后新增“验证半高宽”（代入 $\nu=\nu_0\pm\Delta\nu_D/2$ 得指数 $-4\ln2\cdot\frac14=-\ln2$、$e^{-\ln2}=\frac12$，说明 $-4\ln2$ 是“要求半高处恰好差 $\Delta\nu_D$”的必然结果，与 17.0.3 的“验证半宽”对称）；② “一句话”改为“叠加结果**在窄线近似下**就是它”，并在“怎么读”之后新增一段，交代把有宽度的窄线（$\Delta\nu_H$）按正态分布叠加得到的是 **Voigt 线型**、只有 $\Delta\nu_H\ll\Delta\nu_D$ 才退化为纯高斯，与后文非均匀加宽、烧孔依赖的“每个原子自己的线很窄”前提接上；③ 本节符号清单补 $\nu$、$\nu_0$ 两行（原缺，17.0.3 有）。峰值式 (17-3) 仍照原文写通用 $\Delta\nu$，未改；自检 0.4 与验算系数的数值复核无误。脚本 `scripts/fix_1704_gauss.py`，回滚点 `scripts/_backup39_1.md`。'''

assert lines[idx + 1].startswith('## 三、'), lines[idx + 1][:20]
lines[idx + 1:idx + 1] = [entry, '']

out = "\n".join(lines)
assert out.count('纠错：17.0.4') == 1
io.open(P, "w", encoding="utf-8", newline="").write(out)
print("OK ledger,", len(out.encode("utf-8")), "bytes")
