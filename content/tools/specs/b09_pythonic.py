FILE = "python/bonus/09-pythonic-bonus.toml"
HEADER = "Python yo'nalishi — 09-pythonic. Bonus masalalar."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


def row(xs):
    return " ".join(str(x) for x in xs)


def monotone_case(r):
    n = r.randint(2, 8)
    kind = r.random()
    if kind < 0.3:
        xs = sorted(r.sample(range(-50, 50), n))
    elif kind < 0.6:
        xs = sorted(r.sample(range(-50, 50), n), reverse=True)
    else:
        xs = [r.randint(-3, 3) for _ in range(n)]
    return lines(n, row(xs))


PROBLEMS = [
    # ---------------- py-comprehension ----------------
    dict(
        lesson="py-comprehension", slug="py-b-toq-kublar", title="Toq sonlarning kublari", difficulty="Easy",
        statement="""
Ro'yxatdagi **toq** sonlarning kublarini (`x ** 3`) avvalgi tartibda chiqaring. Bitta list comprehension yetarli. Toq son bo'lmasa, `Bo'sh` chiqaring.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 10^4), ikkinchi qatorda `n` ta butun son (|x| ≤ 10^5).",
        output_format="Kublar bir qatorda yoki `Bo'sh`.",
        solution="""
n = int(input())
a = list(map(int, input().split()))
kublar = [x ** 3 for x in a if x % 2 != 0]
print(*kublar if kublar else ["Bo'sh"])
""",
        brute="""
n = int(input())
out = []
for t in input().split():
    x = int(t)
    if x % 2 == 1:
        out.append(x * x * x)
print(" ".join(map(str, out)) if out else "Bo'sh")
""",
        wrong=["""
n = int(input())
a = list(map(int, input().split()))
kublar = [x ** 3 for x in a if x > 0 and x % 2 == 1]
print(*kublar if kublar else ["Bo'sh"])
""", """
n = int(input())
a = list(map(int, input().split()))
kublar = [x ** 2 for x in a if x % 2 != 0]
print(*kublar if kublar else ["Bo'sh"])
"""],
        tests=[lines(5, "1 2 3 4 5"), lines(3, "2 4 6"), lines(1, "-3"), lines(2, "0 -1"), lines(2, "100000 99999")],
        gen=lambda r: (lambda n: lines(n, row(r.randint(-100, 100) for _ in range(n))))(r.randint(1, 15)),
        big=[lambda r: lines(10**4, row(r.randint(-10**5, 10**5) for _ in range(10**4)))],
    ),
    dict(
        lesson="py-comprehension", slug="py-b-jadval-comp", title="Ko'paytirish jadvali", difficulty="Medium",
        statement="""
`n` qator va `m` ustunli ko'paytirish jadvalini chiqaring: `i`-qator, `j`-ustundagi qiymat `i * j` (1 dan boshlab sanaladi).

Jadvalni ichma-ich comprehension bilan yarating: `[[i * j for j in ...] for i in ...]`.
""",
        input_format="Bitta qatorda `n m` (1 ≤ n, m ≤ 50).",
        output_format="`n` qator, har birida `m` ta son.",
        solution="""
n, m = map(int, input().split())
jadval = [[i * j for j in range(1, m + 1)] for i in range(1, n + 1)]
for qator in jadval:
    print(*qator)
""",
        brute="""
n, m = map(int, input().split())
for i in range(1, n + 1):
    s = []
    for j in range(1, m + 1):
        s.append(str(i * j))
    print(" ".join(s))
""",
        wrong=["""
n, m = map(int, input().split())
jadval = [[i * j for j in range(1, n + 1)] for i in range(1, m + 1)]
for qator in jadval:
    print(*qator)
""", """
n, m = map(int, input().split())
jadval = [[i * j for j in range(m)] for i in range(n)]
for qator in jadval:
    print(*qator)
"""],
        tests=[lines("3 4"), lines("1 1"), lines("1 5"), lines("5 1"), lines("50 50"), lines("2 7")],
        gen=lambda r: lines(f"{r.randint(1, 50)} {r.randint(1, 50)}"),
    ),
    dict(
        lesson="py-comprehension", slug="py-b-teskari-diagonallar", title="Teskari diagonallar yig'indilari", difficulty="Hard",
        statement="""
`n × n` jadval berilgan. `i + j = k` bo'lgan kataklar (`i`, `j` — 0 dan boshlab) bitta "teskari diagonal"ni tashkil qiladi. `k = 0, 1, …, 2n − 2` uchun har bir diagonal yig'indisini bir qatorda chiqaring.

Masalan, `[[1, 2], [3, 4]]` uchun: `1`, `2 + 3 = 5`, `4` → `1 5 4`.

Bitta comprehension bilan yozish mumkin: `[sum(a[i][k - i] for i in ...) for k in ...]` — `i` ning qaysi chegaralarda bo'lishini o'ylab ko'ring.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 150). Keyingi `n` qatorda `n` tadan butun son (|x| ≤ 10^6).",
        output_format="`2n − 1` ta son, bir qatorda.",
        solution="""
n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]
natija = [sum(a[i][k - i] for i in range(max(0, k - n + 1), min(k, n - 1) + 1)) for k in range(2 * n - 1)]
print(*natija)
""",
        brute="""
n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]
s = [0] * (2 * n - 1)
for i in range(n):
    for j in range(n):
        s[i + j] += a[i][j]
print(*s)
""",
        wrong=["""
n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]
s = [0] * (2 * n - 1)
for i in range(n):
    for j in range(n):
        s[i - j + n - 1] += a[i][j]
print(*s)
""", """
n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]
print(*[sum(a[i][k - i] for i in range(0, min(k, n - 1) + 1) if k - i < n) for k in range(n)])
"""],
        tests=[lines(2, "1 2", "3 4"), lines(1, "7"), lines(3, "1 2 3", "4 5 6", "7 8 9"), lines(3, "1 0 0", "0 0 0", "0 0 0")],
        gen=lambda r: (lambda n: lines(n, *(row(r.randint(-9, 9) for _ in range(n)) for _ in range(n))))(r.randint(1, 8)),
        big=[lambda r: lines(150, *(row(r.randint(-10**6, 10**6) for _ in range(150)) for _ in range(150)))],
    ),
    # ---------------- py-ichki-funksiyalar ----------------
    dict(
        lesson="py-ichki-funksiyalar", slug="py-b-skalyar-kopaytma", title="Skalyar ko'paytma", difficulty="Easy",
        statement="""
Ikkita bir xil uzunlikdagi vektor berilgan. Ularning skalyar ko'paytmasini toping: `a₁·b₁ + a₂·b₂ + … + aₙ·bₙ`.

`zip` va `sum` bilan bitta qatorda yozish mumkin.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 10^4). Ikkinchi va uchinchi qatorlarda `n` tadan butun son (|x| ≤ 10^9).",
        output_format="Bitta son.",
        solution="""
n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
print(sum(x * y for x, y in zip(a, b)))
""",
        brute="""
n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
s = 0
for i in range(n):
    s += a[i] * b[i]
print(s)
""",
        wrong=["""
n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
print(sum(a) * sum(b))
""", """
n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
print(sum(x + y for x, y in zip(a, b)))
"""],
        tests=[lines(3, "1 2 3", "4 5 6"), lines(1, "-5", "5"), lines(2, "1 -1", "1 1"),
               lines(2, "1000000000 1000000000", "1000000000 -1000000000")],
        gen=lambda r: (lambda n: lines(n, row(r.randint(-20, 20) for _ in range(n)), row(r.randint(-20, 20) for _ in range(n))))(r.randint(1, 10)),
        big=[lambda r: lines(10**4, row(r.randint(-10**9, 10**9) for _ in range(10**4)), row(r.randint(-10**9, 10**9) for _ in range(10**4)))],
    ),
    dict(
        lesson="py-ichki-funksiyalar", slug="py-b-monoton", title="O'suvchimi yoki kamayuvchimi?", difficulty="Medium",
        statement="""
Ketma-ketlik berilgan. Agar har bir element oldingisidan qat'iy katta bo'lsa — `O'suvchi`, har biri oldingisidan qat'iy kichik bo'lsa — `Kamayuvchi`, aks holda — `Hech biri` chiqaring.

`all()` va `zip(a, a[1:])` juftligi bu yerda juda qulay.
""",
        input_format="Birinchi qatorda `n` (2 ≤ n ≤ 3·10^4), ikkinchi qatorda `n` ta butun son (|x| ≤ 10^9).",
        output_format="`O'suvchi`, `Kamayuvchi` yoki `Hech biri`.",
        solution="""
n = int(input())
a = list(map(int, input().split()))
if all(x < y for x, y in zip(a, a[1:])):
    print("O'suvchi")
elif all(x > y for x, y in zip(a, a[1:])):
    print("Kamayuvchi")
else:
    print("Hech biri")
""",
        brute="""
n = int(input())
a = list(map(int, input().split()))
if a == sorted(set(a)):
    print("O'suvchi")
elif a == sorted(set(a), reverse=True):
    print("Kamayuvchi")
else:
    print("Hech biri")
""",
        wrong=["""
n = int(input())
a = list(map(int, input().split()))
if a == sorted(a):
    print("O'suvchi")
elif a == sorted(a, reverse=True):
    print("Kamayuvchi")
else:
    print("Hech biri")
""", """
n = int(input())
a = list(map(int, input().split()))
if a[0] < a[-1]:
    print("O'suvchi")
elif a[0] > a[-1]:
    print("Kamayuvchi")
else:
    print("Hech biri")
"""],
        tests=[lines(4, "1 3 5 9"), lines(3, "9 5 1"), lines(3, "1 1 2"), lines(2, "5 5"), lines(4, "1 5 2 9"),
               lines(2, "-1 -2")],
        gen=monotone_case,
        random=10,
        big=[lambda r: lines(30000, row(range(-15000, 15000)))],
    ),
    dict(
        lesson="py-ichki-funksiyalar", slug="py-b-ustun-nomi", title="Jadval ustuni nomi", difficulty="Hard",
        statement="""
Elektron jadvallarda ustunlar harflar bilan nomlanadi: `1 → A`, `2 → B`, …, `26 → Z`, `27 → AA`, `28 → AB`, …, `52 → AZ`, `53 → BA`, …, `702 → ZZ`, `703 → AAA`.

Ustun raqami `n` berilgan, uning nomini chiqaring. `divmod` va `chr(ord("A") + ...)` dan foydalaning. Diqqat: bu oddiy 26 lik sanoq sistemasi emas — unda nol raqami yo'q.
""",
        input_format="Bitta butun son `n` (1 ≤ n ≤ 10^18).",
        output_format="Ustun nomi (katta lotin harflari).",
        solution="""
n = int(input())
nom = ""
while n > 0:
    n, q = divmod(n - 1, 26)
    nom = chr(ord("A") + q) + nom
print(nom)
""",
        brute="""
import string
n = int(input())
length = 1
count = 26
while n > count:
    n -= count
    length += 1
    count *= 26
n -= 1
out = []
for _ in range(length):
    n, d = divmod(n, 26)
    out.append(string.ascii_uppercase[d])
print("".join(reversed(out)))
""",
        wrong=["""
n = int(input())
nom = ""
while n > 0:
    n, q = divmod(n, 26)
    nom = chr(ord("A") + q - 1) + nom
print(nom)
""", """
n = int(input())
nom = ""
while n > 0:
    n, q = divmod(n, 26)
    nom = chr(ord("A") + q) + nom
print(nom)
"""],
        tests=[lines(1), lines(26), lines(27), lines(28), lines(52), lines(53), lines(702), lines(703), lines(18278),
               lines(10**18)],
        gen=lambda r: lines(r.randint(1, 10**r.randint(1, 18))),
    ),
]
