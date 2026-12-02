# -*- utf-8 -*-
"""统一单位写法：商式 A/B → 幂指数式 A·B⁻¹（数学段内用 \\cdot、文本段用 ·）"""
import io, os, re, sys

ROOT = r"E:\快速传输\839-波动光学与激光原理"
MACRO = re.compile(r"\\(mathrm|text|si|unit|textrm)\{([^{}]*)\}")

SUP2NUM = {"⁰": 0, "¹": 1, "²": 2, "³": 3, "⁴": 4, "⁵": 5, "⁶": 6, "⁷": 7, "⁸": 8, "⁹": 9, "⁻": "-", "⁺": "+"}
NUM2SUP = {0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹"}

UNITS = ["kW", "MW", "GW", "mW", "kHz", "MHz", "GHz", "keV", "MeV", "kPa", "kV", "mV", "mA", "nC", "pF",
         "nF", "mH", "kg", "mg", "cm", "mm", "nm", "µm", "um", "mol", "rad", "Hz", "Pa", "sr", "eV", "lm",
         "lx", "dB", "Ω", "m", "s", "g", "J", "W", "V", "A", "C", "F", "H", "N", "S", "K", "T"]


def tokenize(s):
    out, i = [], 0
    while i < len(s):
        if s.startswith("\\cdot", i):
            out.append("/sep/")
            i += 5
        elif s.startswith("\\,", i):
            out.append("/sep/")
            i += 2
        elif s[i] in "()":
            out.append(s[i])
            i += 1
        elif s[i] == "/":
            out.append("/")
            i += 1
        elif s[i] == "^":
            out.append("^")
            i += 1
        elif s[i].isspace():
            i += 1
        else:
            j = i
            while j < len(s) and s[j] not in "()/^\\ ":
                j += 1
            out.append(s[i:j])
            i = j
    return out


class Parser:
    def __init__(self, toks):
        self.t = toks
        self.i = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def parse_expr(self, stop=None):
        factors = []
        while True:
            tok = self.peek()
            if tok is None or (stop and tok == stop):
                break
            if tok == "/sep/":
                self.i += 1
                continue
            factors.extend(self.parse_term())
        return factors

    def parse_term(self):
        res = list(self.parse_factor())
        while self.peek() == "/":
            self.i += 1
            for (sym, e) in self.parse_factor():
                res.append((sym, -e))
        return res

    def parse_factor(self):
        tok = self.peek()
        if tok == "(":
            self.i += 1
            inner = self.parse_expr(stop=")")
            self.i += 1
            exp = 1
            if self.peek() == "^":
                self.i += 1
                if self.peek() == "{":
                    self.i += 1
                exp = int(self.peek())
                self.i += 1
                if self.peek() == "}":
                    self.i += 1
            return [(s, e * exp) for (s, e) in inner]
        if tok is None:
            return []
        self.i += 1
        sym, exp = tok, 1
        if self.peek() == "^":
            self.i += 1
            nxt = self.peek()
            if nxt == "(":
                self.i += 1
                exp = int(self.peek())
                self.i += 1
                if self.peek() == ")":
                    self.i += 1
            else:
                exp = int(nxt)
                self.i += 1
        return [(sym, exp)]


def to_power_tex(body):
    toks = tokenize(body)
    if "/" not in toks:
        return None
    factors = Parser(toks).parse_expr()
    out = []
    for (sym, e) in factors:
        if sym in ("1", "/sep/", "/"):
            continue
        if e == 1:
            out.append(sym)
        elif e == -1:
            out.append(sym + "^{-1}")
        else:
            out.append("%s^{%d}" % (sym, e))
    return "\\cdot ".join(out)


def sup_to_num(s):
    e = ""
    for ch in s:
        v = SUP2NUM.get(ch)
        if v is None:
            e += ch
        else:
            e += str(v)
    return int(e) if e not in ("", "-") else 1


def num_to_sup(n):
    sign = "⁻" if n < 0 else ""
    return sign + "".join(NUM2SUP[int(d)] for d in str(abs(n)))


UNIT_RE = "|".join(sorted((re.escape(u) for u in UNITS), key=len, reverse=True))
EXP = r"(?:[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+|\\^\\{?[-\\d]+\\}?)?"
PLAIN = re.compile(r"(?<![A-Za-z0-9])((?:%s)%s(?:[/·](?:%s)%s)+)" % (UNIT_RE, EXP, UNIT_RE, EXP))


def frac_to_power_text(tok):
    parts = re.split(r"[/·\u00b7]", tok)
    if "/" not in tok:
        return None
    # 逐段解析：第一段是分子，其余是分母
    segs = []
    buf = ""
    for ch in tok:
        if ch in "/·\u00b7":
            segs.append((buf, ch))
            buf = ""
        else:
            buf += ch
    segs.append((buf, ""))
    num = segs[0][0]
    out = [num]
    for (seg, sep) in segs[1:]:
        m = re.match(r"^(.*?)([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+|\^\{?[-\d]+\}?)?$", seg)
        base, exp = m.group(1), m.group(2)
        if exp is None or exp == "":
            e = 1
        elif exp.startswith("^"):
            e = int(exp.strip("^{}"))
        else:
            e = sup_to_num(exp)
        out.append(base + num_to_sup(-e))
    return "·".join(out)


def apply(dry=True):
    macro_changes, text_changes, bad = [], 0, []
    for f in sorted(os.listdir(ROOT)):
        if not f.endswith(".md"):
            continue
        path = os.path.join(ROOT, f)
        s = io.open(path, encoding="utf-8").read()

        def rep(m):
            body = m.group(2)
            if "/" not in body:
                return m.group(0)
            new = to_power_tex(body)
            if new is None or new == body:
                return m.group(0)
            macro_changes.append((f, body, new))
            return "\\%s{%s}" % (m.group(1), new)

        s = MACRO.sub(rep, s)

        # 只在数学段之外处理纯文本单位
        pieces = re.split(r"(\$\$.*?\$\$|\$[^$\n]*\$)", s, flags=re.S)
        for idx in range(0, len(pieces), 2):
            def rep2(m):
                tok = m.group(0)
                new = frac_to_power_text(tok)
                if new and new != tok:
                    bad.append((f, tok, new))
                return new or tok
            pieces[idx] = PLAIN.sub(rep2, pieces[idx])
        s2 = "".join(pieces)
        if s2 != s and not dry:
            io.open(path, "w", encoding="utf-8", newline="\n").write(s2)

    print("数学宏替换:", len(macro_changes))
    print("文本单位替换:", len(bad))
    seen = {}
    for (f, a, b) in bad:
        seen[(a, b)] = seen.get((a, b), 0) + 1
    for (a, b), n in sorted(seen.items(), key=lambda x: -x[1]):
        print(n, "|", a, "->", b)


if __name__ == "__main__":
    apply(dry=("--apply" not in sys.argv))
