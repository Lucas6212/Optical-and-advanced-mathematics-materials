import io,re
s=io.open('术语与符号统一-修订说明.md',encoding='utf-8').read()
ls=s.split('\n')
for i,l in enumerate(ls):
    if 'nu-lambda' in l:
        j=l.find('nu-lambda')
        print(i+1, repr(l[j-40:j+60]))
