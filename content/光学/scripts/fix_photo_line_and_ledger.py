import io

# 1) 去掉照片行里多出来的 "1"
p = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()
a = '|210]] 1![[fig-16-photo-tem-grid'
b = '|210]] ![[fig-16-photo-tem-grid'
assert t.count(a) == 1
t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)
print('stray char removed')

# 2) 修订说明：编号与顺延句订正 + 新增往返图条目
p2 = 'E:/快速传输/839-波动光学与激光原理/术语与符号统一-修订说明.md'
s = io.open(p2, encoding='utf-8').read()
reps = [
 ('`fig-16-photo-tem11.jpg`，图 16-5，2026-11-25）', '`fig-16-photo-tem11.jpg`，图 16-6，2026-11-25）'),
 ('因插图在章中部，原图 16-5～16-9 顺延为图 16-6～16-10（仅图注编号，文件名未动；全书无"图 16-"跨章引用）。脚本 `scripts/insert_mode_photos.py`。',
  '编号随后因 16.2.1 插入往返图（图 16-3）整体后移一位，最终定稿为图 16-6（编号总表见"补示意图：16.2.1 腔内往返"一条）。脚本 `scripts/insert_mode_photos.py`。'),
 ('`fig-16-baby-nu-lambda.svg`，图 16-4，2026-11-25）', '`fig-16-baby-nu-lambda.svg`，图 16-5，2026-11-25）'),
 ('插在 图 16-3 图注之后、16.2.3 之前。因插图在章中部，原图 16-4～16-8 顺延为图 16-5～图 16-9（仅改图注编号，文件名未动；全书无"图 16-"跨章引用）。脚本 `scripts/insert_fig_nu_lambda.py`。',
  '插在纵模梳子图（图 16-4）图注之后、16.2.3 之前；编号后因 16.2.1 插入往返图再后移一位，最终定为图 16-5（编号总表见下一条）。脚本 `scripts/insert_fig_nu_lambda.py`。'),
]
for x, y in reps:
    n = s.count(x)
    assert n == 1, (x[:24], n)
    s = s.replace(x, y)

new = ('- **补示意图：16.2.1 腔内往返（`figures/fig-16-baby-roundtrip.svg`，图 16-3，2026-11-25）**：'
       '16.2.1 只说"往返一次，原样回来"，读者不知道"往返"在几何上到底走多远、$2kL$ 从哪来。'
       '新增 700×520 白底图：① 真实腔——两面镜之间一条去线（蓝，"去：单程 $L$"）与一条回线（红，"回：单程 $L$"），下方标腔长 $L$；'
       '② 展开图——把每次反射「翻」过去，来回拉直成直线：镜 1 在 $0$、镜 2 在 $L$、镜 1 的像在 $2L$，虚线续到 $3L,4L$，'
       '双箭头标"往返光程 $2L$，往返相位 $2kL=4\\pi L/\\lambda$"；③ 底部卡：跑满一个往返，场形状回到原样、只乘复常数 $\\gamma$，'
       '$|\\gamma|$ 管收支、$\\arg\\gamma$ 管相位。插在 16.2.1"为什么必须形状不变"之后、"$\\gamma$ 的两个任务"之前。'
       '**本章最终编号表（图 16-1～16-11）**：16-1 g 参数三情形、16-2 菲涅耳数环带、16-3 腔内往返（新）、16-4 纵模梳子、'
       '16-5 频率轴／波长轴（新）、16-6 三张横模照片（新）、16-7 稳定图、16-8 四种横模花样、16-9 四类损耗、'
       '16-10 菲涅耳数几何含义、16-11 模式体积。脚本 `scripts/insert_roundtrip_fig.py`；初版误编为 16-5 的次序错误由 '
       '`scripts/fix_roundtrip_number.py` 纠正。\n')
anchor = '- **补实景图：16.2.3 三张横模照片'
i = s.find(anchor)
assert i > 0
s = s[:i] + new + s[i:]
io.open(p2, 'w', encoding='utf-8').write(s)
print('ledger updated')
