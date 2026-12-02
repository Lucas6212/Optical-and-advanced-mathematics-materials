# -*- utf-8 -*-
import io, os, json, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup7")
os.makedirs(BAK, exist_ok=True)

f11 = os.path.join(P, "11-夫琅禾费衍射-保姆级版.md")
f14 = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
f15 = os.path.join(P, "15-光线矩阵与高斯光束-保姆级版.md")
doc = os.path.join(P, "术语与符号统一-修订说明.md")


def lines(path):
    return io.open(path, encoding="utf-8").read().split("\n")


def write(path, L, tag):
    shutil.copyfile(path, os.path.join(BAK, os.path.basename(path) + "." + tag))
    io.open(path, "w", encoding="utf-8", newline="\n").write("\n".join(L))


# ---------- 11 章：插入定义框 ----------
L = lines(f11)
k = next(i for i, s in enumerate(L) if "$R=\\dfrac{D}{1.22\\lambda}$" in s)
assert "11.7.1" not in L[k], "wrong insertion anchor"
block = [
 "> [!info] 定义：衍射极限（diffraction limit）",
 "> 波穿过有限大小的孔径（口径 $D$）时必然发散，焦面上得不到理想的点；最小可及尺寸只由波长 $\\lambda$ 与口径 $D$ 决定，这个下限叫**衍射极限**。常用量法：圆孔焦斑角半径 $\\theta_{\\min}=1.22\\lambda/D$（屏上半径 $1.22\\lambda f/D$）、单缝中央明纹半角 $\\lambda/a$、高斯光束 $w_0\\theta_0=\\lambda/\\pi$。",
 "> - **它是几何光学失效的下限**：放大率、像素数、算法都只是把已经模糊的像再放大，不能把 $\\theta<\\theta_{\\min}$ 的两个点分开。",
 "> - **怎么破**：只有两条路——缩短 $\\lambda$、增大 $D$（或增大 NA）。望远镜越造越大、光刻机把波长越做越短，根子都在这条。",
 "> - 14 章激光束最小发散角 $\\theta\\approx\\lambda/D$、15.6 节 $w_0\\theta_0=\\lambda/\\pi$ 都是本条的写法（系数差 1.22，源于孔形与光场分布不同），不再重复定义。",
 "",
]
L[k + 2:k + 2] = block
write(f11, L, "bak7b")

# ---------- 14 章：括注改为指向 11.7 ----------
L = lines(f14)
k = next(i for i, s in enumerate(L) if s.startswith("**方向性的数字**"))
L[k] = ("**方向性的数字**：激光束最小发散角受**衍射极限**限制（定义见 11.7）：光穿过有限大小的口径必然\"拐弯\"散开，最小发散角约 $\\lambda/D$。公式是")
write(f14, L, "bak7b")

# ---------- 15 章 ----------
L = lines(f15)
k = next(i for i, s in enumerate(L) if "是衍射极限。" in s)
assert L[k].count("是衍射极限。") == 1
L[k] = L[k].replace("是衍射极限。", "是衍射极限（见 11.7 定义）的高斯光束写法。")

k2 = next(i for i, s in enumerate(L) if s.startswith("也就是说，**哪怕镜片完美"))
note = [
 "**这就是 11.7 定义的衍射极限**：$\\lambda$ 与 $D$ 一定，焦斑尺寸就有下限 $2.44\\lambda f/D$，再好的镜片也只能逼近它。15.6.4 节会看到，高斯光束的 $w_0\\theta_0=\\lambda/\\pi$ 是同一约束在另一种光场分布下的写法——系数不同，量级相同。",
 "",
]
L[k2 + 2:k2 + 2] = note
write(f15, L, "bak7b")

# ---------- registry ----------
rp = os.path.join(P, "scripts", "_defs", "registry.json")
shutil.copyfile(rp, rp + ".bak7")
d = json.load(io.open(rp, encoding="utf-8"))
d["衍射极限"] = "11-夫琅禾费衍射-保姆级版.md"
io.open(rp, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1))

# ---------- 修订说明 ----------
s = io.open(doc, encoding="utf-8").read()
old_row = "| 11 | 7 | 单缝衍射、中央明纹半角宽度、艾里斑、缺级（missing order）、多缝干涉因子、瑞利判据、衍射反比律 |"
assert s.count(old_row) == 1
s = s.replace(old_row, "| 11 | 8 | 单缝衍射、中央明纹半角宽度、艾里斑、缺级（missing order）、多缝干涉因子、瑞利判据、衍射反比律、衍射极限 |")

anchor = "，$\\Delta\\delta$、$\\Delta\\lambda$ 不变。"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n"
 "- **补定义：衍射极限（2026-11-21）**：全书原只有三处零散提及（11.7 一句“放大率不能突破”、14.1.3 括注 $\\lambda/D$、15.6 的 $w_0\\theta_0=\\lambda/\\pi$），无定义框。在 11.7 分辨本领公式后补“定义：衍射极限”，写清“有限口径必然发散、最小尺寸只由 $\\lambda$ 与 $D$ 定”，并给三种量法（$1.22\\lambda/D$、$\\lambda/a$、$\\lambda/\\pi w_0$）与两条突破途径；14.1.3 括注改为“定义见 11.7”，15.6.1 补一句“这就是 11.7 的衍射极限”。全书定义数 161→162。")

io.open(doc, "w", encoding="utf-8", newline="\n").write(s)
print("done")
