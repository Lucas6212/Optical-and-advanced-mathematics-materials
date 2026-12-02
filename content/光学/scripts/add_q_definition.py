# -*- coding: utf-8 -*-
import io, json, shutil, re

P16 = r"E:\快速传输\839-波动光学与激光原理\16-光学谐振腔-保姆级版.md"
P19 = r"E:\快速传输\839-波动光学与激光原理\19-附录-公式速查与模拟卷.md"
BK16 = r"E:\快速传输\839-波动光学与激光原理\scripts\_backup36_1.md"
BK19 = r"E:\快速传输\839-波动光学与激光原理\scripts\_backup36_2.md"
REG = r"E:\快速传输\839-波动光学与激光原理\scripts\_defs\registry.json"

shutil.copyfile(P16, BK16)
shutil.copyfile(P19, BK19)
print("备份:", BK16, "|", BK19)

# ---------- 1. 符号改名 tau_R -> tau_p ----------
for p, tag in ((P16, "16"), (P19, "19")):
    s = io.open(p, encoding="utf-8").read()
    n = s.count("\\tau_R")
    s = s.replace("\\tau_R", "\\tau_p").replace('念"tau R"', '念"tau p"')
    assert "\\tau_R" not in s
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)
    print(tag, "章改名:", n, "处; 残留 tau R 文本:", s.count("tau R"))

# ---------- 2. 品质因数：段落改写 + 定义 callout ----------
s = io.open(P16, encoding="utf-8").read()
old_par = ('**品质因数 $Q$**（$Q$ 来自 quality，品质）：定义为 $Q=2\\pi\\nu\\,\\tau_p$'
           '（$\\nu$ 是频率）。$\\delta$ 越小、腔越长，$Q$ 越高，腔内光场越强——'
           '这是"细长腔更容易出激光"的定量解释。')
assert s.count(old_par) == 1, s.count(old_par)

new_par = ('**品质因数 $Q$**（$Q$ 来自 quality，品质）换了个问法：不问"能存多久"，问"存得好不好"。'
           '$Q$ 越高，说明每个来回损失的那点光相对于腔里存着的能量越小；'
           '$\\delta$ 越小、腔越长，$Q$ 越高，腔内光场越强——这是"细长腔更容易出激光"的定量解释。')

callout = ('\n'.join([
    '> [!info] 定义：品质因数（Q factor）',
    '> 衡量腔"存光本领"的无量纲参数：腔内储存的光能与每弧度损失的能量之比，'
    '$Q=2\\pi\\nu\\,\\tau_p=\\dfrac{2\\pi L\'}{\\lambda\\delta}$'
    '（$\\nu$ 为频率、$\\tau_p$ 为光子寿命、$\\delta$ 为单程损耗率）。'
    '等价地 $Q=\\dfrac{\\nu}{\\Delta\\nu}$（$\\Delta\\nu$ 为该模的谱线宽度），'
    '故 $Q$ 越高，损耗相对越小、谱线越窄。',
]))

s = s.replace(old_par, new_par + "\n\n" + callout)
io.open(P16, "w", encoding="utf-8", newline="\n").write(s)
print("品质因数 callout 已插入")

# ---------- 3. registry 增条目 ----------
reg = json.load(io.open(REG, encoding="utf-8"))
assert "品质因数" not in reg
reg["品质因数"] = "16-光学谐振腔-保姆级版.md"
new_txt = json.dumps(reg, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
io.open(REG, "w", encoding="utf-8", newline="\n").write(new_txt)
print("registry 条数:", len(reg))

# ---------- 复核 ----------
s = io.open(P16, encoding="utf-8").read()
bad = [i for i, ch in enumerate(s) if ord(ch) < 32 and ch not in "\n\t"]
print("控制字符:", len(bad))
print("tau_p 次数:", s.count("\\tau_p"), "| tau_R 残留:", s.count("\\tau_R"))
print("定义块数:", len(re.findall(r"\[!info\] [^：]*定义[^：]*：", s)))
