# -*- utf-8 -*-
import io

p = r"E:\快速传输\839-波动光学与激光原理\scripts\make_fig_freq_width.py"
s = io.open(p, encoding="utf-8").read()

s = s.replace(
    """<path d="M0,0 L10,5 L0,10 z" fill="#5f6368"/></marker>')""",
    """<path d="M0,0 L10,5 L0,10 z" fill="#5f6368"/></marker>')
parts.append('    <marker id="arB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1f3c88"/></marker>')""",
)
s = s.replace("(X0, YB, X1 + 12, YB)", "(X0, YB, X1, YB)")
s = s.replace(
    """parts.append('  <text x="%d" y="%d" font-family="%s" font-size="13" fill="#5f6368">ν（频率）</text>' % (X1 + 16, YB + 5, FONT))""",
    """parts.append('  <text x="%d" y="%d" text-anchor="end" font-family="%s" font-size="13" fill="#5f6368">ν（频率）</text>' % (X1, YB + 38, FONT))""",
)
s = s.replace(
    'marker-start="url(#arL)" marker-end="url(#arL)"/>',
    'marker-start="url(#arB)" marker-end="url(#arB)"/>',
)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
