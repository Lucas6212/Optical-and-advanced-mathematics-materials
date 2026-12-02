import io
p='figures/fig-16-baby-bowl.svg'
t=io.open(p,encoding='utf-8').read()
a='<text x="350" y="540" text-anchor="middle"'
b='<text x="350" y="470" text-anchor="middle"'
assert t.count(a)==1
t=t.replace(a,b)
io.open(p,'w',encoding='utf-8').write(t)
print('label moved')
