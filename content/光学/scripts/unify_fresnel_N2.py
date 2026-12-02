# -*- coding: utf-8 -*-
import io, re

def want(line):
    if '往返次数' in line or ('往返' in line and 'N=1000' in line):
        return False
    keys = ['菲涅', '半波带', 'N_F', '$N\\gg', '$N\\ll', '$N\\sim', '$N\\propto', '$1/N']
    return any(k in line for k in keys)

files = ['10-衍射的基本理论-保姆级版.md',
         '12-衍射光栅与泰伯效应-保姆级版.md',
         '16-光学谐振腔-保姆级版.md',
         '19-附录-公式速查与模拟卷.md']

for f in files:
    M = io.open(f, encoding='utf-8').read().splitlines()
    for i, l in enumerate(M):
        if not want(l):
            continue
        nl = l.replace('N_F', 'N_{\\mathrm F}')
        nl = re.sub(r'1/N(?![_])', lambda m: '1/N_{\\mathrm F}', nl)
        nl = re.sub(r'\$N(?![_{])', lambda m: '$N_{\\mathrm F}', nl)
        if nl != l:
            M[i] = nl
            print(f[:2], i + 1, '|', nl.strip()[:110])
    io.open(f, 'w', encoding='utf-8').write('\n'.join(M) + '\n')
