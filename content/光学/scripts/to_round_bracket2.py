import io, shutil

src = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
shutil.copyfile(src, 'E:/快速传输/839-波动光学与激光原理/scripts/_backup34_1.md')
t = io.open(src, encoding='utf-8').read()

# (16-12) 本体：方括号 → 圆括号
old1 = r'\frac{c}{2L}\left[q+\frac{m+n+1}{\pi}\arccos\sqrt{g_1g_2}\right]'
new1 = r'\frac{c}{2L}\left(q+\frac{m+n+1}{\pi}\arccos\sqrt{g_1g_2}\right)'
assert t.count(old1) == 1, t.count(old1)
t = t.replace(old1, new1)

# 同一式子的共焦腔代入版（正文一处 + 习题解答一处）
old2 = r'\frac{c}{2L}\left[q+\frac{m+n+1}{2}\right]'
new2 = r'\frac{c}{2L}\left(q+\frac{m+n+1}{2}\right)'
assert t.count(old2) == 2, t.count(old2)
t = t.replace(old2, new2)

# 指代该括号的两句文字
for old, new in [('- 方括号里的 $q$：纵模那部分', '- 括号里的 $q$：纵模那部分'),
                 ('方括号加 $1/2$，所以**共焦腔横模间隔', '括号加 $1/2$，所以**共焦腔横模间隔')]:
    assert t.count(old) == 1, (old, t.count(old))
    t = t.replace(old, new)

io.open(src, 'w', encoding='utf-8').write(t)

# 复核：16.4.4 段内不再出现方括号指代
seg = t[t.index('## 16.4.4'):t.index('## 16.5.1')]
print('残留方括号:', seg.count('方括号'))
print('残留 \\left[:', seg.count(r'\left['))
