import io
p = '08-分振幅干涉与光学薄膜-保姆级版.md'
s = io.open(p, encoding='utf-8').read()
for a,b in [('图 8-6','图 8-7'),('图 8-5','图 8-6'),('图 8-4','图 8-5')]:
    n = s.count(a); s = s.replace(a,b); print(a,'->',b,n)
anchor = '所以等倾干涉图样是一组同心圆环，**每一条圆环对应一个确定的倾角**。'
assert anchor in s
block = anchor + '\n\n![[fig-08-etalon-source.png|640]]\n\n*图 8-4　等倾干涉的完整光路与图样：扩展光源上不同点（S₁、S₂）发出的光经平行平板后，同一倾角的光被透镜会聚到焦面同一圆周上，形成同心圆环；右下为条纹仿真。来源：[p5.itc.cn 图片](http://p5.itc.cn/q_70/images03/20200619/6bada9ad66d34e4da70947fae4708db2.png)。*'
s = s.replace(anchor, block, 1)
io.open(p,'w',encoding='utf-8').write(s)
print('inserted')
