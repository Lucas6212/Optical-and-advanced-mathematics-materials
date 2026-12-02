# -*- coding: utf-8 -*-
"""在修订说明“二、”开头补一条：15.0.6 补双曲线示意图并重排 15 章图号。"""
import io

p = 'E:/快速传输/839-波动光学与激光原理/术语与符号统一-修订说明.md'
txt = io.open(p, encoding='utf-8').read()
head = '## 二、符号改动明细（按章）\n'
entry = ('- **补示意图：15.0.6 光束外形（`figures/fig-15-baby-hyperbola.svg`，2026-11-23）**：'
         '15.0.6 讲 $w(z)=w_0\\sqrt{1+(z/z_R)^2}$ 的图像是双曲线，原文只有文字与标准方程，没有图。'
         '新增 720×520 白底图：蓝色上下包络为双曲线两支（腰处全宽 $2w_0$ 最细），'
         '琥珀虚线为远场渐近线 $w=w_0\\lvert z\\rvert/z_R$（斜率即半发散角 $\\theta$），'
         '标出 $z=z_R$ 处 $w=\\sqrt2w_0$；右侧两张卡分别讲“两头是直线”“中间是圆滑过渡”，'
         '底部给出标准方程 $w^2/w_0^2-z^2/z_R^2=1$（原文 15-16）。'
         '图插在标准方程之后、数字例子之前，占图 15-1；该章原有 5 条图注顺延为图 15-2～15-6，文字未改。'
         '`survey_svg.py` 复核 163/163 全白底。\n')
if head not in txt:
    raise SystemExit('heading not found')
txt = txt.replace(head, head + entry, 1)
io.open(p, 'w', encoding='utf-8').write(txt)
print('ok')
