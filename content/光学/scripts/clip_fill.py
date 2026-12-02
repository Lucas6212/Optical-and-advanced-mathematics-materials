import io
p='scripts/redraw_stability2.py'
t=io.open(p,encoding='utf-8').read()

# 1) 定义 clipPath（作图框内）
a='  <rect x="0" y="0" width="700" height="580" rx="16" fill="#FFFFFF"/>'
b=('  <rect x="0" y="0" width="700" height="580" rx="16" fill="#FFFFFF"/>\n'
   '  <defs><clipPath id="plot"><rect x="100" y="90" width="560" height="410"/></clipPath></defs>')
assert t.count(a)==1; t=t.replace(a,b)

# 2) 两个填充加 clip
a2='<path d="%s Z" fill="#dbe4f3" stroke="none"/>'
assert t.count(a2)==2
t=t.replace(a2,'<path d="%s Z" fill="#dbe4f3" stroke="none" clip-path="url(#plot)"/>')
io.open(p,'w',encoding='utf-8').write(t)
print('clip added')
