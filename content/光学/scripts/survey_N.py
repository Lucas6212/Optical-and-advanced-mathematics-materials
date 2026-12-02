# -*- coding: utf-8 -*-
import io
M = io.open('16-光学谐振腔-保姆级版.md', encoding='utf-8').read().splitlines()
n = 0
for i, l in enumerate(M):
    if '$N$' in l:
        n += 1
        print(i + 1, '|', l.strip()[:115])
print('lines with N:', n)
