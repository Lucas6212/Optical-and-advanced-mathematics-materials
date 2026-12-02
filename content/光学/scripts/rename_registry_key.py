# -*- coding: utf-8 -*-
import io, json

p = 'scripts/_defs/registry.json'
d = json.load(io.open(p, encoding='utf-8'))

if '腰斑半径' in d:
    v = d.pop('腰斑半径')
    v = json.loads(json.dumps(v, ensure_ascii=False).replace('腰斑半径', '束腰半径').replace('腰斑', '束腰'))
    d['束腰半径'] = v
    json.dump(d, io.open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('renamed -> 束腰半径')
else:
    print('no key')

print(sorted([k for k in d if '腰' in k or '波前' in k]))
