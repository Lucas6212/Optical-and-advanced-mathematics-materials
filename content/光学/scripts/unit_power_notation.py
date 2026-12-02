# -*- utf-8 -*-
"""把 \\mathrm{...} 等宏里的单位商式 A/B 改成幂指数式 A\\cdot B^{-1}"""
import io, os, re, sys

ROOT = r"E:\快速传输\839-波动光学与激光原理"
MACRO = re.compile(r"\\(mathrm|text|si|unit|textrm)\{([^{}]*)\}")


def tokenize(s):
    """把单位串切成 token：符号、'^'、括号、'/''\\cdot'、'\\,'"""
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


class P:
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
            f = self.parse_term()
            if f:
                factors.extend(f)
        return factors

    def parse_term(self):
        f = self.parse_factor()
        res = list(f)
        while self.peek() == "/":
            self.i += 1
            g = self.parse_factor()
            for (sym, e) in g:
                res.append((sym, -e))
        return res

    def parse_factor(self):
        tok = self.peek()
        if tok == "(":
            self.i += 1
            inner = self.parse_expr(stop=")")
            self.i += 1  # skip )
            exp = 1
            if self.peek() == "^":
                self.i += 1
                exp = int(self.peek())
                self.i += 1
            return [(s, e * exp) for (s, e) in inner]
        if tok is None:
            return []
        self.i += 1
        sym = tok
        exp = 1
        if self.peek() == "^":
            self.i += 1
            nxt = self.peek()
            if nxt == "(":
                self.i += 1
                e = int(self.peek())
                self.i += 1
                if self.peek() == ")":
                    self.i += 1
            else:
                e = int(nxt)
                self.i += 1
            exp = e
        return [(sym, exp)]


def to_power(body):
    toks = tokenize(body)
    if "/" not in toks:
        return None
    factors = P(toks).parse_expr()
    out = []
    for (sym, e) in factors:
        if sym == "1":
            continue
        if sym in ("/sep/", "/"):
            continue
        if e == 1:
            out.append(sym)
        elif e == -1:
            out.append("%s^{-1}" % sym)
        else:
            out.append("%s^{%d}" % (sym, e))
    return "\\cdot ".join(out)


def run(dry=True):
    changed = []
    for f in sorted(os.listdir(ROOT)):
        if not f.endswith(".md"):
            continue
        path = os.path.join(ROOT, f)
        s = io.open(path, encoding="utf-8").read()

        def rep(m):
            body = m.group(2)
            if "/" not in body:
                return m.group(0)
            new = to_power(body)
            if new is None or new == body:
                return m.group(0)
            changed.append((f, body, new))
            return "\\%s{%s}" % (m.group(1), new)

        s2 = MACRO.sub(rep, s)
        if s2 != s and not dry:
            io.open(path, "w", encoding="utf-8", newline="\n").write(s2)
    uniq = {}
    for (f, a, b) in changed:
        uniq[(a, b)] = uniq.get((a, b), 0) + 1
    print("总替换:", len(changed), "不同写法:", len(uniq))
    for (a, b), n in sorted(uniq.items(), key=lambda x: -x[1]):
        print(n, "|", a, " -> ", b)


if __name__ == "__main__":
    run(dry=("--apply" not in sys.argv))
