import io
p='scripts/redraw_stability2.py'
t=io.open(p,encoding='utf-8').read()
a="badge(1, 1, '②', 10, -14)"; b="badge(1, 1, '②', 16, 16)"
assert t.count(a)==1
io.open(p,'w',encoding='utf-8').write(t.replace(a,b))
print('ok')
