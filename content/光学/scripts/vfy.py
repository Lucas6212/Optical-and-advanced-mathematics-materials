import io,re
t=io.open('16-光学谐振腔-保姆级版.md',encoding='utf-8').read()
print([int(m) for m in re.findall(r'^\*图 16-(\d+)　',t,flags=re.M)])
print(re.findall(r'!\[\[fig-16-[^\]|]+',t).__len__())
