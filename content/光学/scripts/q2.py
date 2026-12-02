import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
i=t.index('\u201c')
print(repr(t[max(0,i-90):i+90]))
