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
dark_dark, light_white = [], []
for fn in sorted(os.listdir(FIG)):
    if not fn.endswith(".svg"):
        continue
    s = io.open(os.path.join(FIG, fn), encoding="utf-8").read()
    stack = []
    for m in TOK.finditer(s):
        if m.group(1) is not None:
            a = m.group(1)
            fm = re.search(r'fill="(#[0-9A-Fa-f]{6})"', a)
            if not fm or '"%' in a:
                continue
            nums = {}
            for k in ("x", "y", "width", "height"):
                mm = re.search(k + r'="([\d.]+)"', a)
                nums[k] = float(mm.group(1)) if mm else 0.0
            op = 1.0
            for k in ("opacity", "fill-opacity"):
                mm = re.search(k + r'="([\d.]+)"', a)
                if mm:
                    op *= float(mm.group(1))
            c = rgb(fm.group(1))
            if c:
                stack.append((nums["x"], nums["y"], nums["width"], nums["height"], c, op))
        else:
            a, t = m.group(2), m.group(3).strip()
            if not t:
                continue
            fm = re.search(r'fill="(#[0-9A-Fa-f]{6})"', a)
            xm = re.search(r'x="([\d.]+)"', a)
            ym = re.search(r'y="([\d.]+)"', a)
            if not (fm and xm and ym):
                continue
            tc = rgb(fm.group(1))
            if not tc:
                continue
            x, y = float(xm.group(1)), float(ym.group(1))
            base = [255.0, 255.0, 255.0]
            for (rx, ry, rw, rh, rc, ra) in stack:
                if rw > 0 and rh > 0 and rx <= x <= rx + rw and ry <= y - 4 <= ry + rh:
                    base = [b * (1 - ra) + cc * ra for b, cc in zip(base, rc)]
            bgL, TL = lum(base), lum(tc)
            if bgL < 0.50 and TL < 0.50:
                dark_dark.append((fn, t[:16]))
            elif bgL > 0.75 and TL > 0.88:
                light_white.append((fn, t[:16]))

print("dark-on-dark:", len(dark_dark), " light-on-white:", len(light_white))
for b in (dark_dark + light_white)[:8]:
    print(" ", b)
