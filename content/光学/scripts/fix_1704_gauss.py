# -*- coding: utf-8 -*-
"""17.0.4 高斯线型：修正峰高顺序、补 Voigt 前提与半高宽验算、补符号行。"""
import io, shutil, os

ROOT = r"E:\快速传输\839-波动光学与激光原理"
P = os.path.join(ROOT, "17-光场与物质的相互作用-保姆级版.md")
B = os.path.join(ROOT, "scripts", "_backup39_1.md")

shutil.copyfile(P, B)

text = io.open(P, encoding="utf-8").read()
lines = text.split("\n")


def find(prefix):
    hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    return hits[0]


idx_sent = find('**一句话**：高斯线型是')
idx_read = find('**怎么读**：$\\exp$')
idx_verif = find('**验算系数**')
idx_why = find('**为什么两个峰高不一样**')
idx_gd = find('| $g_D(\\nu)$')

assert '多普勒加宽就是它' in lines[idx_sent]
assert '都约为' in lines[idx_why]

new_sent = ('**一句话**：高斯线型是"中间圆、两边掉得快"的钟形曲线；气体中原子的中心频率按正态分布错开，'
            '叠加结果**在窄线近似下**就是它——多普勒加宽是它最典型的来源。')

caveat = ('**"窄线叠加"要先加个前提**：严格说，把许多**有宽度**的窄线（洛伦兹型，宽度记 $\\Delta\\nu_H$，'
          '见 17.2.2 节 (17-7)）按正态分布错开叠加，得到的是 **Voigt 线型**，并不是纯高斯。'
          '只有当每条窄线自己的宽度远小于叠加后的总宽度（$\\Delta\\nu_H\\ll\\Delta\\nu_D$，低压气体通常成立）时，'
          'Voigt 才退化成 (17-9) 这个纯高斯。本章后面讲非均匀加宽与"烧孔"，用的正是"每个原子自己的线很窄"'
          '这个前提——它得在这里先立住，后面才站得稳。')

halfwidth = ('**验证半高宽**：把 $\\nu=\\nu_0\\pm\\Delta\\nu_D/2$ 代入指数，'
             '$\\frac{(\\nu-\\nu_0)^2}{\\Delta\\nu_D^2}=\\frac{(\\Delta\\nu_D/2)^2}{\\Delta\\nu_D^2}=\\frac14$，'
             '于是指数 $=-4\\ln2\\cdot\\frac14=-\\ln2$，而 $e^{-\\ln2}=\\frac12$。'
             '所以 (17-9) 里的 $\\Delta\\nu_D$ 正是半高全宽，和 (17-5) 里的 $\\Delta\\nu$ 是同一个测量口径。'
             '$-4\\ln2$ 这个"怪系数"不是凑出来的：它就是"要求半高处恰好差 $\\Delta\\nu_D$"的必然结果。')

why_block = [
    '**为什么两个峰不一样高**：因为形状不同。面积都是 $1$，洛伦兹"胖尾"把一半面积摊在半高宽以外'
    '（半高宽内只占 $50\\%$，这一步直接对 $\\frac{1}{x^2+a^2}$ 在 $\\pm a$ 上积分即可验），'
    '高斯"瘦尾"把 $76\\%$ 留在半高宽以内（$\\mathrm{erf}(\\sqrt{\\ln2})\\approx0.76$）。'
    '中心要摊的部分少，峰就能高。',
    '',
    '**注意顺序与直觉相反**：同宽时**高斯峰更高**（$0.939/\\Delta\\nu$）、**洛伦兹峰更矮**（$0.637/\\Delta\\nu$），'
    '两者差 $0.939/0.637\\approx1.47$ 倍（正好 $\\sqrt{\\pi\\ln2}$）。'
    '"尖顶"说的是洛伦兹顶部窄、两翼拖得远，**不是**说它峰更高——这两个印象在这里恰好相反：'
    '尾巴胖，峰必然矮；尾巴瘦，峰才能高。',
]

row_nu = '| $\\nu$ | nu | 频率，每秒振几次 | $\\mathrm{Hz}$ |'
row_nu0 = '| $\\nu_0$ | nu 零 | 中心频率，谱线最高点 | $\\mathrm{Hz}$ |'

# 从后往前改，避免索引漂移
lines[idx_gd + 1:idx_gd + 1] = [row_nu, row_nu0]
lines[idx_why:idx_why + 1] = why_block
lines[idx_verif + 1:idx_verif + 1] = ['', halfwidth]
lines[idx_read + 1:idx_read + 1] = ['', caveat]
lines[idx_sent] = new_sent

out = "\n".join(lines)
assert '都约为' not in out
assert '峰必须更高一点' not in out
assert out.count('注意顺序与直觉相反') == 1
assert out.count('Voigt 线型') == 1
assert out.count('| $\\nu_0$ | nu 零 | 中心频率，谱线最高点 | $\\mathrm{Hz}$ |') >= 2

io.open(P, "w", encoding="utf-8", newline="").write(out)
print("OK", len(out.encode("utf-8")), "bytes,", out.count("\n") + 1, "lines")
