import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
a='两面镜像两只碗把光拢住'
b='两面镜像两只碗把光拢住'
print(t.count(a))
t=t.replace(a,b)
io.open(p,'w',encoding='utf-8').write(t)
print('fixed')
