# -*- coding: utf-8 -*-
import io, re

p = 'E:/快速传输/839-波动光学与激光原理/15-光线矩阵与高斯光束-保姆级版.md'
lines = io.open(p, encoding='utf-8').read().split('\n')

def blocks():
    out = []
    i = 0
    while i < len(lines):
        if lines[i].startswith('> [!info]'):
            start = i
            j = i
            while j < len(lines) and (lines[j].startswith('>') or lines[j].strip() == ''):
                if lines[j].strip() == '':
                    break
                j += 1
            out.append((start + 1, j, lines[start]))
            i = j
        else:
            i += 1
    return out

print('=== 定义框')
for s, e, first in blocks():
    print('%4d-%4d  %s' % (s, e, first))
print()
print('=== 标题')
for n, l in enumerate(lines, 1):
    if re.match(r'^(#{1,4})\s', l):
        print('%4d  %s' % (n, l[:60]))
print()
print('总行数', len(lines))
