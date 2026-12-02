# -*- coding: utf-8 -*-
"""修订说明补一条：15.1.3 补纵向包络示意图（图 15-2）。"""
import io

p = 'E:/快速传输/839-波动光学与激光原理/术语与符号统一-修订说明.md'
txt = io.open(p, encoding='utf-8').read()
head = '## 二、符号改动明细（按章）\n'
entry = ('- **补示意图：15.1.3 纵向包络（`figures/fig-15-baby-envelope.svg`，2026-11-23）**：'
         '15.1.3 用“横截面高斯型 + 纵向双曲线包络”两句话立起正确图像，但只有公式与数值表，没有图。'
         '新增 720×520 白底图：浅蓝光束自左向右张开、右端淡出（表示继续张开），深蓝包络为双曲线，'
         '标出腰 $w_0$、$z_R$、竖直双箭头 $w(z)$（包络到光轴的距离）与远场渐近线；'
         '右侧两卡分别讲“横截面：中心最亮、降到 13.5% 算边界”“纵向：一个 $z_R$ 之内只涨到 $\\sqrt2$ 倍”。'
         '图插在“第二句（纵向包络）”之后、数值表之前，占图 15-2；该章原有图 15-2～15-6 顺延为 15-3～15-7，文字未改。'
         '`survey_svg.py` 复核 164/164 全白底。\n')
if head not in txt:
    raise SystemExit('heading not found')
txt = txt.replace(head, head + entry, 1)
io.open(p, 'w', encoding='utf-8').write(txt)
print('ok')
