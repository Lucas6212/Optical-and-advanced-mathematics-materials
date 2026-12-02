# -*- coding: utf-8 -*-
"""术语规范：腰斑→束腰、腰斑半径→束腰半径、光斑半径→光束半径、z 明确为纵向坐标。"""
import io, os, re, glob

base = 'E:/快速传输/839-波动光学与激光原理'
SKIP = {'术语与符号统一-修订说明.md', '物理光学_全本术语与符号.md', '未命名.md'}

md_files = []
for p in glob.glob(os.path.join(base, '*.md')):
    n = os.path.basename(p)
    if n in SKIP:
        continue
    if re.match(r'^(0[0-9][A-Z]?|1[0-9])-', n) or n.startswith('00-目录') or n.startswith('_保姆级'):
        md_files.append(p)

def fix(text):
    reps = [
        ('腰斑半径', '束腰半径'),
        ('腰斑', '束腰'),
        ('光斑半径', '光束半径'),
        ('腰心', '束腰中心'),
        ('沿光轴、从束腰算起的距离', '纵向坐标：沿光轴，从束腰算起'),
        ('离束腰的距离（束腰处为 0）', '纵向坐标（束腰处为 0）'),
        ('距离束腰 $z$ 处', '距束腰 $z$ 处'),
        ('离束腰 $z$ 处', '距束腰 $z$ 处'),
    ]
    for a, b in reps:
        text = text.replace(a, b)
    text = re.sub(r'腰上(?![游])', '束腰处', text)
    text = re.sub(r'(?<!束)腰', '束腰', text)
    return text

total = {}
for p in md_files + sorted(glob.glob(os.path.join(base, 'figures', '*.svg'))):
    with io.open(p, encoding='utf-8') as h:
        s = h.read()
    if not re.search('腰|光斑半径', s):
        continue
    t = fix(s)
    if t != s:
        with io.open(p, 'w', encoding='utf-8', newline='\n') as h:
            h.write(t)
        total[os.path.basename(p)] = len(re.findall('束腰', t)) - len(re.findall('束腰', s))

for k, v in total.items():
    print(k, '+%d 处"束腰"' % v)
print('files touched:', len(total))
