# -*- utf-8 -*-
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"
FIG = os.path.join(P, "figures")


def rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    try:
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return None


def lum(c):
    r, g, b = (v / 255.0 for v in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


TOK = re.compile(r"<rect([^>]*)/>|<text([^>]*)>([^<]*)</text>")
total = 0
for round_no in range(3):
    edits_round = 0
    for fn in sorted(os.listdir(FIG)):
        if not fn.endswith(".svg"):
            continue
        path = os.path.join(FIG, fn)
        s = io.open(path, encoding="utf-8").read()
        stack = []  # (x,y,w,h,rgb,a)
        edits = []
        for m in TOK.finditer(s):
            if m.group(1) is not None:
                a_str = m.group(1)
                fm = re.search(r'fill="(#[0-9A-Fa-f]{6})"', a_str)
                if not fm:
                    continue
                nums = {}
                for k in ("x", "y", "width", "height"):
                    mm = re.search(k + r'="([\d.]+)"', a_str)
                    nums[k] = float(mm.group(1)) if mm else 0.0
                if '"%' in a_str:
                    continue
                op = 1.0
                for k in ("opacity", "fill-opacity"):
                    mm = re.search(k + r'="([\d.]+)"', a_str)
                    if mm:
                        op *= float(mm.group(1))
                c = rgb(fm.group(1))
                if c is None:
                    continue
                stack.append((nums["x"], nums["y"], nums["width"], nums["height"], c, op))
            else:
                a_str, t = m.group(2), m.group(3).strip()
                if not t:
                    continue
                fm = re.search(r'fill="(#[0-9A-Fa-f]{6})"', a_str)
                xm = re.search(r'x="([\d.]+)"', a_str)
                ym = re.search(r'y="([\d.]+)"', a_str)
                if not (fm and xm and ym):
                    continue
                f = fm.group(1)
                tc = rgb(f)
                if tc is None:
                    continue
                x, y = float(xm.group(1)), float(ym.group(1))
                base = [255.0, 255.0, 255.0]
                for (rx, ry, rw, rh, rc, ra) in stack:
                    if rw <= 0 or rh <= 0:
                        continue
                    if rx <= x <= rx + rw and ry <= y - 4 <= ry + rh:
                        base = [b * (1 - ra) + cc * ra for b, cc in zip(base, rc)]
                bgL = lum(base)
                TL = lum(tc)
                new = None
                if bgL > 0.75 and TL > 0.80:
                    new = "#1c1c1e"
                elif bgL < 0.50 and TL < 0.50:
                    new = "#F5F7FA"
                if new and new.lower() != f.lower():
                    start, end = m.start(2), m.end(2)
                    snip = s[start:end].replace(fm.group(0), 'fill="%s"' % new, 1)
                    edits.append((start, end, snip))
                    edits_round += 1
        if edits:
            for start, end, snip in sorted(edits, reverse=True):
                s = s[:start] + snip + s[end:]
            io.open(path, "w", encoding="utf-8", newline="\n").write(s)
    total += edits_round
    print("round", round_no + 1, "edits", edits_round)
    if edits_round == 0:
        break
print("total edits", total)
