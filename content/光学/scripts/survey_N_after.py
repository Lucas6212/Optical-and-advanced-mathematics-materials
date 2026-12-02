# -*- coding: utf-8 -*-
import io, glob

for f in ['16-光学谐振腔-保姆级版.md', '19-附录-公式速查与模拟卷.md',
          '10-衍射的基本理论-保姆级版.md', '12-衍射光栅与泰伯效应-保姆级版.md']:
    M = io.open(f, encoding='utf-8').read().splitlines()
    print('==', f)
    for i, l in enumerate(M):
        if '$N$' in l:
            print('  bare', i + 1, '|', l.strip()[:100])
    print('  N_F left:', io.open(f, encoding='utf-8').read().count('N_F'),
          ' N_{mathrm F}:', io.open(f, encoding='utf-8').read().count('N_{\\mathrm F}'))
