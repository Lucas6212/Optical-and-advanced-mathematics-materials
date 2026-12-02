import math, io, os

FONT = "'Microsoft YaHei','PingFang SC',SimSun,sans-serif"

def curve(a, top, h, vals=None, blur=0.0):
    pts = []
    for i in range(121):
        X = -10 + 20*i/120
        u = math.pi*a*X
        env = 1.0 if abs(u) < 1e-9 else (math.sin(u)/u)**2
        I = env*(math.cos(math.pi*X)**2)
        if blur:
            I = blur + (1-blur)*I
        px = 80 + (620-80)*i/120
        py = top + h - I*h
        pts.append(f"{px:.1f},{py:.1f}")
    return "M " + " L ".join(pts)

def env_curve(a, top, h):
    pts = []
    for i in range(121):
        X = -10 + 20*i/120
        u = math.pi*a*X
        env = 1.0 if abs(u) < 1e-9 else (math.sin(u)/u)**2
        px = 80 + (620-80)*i/120
        py = top + h - env*h
        pts.append(f"{px:.1f},{py:.1f}")
    return "M " + " L ".join(pts)

slit = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 480" width="700" height="480" font-family="{FONT}">
  <rect width="100%" height="100%" fill="#ffffff"/>
  <text x="350" y="26" text-anchor="middle" font-size="14" fill="#1c1c1e">狭缝加宽：包络变窄、条纹变少、对比度下降</text>

  <!-- 上：a 小 -->
  <text x="80" y="58" font-size="12.5" fill="#1c1c1e">① 缝窄（a 小）：衍射包络宽，能看到很多条干涉条纹</text>
  <line x1="80" y1="170" x2="620" y2="170" stroke="#5f6368" stroke-width="1"/>
  <line x1="80" y1="70" x2="80" y2="170" stroke="#5f6368" stroke-width="1"/>
  <text x="70" y="170" text-anchor="end" font-size="11" fill="#5f6368">0</text>
  <text x="66" y="104" text-anchor="end" font-size="11" fill="#5f6368">I</text>
  <path d="{env_curve(0.18, 70, 100)}" fill="none" stroke="#8E9AC0" stroke-width="1.4" stroke-dasharray="6 4"/>
  <path d="{curve(0.18, 70, 100)}" fill="none" stroke="#1f3c88" stroke-width="1.6"/>
  <text x="612" y="66" text-anchor="end" font-size="10.5" fill="#8E9AC0">虚线：单缝包络</text>

  <!-- 下：a 大 -->
  <text x="80" y="288" font-size="12.5" fill="#1c1c1e">② 缝宽（a 大）：包络变窄，只剩中央几条；暗处也填亮，对比度下降</text>
  <line x1="80" y1="400" x2="620" y2="400" stroke="#5f6368" stroke-width="1"/>
  <line x1="80" y1="300" x2="80" y2="400" stroke="#5f6368" stroke-width="1"/>
  <text x="70" y="400" text-anchor="end" font-size="11" fill="#5f6368">0</text>
  <text x="66" y="334" text-anchor="end" font-size="11" fill="#5f6368">I</text>
  <path d="{env_curve(1.1, 300, 100)}" fill="none" stroke="#8E9AC0" stroke-width="1.4" stroke-dasharray="6 4"/>
  <path d="{curve(1.1, 300, 100, 0.0, 0.12)}" fill="none" stroke="#a8322b" stroke-width="1.6"/>
  <text x="612" y="296" text-anchor="end" font-size="10.5" fill="#8E9AC0">虚线：单缝包络</text>
  <text x="612" y="380" text-anchor="end" font-size="10.5" fill="#a8322b">暗处不黑</text>

  <line x1="80" y1="438" x2="620" y2="438" stroke="#9aa3b2" stroke-width="1" marker-start="url(#x)" marker-end="url(#x)"/>
  <defs><marker id="x" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#9aa3b2"/></marker></defs>
  <text x="350" y="432" text-anchor="middle" font-size="12" fill="#5f6368">屏上位置 x</text>
  <text x="350" y="466" text-anchor="middle" font-size="11.5" fill="#1c1c1e">缝宽 a 越大 → 包络约 λ/a 越窄、可容纳条纹约 2d/a 越少；同时空间相干性下降，暗处被填亮</text>
</svg>
'''

glass = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 420" width="700" height="420" font-family="{FONT}">
  <rect width="100%" height="100%" fill="#ffffff"/>
  <text x="350" y="26" text-anchor="middle" font-size="14" fill="#1c1c1e">介质片插入：一路光程多走 (n−1)t，条纹整体向贴片一侧平移</text>

  <!-- 入射光 -->
  <line x1="110" y1="150" x2="205" y2="150" stroke="#1f3c88" stroke-width="1.6" marker-end="url(#g1)"/>
  <line x1="110" y1="250" x2="270" y2="250" stroke="#1f3c88" stroke-width="1.6" marker-end="url(#g1)"/>
  <defs><marker id="g1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1f3c88"/></marker></defs>

  <!-- 双缝板 -->
  <line x1="280" y1="80" x2="280" y2="140" stroke="#8d6e63" stroke-width="5"/>
  <line x1="280" y1="160" x2="280" y2="240" stroke="#8d6e63" stroke-width="5"/>
  <line x1="280" y1="260" x2="280" y2="330" stroke="#8d6e63" stroke-width="5"/>
  <text x="272" y="146" text-anchor="end" font-size="13" font-style="italic" fill="#5f6368">S₁</text>
  <text x="272" y="246" text-anchor="end" font-size="13" font-style="italic" fill="#5f6368">S₂</text>

  <!-- 玻璃片 -->
  <rect x="205" y="128" width="42" height="44" fill="rgba(126,151,242,0.28)" stroke="#3E5FE0" stroke-width="1.4"/>
  <text x="226" y="120" text-anchor="middle" font-size="11.5" fill="#3E5FE0">玻璃片 n</text>
  <line x1="205" y1="184" x2="247" y2="184" stroke="#3E5FE0" stroke-width="1" marker-start="url(#g1b)" marker-end="url(#g1b)"/>
  <defs><marker id="g1b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3E5FE0"/></marker></defs>
  <text x="226" y="199" text-anchor="middle" font-size="12" font-style="italic" fill="#3E5FE0">t</text>
  <text x="100" y="110" font-size="11.5" fill="#3E5FE0">这一路多走 (n−1)t</text>

  <!-- 出射光 -->
  <line x1="247" y1="150" x2="600" y2="150" stroke="#1f3c88" stroke-width="1.2"/>
  <line x1="280" y1="250" x2="600" y2="150" stroke="#1f3c88" stroke-width="1.2"/>

  <!-- 屏 -->
  <line x1="600" y1="70" x2="600" y2="360" stroke="#5f6368" stroke-width="2"/>
  <text x="600" y="62" text-anchor="middle" font-size="12" fill="#5f6368">屏</text>

  <!-- 原条纹（灰） -->
  <g stroke="#9aa3b2" stroke-width="1">
    <line x1="586" y1="200" x2="614" y2="200"/>
    <line x1="586" y1="220" x2="614" y2="220"/>
    <line x1="586" y1="240" x2="614" y2="240"/>
    <line x1="586" y1="260" x2="614" y2="260"/>
    <line x1="586" y1="280" x2="614" y2="280"/>
  </g>
  <text x="620" y="244" font-size="10.5" fill="#9aa3b2">原条纹</text>

  <!-- 新条纹（红，向 S1 一侧上移） -->
  <g stroke="#a8322b" stroke-width="1.6">
    <line x1="586" y1="160" x2="614" y2="160"/>
    <line x1="586" y1="180" x2="614" y2="180"/>
    <line x1="586" y1="200" x2="614" y2="200"/>
    <line x1="586" y1="220" x2="614" y2="220"/>
    <line x1="586" y1="240" x2="614" y2="240"/>
  </g>
  <text x="620" y="176" font-size="10.5" fill="#a8322b">新条纹</text>

  <!-- 平移箭头 -->
  <line x1="566" y1="244" x2="566" y2="164" stroke="#a8322b" stroke-width="1.6" marker-end="url(#g1r)"/>
  <defs><marker id="g1r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#a8322b"/></marker></defs>
  <text x="556" y="208" text-anchor="end" font-size="11.5" fill="#a8322b">向 S₁ 一侧</text>
  <text x="556" y="224" text-anchor="end" font-size="11.5" fill="#a8322b">移 NΔx</text>

  <text x="350" y="384" text-anchor="middle" font-size="12" fill="#1c1c1e">光程差改变 (n−1)t ⇒ 条纹移动条数 N=(n−1)t/λ₀；条纹朝“光程被加长的那一路”一侧移动</text>
  <text x="350" y="404" text-anchor="middle" font-size="11" fill="#8E9AC0">图中把平移量放大画了（实际 N 由片的厚度和折射率决定）</text>
</svg>
'''

os.makedirs('figures', exist_ok=True)
with open('figures/fig-07-glass-plate.svg','w',encoding='utf-8') as f:
    f.write(glass)
with open('figures/fig-07-slit-width.svg','w',encoding='utf-8') as f:
    f.write(slit)
print('written')
