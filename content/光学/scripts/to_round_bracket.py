import io, shutil

src = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
shutil.copyfile(src, 'E:/快速传输/839-波动光学与激光原理/scripts/_backup34_1.md')
t = io.open(src, encoding='utf-8').read()

pairs = [
    # (16-12) 本体：方括号 → 圆括号
    (r'\frac{c}{2L}\left[q+\frac{m+n+1}{\pi}\arccos\sqrt{g_1g_2}\right]',
     r'\frac{c}{2L}\left(q+\frac{m+n+1}{\pi}\arccos\sqrt{g_1g_2}\right)'),
    # 共焦腔特例（同一式子的代入版）
    (r'\frac{c}{2L}\left[q+\frac{m+n+1}{2}\right]',
     r'\frac{c}{2L}\left(q+\frac{m+n+1}{2}\right)'),
    # 指代该括号的两句文字
    ('- 方括号里的 $q$：纵模那部分', '- 括号里的 $q$：纵模那部分'),
    ('方括号加 $1/2$，所以**共焦腔横模间隔', '括号加 $1/2$，所以**共焦腔横模间隔'),
]

for old, new in pairs:
    c = t.count(old)
    assert c == 1, (old[:30], c)
    t = t.replace(old, new)

io.open(src, 'w', encoding='utf-8').write(t)
print('done')
