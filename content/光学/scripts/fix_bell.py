import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
bad=[c for c in t if ord(c)<32 and c not in '\n\t']
print('control chars:', set(bad), len(bad))
c=t.count('\x07rccos'); print('bad arccos:', c)
t=t.replace('\x07rccos', r'\arccos')
io.open(p,'w',encoding='utf-8').write(t)
bad=[c for c in t if ord(c)<32 and c not in '\n\t']
print('after:', len(bad))
