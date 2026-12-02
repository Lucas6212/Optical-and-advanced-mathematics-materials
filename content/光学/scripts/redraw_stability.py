import io

svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 540" width="700" height="540">
  <rect x="0" y="0" width="700" height="540" rx="16" fill="#FFFFFF"/>
  <text x="30" y="40" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="20" font-weight="bold" fill="#b06a00">稳定图：只有 0 ≤ g₁g₂ ≤ 1 的区域里腔才稳定</text>
  <text x="30" y="66" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="13" fill="#5f6368">金线 g₁g₂ = 1 与两条坐标轴是临界边界；浅蓝区（第一、第三象限）是稳定区，落在边界上的点属临界腔</text>

  <line x1="90" y1="285" x2="645" y2="285" stroke="#5f6368" stroke-width="1.6"/>
  <line x1="360" y1="90" x2="360" y2="480" stroke="#5f6368" stroke-width="1.6"/>

  <line x1="210" y1="285" x2="210" y2="292" stroke="#5f6368" stroke-width="1.4"/>
  <line x1="510" y1="285" x2="510" y2="292" stroke="#5f6368" stroke-width="1.4"/>
  <line x1="353" y1="135" x2="360" y2="135" stroke="#5f6368" stroke-width="1.4"/>
  <line x1="353" y1="435" x2="360" y2="435" stroke="#5f6368" stroke-width="1.4"/>
  <text x="210" y="306" text-anchor="middle" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12.5" fill="#1c1c1e">−1</text>
  <text x="510" y="306" text-anchor="middle" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12.5" fill="#1c1c1e">1</text>
  <text x="348" y="139" text-anchor="end" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12.5" fill="#1c1c1e">1</text>
  <text x="348" y="439" text-anchor="end" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12.5" fill="#1c1c1e">−1</text>
  <text x="652" y="290" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="15" fill="#1f3c88">g₁</text>
  <text x="370" y="86" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="15" fill="#1f3c88">g₂</text>

  <path d="M360,285 L552,285 L552,167.8 L540,160 L525,148.6 L510,135 L495,118.3 L484.5,104.3 L477.2,93 L360,93 Z" fill="#1f3c88" fill-opacity="0.22"/>
  <path d="M360,285 L168,285 L168,402.2 L180,410 L195,421.4 L210,435 L225,451.7 L235.5,465.7 L242.8,477 L360,477 Z" fill="#1f3c88" fill-opacity="0.22"/>

  <polyline points="552,167.8 540,160 525,148.6 510,135 495,118.3 484.5,104.3 477.2,93" fill="none" stroke="#b06a00" stroke-width="2.4"/>
  <polyline points="168,402.2 180,410 195,421.4 210,435 225,451.7 235.5,465.7 242.8,477" fill="none" stroke="#b06a00" stroke-width="2.4"/>

  <line x1="552" y1="285" x2="552" y2="167.8" stroke="#c9cdd6" stroke-width="1.4" stroke-dasharray="5 4"/>
  <line x1="360" y1="93" x2="477.2" y2="93" stroke="#c9cdd6" stroke-width="1.4" stroke-dasharray="5 4"/>
  <line x1="168" y1="285" x2="168" y2="402.2" stroke="#c9cdd6" stroke-width="1.4" stroke-dasharray="5 4"/>
  <line x1="360" y1="477" x2="242.8" y2="477" stroke="#c9cdd6" stroke-width="1.4" stroke-dasharray="5 4"/>

  <text x="452" y="152" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="14" fill="#b06a00">稳定区</text>
  <text x="295" y="442" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="14" fill="#b06a00">稳定区</text>
  <text x="566" y="112" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12" fill="#5f6368">非稳区 g₁g₂ &gt; 1</text>
  <text x="108" y="146" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12" fill="#5f6368">非稳区 g₁g₂ &lt; 0</text>
  <text x="500" y="424" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12" fill="#5f6368">非稳区 g₁g₂ &lt; 0</text>
  <text x="96" y="470" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12" fill="#5f6368">非稳区 g₁g₂ &gt; 1</text>

  <circle cx="360" cy="285" r="5.5" fill="#1f3c88"/>
  <circle cx="510" cy="135" r="5.5" fill="#1f3c88"/>
  <circle cx="210" cy="435" r="5.5" fill="#1f3c88"/>
  <text x="368" y="272" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12" font-weight="bold" fill="#1f3c88">①</text>
  <text x="517" y="130" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12" font-weight="bold" fill="#1f3c88">②</text>
  <text x="194" y="456" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12" font-weight="bold" fill="#1f3c88">③</text>

  <text x="30" y="500" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="11.5" fill="#5f6368">图只画到 |g| ≈ 1.28：稳定区实际沿两条轴无限延伸，灰虚线是作图截断，不是边界</text>
  <text x="30" y="522" font-family="'Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="11.5" fill="#1f3c88">蓝点 = 临界腔　① (0,0) 对称共焦腔　② (1,1) 平行平面腔　③ (−1,−1) 对称共心腔</text>
</svg>
'''
p = 'E:/快速传输/839-波动光学与激光原理/figures/fig-16-baby-01.svg'
io.open(p, 'w', encoding='utf-8').write(svg)
print('written', len(svg))
