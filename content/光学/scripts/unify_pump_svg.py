# -*- coding: utf-8 -*-
import io

def fix(path, pairs):
    t = io.open(path, encoding='utf-8').read()
    for a, b in pairs:
        n = t.count(a)
        if n == 0:
            print('  MISS', path, a[:40]); continue
        t = t.replace(a, b)
        print('  %d' % n, b[:40])
    io.open(path, 'w', encoding='utf-8').write(t)

fix('figures/fig-14-03.svg', [('fill="#a8322b">泵浦</text>', 'fill="#a8322b">泵浦光</text>')])
fix('figures/fig-14-05.svg', [('fill="#a8322b">泵浦</text>', 'fill="#a8322b">泵浦光</text>')])
fix('figures/fig-14-baby-3v4.svg', [('fill="#b06a00" font-size="12">泵浦</text>', 'fill="#b06a00" font-size="12">泵浦光</text>')])
fix('figures/fig-14-baby-cavity.svg', [
    ('激光器的三个组成部分：泵浦给能量、介质给增益、腔给反馈', '激光器的三个组成部分：泵浦源给能量、介质给增益、腔给反馈'),
    ('泵浦的作用：把原子从 E₁ 抬到 E₂，', '泵浦光的作用：把原子从 E₁ 抬到 E₂，'),
    ('要求：泵浦超过阈值功率', '要求：泵浦功率超过阈值'),
])
fix('figures/fig-17-04.svg', [('fill="#1f3c88">泵浦</text>', 'fill="#1f3c88">泵浦光</text>')])
fix('figures/fig-17-baby-levels.svg', [
    ('蓝箭头 = 泵浦（往上搬人）', '蓝箭头 = 泵浦跃迁（往上搬人）'),
    ('fill="#1f3c88" font-size="11.5">泵浦</text>', 'fill="#1f3c88" font-size="11.5">泵浦光</text>'),
    ('一点点泵浦就有反转', '很小的泵浦功率就有反转'),
])
fix('figures/fig-18-03.svg', [('增益正比于泵浦，与损耗线交点即阈值', '增益正比于泵浦功率，与损耗线交点即阈值')])
fix('figures/fig-18-baby-power.svg', [
    ('对泵浦是直线', '对泵浦功率是直线'),
    ('P 随泵浦 Pp 线性上升', 'P 随泵浦功率 Pp 线性上升'),
    ('随泵浦线性上升', '随泵浦功率线性上升'),
])
print('done')
