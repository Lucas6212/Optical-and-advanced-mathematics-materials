# -*- coding: utf-8 -*-
import io

p = 'figures/fig-16-baby-04.svg'
t = io.open(p, encoding='utf-8').read()

# 1) 「镜 1」标签从卡片内挪到镜柱左侧下方
old = '<text x="118" y="132" font-family="\'Microsoft YaHei\',\'PingFang SC\',\'Noto Sans CJK SC\',sans-serif" font-size="13" fill="#1c1c1e">镜 1</text>'
new = '<text x="134" y="186" text-anchor="end" font-family="\'Microsoft YaHei\',\'PingFang SC\',\'Noto Sans CJK SC\',sans-serif" font-size="13" fill="#1c1c1e">镜 1</text>'
assert old in t
t = t.replace(old, new)

# 2) 底部注释里的 N 改为 N_F
old2 = 'a 是镜面半径不是直径；N 无量纲，N 越大衍射损耗越小（量级约 1/N）'
new2 = 'a 是镜面半径不是直径；N_F 无量纲，N_F 越大衍射损耗越小（量级约 1/N_F）'
assert old2 in t
t = t.replace(old2, new2)

io.open(p, 'w', encoding='utf-8').write(t)
print('ok')
