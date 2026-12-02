# -*- coding: utf-8 -*-
"""15 章插入图 15-7（成像判据 B=0），并把原 15-7/8/9 顺延为 15-8/9/10。"""
import io, os

base = 'E:/快速传输/839-波动光学与激光原理'
md = os.path.join(base, '15-光线矩阵与高斯光束-保姆级版.md')
s = io.open(md, encoding='utf-8').read()

# 1) 先顺延原有图号（从大到小，避免连环覆盖）
s = s.replace('*图 15-9　焦深。', '*图 15-10　焦深。')
s = s.replace('*图 15-8　$q$ 参数与 ABCD 定律。', '*图 15-9　$q$ 参数与 ABCD 定律。')
s = s.replace('*图 15-7　高斯光束的传播。', '*图 15-8　高斯光束的传播。')

# 2) 插入新图（15.5.2 概念框之后、"打个比方"之前）
anchor = '> [!tip] 打个比方\n> 把它想成**撒网收网**'
block = (
    '![[fig-15-baby-imaging.svg|700]]\n\n'
    '*图 15-7　成像判据就是 $B=0$。物面上一个点（高度 $y$）发出无数条光线、方向 $\\theta$ 各不相同，'
    '出射后落在像面上的高度是 $y\'=Ay+B\\theta$；只有当 $\\theta$ 的系数 $B=0$ 时 $y\'$ 才与方向无关，'
    '所有光线重新聚到同一点——这就是"成像"，此时像高 $y\'=Ay$、$A$ 就是横向放大率 $\\beta$。'
    '下方对照条：$A=0$ 的焦面恰好相反，同一方向的光聚成一点、不同方向落到不同位置。*\n\n'
)
assert anchor in s
s = s.replace(anchor, block + anchor, 1)

io.open(md, 'w', encoding='utf-8').write(s)
print('ok; 图 15-7 计数', s.count('*图 15-7　'), '15-8', s.count('*图 15-8　'),
      '15-9', s.count('*图 15-9　'), '15-10', s.count('*图 15-10　'))
