import io
p='figures/fig-16-baby-01.svg'
t=io.open(p,encoding='utf-8').read()
reps=[('<text x="452" y="152"','<text x="386" y="150"'),('<text x="194" y="456"','<text x="240" y="452"')]
for a,b in reps:
    n=t.count(a); assert n==1,(a,n); t=t.replace(a,b)
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
