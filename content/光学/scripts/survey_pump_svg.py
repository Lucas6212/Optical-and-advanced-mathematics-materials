# -*- coding: utf-8 -*-
import glob, io, re

bad = 0
for f in sorted(glob.glob('figures/*.svg')):
    t = io.open(f, encoding='utf-8').read()
    for m in re.finditer('泵浦', t):
        tail = t[m.end():m.end() + 2]
        if not tail or tail[0] in '、和与是的等在本身就也不为下中时后前能可会将被对从由至到作（），。"<':
            bad += 1
            print('%s | …%s…' % (f.split('/')[-1], t[max(0, m.start() - 18):m.end() + 14].replace('\n', ' ')))
print('bare', bad)
