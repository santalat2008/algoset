import string

FILE = "python/bonus/07-tuple-set-dict-bonus.toml"
HEADER = "Python yo'nalishi — 07-tuple, set, dict. Bonus masalalar."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


def row(xs):
    return " ".join(str(x) for x in xs)


def word(r, lo, hi, alphabet=string.ascii_lowercase):
    return "".join(r.choice(alphabet) for _ in range(r.randint(lo, hi)))


def segments(r, n, span, maxlen):
    out = []
    for _ in range(n):
        l = r.randint(0, span)
        out.append(f"{l} {l + r.randint(0, maxlen)}")
    return lines(n, *out)


def iso_case(r):
    a = word(r, 1, 8, "abcd")
    letters = list("abcd")
    r.shuffle(letters)
    mapping = dict(zip("abcd", letters))
    b = "".join(mapping[c] for c in a)
    if r.random() < 0.5 and len(b) > 1:
        i = r.randrange(len(b))
        b = b[:i] + r.choice("abcd") + b[i + 1:]
    return lines(a, b)


PROBLEMS = [
    # ---------------- py-tuple ----------------
    dict(
        lesson="py-tuple", slug="py-b-eng-uzoq-nuqta", title="Eng uzoq nuqta", difficulty="Easy",
        statement="""
Tekislikda `n` ta nuqta berilgan. Koordinatalar boshi `(0, 0)` dan eng uzoqda joylashgan nuqtani chiqaring. Bir nechta shunday nuqta bo'lsa, ro'yxatda **birinchi** kelganini chiqaring.

Maslahat: masofalarni emas, `x² + y²` ni taqqoslang — ildiz olish shart emas.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 1000). Keyingi `n` qatorda `x y` (|x|, |y| ≤ 10^9).",
        output_format="Nuqtaning koordinatalari: `x y`.",
        solution="""
n = int(input())
nuqtalar = []
for _ in range(n):
    x, y = map(int, input().split())
    nuqtalar.append((x, y))
eng = nuqtalar[0]
for p in nuqtalar:
    if p[0] ** 2 + p[1] ** 2 > eng[0] ** 2 + eng[1] ** 2:
        eng = p
print(eng[0], eng[1])
""",
        brute="""
n = int(input())
pts = [tuple(map(int, input().split())) for _ in range(n)]
best = max(range(n), key=lambda i: (pts[i][0] ** 2 + pts[i][1] ** 2, -i))
print(*pts[best])
""",
        wrong=["""
n = int(input())
nuqtalar = [tuple(map(int, input().split())) for _ in range(n)]
eng = nuqtalar[0]
for p in nuqtalar:
    if p[0] ** 2 + p[1] ** 2 >= eng[0] ** 2 + eng[1] ** 2:
        eng = p
print(eng[0], eng[1])
""", """
n = int(input())
nuqtalar = [tuple(map(int, input().split())) for _ in range(n)]
eng = max(nuqtalar)
print(eng[0], eng[1])
""", """
n = int(input())
nuqtalar = [tuple(map(int, input().split())) for _ in range(n)]
eng = nuqtalar[0]
for p in nuqtalar:
    if abs(p[0]) + abs(p[1]) > abs(eng[0]) + abs(eng[1]):
        eng = p
print(eng[0], eng[1])
"""],
        tests=[lines(3, "1 1", "-3 4", "2 2"), lines(1, "0 0"), lines(3, "3 4", "5 0", "-4 -3"),
               lines(2, "1000000000 1000000000", "-1000000000 -1000000000"), lines(2, "0 5", "4 4"), lines(2, "1 5", "4 4"), lines(2, "3 3", "5 0")],
        gen=lambda r: (lambda n: lines(n, *(f"{r.randint(-5, 5)} {r.randint(-5, 5)}" for _ in range(n))))(r.randint(1, 10)),
        big=[lambda r: lines(1000, *(f"{r.randint(-10**9, 10**9)} {r.randint(-10**9, 10**9)}" for _ in range(1000)))],
    ),
    dict(
        lesson="py-tuple", slug="py-b-ball-ism-saralash", title="Ball va ism bo'yicha", difficulty="Medium",
        statement="""
`n` ta o'quvchining ismi va bali berilgan. Ularni bali bo'yicha **kamayish** tartibida chiqaring; ballari teng bo'lsa — ismi bo'yicha alifbo tartibida.

Maslahat: `(-ball, ism)` ko'rinishidagi tuple'lar ro'yxatini oddiy `sort()` bilan saralash kifoya.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 10^4). Keyingi `n` qatorda `ism ball` (ism — kichik lotin harflari, 0 ≤ ball ≤ 100).",
        output_format="`n` qator: `ism ball`.",
        solution="""
n = int(input())
royxat = []
for _ in range(n):
    ism, ball = input().split()
    royxat.append((-int(ball), ism))
royxat.sort()
for b, ism in royxat:
    print(ism, -b)
""",
        brute="""
n = int(input())
a = [input().split() for _ in range(n)]
a.sort(key=lambda t: t[0])
a.sort(key=lambda t: int(t[1]), reverse=True)
for ism, ball in a:
    print(ism, ball)
""",
        wrong=["""
n = int(input())
a = [input().split() for _ in range(n)]
a.sort(key=lambda t: int(t[1]), reverse=True)
for ism, ball in a:
    print(ism, ball)
""", """
n = int(input())
a = [input().split() for _ in range(n)]
a.sort(key=lambda t: (t[1], t[0]), reverse=True)
for ism, ball in a:
    print(ism, ball)
""", """
n = int(input())
a = [(int(b), i) for i, b in (input().split() for _ in range(n))]
a.sort(reverse=True)
for ball, ism in a:
    print(ism, ball)
"""],
        tests=[lines(4, "vali 90", "ali 90", "sami 100", "bek 5"), lines(1, "a 0"), lines(3, "c 9", "b 10", "a 100"),
               lines(3, "zed 50", "amir 50", "bobur 50")],
        gen=lambda r: (lambda n: lines(n, *(f"{word(r, 1, 6, 'abcz')} {r.randint(0, 100)}" for _ in range(n))))(r.randint(1, 15)),
        big=[lambda r: lines(10**4, *(f"{word(r, 1, 10)} {r.randint(0, 100)}" for _ in range(10**4)))],
    ),
    dict(
        lesson="py-tuple", slug="py-b-kesmalar-birlashmasi", title="Kesmalar birlashmasi", difficulty="Hard",
        statement="""
Son o'qida `n` ta kesma `[l, r]` berilgan. Ular birgalikda qoplagan umumiy uzunlikni toping (ustma-ust tushgan qismlar bir marta hisoblanadi).

Masalan, `[1, 5]`, `[3, 7]`, `[10, 12]` → `(7 − 1) + (12 − 10) = 8`.

Kesmalarni `(l, r)` tuple'lari sifatida saqlab, `l` bo'yicha saralang va ketma-ket birlashtiring.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 2·10^4). Keyingi `n` qatorda `l r` (0 ≤ l ≤ r ≤ 10^9).",
        output_format="Bitta son — umumiy uzunlik.",
        solution="""
n = int(input())
kesmalar = []
for _ in range(n):
    l, r = map(int, input().split())
    kesmalar.append((l, r))
kesmalar.sort()
jami = 0
bosh, oxir = kesmalar[0]
for l, r in kesmalar[1:]:
    if l > oxir:
        jami += oxir - bosh
        bosh, oxir = l, r
    else:
        oxir = max(oxir, r)
jami += oxir - bosh
print(jami)
""",
        brute="""
n = int(input())
cells = set()
for _ in range(n):
    l, r = map(int, input().split())
    cells.update(range(l, r))
print(len(cells))
""",
        wrong=["""
n = int(input())
jami = 0
for _ in range(n):
    l, r = map(int, input().split())
    jami += r - l
print(jami)
""", """
n = int(input())
kesmalar = [tuple(map(int, input().split())) for _ in range(n)]
jami = 0
bosh, oxir = kesmalar[0]
for l, r in kesmalar[1:]:
    if l > oxir:
        jami += oxir - bosh
        bosh, oxir = l, r
    else:
        oxir = max(oxir, r)
jami += oxir - bosh
print(jami)
""", """
n = int(input())
kesmalar = sorted(tuple(map(int, input().split())) for _ in range(n))
jami = 0
bosh, oxir = kesmalar[0]
for l, r in kesmalar[1:]:
    if l > oxir:
        jami += oxir - bosh
        bosh, oxir = l, r
    else:
        oxir = r
jami += oxir - bosh
print(jami)
"""],
        tests=[lines(3, "1 5", "3 7", "10 12"), lines(1, "4 4"), lines(2, "0 10", "2 3"), lines(2, "5 6", "1 2"),
               lines(2, "1 3", "3 5"), lines(3, "1 2", "2 3", "0 1")],
        gen=lambda r: segments(r, r.randint(1, 12), 60, 15),
        random=10,
        big=[lambda r: segments(r, 20000, 10**9 - 10**6, 10**6)],
    ),
    # ---------------- py-set ----------------
    dict(
        lesson="py-set", slug="py-b-pangramma", title="Pangramma", difficulty="Easy",
        statement="""
Lotin alifbosining barcha 26 harfi kamida bir marta uchraydigan gap **pangramma** deyiladi (katta-kichik harf farqi yo'q). Gap pangramma bo'lsa `Ha`, aks holda `Yo'q` chiqaring.
""",
        input_format="Bitta qator (1 dan 1000 gacha belgi: harflar, bo'sh joy va tinish belgilari).",
        output_format="`Ha` yoki `Yo'q`.",
        solution="""
s = input().lower()
harflar = set()
for ch in s:
    if "a" <= ch <= "z":
        harflar.add(ch)
print("Ha" if len(harflar) == 26 else "Yo'q")
""",
        brute="""
import string
s = input().lower()
print("Ha" if all(c in s for c in string.ascii_lowercase) else "Yo'q")
""",
        wrong=["""
s = input()
print("Ha" if len(set(s)) >= 26 else "Yo'q")
""", """
s = input()
harflar = set(ch for ch in s if "a" <= ch <= "z")
print("Ha" if len(harflar) == 26 else "Yo'q")
"""],
        tests=[lines("The quick brown fox jumps over the lazy dog"), lines("Salom dunyo"), lines("a"),
               lines("ABCDEFGHIJKLMNOPQRSTUVWXYZ"), lines("abcdefghijklmnopqrstuvwxy, ABCDEFGHIJKLMNOPQRSTUVWXY!"),
               lines("Pack my box with five dozen liquor jugs."),
               lines("abcdefghijklm NOPQRSTUVWXYZ 0123456789 !?")],
        gen=lambda r: lines("".join(r.choice(string.ascii_letters + " ,.") for _ in range(r.randint(20, 120)))),
    ),
    dict(
        lesson="py-set", slug="py-b-faqat-birida", title="Faqat bittasida", difficulty="Medium",
        statement="""
Ikkita sonlar ro'yxati berilgan. Ulardan **faqat bittasida** uchraydigan qiymatlarni (ikkalasida ham bor qiymatlar kirmaydi) o'sish tartibida, takrorsiz chiqaring. Bunday qiymat bo'lmasa, `Bo'sh` chiqaring.

Maslahat: to'plamlarning simmetrik ayirmasi — `a ^ b`.
""",
        input_format="Ikki qator, har birida 1 dan 10^4 gacha butun son (|x| ≤ 10^9).",
        output_format="Qiymatlar bir qatorda yoki `Bo'sh`.",
        solution="""
a = set(map(int, input().split()))
b = set(map(int, input().split()))
natija = sorted(a ^ b)
if natija:
    print(*natija)
else:
    print("Bo'sh")
""",
        brute="""
a = list(map(int, input().split()))
b = list(map(int, input().split()))
out = sorted(set([x for x in a if x not in b] + [x for x in b if x not in a]))
print(" ".join(map(str, out)) if out else "Bo'sh")
""",
        wrong=["""
a = set(map(int, input().split()))
b = set(map(int, input().split()))
natija = sorted(a - b)
print(*natija if natija else ["Bo'sh"])
""", """
a = set(map(int, input().split()))
b = set(map(int, input().split()))
natija = sorted(a | b)
print(*natija if natija else ["Bo'sh"])
""", """
a = set(input().split())
b = set(input().split())
natija = sorted(a ^ b)
print(*natija if natija else ["Bo'sh"])
"""],
        tests=[lines("1 2 3 4", "3 4 5"), lines("1 1 2", "2 1"), lines("5", "6"), lines("10 9 2", "1"),
               lines("-1 -2", "-2 3 3")],
        gen=lambda r: lines(row(r.randint(-15, 15) for _ in range(r.randint(1, 12))),
                            row(r.randint(-15, 15) for _ in range(r.randint(1, 12)))),
        big=[lambda r: lines(row(r.randint(-10**9, 10**9) for _ in range(10**4)), row(r.randint(-10**9, 10**9) for _ in range(10**4)))],
    ),
    dict(
        lesson="py-set", slug="py-b-birinchi-takror", title="Birinchi takror", difficulty="Hard",
        statement="""
Sonlar ketma-ketligi chapdan o'ngga o'qiladi. Qaysi son **birinchi bo'lib ikkinchi marta** uchraydi? Masalan, `1 2 2 1` da `2` (u 3-o'rinda takrorlandi, `1` esa faqat 4-o'rinda). Hech bir son takrorlanmasa, `Yo'q` chiqaring.

Ko'rilgan sonlarni `set` da saqlang: `x in royxat` tekshiruvi uzun ro'yxatda sekin ishlaydi.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 3·10^4), ikkinchi qatorda `n` ta butun son (|x| ≤ 10^9).",
        output_format="Takrorlangan son yoki `Yo'q`.",
        solution="""
n = int(input())
a = list(map(int, input().split()))
korilgan = set()
javob = "Yo'q"
for x in a:
    if x in korilgan:
        javob = x
        break
    korilgan.add(x)
print(javob)
""",
        brute="""
n = int(input())
a = list(map(int, input().split()))
best = None
for j in range(n):
    if a[j] in a[:j]:
        best = a[j]
        break
print("Yo'q" if best is None else best)
""",
        wrong=["""
n = int(input())
a = list(map(int, input().split()))
javob = "Yo'q"
for x in a:
    if a.count(x) > 1:
        javob = x
        break
print(javob)
""", """
n = int(input())
a = list(map(int, input().split()))
korilgan = set()
javob = "Yo'q"
for x in a:
    if x in korilgan:
        javob = x
    korilgan.add(x)
print(javob)
""", """
n = int(input())
a = list(map(int, input().split()))
korilgan = []
javob = "Yo'q"
for x in a:
    if x in korilgan:
        javob = x
        break
    korilgan.append(x)
print(javob)
"""],
        tests=[lines(4, "1 2 2 1"), lines(1, "5"), lines(3, "1 2 3"), lines(5, "7 7 7 7 7"), lines(5, "3 1 4 1 3"),
               lines(6, "-1 5 -1 5 9 9")],
        gen=lambda r: (lambda n: lines(n, row(r.randint(-12, 12) for _ in range(n))))(r.randint(1, 12)),
        big=[lambda r: lines(30000, row(list(range(1, 30000)) + [29999]))],
    ),
    # ---------------- py-dict ----------------
    dict(
        lesson="py-dict", slug="py-b-saylov", title="Saylov g'olibi", difficulty="Easy",
        statement="""
Saylovda `n` ta ovoz berildi; har bir ovoz — nomzodning ismi. Eng ko'p ovoz olgan nomzodni va uning ovozlari sonini chiqaring. Bir nechta nomzod teng ovoz olgan bo'lsa, ismi alifbo bo'yicha birinchi keladiganini chiqaring.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 3·10^4). Keyingi `n` qatorda bittadan ism (kichik lotin harflari).",
        output_format="`ism ovozlar_soni`.",
        solution="""
n = int(input())
ovozlar = {}
for _ in range(n):
    ism = input()
    ovozlar[ism] = ovozlar.get(ism, 0) + 1
golib = None
for ism in sorted(ovozlar):
    if golib is None or ovozlar[ism] > ovozlar[golib]:
        golib = ism
print(golib, ovozlar[golib])
""",
        brute="""
from collections import Counter
n = int(input())
c = Counter(input() for _ in range(n))
best = min(c.items(), key=lambda t: (-t[1], t[0]))
print(*best)
""",
        wrong=["""
from collections import Counter
n = int(input())
c = Counter(input() for _ in range(n))
print(*c.most_common(1)[0])
""", """
n = int(input())
ovozlar = {}
for _ in range(n):
    ism = input()
    ovozlar[ism] = ovozlar.get(ism, 0) + 1
golib = max(ovozlar)
print(golib, ovozlar[golib])
"""],
        tests=[lines(5, "ali", "vali", "ali", "soli", "vali"), lines(1, "bek"), lines(3, "zara", "zara", "anna"),
               lines(4, "b", "a", "b", "a")],
        gen=lambda r: (lambda n: lines(n, *(r.choice(["ali", "vali", "soli", "bek", "zara"]) for _ in range(n))))(r.randint(1, 15)),
        big=[lambda r: lines(30000, *(word(r, 1, 3, "abc") for _ in range(30000)))],
    ),
    dict(
        lesson="py-dict", slug="py-b-talaba-hisoboti", title="Talabalar hisoboti", difficulty="Medium",
        statement="""
Jurnalda `n` ta yozuv bor: `ism ball`. Bitta talaba bir necha marta uchrashi mumkin. Har bir talaba uchun bitta qator chiqaring: ismi, ballari yig'indisi va eng yuqori bali. Talabalar ismi bo'yicha alifbo tartibida chiqsin.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 2·10^4). Keyingi `n` qatorda `ism ball` (0 ≤ ball ≤ 100).",
        output_format="Har bir talaba uchun: `ism yig'indi eng_yuqori`.",
        solution="""
n = int(input())
yigindi = {}
eng_yuqori = {}
for _ in range(n):
    ism, ball = input().split()
    ball = int(ball)
    yigindi[ism] = yigindi.get(ism, 0) + ball
    eng_yuqori[ism] = max(eng_yuqori.get(ism, 0), ball)
for ism in sorted(yigindi):
    print(ism, yigindi[ism], eng_yuqori[ism])
""",
        brute="""
n = int(input())
rows = [input().split() for _ in range(n)]
for name in sorted(set(r[0] for r in rows)):
    bs = [int(r[1]) for r in rows if r[0] == name]
    print(name, sum(bs), max(bs))
""",
        wrong=["""
n = int(input())
d = {}
for _ in range(n):
    ism, ball = input().split()
    d[ism] = int(ball)
for ism in sorted(d):
    print(ism, d[ism], d[ism])
""", """
n = int(input())
yigindi = {}
eng_yuqori = {}
for _ in range(n):
    ism, ball = input().split()
    ball = int(ball)
    yigindi[ism] = yigindi.get(ism, 0) + ball
    eng_yuqori[ism] = max(eng_yuqori.get(ism, 0), ball)
for ism in yigindi:
    print(ism, yigindi[ism], eng_yuqori[ism])
""", """
n = int(input())
yigindi = {}
eng_yuqori = {}
for _ in range(n):
    ism, ball = input().split()
    yigindi[ism] = yigindi.get(ism, 0) + int(ball)
    eng_yuqori[ism] = max(eng_yuqori.get(ism, "0"), ball)
for ism in sorted(yigindi):
    print(ism, yigindi[ism], eng_yuqori[ism])
"""],
        tests=[lines(4, "vali 80", "ali 70", "vali 95", "ali 60"), lines(1, "a 0"), lines(3, "b 9", "b 100", "a 5"),
               lines(2, "x 100", "x 100")],
        gen=lambda r: (lambda n: lines(n, *(f"{r.choice(['ali', 'vali', 'bek', 'zara'])} {r.randint(0, 100)}" for _ in range(n))))(
            r.randint(1, 15)),
        big=[lambda r: lines(20000, *(f"{word(r, 1, 3, 'abcd')} {r.randint(0, 100)}" for _ in range(20000)))],
    ),
    dict(
        lesson="py-dict", slug="py-b-izomorf", title="Izomorf so'zlar", difficulty="Hard",
        statement="""
Ikki so'z **izomorf** deyiladi, agar birinchi so'zdagi har bir harfni boshqa (yoki o'sha) harf bilan almashtirib, ikkinchi so'zni hosil qilish mumkin bo'lsa. Bunda bir xil harflar bir xil harfga, har xil harflar har xil harflarga almashishi kerak.

Masalan, `egg` va `add` — izomorf (`e→a`, `g→d`); `foo` va `bar` — yo'q; `ab` va `aa` — yo'q (ikki har xil harf bitta harfga o'tib qoladi).

`Ha` yoki `Yo'q` chiqaring.
""",
        input_format="Ikki qator, har birida so'z (1 dan 10^4 gacha kichik lotin harfi).",
        output_format="`Ha` yoki `Yo'q`.",
        solution="""
a = input()
b = input()
javob = "Ha"
if len(a) != len(b):
    javob = "Yo'q"
else:
    oldinga = {}
    orqaga = {}
    for x, y in zip(a, b):
        if oldinga.get(x, y) != y or orqaga.get(y, x) != x:
            javob = "Yo'q"
            break
        oldinga[x] = y
        orqaga[y] = x
print(javob)
""",
        brute="""
a = input()
b = input()
def shakl(s):
    return [s.index(c) for c in s]
print("Ha" if len(a) == len(b) and shakl(a) == shakl(b) else "Yo'q")
""",
        wrong=["""
a = input()
b = input()
javob = "Ha"
if len(a) != len(b):
    javob = "Yo'q"
else:
    oldinga = {}
    for x, y in zip(a, b):
        if oldinga.get(x, y) != y:
            javob = "Yo'q"
            break
        oldinga[x] = y
print(javob)
""", """
a = input()
b = input()
print("Ha" if len(a) == len(b) and len(set(a)) == len(set(b)) else "Yo'q")
""", """
a = input()
b = input()
javob = "Ha"
oldinga = {}
orqaga = {}
for x, y in zip(a, b):
    if oldinga.get(x, y) != y or orqaga.get(y, x) != x:
        javob = "Yo'q"
        break
    oldinga[x] = y
    orqaga[y] = x
print(javob)
"""],
        tests=[lines("egg", "add"), lines("foo", "bar"), lines("ab", "aa"), lines("aa", "ab"), lines("a", "z"),
               lines("abc", "ab"), lines("abab", "baba"), lines("aab", "xyz"), lines("abca", "zbxz")],
        gen=iso_case,
        random=12,
        big=[lambda r: (lambda a: lines(a, a.translate(str.maketrans(string.ascii_lowercase, string.ascii_lowercase[::-1]))))(
            word(r, 10**4, 10**4))],
    ),
]
