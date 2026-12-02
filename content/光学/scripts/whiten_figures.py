# -*- utf-8 -*-
import io, os, re, shutil, xml.etree.ElementTree as ET

P = r"E:\快速传输\839-波动光学与激光原理"
FIG = os.path.join(P, "figures")
BAK = os.path.join(P, "scripts", "_backup8", "figures_dark")

MAP = {
    "#15233b": "#1c1c1e",
    "#1e2d4a": "#f1f4fa",
    "#24365a": "#e8edf7",
    "#7e97f2": "#1f3c88",
    "#3e5fe0": "#1f3c88",
    "#6f8ef2": "#1f3c88",
    "#e9c46a": "#b06a00",
    "#8e9ac0": "#5f6368",
    "#c7cfe2": "#1c1c1e",
    "#5ec8c8": "#0f766e",
    "#ffffff": "#1c1c1e",
}

def convert(s):
    m = re.search(r'viewBox="0 0 (\d+(?:\.\d+)?) (\d+(?:\.\d+)?)"', s)
    if m:
        W, H = m.group(1), m.group(2)
        pat_bg = re.compile(r'(<rect[^>]*?width="%s"[^>]*?height="%s"[^>]*?fill=")(#[0-9A-Fa-f]{6})(")' % (W, H))
        s = pat_bg.sub(r"\1@@BG@@\3", s, count=1)
    if "@@BG@@" not in s:
        pat100 = re.compile(r'(<rect[^>]*?width="100%"[^>]*?height="100%"[^>]*?fill=")(#[0-9A-Fa-f]{6})(")')
        s = pat100.sub(r"\1@@BG@@\3", s, count=1)

    def rep(mm):
        return mm.group(1) + MAP.get(mm.group(2).lower(), mm.group(2)) + mm.group(3)

    s = re.sub(r'(fill=")(#[0-9A-Fa-f]{6})(")', rep, s)
    s = re.sub(r'(stroke=")(#[0-9A-Fa-f]{6})(")', rep, s)
    s = re.sub(r'(stop-color=")(#[0-9A-Fa-f]{6})(")', rep, s)
    return s.replace("@@BG@@", "#FFFFFF")

files = [f for f in sorted(os.listdir(BAK)) if f.endswith(".svg")]
done, bad = 0, []
for f in files:
    src = os.path.join(BAK, f)
    dst = os.path.join(FIG, f)
    s = io.open(src, encoding="utf-8").read()
    assert "#15233b" in s.lower() or "#15233B" in s, f
    new = convert(s)
    try:
        ET.fromstring(new)
    except Exception as e:
        bad.append((f, str(e)[:60]))
        continue
    io.open(dst, "w", encoding="utf-8", newline="\n").write(new)
    done += 1
print("converted:", done, "of", len(files), "bad:", bad)
