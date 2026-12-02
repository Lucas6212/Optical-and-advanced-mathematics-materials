import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
old="。*\n**数字例子**"
assert t.count(old)==1, t.count(old)
t=t.replace(old,"。*\n\n**数字例子**")
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
