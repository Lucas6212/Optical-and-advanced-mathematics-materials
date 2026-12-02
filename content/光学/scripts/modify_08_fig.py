import io, re
p = '08-分振幅干涉与光学薄膜-保姆级版.md'
s = io.open(p, encoding='utf-8').read()
pairs = [('图 8-5','图 8-6'),('图 8-4','图 8-5'),('图 8-3','图 8-4'),('图 8-2','图 8-3'),('图 8-1','图 8-2')]
for a,b in pairs:
    n = s.count(a)
    s = s.replace(a,b)
    print(a,'->',b,n)
anchor = '**天然满足相干条件**。'
assert anchor in s
block = anchor + '\n\n![[fig-08-amplitude.svg|620]]\n\n*图 8-1　分振幅：同一束入射光在薄膜上表面分成反射光 1 与“折射—反射—再折射”光 2；两束光平行出射，经透镜会聚后干涉。它们来自同一入射光，天然满足相干条件。图中折射方向为示意。*'
s = s.replace(anchor, block, 1)
io.open(p,'w',encoding='utf-8').write(s)
print('inserted, length', len(s))
