import io, shutil, re

src = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
shutil.copyfile(src, 'E:/快速传输/839-波动光学与激光原理/scripts/_backup34_3.md')
t = io.open(src, encoding='utf-8').read()

nums = [int(m) for m in re.findall(r'^\*图 16-(\d+)　', t, flags=re.M)]
assert nums == list(range(1, 17)), nums

# 16-14..16-16 顺延为 16-15..16-17（降序替换避免撞号）
for n in range(16, 13, -1):
    old = '*图 16-%d　' % n
    new = '*图 16-%d　' % (n + 1)
    assert t.count(old) == 1, (n, t.count(old))
    t = t.replace(old, new)

# 在 图 16-13 图注行之后插入三张照片（同一批文件，第二次引用）
head = '*图 16-13　'
i = t.index(head)
j = t.index('\n', i)

block = '''

![[fig-16-photo-tem00.jpg|210]] ![[fig-16-photo-tem-grid.jpg|214]] ![[fig-16-photo-tem11.jpg|150]]

*图 16-14　对着数节线（与 16.2.3 是同一组素材，此处换一个用法）：左 $\\mathrm{TEM}_{00}$ 一个圆亮斑、零条暗线；中 $\\mathrm{TEM}_{00}$–$\\mathrm{TEM}_{33}$ 一览，竖暗线有几条 $m$ 就是几、横暗线有几条 $n$ 就是几，到 $\\mathrm{TEM}_{33}$ 已是三竖三横；右 $\\mathrm{TEM}_{11}$ 一竖一横两刀切出四瓣。图 16-13 的示意图给规律，这三张给实物，对照着看。*
'''

t = t[:j + 1] + block.lstrip('\n') + t[j + 1:]

io.open(src, 'w', encoding='utf-8').write(t)

nums2 = [int(m) for m in re.findall(r'^\*图 16-(\d+)　', t, flags=re.M)]
print('captions:', nums2)
print('照片引用次数:', t.count('fig-16-photo-tem00.jpg'))
bad = [hex(ord(c)) for c in t if ord(c) < 32 and c not in '\n\t']
print('control:', set(bad))
