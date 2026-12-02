import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
reps=[('*图 16-5　光在腔内的往返','§RT§'),
      ('*图 16-3　纵模是一把等间隔','*图 16-4　纵模是一把等间隔'),
      ('*图 16-4　同一个横模的各个纵模','*图 16-5　同一个横模的各个纵模'),
      ('§RT§','*图 16-3　光在腔内的往返')]
for a,b in reps:
    n=t.count(a); assert n==1,(a,n); t=t.replace(a,b)
io.open(p,'w',encoding='utf-8').write(t)
print('fixed order')
