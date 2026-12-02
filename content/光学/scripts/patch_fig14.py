# -*- utf-8 -*-
import io

p = r"E:\快速传输\839-波动光学与激光原理\figures\fig-14-baby-inversion.svg"
s = io.open(p, encoding="utf-8").read()

old_arrow = '''  <line x1="418" y1="382" x2="418" y2="350" stroke="#b06a00" stroke-width="3" marker-end="url(#ar2)"/>
  <text x="428" y="380" fill="#b06a00" font-size="12">泵浦：不停往上搬</text>'''
new_arrow = '''  <text x="536" y="146" text-anchor="middle" fill="#b06a00" font-size="12">泵浦：不停把粒子往上搬</text>
  <line x1="536" y1="190" x2="536" y2="160" stroke="#b06a00" stroke-width="3" marker-end="url(#ar2)"/>'''
assert old_arrow in s
s = s.replace(old_arrow, new_arrow)

s = s.replace('<text x="40" y="482" fill="#5f6368" font-size="12">',
              '<text x="40" y="478" fill="#5f6368" font-size="12">')
s = s.replace('<text x="40" y="458" fill="#1c1c1e" font-size="12">',
              '<text x="40" y="454" fill="#1c1c1e" font-size="12">')
s = s.replace('<text x="40" y="432" fill="#b06a00" font-size="13.5" font-weight="700">',
              '<text x="40" y="430" fill="#b06a00" font-size="13.5" font-weight="700">')
io.open(p, "w", encoding="utf-8").write(s)
print("patched")
print([l for l in s.split("\n") if "泵浦" in l or "y=\"478\"" in l])
