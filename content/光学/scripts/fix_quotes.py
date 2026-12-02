import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
for k in ['“阶数越高越费镜面”','“降”','“模自己变了”','“饿死”']:
    assert t.count(k)==1, (k, t.count(k))
    t=t.replace(k,'"'+k[1:-1]+'"')
print('after curly', t.count('\u201c'))
io.open(p,'w',encoding='utf-8').write(t)
