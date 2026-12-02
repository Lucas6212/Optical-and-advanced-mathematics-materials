# -*- utf-8 -*-
import io

P = r"E:\快速传输\839-波动光学与激光原理"

# 1) 生成脚本：纵轴标签挪到轴中线
pgen = P + r"\scripts\make_fig_freq_width.py"
s = io.open(pgen, encoding="utf-8").read()
old = """parts.append('  <text x="%d" y="%d" font-family="%s" font-size="13" fill="#5f6368" transform="rotate(-90 %d %d)">I（相对强度）</text>' % (X0 - 46, YT + 10, FONT, X0 - 46, YT + 10))"""
new = """parts.append('  <text x="%d" y="%d" text-anchor="middle" font-family="%s" font-size="13" fill="#5f6368" transform="rotate(-90 %d %d)">I（相对强度）</text>' % (X0 - 44, (YT + YB) // 2, FONT, X0 - 44, (YT + YB) // 2))"""
assert old in s
io.open(pgen, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

# 2) 编写标准：白底成为硬规则
pstd = P + r"\_保姆级教材编写标准.md"
st = io.open(pstd, encoding="utf-8").read()
old2 = "- 风格统一（与既有图例一致）：深蓝底 `#15233B`，卡片 `#1E2D4A`，金色强调 `#E9C46A`，蓝 `#7E97F2/#3E5FE0`，正文灰 `#C7CFE2`，次要 `#8E9AC0`；圆角 12–16；中文系统字体栈；viewBox 约 700×520。"
new2 = ("- **底一律白**（用户 2026-11-21 定规，适用于所有配图：示意图、生成图、对话里临时出的图都算）：`<rect fill=\"#ffffff\"/>` 铺满画布，不放深色底、不放渐变底、不留透明底。\n"
        "- 白底配色：深蓝 `#1F3C88`、砖红 `#A8322B`、灰 `#9AA3B2` / 文字灰 `#5F6368`、正文黑 `#1C1C1E`、浅蓝衬底 `rgba(31,60,136,0.06)`；圆角 12–16；中文系统字体栈；viewBox 约 700×520。\n"
        "- 历史图例多为深蓝底 `#15233B`（旧规范）；**重画或改到该图时一并转白底**，新图不得再按深蓝底画。")
assert old2 in st
io.open(pstd, "w", encoding="utf-8", newline="\n").write(st.replace(old2, new2, 1))
print("ok")
