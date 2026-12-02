import io
p='scripts/make_symcav2.py'
t=io.open(p,encoding='utf-8').read()
a="% (XC + 62, yd - 6, F))"; b="% (XC + 40, yd + 22, F))"
assert t.count(a)==1, t.count(a)
io.open(p,'w',encoding='utf-8').write(t.replace(a,b))
print('ok')
