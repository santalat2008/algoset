FILE = "python/bonus/04-sikllar-bonus.toml"
HEADER = "Python yo'nalishi — 04-sikllar. Bonus masalalar (ro'yxatsiz, faqat sikllar)."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


def nums(*xs):
    return " ".join(str(x) for x in xs) + "\n"


def seq_until_zero(r, n, lo, hi):
    xs = [r.randint(lo, hi) for _ in range(n)]
    xs = [x if x != 0 else 1 for x in xs]
    return lines(*(xs + [0]))


PROBLEMS = [
    # ---------------- py-while ----------------
    dict(
        lesson="py-while", slug="py-b-raqamlar-yigindisi", title="Raqamlar yig'indisi", difficulty="Easy",
        statement="""
Manfiy bo'lmagan butun son `n` berilgan. Uning raqamlari yig'indisini `while` sikli yordamida toping (`str()` ishlatmasdan urinib ko'ring).
""",
        input_format="Bitta butun son `n` (0 ≤ n ≤ 10^18).",
        output_format="Bitta son — raqamlar yig'indisi.",
        solution="""
n = int(input())
s = 0
while n > 0:
    s += n % 10
    n //= 10
print(s)
""",
        brute="""
print(sum(int(c) for c in input().strip()))
""",
        wrong=["""
n = int(input())
s = 0
while n > 9:
    s += n % 10
    n //= 10
print(s)
""", """
n = int(input())
s = 0
while n > 0:
    s += n % 10
    n = n / 10
print(int(s))
"""],
        tests=[lines(1234), lines(0), lines(7), lines(10), lines(999999999999999999), lines(10**18), lines(505)],
        gen=lambda r: lines(r.randint(0, 10**18)),
    ),
    dict(
        lesson="py-while", slug="py-b-teskari-son", title="Teskari son", difficulty="Medium",
        statement="""
Musbat butun son `n` berilgan. Uning raqamlarini teskari tartibda yozib hosil bo'lgan **sonni** chiqaring. Boshidagi nollar yozilmaydi: `1200` → `21`.
""",
        input_format="Bitta butun son `n` (1 ≤ n ≤ 10^18).",
        output_format="Bitta son.",
        solution="""
n = int(input())
r = 0
while n > 0:
    r = r * 10 + n % 10
    n //= 10
print(r)
""",
        brute="""
print(int(input().strip()[::-1]))
""",
        wrong=["""
print(input().strip()[::-1])
""", """
n = int(input())
r = 0
while n > 10:
    r = r * 10 + n % 10
    n //= 10
print(r)
"""],
        tests=[lines(1234), lines(1200), lines(1), lines(10), lines(10**18), lines(900000000000000001), lines(55)],
        gen=lambda r: lines(r.randint(1, 10**r.randint(1, 18))),
    ),
    dict(
        lesson="py-while", slug="py-b-ikkilik", title="Ikkilik ko'rinish", difficulty="Hard",
        statement="""
Manfiy bo'lmagan butun son `n` berilgan. Uni ikkilik sanoq sistemasida yozing. `bin()` va `format()` funksiyalarini ishlatmang — `while` sikli va `% 2`, `// 2` amallari yetarli.

Masalan, `6` → `110`, `0` → `0`.
""",
        input_format="Bitta butun son `n` (0 ≤ n ≤ 10^18).",
        output_format="`n` ning ikkilik yozuvi (boshida ortiqcha nollarsiz).",
        solution="""
n = int(input())
if n == 0:
    print(0)
else:
    s = ""
    while n > 0:
        s = str(n % 2) + s
        n //= 2
    print(s)
""",
        brute="""
print(bin(int(input()))[2:])
""",
        wrong=["""
n = int(input())
s = ""
while n > 0:
    s = str(n % 2) + s
    n //= 2
print(s)
""", """
n = int(input())
s = ""
while n > 0:
    s += str(n % 2)
    n //= 2
print(s if s else 0)
"""],
        tests=[lines(6), lines(0), lines(1), lines(2), lines(255), lines(256), lines(10**18), lines(2**59 - 1)],
        gen=lambda r: lines(r.randint(0, 10**r.randint(1, 18))),
    ),
    # ---------------- py-for-range ----------------
    dict(
        lesson="py-for-range", slug="py-b-faktorial", title="Faktorial", difficulty="Easy",
        statement="""
`n! = 1 · 2 · 3 · … · n` (ta'rif bo'yicha `0! = 1`). `n` berilgan, `n!` ni `for` sikli bilan hisoblang. Python katta sonlar bilan bemalol ishlaydi.
""",
        input_format="Bitta butun son `n` (0 ≤ n ≤ 1000).",
        output_format="Bitta son — `n!`.",
        solution="""
n = int(input())
f = 1
for i in range(1, n + 1):
    f *= i
print(f)
""",
        brute="""
import math
print(math.factorial(int(input())))
""",
        wrong=["""
n = int(input())
f = 1
for i in range(1, n):
    f *= i
print(f)
""", """
n = int(input())
f = 0
for i in range(1, n + 1):
    f *= i
print(f)
"""],
        tests=[lines(5), lines(0), lines(1), lines(2), lines(20), lines(21), lines(1000), lines(500)],
        gen=lambda r: lines(r.randint(0, 1000)),
    ),
    dict(
        lesson="py-for-range", slug="py-b-ishora-almashuvchi", title="Ishorasi almashuvchi yig'indi", difficulty="Medium",
        statement="""
`1 − 2 + 3 − 4 + 5 − … ± n` yig'indisini hisoblang: toq sonlar qo'shiladi, juft sonlar ayiriladi.
""",
        input_format="Bitta butun son `n` (1 ≤ n ≤ 3·10^5).",
        output_format="Bitta son — yig'indi.",
        solution="""
n = int(input())
s = 0
for i in range(1, n + 1):
    if i % 2 == 1:
        s += i
    else:
        s -= i
print(s)
""",
        brute="""
n = int(input())
print((n + 1) // 2 if n % 2 == 1 else -(n // 2))
""",
        wrong=["""
n = int(input())
s = 0
for i in range(1, n):
    if i % 2 == 1:
        s += i
    else:
        s -= i
print(s)
""", """
n = int(input())
s = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        s += i
    else:
        s -= i
print(s)
"""],
        tests=[lines(5), lines(1), lines(2), lines(3), lines(300000), lines(299999)],
        gen=lambda r: lines(r.randint(1, 300000)),
    ),
    dict(
        lesson="py-for-range", slug="py-b-ikkinchi-katta", title="Ikkinchi eng katta", difficulty="Hard",
        statement="""
`n` ta butun son ketma-ket kiritiladi. Ular orasidagi **ikkinchi eng katta har xil** qiymatni toping. Masalan, `5 9 9 7` uchun javob `7`. Agar hamma sonlar bir xil bo'lsa, `Yo'q` chiqaring.

Ro'yxat ishlatmasdan, sonlarni o'qish davomida ikkita o'zgaruvchida eng katta va ikkinchi eng kattani saqlab boring.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 3·10^4). Keyingi `n` qatorda bittadan butun son (|x| ≤ 10^9).",
        output_format="Ikkinchi eng katta qiymat yoki `Yo'q`.",
        solution="""
n = int(input())
birinchi = None
ikkinchi = None
for _ in range(n):
    x = int(input())
    if birinchi is None or x > birinchi:
        if birinchi is not None:
            ikkinchi = birinchi
        birinchi = x
    elif x < birinchi and (ikkinchi is None or x > ikkinchi):
        ikkinchi = x
if ikkinchi is None:
    print("Yo'q")
else:
    print(ikkinchi)
""",
        brute="""
n = int(input())
xs = sorted(set(int(input()) for _ in range(n)))
print(xs[-2] if len(xs) > 1 else "Yo'q")
""",
        wrong=["""
n = int(input())
xs = sorted(int(input()) for _ in range(n))
print(xs[-2] if n > 1 else "Yo'q")
""", """
n = int(input())
birinchi = 0
ikkinchi = 0
for _ in range(n):
    x = int(input())
    if x > birinchi:
        ikkinchi = birinchi
        birinchi = x
    elif x < birinchi and x > ikkinchi:
        ikkinchi = x
print(ikkinchi if ikkinchi != 0 else "Yo'q")
""", """
n = int(input())
birinchi = None
ikkinchi = None
for _ in range(n):
    x = int(input())
    if birinchi is None or x > birinchi:
        birinchi = x
    elif x < birinchi and (ikkinchi is None or x > ikkinchi):
        ikkinchi = x
print("Yo'q" if ikkinchi is None else ikkinchi)
"""],
        tests=[lines(4, 5, 9, 9, 7), lines(1, 42), lines(3, 7, 7, 7), lines(3, -5, -2, -9), lines(2, 1, 2),
               lines(2, 2, 1), lines(5, 0, 0, -1, 0, 0), lines(4, 1, 2, 3, 4)],
        gen=lambda r: (lambda n: lines(n, *(r.randint(-5, 5) for _ in range(n))))(r.randint(1, 8)),
        random=10,
        big=[lambda r: lines(30000, *(r.randint(-10**9, 10**9) for _ in range(30000)))],
    ),
    # ---------------- py-break-continue ----------------
    dict(
        lesson="py-break-continue", slug="py-b-musbatlar-nolgacha", title="Nolgacha musbatlar", difficulty="Easy",
        statement="""
Har bir qatorda bittadan butun son kiritiladi; ketma-ketlik `0` bilan tugaydi (`0` ning o'zi hisobga kirmaydi). Faqat **musbat** sonlar yig'indisini chiqaring. Manfiylarni `continue` bilan o'tkazib yuboring, `0` kelganda `break` qiling.
""",
        input_format="Bir nechta qator, har birida butun son (|x| ≤ 10^9). Oxirgi qator — `0`. Sonlar soni 3·10^4 dan oshmaydi.",
        output_format="Bitta son — musbat sonlar yig'indisi.",
        solution="""
s = 0
while True:
    x = int(input())
    if x == 0:
        break
    if x < 0:
        continue
    s += x
print(s)
""",
        brute="""
import sys
xs = [int(t) for t in sys.stdin.read().split()]
xs = xs[:xs.index(0)]
print(sum(x for x in xs if x > 0))
""",
        wrong=["""
s = 0
while True:
    x = int(input())
    if x == 0:
        break
    s += x
print(s)
""", """
s = 0
while True:
    x = int(input())
    if x < 0:
        continue
    s += x
    if x == 0:
        break
print(s - 1)
"""],
        tests=[lines(5, -3, 2, 0), lines(0), lines(-1, -2, 0), lines(10**9, 10**9, 0), lines(1, 0)],
        gen=lambda r: seq_until_zero(r, r.randint(1, 10), -20, 20),
        big=[lambda r: seq_until_zero(r, 30000 - 1, -10**9, 10**9)],
    ),
    dict(
        lesson="py-break-continue", slug="py-b-tubmi", time_limit_ms=2000, title="Tub sonmi?", difficulty="Medium",
        statement="""
Butun son `n` berilgan. U tub bo'lsa `Tub`, aks holda `Tub emas` chiqaring. (1 tub emas.)

`n` juda katta bo'lishi mumkin: bo'luvchilarni faqat `√n` gacha tekshiring va bo'luvchi topilishi bilan `break` qiling.
""",
        input_format="Bitta butun son `n` (1 ≤ n ≤ 10^12).",
        output_format="`Tub` yoki `Tub emas`.",
        solution="""
n = int(input())
tub = n >= 2
d = 2
while d * d <= n:
    if n % d == 0:
        tub = False
        break
    d += 1
print("Tub" if tub else "Tub emas")
""",
        brute="""
n = int(input())
def tubmi(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
print("Tub" if tubmi(n) else "Tub emas")
""",
        wrong=["""
n = int(input())
tub = True
d = 2
while d * d <= n:
    if n % d == 0:
        tub = False
        break
    d += 1
print("Tub" if tub else "Tub emas")
""", """
n = int(input())
tub = n >= 2
for d in range(2, n):
    if n % d == 0:
        tub = False
        break
print("Tub" if tub else "Tub emas")
""", """
n = int(input())
tub = n >= 2
d = 2
while d * d < n:
    if n % d == 0:
        tub = False
        break
    d += 1
print("Tub" if tub else "Tub emas")
"""],
        tests=[lines(7), lines(1), lines(2), lines(4), lines(9), lines(25), lines(999999999989),
               lines(999999000001), lines(10**12), lines(97), lines(999966000289)],
        gen=lambda r: lines(r.randint(1, 10**4)),
    ),
    dict(
        lesson="py-break-continue", slug="py-b-pifagor", time_limit_ms=2000, title="Pifagor uchliklari", difficulty="Hard",
        statement="""
`a² + b² = c²` tenglikni qanoatlantiradigan va `1 ≤ a < b < c ≤ n` bo'lgan butun sonlar uchliklari nechta?

Masalan, `n = 13` uchun: `(3, 4, 5)`, `(6, 8, 10)`, `(5, 12, 13)` — javob `3`.

Ichma-ich sikllardan foydalaning; `c` ni uchinchi sikl bilan qidirish o'rniga `math.isqrt` yoki `int(x ** 0.5)` bilan tekshirsangiz tezroq ishlaydi.
""",
        input_format="Bitta butun son `n` (1 ≤ n ≤ 500).",
        output_format="Bitta son — uchliklar soni.",
        solution="""
n = int(input())
soni = 0
for a in range(1, n + 1):
    for b in range(a + 1, n + 1):
        k = a * a + b * b
        if k > n * n:
            break
        c = int(k ** 0.5)
        while c * c < k:
            c += 1
        while c * c > k:
            c -= 1
        if c * c == k:
            soni += 1
print(soni)
""",
        brute="""
n = int(input())
kv = set(c * c for c in range(1, n + 1))
print(sum(1 for a in range(1, n + 1) for b in range(a + 1, n + 1) if a * a + b * b in kv))
""",
        wrong=["""
n = int(input())
soni = 0
for a in range(1, n + 1):
    for b in range(1, n + 1):
        k = a * a + b * b
        c = int(k ** 0.5)
        if c * c == k and c <= n:
            soni += 1
print(soni)
""", """
n = int(input())
soni = 0
for a in range(1, n):
    for b in range(a + 1, n):
        k = a * a + b * b
        c = int(k ** 0.5)
        if c * c == k and c < n:
            soni += 1
print(soni)
"""],
        tests=[lines(13), lines(1), lines(4), lines(5), lines(10), lines(100), lines(500), lines(499)],
        gen=lambda r: lines(r.randint(1, 300)),
    ),
]
