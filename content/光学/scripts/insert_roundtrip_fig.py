import io

p = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

pairs = [('图 16-10　', '图 16-11　'), ('图 16-9　', '图 16-10　'),
         ('图 16-8　', '图 16-9　'), ('图 16-7　', '图 16-8　'),
         ('图 16-6　', '图 16-7　'), ('图 16-5　', '图 16-6　')]
for a, b in pairs:
    n = t.count(a)
    assert n == 1, (a, n)
    t = t.replace(a, b)
    print('renumber', a.strip(), '->', b.strip())

anchor = '这与两端固定的弦上形成驻波完全一样。'
i = t.find(anchor)
assert i > 0, 'anchor missing'
j = t.find('\n', i)
block = ('\n\n![[fig-16-baby-roundtrip.svg|700]]\n\n'
         '*图 16-5　光在腔内的往返。上：真实腔里光从镜 1 出发走到镜 2（单程 $L$），反射后再回到镜 1（又走 $L$），'
         '一个往返共 $2L$；下：把每次反射「翻」过去，来回拉直成一条线——镜 2 落在 $L$、镜 1 的像落在 $2L$，'
         '往返相位 $2kL=4\\pi L/\\lambda$ 就从这条直线上一次读出。*')
t = t[:j] + block + t[j:]

io.open(p, 'w', encoding='utf-8').write(t)
print('inserted; captions =', t.count('*图 16-'))
