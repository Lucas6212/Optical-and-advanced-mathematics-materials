import io
p = 'E:/快速传输/839-波动光学与激光原理/figures/fig-16-baby-bowl.svg'
t = io.open(p, encoding='utf-8').read()
reps = [
 # ② 弯得更明显、束腰更收
 ('<path d="M115,275 Q103,325 115,375" fill="none" stroke="#b06a00" stroke-width="6"/>',
  '<path d="M115,275 Q100,325 115,375" fill="none" stroke="#b06a00" stroke-width="7"/>'),
 ('<path d="M585,275 Q597,325 585,375" fill="none" stroke="#b06a00" stroke-width="6"/>',
  '<path d="M585,275 Q600,325 585,375" fill="none" stroke="#b06a00" stroke-width="7"/>'),
 ('<path d="M118,298 Q350,317 582,298" fill="none" stroke="#1f3c88" stroke-width="1.8"/>',
  '<path d="M118,292 Q350,320 582,292" fill="none" stroke="#1f3c88" stroke-width="1.8"/>'),
 ('<path d="M118,352 Q350,333 582,352" fill="none" stroke="#1f3c88" stroke-width="1.8"/>',
  '<path d="M118,358 Q350,330 582,358" fill="none" stroke="#1f3c88" stroke-width="1.8"/>'),
 # ③ 交叉点标签下移，避开光路
 ('<text x="350" y="502" text-anchor="middle"', '<text x="350" y="540" text-anchor="middle"'),
]
for a, b in reps:
    n = t.count(a)
    assert n == 1, (a[:40], n)
    t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)
print('tuned')
