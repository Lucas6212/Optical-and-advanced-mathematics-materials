import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
a='③ $(-1,-1)$ 对称共心腔。作图只取'
b='③ $(-1,-1)$ 对称共心腔；②③ 各带两条灰色虚线投到两轴上，读数就是 $(1,1)$ 与 $(-1,-1)$。作图只取'
assert t.count(a)==1, t.count(a)
io.open(p,'w',encoding='utf-8').write(t.replace(a,b))
print('caption ok')
