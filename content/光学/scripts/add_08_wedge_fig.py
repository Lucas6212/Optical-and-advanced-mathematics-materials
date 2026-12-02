import io
p='08-分振幅干涉与光学薄膜-保姆级版.md'
s=io.open(p,encoding='utf-8').read()
for a,b in [('图 8-7','图 8-8'),('图 8-6','图 8-7'),('图 8-5','图 8-6')]:
    n=s.count(a); s=s.replace(a,b); print(a,'->',b,n)
anchor=r'$$d(x)=x\tan\alpha\approx x\alpha \qquad (8\text{-}13)$$'
assert anchor in s
block=anchor+'\n\n![[fig-08-wedge.svg|620]]\n\n*图 8-5　楔形板等厚干涉。两块平板一端接触形成空气楔，楔角 $\\alpha$（图中已放大）；距交棱 $x$ 处膜厚 $d(x)=x\\alpha$。上表面反射（玻璃→空气）无半波损失，下表面反射（空气→玻璃）有半波损失，所以交棱处（$d=0$）是暗纹；条纹平行于交棱且等间距，间距 $l=\\lambda_0/(2\\alpha)$。*'
s=s.replace(anchor,block,1)
s=s.replace('（图 8-6 左）','（图 8-5）',1)
io.open(p,'w',encoding='utf-8').write(s)
print('inserted, left-refs fixed')
