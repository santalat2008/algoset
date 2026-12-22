import string

FILE = "python/bonus/11-modullar-bonus.toml"
HEADER = "Python yo'nalishi — 11-modullar. Bonus masalalar."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


def row(xs):
    return " ".join(str(x) for x in xs)


def anagram_case(r):
    a = "".join(r.choice("abcde") for _ in range(r.randint(1, 10)))
    b = list(a)
    r.shuffle(b)
    b = "".join(b)
    if r.random() < 0.5:
        i = r.randrange(len(b))
        b = b[:i] + r.choice("abcde") + b[i + 1:]
    return lines(a, b)


def squares_case(r):
    a = r.randint(1, 10**r.randint(1, 18))
    b = a + r.randint(0, 10**r.randint(0, 18))
    return lines(f"{a} {min(b, 10**18)}")


PROBLEMS = [
    # ---------------- py-import ----------------
    dict(
        lesson="py-import", slug="py-b-gipotenuza", title="Gipotenuza", difficulty="Easy",
        statement="""
To'g'ri burchakli uchburchakning katetlari `a` va `b` berilgan. Gipotenuzani `math` modulidan foydalanib toping (`math.sqrt` yoki `math.hypot`).

Javob `10^-6` aniqlikda tekshiriladi, shuning uchun uni yaxlitlamasdan chiqaring.
""",
        input_format="Bitta qatorda `a b` (1 ≤ a, b ≤ 10^6, butun).",
        output_format="Bitta son — gipotenuza uzunligi.",
        checker="float_tolerance",
        solution="""
import math

a, b = map(int, input().split())
print(math.hypot(a, b))
""",
        brute="""
a, b = map(int, input().split())
print("%.9f" % ((a * a + b * b) ** 0.5))
""",
        wrong=["""
import math

a, b = map(int, input().split())
print(round(math.hypot(a, b), 2))
""", """
a, b = map(int, input().split())
print(a + b)
"""],
        tests=[lines("3 4"), lines("1 1"), lines("5 12"), lines("1000000 1000000"), lines("1 1000000"), lines("2 3")],
        gen=lambda r: lines(f"{r.randint(1, 10**6)} {r.randint(1, 10**6)}"),
    ),
    dict(
        lesson="py-import", slug="py-b-doira", title="Doira yuzi va uzunligi", difficulty="Medium",
        statement="""
Doira radiusi `r` berilgan. Birinchi qatorda doira yuzini (`π·r²`), ikkinchi qatorda aylana uzunligini (`2·π·r`) chiqaring. `math.pi` dan foydalaning — `3.14` yetarlicha aniq emas.

Javob `10^-6` nisbiy aniqlikda tekshiriladi.
""",
        input_format="Bitta butun son `r` (1 ≤ r ≤ 10^6).",
        output_format="Ikki qator: yuz va uzunlik.",
        checker="float_tolerance",
        solution="""
import math

r = int(input())
print(math.pi * r * r)
print(2 * math.pi * r)
""",
        brute="""
from math import pi
r = int(input())
print("%.6f" % (pi * r ** 2))
print("%.6f" % (pi * 2 * r))
""",
        wrong=["""
r = int(input())
print(3.14 * r * r)
print(2 * 3.14 * r)
""", """
import math

r = int(input())
print(2 * math.pi * r)
print(math.pi * r * r)
"""],
        tests=[lines(1), lines(2), lines(10), lines(10**6), lines(7)],
        gen=lambda r: lines(r.randint(1, 10**6)),
    ),
    dict(
        lesson="py-import", slug="py-b-kvadratlar-soni", title="Oraliqdagi to'liq kvadratlar", difficulty="Hard",
        statement="""
`[a, b]` oraliqda nechta to'liq kvadrat (`1, 4, 9, 16, …`) bor?

Sonlar juda katta: `b ** 0.5` kasr son bilan hisoblanadi va `10^18` atrofida xato beradi. Aniq butun ildiz uchun `math.isqrt` dan foydalaning: oraliqdagi kvadratlar soni `isqrt(b) − isqrt(a − 1)`.
""",
        input_format="Bitta qatorda `a b` (1 ≤ a ≤ b ≤ 10^18).",
        output_format="Bitta son.",
        solution="""
import math

a, b = map(int, input().split())
print(math.isqrt(b) - math.isqrt(a - 1))
""",
        brute="""
def isqrt(n):
    lo, hi = 0, 2 * 10**9
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo
a, b = map(int, input().split())
print(isqrt(b) - isqrt(a - 1))
""",
        wrong=["""
a, b = map(int, input().split())
print(int(b ** 0.5) - int((a - 1) ** 0.5))
""", """
import math

a, b = map(int, input().split())
print(math.isqrt(b) - math.isqrt(a))
"""],
        tests=[lines("1 10"), lines("1 1"), lines("4 4"), lines("5 8"), lines("1 1000000000000000000"),
               lines("999999999999999999 1000000000000000000"), lines("999999998000000001 999999998000000001"),
               lines("999999998000000000 999999998000000000"), lines("16 25")],
        gen=squares_case,
        random=8,
    ),
    # ---------------- py-collections ----------------
    dict(
        lesson="py-collections", slug="py-b-anagrammi", title="Anagrammi?", difficulty="Easy",
        statement="""
Ikki so'z bir xil harflardan (har bir harf bir xil miqdorda) tuzilgan bo'lsa, ular **anagramma** deyiladi: `listen` va `silent`. `Counter` yordamida tekshiring: `Ha` yoki `Yo'q`.
""",
        input_format="Ikki qator, har birida so'z (1 dan 10^4 gacha kichik lotin harfi).",
        output_format="`Ha` yoki `Yo'q`.",
        solution="""
from collections import Counter

a = input()
b = input()
print("Ha" if Counter(a) == Counter(b) else "Yo'q")
""",
        brute="""
a = input()
b = input()
print("Ha" if sorted(a) == sorted(b) else "Yo'q")
""",
        wrong=["""
a = input()
b = input()
print("Ha" if set(a) == set(b) else "Yo'q")
""", """
a = input()
b = input()
print("Ha" if len(a) == len(b) else "Yo'q")
"""],
        tests=[lines("listen", "silent"), lines("aab", "abb"), lines("a", "a"), lines("abc", "abcd"), lines("aabb", "bbaa")],
        gen=anagram_case,
        random=10,
    ),
    dict(
        lesson="py-collections", slug="py-b-shaharlar", title="Shaharlar bo'yicha guruhlash", difficulty="Medium",
        statement="""
`n` ta odam va ular yashaydigan shahar berilgan. Shaharlarni alifbo tartibida chiqaring; har bir shahar qatorida — shahar nomi, ikki nuqta va shu shahardagi odamlar **kiritilgan tartibda**.

Masalan: `toshkent: ali vali`.

`defaultdict(list)` bu yerda juda qulay.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 2·10^4). Keyingi `n` qatorda `shahar ism` (kichik lotin harflari).",
        output_format="Har bir shahar uchun bitta qator.",
        solution="""
from collections import defaultdict

n = int(input())
guruh = defaultdict(list)
for _ in range(n):
    shahar, ism = input().split()
    guruh[shahar].append(ism)
for shahar in sorted(guruh):
    print(shahar + ":", *guruh[shahar])
""",
        brute="""
n = int(input())
rows = [input().split() for _ in range(n)]
for c in sorted(set(r[0] for r in rows)):
    print(c + ": " + " ".join(r[1] for r in rows if r[0] == c))
""",
        wrong=["""
from collections import defaultdict

n = int(input())
guruh = defaultdict(list)
for _ in range(n):
    shahar, ism = input().split()
    guruh[shahar].append(ism)
for shahar in sorted(guruh):
    print(shahar + ":", *sorted(guruh[shahar]))
""", """
from collections import defaultdict

n = int(input())
guruh = defaultdict(list)
for _ in range(n):
    shahar, ism = input().split()
    guruh[shahar].append(ism)
for shahar in guruh:
    print(shahar + ":", *guruh[shahar])
"""],
        tests=[lines(4, "toshkent vali", "samarqand bek", "toshkent ali", "buxoro zara"), lines(1, "a b"),
               lines(3, "x c", "x b", "x a")],
        gen=lambda r: (lambda n: lines(n, *(f"{r.choice(['toshkent', 'samarqand', 'buxoro', 'xiva'])} {r.choice(['ali', 'vali', 'bek', 'zara', 'anna'])}" for _ in range(n))))(r.randint(1, 15)),
        big=[lambda r: lines(20000, *(f"{''.join(r.choice('abc') for _ in range(3))} {''.join(r.choice('xyz') for _ in range(4))}" for _ in range(20000)))],
    ),
    dict(
        lesson="py-collections", slug="py-b-oyna-maksimumi", title="Sirpanuvchi oyna maksimumi", difficulty="Hard",
        statement="""
`n` ta son va oyna uzunligi `k` berilgan. Ketma-ket keladigan har bir `k` ta element (`a[0..k-1]`, `a[1..k]`, …) ichidagi eng katta qiymatni chiqaring — jami `n − k + 1` ta son.

Har bir oynada `max()` ni qayta hisoblash `n·k` amal oladi va katta testlarda sekin. `deque` da indekslarni shunday saqlangki, ularga mos qiymatlar kamayib borsin: yangi element kelganda o'zidan kichiklarni oxiridan chiqarib tashlaydi, oynadan chiqib ketgan indeks esa boshidan olinadi.
""",
        input_format="Birinchi qatorda `n k` (1 ≤ k ≤ n ≤ 10^5), ikkinchi qatorda `n` ta butun son (|x| ≤ 10^9).",
        output_format="`n − k + 1` ta son, bir qatorda.",
        time_limit_ms=2000,
        solution="""
from collections import deque

n, k = map(int, input().split())
a = list(map(int, input().split()))
d = deque()
natija = []
for i in range(n):
    while d and a[d[-1]] <= a[i]:
        d.pop()
    d.append(i)
    if d[0] <= i - k:
        d.popleft()
    if i >= k - 1:
        natija.append(a[d[0]])
print(*natija)
""",
        brute="""
n, k = map(int, input().split())
a = list(map(int, input().split()))
print(*[max(a[i:i + k]) for i in range(n - k + 1)])
""",
        wrong=["""
n, k = map(int, input().split())
a = list(map(int, input().split()))
print(*[max(a[i:i + k]) for i in range(n - k + 1)])
""", """
from collections import deque

n, k = map(int, input().split())
a = list(map(int, input().split()))
d = deque()
natija = []
for i in range(n):
    while d and a[d[-1]] <= a[i]:
        d.pop()
    d.append(i)
    if d[0] < i - k:
        d.popleft()
    if i >= k - 1:
        natija.append(a[d[0]])
print(*natija)
""", """
n, k = map(int, input().split())
a = list(map(int, input().split()))
print(*[max(a[i:i + k]) for i in range(n - k)])
"""],
        tests=[lines("8 3", "1 3 -1 -3 5 3 6 7"), lines("1 1", "5"), lines("4 4", "1 2 3 4"), lines("5 1", "5 4 3 2 1"),
               lines("5 2", "9 1 1 1 1")],
        gen=lambda r: (lambda n: lines(f"{n} {r.randint(1, n)}", row(r.randint(-9, 9) for _ in range(n))))(r.randint(1, 15)),
        random=10,
        big=[lambda r: lines("100000 50000", row(r.randint(0, 9) for _ in range(100000))),
             lambda r: lines("100000 30000", row(9 - i * 10 // 100000 for i in range(100000))),
             lambda r: lines("30000 10000", row(r.randint(-10**9, 10**9) for _ in range(30000)))],
    ),
]
