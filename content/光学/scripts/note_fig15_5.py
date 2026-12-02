# -*- coding: utf-8 -*-
"""修订说明补一条：15.3.4 补球面镜 f=R/2 示意图（图 15-5）。"""
import io

p = 'E:/快速传输/839-波动光学与激光原理/术语与符号统一-修订说明.md'
txt = io.open(p, encoding='utf-8').read()
head = '## 二、符号改动明细（按章）\n'
entry = ('- **补示意图：15.3.4 球面镜 f=R/2（`figures/fig-15-baby-mirror.svg`，2026-11-23）**：'
         '“两个 α 合成 2α、交点落在 R/2”是本节推导的全部内容，原文纯文字。新增 720×520 白底图：'
         '凹面镜（圆心 $C$、顶点 $O$）、平行光在高度 $y$ 打击，虚线画法线并标 $\\alpha$、红弧标 $2\\alpha$；'
         '反射光与光轴交点标 $F$，长度条分别标 $R$（$O\\to C$）与 $R/2$（$O\\to F$）；'
         '中段说明条列出 α 的三步来历，底部结论条给 $f=R/2$、矩阵 $(-2/R)$ 与"$R>0$ 凹面镜／$R$ 取负凸面镜"，并注明与 16 章 $g=1-L/R$ 同一套符号。'
         '图插在推导之后、数字验证之前，占图 15-5；该章原图 15-5～15-8 顺延为 15-6～15-9，文字未改。'
         '`survey_svg.py` 复核 166/166 全白底。\n')
if head not in txt:
    raise SystemExit('heading not found')
txt = txt.replace(head, head + entry, 1)
io.open(p, 'w', encoding='utf-8').write(txt)
print('ok')
