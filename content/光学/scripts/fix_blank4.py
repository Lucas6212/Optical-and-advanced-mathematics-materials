import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
a='抄错。\n**简并的普遍判据'
b='互不相同"。\n\n\n**数字例子'
assert t.count(a)==1 and t.count(b)==1, (t.count(a), t.count(b))
t=t.replace(a,'抄错。\n\n**简并的普遍判据').replace(b,'互不相同"。\n\n**数字例子')
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
