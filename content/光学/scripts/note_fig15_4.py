# -*- coding: utf-8 -*-
"""修订说明补一条：15.3.3 补薄透镜出射角示意图（图 15-4）。"""
import io

p = 'E:/快速传输/839-波动光学与激光原理/术语与符号统一-修订说明.md'
txt = io.open(p, encoding='utf-8').read()
head = '## 二、符号改动明细（按章）\n'
entry = ('- **补示意图：15.3.3 薄透镜出射角（`figures/fig-15-baby-lens-angle.svg`，2026-11-23）**：'
         '$\\theta_2=\\theta_1-y_1/f$ 是本章"两部分叠加"的核心式子，原文只有文字。新增 720×520 白底图，上下两格：'
         '① $\\theta_1=0$——从高度 $y_1$ 平行入射，出射过焦点 $F$，弧标偏角 $-y_1/f$；'
         '② $\\theta_1\\ne0$——入射光自带倾角，虚线画出"没有透镜时的原方向"，实测出射线与虚线之间的夹角即 $-y_1/f$，'
         '与轴夹角为 $\\theta_2$，底部公式条写 $\\theta_2=\\theta_1-y_1/f$ 并注明"$\\theta_1$ 是本来怎么斜、$-y_1/f$ 是透镜掰回多少"。'
         '图插在式 (15-4) 前、"为什么能简单叠加"之前，占图 15-4；该章原图 15-4～15-7 顺延为 15-5～15-8，文字未改。'
         '`survey_svg.py` 复核 165/165 全白底。\n')
if head not in txt:
    raise SystemExit('heading not found')
txt = txt.replace(head, head + entry, 1)
io.open(p, 'w', encoding='utf-8').write(txt)
print('ok')
