import io
p = 'E:/快速传输/839-波动光学与激光原理/scripts/make_cavtypes.py'
t = io.open(p, encoding='utf-8').read()
reps = [
 ("(418, '平凹腔', 'flat', 'arc',", "(418, '平凹腔', 'flat', 'weak',"),
 ("(514, '半共心腔', 'flat', 'arc',", "(514, '半共心腔', 'flat', 'strong',"),
 ("        q = 208 if kind == 'arc' else 196\n", ""),
 ("            ctrl = x - (14 if kind == 'arc' else 26)", "            ctrl = x - DEPTH[kind]"),
 ("            ctrl = x + (14 if kind == 'arc' else 26)", "            ctrl = x + DEPTH[kind]"),
 ("rows = [", "DEPTH = {'weak': 9, 'arc': 14, 'strong': 20, 'deep': 34}\n\nrows = ["),
 ("     ['R₁ = ∞，R₂ = 2L', 'g₁ = 1，g₂ = 0.5', 'g₁g₂ = 0.5 → 稳定'], None),",
  "     ['R₁ = ∞，R₂ = 2L', 'g₁ = 1，g₂ = 0.5', 'g₁g₂ = 0.5 → 稳定'], 'C₂ 在左侧腔外'),"),
 ("    elif name == '半共心腔':", "    elif name == '平凹腔':\n        parts.append('  <text x=\"236\" y=\"%d\" font-family=\"%s\" font-size=\"10.5\" fill=\"#5f6368\">%s</text>' % (yc + 21, F, note))\n    elif name == '半共心腔':"),
]
for a, b in reps:
    n = t.count(a)
    assert n >= 1, (a[:40], n)
    t = t.replace(a, b, 1)
io.open(p, 'w', encoding='utf-8').write(t)
print('patched')
