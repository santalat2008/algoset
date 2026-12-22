FILE = "python/bonus/13-ilgor-bonus.toml"
HEADER = "Python yo'nalishi — 13-ilg'or mavzular. Bonus masalalar."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


def row(xs):
    return " ".join(str(x) for x in xs)


def grid(r, n, m, p):
    g = [["#" if r.random() < p else "." for _ in range(m)] for _ in range(n)]
    g[0][0] = "."
    g[-1][-1] = "."
    return lines(f"{n} {m}", *("".join(x) for x in g))


PROBLEMS = [
    # ---------------- py-generator ----------------
    dict(
        lesson="py-generator", slug="py-b-kvadratlar-generatori", title="Kvadratlar generatori", difficulty="Easy",
        statement="""
`kvadratlar(n)` generatorini yozing: u `1, 4, 9, 16, …` to'liq kvadratlarni `n` dan oshmaguncha `yield` qilsin. Generatordan olingan sonlarni bir qatorda chiqaring.
""",
        input_format="Bitta butun son `n` (1 ≤ n ≤ 10^8).",
        output_format="`n` dan oshmaydigan to'liq kvadratlar, bir qatorda.",
        solution="""
def kvadratlar(n):
    i = 1
    while i * i <= n:
        yield i * i
        i += 1


n = int(input())
print(*kvadratlar(n))
""",
        brute="""
import math
n = int(input())
print(" ".join(str(i * i) for i in range(1, math.isqrt(n) + 1)))
""",
        wrong=["""
def kvadratlar(n):
    i = 1
    while i * i < n:
        yield i * i
        i += 1


print(*kvadratlar(int(input())))
""", """
def kvadratlar(n):
    i = 0
    while i * i <= n:
        yield i * i
        i += 1


print(*kvadratlar(int(input())))
"""],
        tests=[lines(30), lines(1), lines(3), lines(4), lines(100), lines(10**8), lines(99999999)],
        gen=lambda r: lines(r.randint(1, 10**r.randint(1, 8))),
    ),
    dict(
        lesson="py-generator", slug="py-b-kollats-generatori", title="Kollats generatori", difficulty="Medium",
        statement="""
`kollats(n)` generatori Kollats ketma-ketligini `yield` qilsin: `n` dan boshlanadi; juft son ikkiga bo'linadi, toq son `3n + 1` ga almashadi; `1` ga yetganda (uni ham `yield` qilib) to'xtaydi.

Ketma-ketlikni ro'yxatga yig'masdan, generator bo'ylab bir marta o'tib, uning **uzunligini** va **eng katta** elementini chiqaring.
""",
        input_format="Bitta butun son `n` (1 ≤ n ≤ 10^12).",
        output_format="Bitta qatorda ikki son: uzunlik va eng katta element.",
        solution="""
def kollats(n):
    while n != 1:
        yield n
        n = n // 2 if n % 2 == 0 else 3 * n + 1
    yield 1


n = int(input())
uzunlik = 0
eng_katta = 0
for x in kollats(n):
    uzunlik += 1
    eng_katta = max(eng_katta, x)
print(uzunlik, eng_katta)
""",
        brute="""
n = int(input())
seq = [n]
while seq[-1] != 1:
    x = seq[-1]
    seq.append(x // 2 if x % 2 == 0 else 3 * x + 1)
print(len(seq), max(seq))
""",
        wrong=["""
def kollats(n):
    while n != 1:
        yield n
        n = n // 2 if n % 2 == 0 else 3 * n + 1


n = int(input())
s = list(kollats(n))
print(len(s), max(s) if s else 1)
""", """
def kollats(n):
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        yield n


n = int(input())
s = list(kollats(n))
print(len(s) + 1, max(s) if s else 1)
"""],
        tests=[lines(6), lines(1), lines(2), lines(27), lines(837799), lines(10**12), lines(999999999999), lines(7)],
        gen=lambda r: lines(r.randint(1, 10**r.randint(1, 12))),
    ),
    dict(
        lesson="py-generator", slug="py-b-tub-generator", title="Cheksiz tub sonlar generatori", difficulty="Hard",
        statement="""
**Cheksiz** generator `tub_sonlar()` yozing: u `2, 3, 5, 7, 11, …` tub sonlarni ketma-ket `yield` qilsin. Har bir yangi nomzodni faqat avval topilgan, kvadrati nomzoddan oshmaydigan tub sonlarga bo'lib tekshiring.

Generatordan birinchi `n` ta tub sonni oling (`itertools.islice` yoki `next()` bilan) va `n`-chi tub sonni hamda birinchi `n` ta tub son yig'indisini chiqaring.
""",
        input_format="Bitta butun son `n` (1 ≤ n ≤ 10^4).",
        output_format="Bitta qatorda ikki son: `n`-chi tub son va yig'indi.",
        time_limit_ms=2000,
        solution="""
from itertools import islice


def tub_sonlar():
    topilgan = []
    x = 2
    while True:
        tub = True
        for p in topilgan:
            if p * p > x:
                break
            if x % p == 0:
                tub = False
                break
        if tub:
            topilgan.append(x)
            yield x
        x += 1


n = int(input())
birinchilar = list(islice(tub_sonlar(), n))
print(birinchilar[-1], sum(birinchilar))
""",
        brute="""
n = int(input())
N = 120000
sieve = bytearray([1]) * (N + 1)
sieve[0] = sieve[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
ps = [i for i in range(N + 1) if sieve[i]][:n]
print(ps[-1], sum(ps))
""",
        wrong=["""
from itertools import islice


def tub_sonlar():
    x = 2
    while True:
        if all(x % d for d in range(2, x)):
            yield x
        x += 1


n = int(input())
b = list(islice(tub_sonlar(), n))
print(b[-1], sum(b))
""", """
from itertools import islice


def tub_sonlar():
    yield 2
    x = 3
    while True:
        if all(x % d for d in range(3, int(x ** 0.5) + 1, 2)):
            yield x
        x += 2


n = int(input())
b = list(islice(tub_sonlar(), n))
print(b[-1], sum(b) - 2)
"""],
        tests=[lines(5), lines(1), lines(2), lines(100), lines(10**4), lines(9999), lines(1000)],
        gen=lambda r: lines(r.randint(1, 10**4)),
        random=4,
    ),
    # ---------------- py-dekorator ----------------
    dict(
        lesson="py-dekorator", slug="py-b-chaqiruvlar-sanogi", title="Chaqiruvlar sanog'i", difficulty="Easy",
        statement="""
`sanagich` dekoratorini yozing: u bezatilgan funksiya necha marta chaqirilganini hisoblasin (masalan, `wrapper.soni` atributida). Uni oddiy (keshsiz) rekursiv Fibonachchi funksiyasiga qo'llang:

```
@sanagich
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
```

`fib(n)` qiymatini va hisoblash davomida `fib` jami necha marta chaqirilganini chiqaring.
""",
        input_format="Bitta butun son `n` (0 ≤ n ≤ 22).",
        output_format="Bitta qatorda ikki son: `fib(n)` va chaqiruvlar soni.",
        solution="""
def sanagich(f):
    def wrapper(*args):
        wrapper.soni += 1
        return f(*args)
    wrapper.soni = 0
    return wrapper


@sanagich
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


n = int(input())
print(fib(n), fib.soni)
""",
        brute="""
n = int(input())
a, b = 0, 1
F = [0, 1]
for i in range(2, n + 3):
    F.append(F[-1] + F[-2])
print(F[n], 2 * F[n + 1] - 1)
""",
        wrong=["""
def sanagich(f):
    def wrapper(*args):
        wrapper.soni += 1
        return f(*args)
    wrapper.soni = 0
    return wrapper


@sanagich
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


n = int(input())
print(fib(n), fib.soni - 1)
""", """
from functools import lru_cache
soni = 0


@lru_cache(maxsize=None)
def fib(n):
    global soni
    soni += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)


n = int(input())
print(fib(n), soni)
"""],
        tests=[lines(5), lines(0), lines(1), lines(2), lines(10), lines(22), lines(20)],
        gen=lambda r: lines(r.randint(0, 22)),
    ),
    dict(
        lesson="py-dekorator", slug="py-b-zinapoya", title="Zinapoya", difficulty="Medium",
        statement="""
Zinapoyada `n` ta pog'ona bor. Bir qadamda 1, 2 yoki 3 pog'ona ko'tarilish mumkin. Yuqoriga necha xil usulda chiqish mumkin?

Masalan, `n = 3`: `1+1+1`, `1+2`, `2+1`, `3` — 4 usul. (`n = 0` uchun javob 1.)

Rekursiv funksiyani `@lru_cache` bilan bezating — keshsiz u juda sekin ishlaydi. Rekursiya 500 qavat chuqurlashadi: Python 3.8 da `lru_cache` har bir chaqiruvni chuqurlik hisobiga qo'shadi, shuning uchun boshida `sys.setrecursionlimit(10000)` yozing, aks holda `RecursionError` chiqadi.
""",
        input_format="Bitta butun son `n` (0 ≤ n ≤ 500).",
        output_format="Bitta son — usullar soni.",
        solution="""
import sys
from functools import lru_cache

sys.setrecursionlimit(10000)


@lru_cache(maxsize=None)
def usullar(n):
    if n < 0:
        return 0
    if n == 0:
        return 1
    return usullar(n - 1) + usullar(n - 2) + usullar(n - 3)


print(usullar(int(input())))
""",
        brute="""
n = int(input())
d = [1, 1, 2]
for i in range(3, n + 1):
    d.append(d[-1] + d[-2] + d[-3])
print(d[n])
""",
        wrong=["""
def usullar(n):
    if n < 0:
        return 0
    if n == 0:
        return 1
    return usullar(n - 1) + usullar(n - 2) + usullar(n - 3)


print(usullar(int(input())))
""", """
from functools import lru_cache


@lru_cache(maxsize=None)
def usullar(n):
    if n <= 1:
        return 1
    return usullar(n - 1) + usullar(n - 2)


print(usullar(int(input())))
"""],
        tests=[lines(3), lines(0), lines(1), lines(2), lines(4), lines(50), lines(500)],
        gen=lambda r: lines(r.randint(0, 500)),
    ),
    dict(
        lesson="py-dekorator", slug="py-b-tosiqli-yollar", title="To'siqli yo'llar", difficulty="Hard",
        statement="""
`n × m` maydon berilgan: `.` — bo'sh katak, `#` — to'siq. Chap-yuqori katakdan o'ng-pastki katakka faqat **o'ngga** yoki **pastga** yurib, to'siqlarga kirmasdan necha xil yo'l bilan borish mumkin? Javob katta bo'lishi mumkin — uni `10^9 + 7` ga bo'lgandagi qoldiqni chiqaring.

`yollar(i, j)` — `(i, j)` katakdan oxirgacha bo'lgan yo'llar soni. Uni rekursiv yozib, `@lru_cache` bilan keshlang. Boshlang'ich va oxirgi kataklar doim bo'sh.
""",
        input_format="Birinchi qatorda `n m` (1 ≤ n, m ≤ 60). Keyingi `n` qatorda `m` ta belgidan iborat satr.",
        output_format="Bitta son.",
        solution="""
import sys
from functools import lru_cache

sys.setrecursionlimit(10000)
MOD = 10**9 + 7
n, m = map(int, input().split())
maydon = [input() for _ in range(n)]


@lru_cache(maxsize=None)
def yollar(i, j):
    if i >= n or j >= m or maydon[i][j] == "#":
        return 0
    if i == n - 1 and j == m - 1:
        return 1
    return (yollar(i + 1, j) + yollar(i, j + 1)) % MOD


print(yollar(0, 0))
""",
        brute="""
n, m = map(int, input().split())
g = [input() for _ in range(n)]
d = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(n - 1, -1, -1):
    for j in range(m - 1, -1, -1):
        if g[i][j] == "#":
            d[i][j] = 0
        elif i == n - 1 and j == m - 1:
            d[i][j] = 1
        else:
            d[i][j] = d[i + 1][j] + d[i][j + 1]
print(d[0][0] % (10**9 + 7))
""",
        wrong=["""
import sys
from functools import lru_cache

sys.setrecursionlimit(10000)
n, m = map(int, input().split())
maydon = [input() for _ in range(n)]


@lru_cache(maxsize=None)
def yollar(i, j):
    if i >= n or j >= m or maydon[i][j] == "#":
        return 0
    if i == n - 1 and j == m - 1:
        return 1
    return (yollar(i + 1, j) + yollar(i, j + 1)) % (10**9 + 9)


print(yollar(0, 0))
""", """
import sys
from functools import lru_cache

sys.setrecursionlimit(10000)
MOD = 10**9 + 7
n, m = map(int, input().split())
maydon = [input() for _ in range(n)]


@lru_cache(maxsize=None)
def yollar(i, j):
    if i >= n or j >= m:
        return 0
    if i == n - 1 and j == m - 1:
        return 1
    return (yollar(i + 1, j) + yollar(i, j + 1)) % MOD


print(yollar(0, 0))
"""],
        tests=[lines("3 3", "...", ".#.", "..."), lines("1 1", "."), lines("2 2", ".#", "#."), lines("1 5", "....."),
               lines("60 60", *(["." * 60] * 60)), lines("3 4", "....", "#.#.", "....")],
        gen=lambda r: grid(r, r.randint(1, 8), r.randint(1, 8), 0.25),
        random=8,
        big=[lambda r: grid(r, 60, 60, 0.05), lambda r: grid(r, 60, 60, 0.15)],
    ),
    # ---------------- py-musobaqa-python ----------------
    dict(
        lesson="py-musobaqa-python", slug="py-b-eng-kop-takror", title="Eng ko'p takrorlangan", difficulty="Easy",
        statement="""
`n` ta son berilgan. Eng ko'p uchragan qiymatni va uning necha marta uchraganini chiqaring; bir nechta bo'lsa — eng kichik qiymatni.

`n` katta: hammasini `sys.stdin.read().split()` bilan bir yo'la o'qing va `Counter` dan foydalaning.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 10^5), ikkinchi qatorda `n` ta butun son (|x| ≤ 100).",
        output_format="Bitta qatorda: qiymat va uchrashlar soni.",
        solution="""
import sys
from collections import Counter

data = sys.stdin.read().split()
n = int(data[0])
c = Counter(map(int, data[1:n + 1]))
eng_kop = max(c.values())
qiymat = min(x for x in c if c[x] == eng_kop)
print(qiymat, eng_kop)
""",
        brute="""
n = int(input())
a = sorted(map(int, input().split()))
best_v, best_c = None, 0
i = 0
while i < n:
    j = i
    while j < n and a[j] == a[i]:
        j += 1
    if j - i > best_c:
        best_v, best_c = a[i], j - i
    i = j
print(best_v, best_c)
""",
        wrong=["""
import sys
from collections import Counter

data = sys.stdin.read().split()
c = Counter(map(int, data[1:]))
print(*c.most_common(1)[0])
""", """
import sys
from collections import Counter

data = sys.stdin.read().split()
c = Counter(data[1:])
v, k = min(c.items(), key=lambda t: (-t[1], t[0]))
print(v, k)
"""],
        tests=[lines(6, "3 1 3 2 1 5"), lines(1, "-100"), lines(4, "2 2 -3 -3"), lines(5, "10 9 10 9 100"),
               lines(3, "-5 -10 7")],
        gen=lambda r: (lambda n: lines(n, row(r.randint(-12, 12) for _ in range(n))))(r.randint(1, 20)),
        big=[lambda r: lines(10**5, row(r.randint(-100, 100) for _ in range(10**5)))],
    ),
    dict(
        lesson="py-musobaqa-python", slug="py-b-ikki-korsatkich", title="Byudjetga sig'adigan eng uzun bo'lak", difficulty="Medium",
        statement="""
`n` ta manfiy bo'lmagan son va byudjet `S` berilgan. Yig'indisi `S` dan oshmaydigan eng uzun **ketma-ket** bo'lak uzunligini toping (bunday bo'lak bo'lmasa — `0`).

Ikki ko'rsatkich usuli: o'ng chegarani birma-bir suring, yig'indi `S` dan oshib ketsa, chap chegarani o'ngga suring. Bu `O(n)` ishlaydi.
""",
        input_format="Birinchi qatorda `n S` (1 ≤ n ≤ 6·10^4, 0 ≤ S ≤ 10^9), ikkinchi qatorda `n` ta butun son (0 ≤ x ≤ 10^4).",
        output_format="Bitta son.",
        time_limit_ms=2000,
        solution="""
import sys

data = sys.stdin.read().split()
n, s = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
chap = 0
yigindi = 0
eng = 0
for ong in range(n):
    yigindi += a[ong]
    while yigindi > s:
        yigindi -= a[chap]
        chap += 1
    eng = max(eng, ong - chap + 1)
print(eng)
""",
        brute="""
n, s = map(int, input().split())
a = list(map(int, input().split()))
best = 0
for i in range(n):
    t = 0
    for j in range(i, n):
        t += a[j]
        if t > s:
            break
        best = max(best, j - i + 1)
print(best)
""",
        wrong=["""
n, s = map(int, input().split())
a = list(map(int, input().split()))
best = 0
for i in range(n):
    t = 0
    for j in range(i, n):
        t += a[j]
        if t > s:
            break
        best = max(best, j - i + 1)
print(best)
""", """
n, s = map(int, input().split())
a = sorted(map(int, input().split()))
t = 0
k = 0
for x in a:
    if t + x > s:
        break
    t += x
    k += 1
print(k)
"""],
        tests=[lines("6 7", "2 1 5 1 1 3"), lines("1 0", "5"), lines("1 5", "5"), lines("3 0", "0 0 0"),
               lines("5 10", "10 1 1 1 10"), lines("4 3", "9 1 1 9")],
        gen=lambda r: (lambda n: lines(f"{n} {r.randint(0, 30)}", row(r.randint(0, 10) for _ in range(n))))(r.randint(1, 15)),
        random=10,
        big=[lambda r: lines("60000 30000000", row(r.randint(0, 2000) for _ in range(60000))),
             lambda r: lines("60000 1000000000", row(r.randint(0, 10**4) for _ in range(60000)))],
    ),
    dict(
        lesson="py-musobaqa-python", slug="py-b-bisect-sorovlar", title="Nechtasi x dan oshmaydi?", difficulty="Hard",
        statement="""
`n` ta son va `q` ta so'rov berilgan. Har bir so'rov `x` uchun nechta son `x` dan **oshmasligini** (`≤ x`) chiqaring.

Har bir so'rovda butun ro'yxatni aylanish `n·q` amal oladi. Ro'yxatni bir marta saralab, `bisect.bisect_right` bilan har bir so'rovga `O(log n)` da javob bering. Javoblarni `"\\n".join(...)` bilan bir yo'la chiqaring.
""",
        input_format="Birinchi qatorda `n q` (1 ≤ n, q ≤ 2.5·10^4). Ikkinchi qatorda `n` ta son, uchinchi qatorda `q` ta so'rov (|qiymatlar| ≤ 10^4).",
        output_format="`q` qator — javoblar.",
        time_limit_ms=2000,
        solution="""
import sys
from bisect import bisect_right

data = sys.stdin.read().split()
n, q = int(data[0]), int(data[1])
a = sorted(map(int, data[2:2 + n]))
sorovlar = map(int, data[2 + n:2 + n + q])
print("\\n".join(str(bisect_right(a, x)) for x in sorovlar))
""",
        brute="""
n, q = map(int, input().split())
a = list(map(int, input().split()))
for x in map(int, input().split()):
    print(sum(1 for v in a if v <= x))
""",
        wrong=["""
n, q = map(int, input().split())
a = list(map(int, input().split()))
for x in map(int, input().split()):
    print(sum(1 for v in a if v <= x))
""", """
import sys
from bisect import bisect_left

data = sys.stdin.read().split()
n, q = int(data[0]), int(data[1])
a = sorted(map(int, data[2:2 + n]))
print("\\n".join(str(bisect_left(a, int(x))) for x in data[2 + n:2 + n + q]))
""", """
import sys
from bisect import bisect_right

data = sys.stdin.read().split()
n, q = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
print("\\n".join(str(bisect_right(a, int(x))) for x in data[2 + n:2 + n + q]))
"""],
        tests=[lines("5 4", "5 1 3 3 9", "0 3 4 10"), lines("1 1", "7", "7"), lines("3 2", "-1 -1 -1", "-2 -1")],
        gen=lambda r: (lambda n, q: lines(f"{n} {q}", row(r.randint(-10, 10) for _ in range(n)), row(r.randint(-12, 12) for _ in range(q))))(
            r.randint(1, 15), r.randint(1, 10)),
        random=8,
        big=[lambda r: lines("25000 25000", row(r.randint(-10**4, 10**4) for _ in range(25000)), row(r.randint(-10**4, 10**4) for _ in range(25000)))],
    ),
]
