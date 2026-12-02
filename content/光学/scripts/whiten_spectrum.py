# -*- utf-8 -*-
import io, os, re, shutil, xml.etree.ElementTree as ET

P = r"E:\快速传输\839-波动光学与激光原理"
f = os.path.join(P, "figures", "fig-spectrum-full.svg")
s = io.open(f, encoding="utf-8").read()

MAP = {"#15233b": "#1c1c1e", "#1e2d4a": "#f1f4fa", "#24365a": "#e8edf7",
       "#7e97f2": "#1f3c88", "#3e5fe0": "#1f3c88", "#6f8ef2": "#1f3c88",
       "#e9c46a": "#b06a00", "#8e9ac0": "#5f6368", "#c7cfe2": "#1c1c1e",
       "#5ec8c8": "#0f766e", "#ffffff": "#1c1c1e"}

old = '<rect width="100%" height="100%" fill="#15233B"/>'
assert s.count(old) == 1
s = s.replace(old, '<rect width="100%" height="100%" fill="@@BG@@"/>')


def rep(m):
    key = "#" + m.group(2).lower()
    return m.group(1) + MAP.get(key, m.group(2)) + m.group(3)


s = re.sub(r'(fill=")(#[0-9A-Fa-f]{6})(")', rep, s)
s = re.sub(r'(stroke=")(#[0-9A-Fa-f]{6})(")', rep, s)
s = re.sub(r'(stop-color=")(#[0-9A-Fa-f]{6})(")', rep, s)
s = s.replace("@@BG@@", "#FFFFFF")
ET.fromstring(s)
shutil.copyfile(f, os.path.join(P, "scripts", "_backup8", "figures_dark", os.path.basename(f)))
io.open(f, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
