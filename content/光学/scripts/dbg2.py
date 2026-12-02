import io
t=io.open('16-光学谐振腔-保姆级版.md',encoding='utf-8').read()
s=r'\frac{c}{2L}\left[q+\frac{m+n+1}{2}\right]'
i=0; idx=[]
while True:
    k=t.find(s,i)
    if k<0: break
    idx.append(k); i=k+1
print(len(idx))
for k in idx:
    print('---', repr(t[max(0,k-120):k+len(s)+40]))
