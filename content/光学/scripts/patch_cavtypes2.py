import io
p='scripts/make_cavtypes.py'
t=io.open(p,encoding='utf-8').read()
a="DEPTH = {'weak': 9, 'arc': 14, 'strong': 20, 'deep': 34}"
b="DEPTH = {'weak': 10, 'arc': 20, 'strong': 20, 'deep': 40}"
assert t.count(a)==1
io.open(p,'w',encoding='utf-8').write(t.replace(a,b))
print('ok')
