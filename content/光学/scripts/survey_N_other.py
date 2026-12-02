# -*- coding: utf-8 -*-
import io, glob, re

files = ['19-附录-公式速查与模拟卷.md', '12-衍射光栅与泰伯效应-保姆级版.md',
         '18-连续激光器的运行特性-保姆级版.md', '10-衍射的基本理论-保姆级版.md',
         '11-夫琅禾费衍射-保姆级版.md']
for f in files:
    t = io.open(f, encoding='utf-8').read()
    if '菲涅' not in t and 'N_F' not in t:
        continue
    M = t.splitlines()
    print('==', f, 'N_F:', t.count('N_F'))
    for i, l in enumerate(M):
        if 'N_F' in l or ('菲涅' in l and '$N' in l) or re.search(r'N_?\{?F', l):
            print(i + 1, '|', l.strip()[:120])

print('== svg labels')
for p in glob.glob('figures/*.svg'):
    s = io.open(p, encoding='utf-8').read()
    if '菲涅' in s or 'N = a' in s or 'N =' in s:
        for line in s.splitlines():
            if 'N' in line and ('a²' in line or 'λ' in line or '带' in line):
                print(p, '|', line.strip()[:120])
