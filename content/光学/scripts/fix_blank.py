import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
old="*图 16-3　把 $g$ 反解回 $R$"
i=t.index(old); j=t.index("\n",i)
seg=t[j:j+40]
print(repr(seg))
t=t[:j+1]+t[j:].lstrip("\n")
io.open(p,'w',encoding='utf-8').write(t)
print(repr(t[j-30:j+30]))
