import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
old='节线数正好等于模序数。*\n![[fig-16-photo-tem00.jpg'
assert t.count(old)==1, t.count(old)
t=t.replace(old,'节线数正好等于模序数。*\n\n![[fig-16-photo-tem00.jpg')
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
