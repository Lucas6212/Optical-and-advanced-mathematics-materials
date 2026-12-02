import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
print('curly open', t.count('\u201c'), 'close', t.count('\u201d'), 'straight', t.count('"'))
