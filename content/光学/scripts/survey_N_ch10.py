# -*- coding: utf-8 -*-
import io, glob

for f in ['10-衍射的基本理论-保姆级版.md', '11-夫琅禾费衍射-保姆级版.md',
          '13-光的偏振与晶体光学器件-保姆级版.md', '14-激光概述与产生机理-保姆级版.md']:
    t = io.open(f, encoding='utf-8').read()
    M = t.splitlines()
    lines_n = sum(1 for l in M if '$N$' in l)
    lines_fres = sum(1 for l in M if '菲涅耳数' in l)
    print('==', f, 'bare-N lines:', lines_n, '菲涅耳数 lines:', lines_fres)

M = io.open('10-衍射的基本理论-保姆级版.md', encoding='utf-8').read().splitlines()
for i, l in enumerate(M):
    if '$N$' in l or '$N\\gg' in l or '$N\\ll' in l:
        print(i + 1, '|', l.strip()[:120])
