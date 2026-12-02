# -*- coding: utf-8 -*-
import glob, io, re, collections

files = ['14-激光概述与产生机理-保姆级版.md', '15-光线矩阵与高斯光束-保姆级版.md',
         '16-光学谐振腔-保姆级版.md', '17-光场与物质的相互作用-保姆级版.md',
         '18-连续激光器的运行特性-保姆级版.md', '19-附录-公式速查与模拟卷.md']
c = collections.Counter()
for f in files:
    t = io.open(f, encoding='utf-8').read()
    for m in re.finditer('泵浦', t):
        c[t[m.end():m.end() + 2]] += 1
for k, v in c.most_common(60):
    print('%4d  %r' % (v, k))
