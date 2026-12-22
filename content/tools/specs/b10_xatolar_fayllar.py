import string

FILE = "python/bonus/10-xatolar-fayllar-bonus.toml"
HEADER = "Python yo'nalishi — 10-xatolar va fayllar. Bonus masalalar (fayl o'rnida standart kirish o'qiladi)."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


TOKENS = ["5", "-12", "+7", "0", "3.14", "-0.5", ".5", "5.", "1e3", "2E-2", "abc", "12a", "a12", "--1", "1.2.3", "-",
          "inf", "nan", "007", "x"]


def calc_line(r):
    def num():
        return r.choice([str(r.randint(-50, 50)), str(r.randint(-50, 50)), "0", "abc", "1.5"])
    return f"{num()} {r.choice(['+', '-', '*', '/', '%', '/', '^'])} {num()}"


def text_block(r, n):
    out = []
    for _ in range(n):
        if r.random() < 0.25:
            out.append(r.choice(["", "   "]))
        else:
            out.append(" ".join("".join(r.choice(string.ascii_lowercase) for _ in range(r.randint(1, 7)))
                                for _ in range(r.randint(1, 6))))
    return "\n".join(out) + "\n"


def csv_block(r, n, fanlar, ismlar):
    rows = ["ism,fan,ball"] + [f"{r.choice(ismlar)},{r.choice(fanlar)},{r.randint(0, 100)}" for _ in range(n)]
    return lines(*rows)


PROBLEMS = [
    # ---------------- py-try-except ----------------
    dict(
        lesson="py-try-except", slug="py-b-son-turi", title="Butun, kasr yoki matn?", difficulty="Easy",
        statement="""
Har bir qatorda bitta so'z (bo'sh joysiz) berilgan. Uning turini aniqlang:

* `int()` uni qabul qilsa — `butun`;
* aks holda `float()` qabul qilsa — `kasr`;
* aks holda — `matn`.

`try / except ValueError` dan foydalaning. Diqqat: `isdigit()` `-5` va `+7` ni son deb bilmaydi, `float()` esa `1e3` va `inf` ni ham qabul qiladi.
""",
        input_format="Birinchi qatorda `q` (1 ≤ q ≤ 1000). Keyingi `q` qatorda bittadan so'z (1 dan 20 gacha belgi; raqamlar, harflar, `+`, `-`, `.`).",
        output_format="Har bir so'z uchun `butun`, `kasr` yoki `matn`.",
        solution="""
q = int(input())
for _ in range(q):
    s = input()
    try:
        int(s)
        print("butun")
    except ValueError:
        try:
            float(s)
            print("kasr")
        except ValueError:
            print("matn")
""",
        brute="""
q = int(input())
for _ in range(q):
    s = input()
    kind = "matn"
    try:
        float(s)
        kind = "kasr"
        int(s)
        kind = "butun"
    except ValueError:
        pass
    print(kind)
""",
        wrong=["""
q = int(input())
for _ in range(q):
    s = input()
    if s.isdigit():
        print("butun")
    elif s.replace(".", "", 1).isdigit():
        print("kasr")
    else:
        print("matn")
""", """
q = int(input())
for _ in range(q):
    s = input()
    try:
        float(s)
        print("kasr")
    except ValueError:
        print("matn")
"""],
        tests=[lines(5, "5", "3.14", "abc", "-12", "1e3"), lines(len(TOKENS), *TOKENS), lines(1, "+7"), lines(1, "inf")],
        gen=lambda r: (lambda q: lines(q, *(r.choice(TOKENS) for _ in range(q))))(r.randint(1, 20)),
    ),
    dict(
        lesson="py-try-except", slug="py-b-xavfsiz-kalkulyator", title="Xavfsiz kalkulyator", difficulty="Medium",
        statement="""
Har bir qatorda `a amal b` ko'rinishidagi ifoda berilgan. Amallar: `+`, `-`, `*`, `/` (butun bo'lish, `//`) va `%`. Natijani chiqaring, xato bo'lsa — xabarni:

* `a` yoki `b` butun son bo'lmasa — `Noto'g'ri son`;
* nolga bo'lishda (`/` va `%`) — `Nolga bo'lish mumkin emas`;
* amal noma'lum bo'lsa — `Noma'lum amal`.

Bir qatorda bir nechta xato bo'lsa, yuqoridagi tartibda birinchisi chiqariladi (avval sonlar tekshiriladi). `ValueError` va `ZeroDivisionError` ni ushlang.
""",
        input_format="Birinchi qatorda `q` (1 ≤ q ≤ 1000). Keyingi `q` qatorda `a amal b` (uchta so'z, bo'sh joy bilan ajratilgan).",
        output_format="Har bir ifoda uchun natija yoki xato xabari.",
        solution="""
q = int(input())
for _ in range(q):
    a, amal, b = input().split()
    try:
        a = int(a)
        b = int(b)
        if amal == "+":
            print(a + b)
        elif amal == "-":
            print(a - b)
        elif amal == "*":
            print(a * b)
        elif amal == "/":
            print(a // b)
        elif amal == "%":
            print(a % b)
        else:
            print("Noma'lum amal")
    except ValueError:
        print("Noto'g'ri son")
    except ZeroDivisionError:
        print("Nolga bo'lish mumkin emas")
""",
        brute="""
import re
q = int(input())
for _ in range(q):
    a, op, b = input().split()
    num = re.compile(r"^[+-]?[0-9]+$")
    if not num.match(a) or not num.match(b):
        print("Noto'g'ri son")
    elif op not in "+-*/%" or len(op) != 1:
        print("Noma'lum amal")
    elif op in "/%" and int(b) == 0:
        print("Nolga bo'lish mumkin emas")
    else:
        x, y = int(a), int(b)
        print({"+": x + y, "-": x - y, "*": x * y, "/": x // y if y else 0, "%": x % y if y else 0}[op])
""",
        wrong=["""
q = int(input())
for _ in range(q):
    a, amal, b = input().split()
    try:
        a = int(a)
        b = int(b)
        if amal == "+":
            print(a + b)
        elif amal == "-":
            print(a - b)
        elif amal == "*":
            print(a * b)
        elif amal == "/":
            print(int(a / b))
        elif amal == "%":
            print(a % b)
        else:
            print("Noma'lum amal")
    except ValueError:
        print("Noto'g'ri son")
    except ZeroDivisionError:
        print("Nolga bo'lish mumkin emas")
""", """
q = int(input())
for _ in range(q):
    a, amal, b = input().split()
    try:
        a = int(a)
        b = int(b)
        if amal == "+":
            print(a + b)
        elif amal == "-":
            print(a - b)
        elif amal == "*":
            print(a * b)
        elif amal == "/":
            print(a // b)
        else:
            print(a % b)
    except ValueError:
        print("Noto'g'ri son")
    except ZeroDivisionError:
        print("Nolga bo'lish mumkin emas")
""", """
q = int(input())
for _ in range(q):
    a, amal, b = input().split()
    try:
        a = float(a)
        b = float(b)
        if amal == "+":
            print(int(a + b))
        elif amal == "-":
            print(int(a - b))
        elif amal == "*":
            print(int(a * b))
        elif amal == "/":
            print(int(a // b))
        elif amal == "%":
            print(int(a % b))
        else:
            print("Noma'lum amal")
    except ValueError:
        print("Noto'g'ri son")
    except ZeroDivisionError:
        print("Nolga bo'lish mumkin emas")
"""],
        tests=[lines(5, "7 + 5", "7 / 2", "7 / 0", "x * 3", "2 ^ 3"), lines(1, "-7 / 2"), lines(1, "-7 % 3"),
               lines(2, "0 % 0", "abc ^ 0"), lines(1, "1.5 + 1"), lines(1, "100000000000 * 100000000000")],
        gen=lambda r: (lambda q: lines(q, *(calc_line(r) for _ in range(q))))(r.randint(1, 12)),
        random=10,
    ),
    dict(
        lesson="py-try-except", slug="py-b-indeks-sorovlari", title="Indeks so'rovlari", difficulty="Hard",
        statement="""
Ro'yxat va so'rovlar berilgan. Har bir so'rov — bitta so'z. U butun son `i` bo'lsa va `a[i]` mavjud bo'lsa (manfiy indekslar ham Python qoidasi bo'yicha ishlaydi), `a[i]` ni chiqaring. Aks holda:

* so'z butun son bo'lmasa — `ValueError`;
* indeks chegaradan tashqarida bo'lsa — `IndexError`.

Ya'ni ushlangan xato turining nomini chiqaring. Maslahat: `except (ValueError, IndexError) as e:` va `type(e).__name__`.
""",
        input_format="Birinchi qatorda ro'yxat elementlari (1 dan 1000 gacha butun son). Ikkinchi qatorda `q` (1 ≤ q ≤ 1000). Keyingi `q` qatorda bittadan so'z.",
        output_format="Har bir so'rov uchun element yoki xato nomi.",
        solution="""
a = input().split()
q = int(input())
for _ in range(q):
    s = input()
    try:
        print(a[int(s)])
    except (ValueError, IndexError) as e:
        print(type(e).__name__)
""",
        brute="""
a = input().split()
q = int(input())
n = len(a)
for _ in range(q):
    s = input().strip()
    t = s[1:] if s[:1] in "+-" else s
    if not t.isdigit() or not t.isascii():
        print("ValueError")
        continue
    i = int(s)
    print(a[i] if -n <= i < n else "IndexError")
""",
        wrong=["""
a = input().split()
q = int(input())
for _ in range(q):
    s = input()
    try:
        i = int(s)
        if i < 0:
            raise IndexError
        print(a[i])
    except (ValueError, IndexError) as e:
        print(type(e).__name__)
""", """
a = input().split()
q = int(input())
for _ in range(q):
    s = input()
    try:
        print(a[int(s)])
    except Exception:
        print("ValueError")
"""],
        tests=[lines("10 20 30", 6, "0", "-1", "3", "abc", "-4", "2"), lines("5", 3, "0", "-1", "1"),
               lines("1 2", 4, "+1", "1.0", "", "-2")],
        gen=lambda r: (lambda n: lines(" ".join(str(r.randint(-99, 99)) for _ in range(n)), 10,
                                       *(r.choice([str(r.randint(-n - 2, n + 2)), "x", "1.5", "-", "+0"]) for _ in range(10))))(
            r.randint(1, 6)),
    ),
    # ---------------- py-fayllar ----------------
    dict(
        lesson="py-fayllar", slug="py-b-qatorlarni-raqamlash", title="Qatorlarni raqamlash", difficulty="Medium",
        statement="""
Matn fayli kabi bir nechta qator beriladi (oxirigacha o'qing — `sys.stdin` ham fayl kabi ishlaydi: `for qator in sys.stdin:`). Har bir **bo'sh bo'lmagan** qatorni (faqat bo'sh joylardan iborat qatorlar ham bo'sh hisoblanadi) tartib raqami bilan chiqaring: `1: matn`. Raqamlash faqat bo'sh bo'lmagan qatorlar bo'yicha. Qator boshidagi va oxiridagi bo'sh joylar olib tashlansin.

Oxirida `Jami: k` qatorini chiqaring.
""",
        input_format="1 dan 1000 gacha qator; har biri 100 belgidan oshmaydi.",
        output_format="Raqamlangan qatorlar va `Jami: k`.",
        checker="exact",
        solution="""
import sys

k = 0
for qator in sys.stdin:
    qator = qator.strip()
    if qator:
        k += 1
        print(f"{k}: {qator}")
print(f"Jami: {k}")
""",
        brute="""
import sys
rows = [l.strip() for l in sys.stdin.read().split("\\n")]
rows = [l for l in rows if l]
for i, l in enumerate(rows, 1):
    print(str(i) + ": " + l)
print("Jami: " + str(len(rows)))
""",
        wrong=["""
import sys

k = 0
for i, qator in enumerate(sys.stdin, 1):
    qator = qator.strip()
    if qator:
        k += 1
        print(f"{i}: {qator}")
print(f"Jami: {k}")
""", """
import sys

k = 0
for qator in sys.stdin:
    if qator != "\\n":
        k += 1
        print(f"{k}: {qator.strip()}")
print(f"Jami: {k}")
"""],
        tests=[lines("salom", "", "dunyo", "   ", "python"), lines("bir"), lines(""), lines("  a  b  ", "c")],
        gen=lambda r: text_block(r, r.randint(1, 15)),
        random=8,
    ),
    dict(
        lesson="py-fayllar", slug="py-b-csv-fanlar", title="CSV: fanlar bo'yicha eng yaxshilar", difficulty="Hard",
        statement="""
CSV fayl beriladi (oxirigacha o'qing). Birinchi qator — sarlavha `ism,fan,ball`, keyingilari — ma'lumotlar. Har bir fan uchun eng yuqori ball olgan o'quvchini toping; bir nechta bo'lsa — ismi alifbo bo'yicha birinchisini.

Fanlarni alifbo tartibida, `fan: ism (ball)` ko'rinishida chiqaring.
""",
        input_format="Sarlavha va 1 dan 5000 gacha ma'lumot qatori. Ism va fan — kichik lotin harflari, 0 ≤ ball ≤ 100.",
        output_format="Har bir fan uchun bitta qator: `fan: ism (ball)`.",
        solution="""
import sys

qatorlar = sys.stdin.read().split()
eng = {}
for qator in qatorlar[1:]:
    ism, fan, ball = qator.split(",")
    ball = int(ball)
    if fan not in eng or ball > eng[fan][0] or (ball == eng[fan][0] and ism < eng[fan][1]):
        eng[fan] = (ball, ism)
for fan in sorted(eng):
    ball, ism = eng[fan]
    print(f"{fan}: {ism} ({ball})")
""",
        brute="""
import csv, sys
rows = list(csv.DictReader(sys.stdin))
for fan in sorted(set(r["fan"] for r in rows)):
    best = min((r for r in rows if r["fan"] == fan), key=lambda r: (-int(r["ball"]), r["ism"]))
    print(fan + ": " + best["ism"] + " (" + best["ball"] + ")")
""",
        wrong=["""
import sys

qatorlar = sys.stdin.read().split()
eng = {}
for qator in qatorlar[1:]:
    ism, fan, ball = qator.split(",")
    ball = int(ball)
    if fan not in eng or ball > eng[fan][0]:
        eng[fan] = (ball, ism)
for fan in sorted(eng):
    ball, ism = eng[fan]
    print(f"{fan}: {ism} ({ball})")
""", """
import sys

qatorlar = sys.stdin.read().split()
eng = {}
for qator in qatorlar[1:]:
    ism, fan, ball = qator.split(",")
    if fan not in eng or ball > eng[fan][0] or (ball == eng[fan][0] and ism < eng[fan][1]):
        eng[fan] = (ball, ism)
for fan in sorted(eng):
    ball, ism = eng[fan]
    print(f"{fan}: {ism} ({ball})")
""", """
import sys

qatorlar = sys.stdin.read().split()
eng = {}
for qator in qatorlar:
    ism, fan, ball = qator.split(",")
    if ball == "ball":
        ball = "-1"
    ball = int(ball)
    if fan not in eng or ball > eng[fan][0] or (ball == eng[fan][0] and ism < eng[fan][1]):
        eng[fan] = (ball, ism)
for fan in eng:
    ball, ism = eng[fan]
    print(f"{fan}: {ism} ({ball})")
"""],
        tests=[lines("ism,fan,ball", "vali,fizika,90", "ali,fizika,90", "soli,tarix,75", "bek,fizika,60"),
               lines("ism,fan,ball", "a,b,0"), lines("ism,fan,ball", "z,matem,100", "y,matem,9", "x,adabiyot,9")],
        gen=lambda r: csv_block(r, r.randint(1, 15), ["matem", "fizika", "tarix", "ingliz"], ["ali", "vali", "bek", "zara", "anna"]),
        big=[lambda r: csv_block(r, 5000, ["".join(r.choice("abcdef") for _ in range(4)) for _ in range(30)],
                                 ["".join(r.choice("abcdef") for _ in range(5)) for _ in range(300)])],
    ),
]
