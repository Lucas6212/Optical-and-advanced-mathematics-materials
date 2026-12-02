# -*- coding: utf-8 -*-
"""把「定义：光线矩阵的四个元素」从 15.0.2 挪到 15.3.1（通式之后）。"""
import io, os, shutil

p = 'E:/快速传输/839-波动光学与激光原理/15-光线矩阵与高斯光束-保姆级版.md'
bak = 'E:/快速传输/839-波动光学与激光原理/scripts/_backup20/15-光线矩阵与高斯光束-保姆级版.md'
os.makedirs('E:/快速传输/839-波动光学与激光原理/scripts/_backup20', exist_ok=True)
if not os.path.exists(bak):
    shutil.copy(p, bak)

lines = io.open(p, encoding='utf-8').read().split('\n')

# 定位定义框（从标题行到“> **三条前提**”那一行，含其后空行）
start = next(i for i, l in enumerate(lines) if l.startswith('> [!info] 定义：光线矩阵的四个元素'))
end = next(i for i, l in enumerate(lines) if i > start and l.startswith('> **三条前提**'))
block = lines[start:end + 1]
assert len(block) >= 8, len(block)
rest = lines[:start] + lines[end + 1:]
# 去掉挪走后留下的连续空行
if rest[start - 1].strip() == '' and rest[start].strip() == '':
    rest.pop(start)

# 插入点：15.3.1 中“整个 839 的光线矩阵部分 …”那一行之后
anchor = next(i for i, l in enumerate(rest) if l.startswith('即 $y_2=Ay_1+B\\theta_1$、$\\theta_2=Cy_1+D\\theta_1$。整个 839'))
new = rest[:anchor + 1] + [''] + block + rest[anchor + 1:]

io.open(p, 'w', encoding='utf-8').write('\n'.join(new))
print('moved; block lines:', len(block), 'anchor', anchor)
