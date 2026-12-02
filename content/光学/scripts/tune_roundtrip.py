import io
p='figures/fig-16-baby-roundtrip.svg'
t=io.open(p,encoding='utf-8').read()
reps=[('<line x1="118" y1="268" x2="564" y2="268"','<line x1="118" y1="262" x2="564" y2="262"'),
      ('M118,268','M118,262'),('M564,268','M564,262'),
      ('<text x="341" y="288"','<text x="341" y="280"'),
      ('y="308" font-family','y="300" font-family')]
for a,b in reps:
    n=t.count(a); assert n==1,(a,n); t=t.replace(a,b)
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
