FILE = "original/algoset-original.toml"
HEADER = "AlgoSet'ning o'z masalalari: darsga bog'lanmagan, hammaga ochiq."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


def nums(*xs):
    return " ".join(str(x) for x in xs) + "\n"


def arr(r, n, lo, hi):
    return nums(*[r.randint(lo, hi) for _ in range(n)])


def word(r, n, alphabet):
    return "".join(r.choice(alphabet) for _ in range(n))


def grid(r, n, m, lo, hi):
    return lines(f"{n} {m}", *[" ".join(str(r.randint(lo, hi)) for _ in range(m)) for _ in range(n)])


def maze(r, n, m, p):
    cells = [["#" if r.random() < p else "." for _ in range(m)] for _ in range(n)]
    cells[0][0] = cells[n - 1][m - 1] = "."
    return lines(f"{n} {m}", *["".join(row) for row in cells])


def with_list(r, n, lo, hi, *head):
    return lines(nums(n, *head).strip(), arr(r, n, lo, hi).strip())


PROBLEMS = [
    dict(
        slug="as-choyxona-hisobi", title="Choyxona hisobi", difficulty="Easy",
        statement="""
`n` ta do'st choyxonada `s` so'mlik ovqat yeyishdi. Hisobni teng bo'lishmoqchi, lekin har kim **butun so'm** beradi va yig'ilgan pul hisobdan kam bo'lmasligi kerak.

Har bir do'st kamida necha so'm berishi kerak va qancha qaytim qoladi?
""",
        input_format="Bitta qatorda ikki butun son: `s` va `n` (1 ≤ s ≤ 10^18, 1 ≤ n ≤ 10^9).",
        output_format="Ikki son: har bir do'st beradigan summa va qaytim.",
        solution="""
s, n = map(int, input().split())
each = (s + n - 1) // n
print(each, each * n - s)
""",
        brute="""
s, n = map(int, input().split())
q, rest = divmod(s, n)
if rest:
    print(q + 1, n - rest)
else:
    print(q, 0)
""",
        wrong=["""
s, n = map(int, input().split())
print(s // n, s % n)
""", """
import math
s, n = map(int, input().split())
e = math.ceil(s / n)
print(e, e * n - s)
"""],
        tests=[nums(100000, 3), nums(1, 1), nums(90000, 3), nums(1, 1000000000), nums(10**18, 3),
               nums(10**18 - 1, 7), nums(999999999999999999, 1000000000)],
        gen=lambda r: nums(r.randint(1, 10**18), r.randint(1, 10**9)),
    ),
    dict(
        slug="as-halqa-yoli", title="Halqa yo'li", difficulty="Easy",
        statement="""
Metroning halqa yo'lida `n` ta bekat bor, ular 1 dan `n` gacha raqamlangan. `n`-bekatdan keyin yana 1-bekat keladi. Poyezdlar ikkala yo'nalishda ham yuradi.

`a`-bekatdan `b`-bekatga borish uchun kamida nechta bekat yurish kerak?
""",
        input_format="Bitta qatorda uch butun son: `n`, `a`, `b` (2 ≤ n ≤ 10^12, 1 ≤ a, b ≤ n).",
        output_format="Bitta son — eng kam bekatlar soni.",
        solution="""
n, a, b = map(int, input().split())
d = abs(a - b)
print(min(d, n - d))
""",
        brute="""
n, a, b = map(int, input().split())
print(min((b - a) % n, (a - b) % n))
""",
        wrong=["""
n, a, b = map(int, input().split())
print(abs(a - b))
""", """
n, a, b = map(int, input().split())
print((b - a) % n)
"""],
        tests=[nums(10, 2, 9), nums(2, 1, 2), nums(5, 3, 3), nums(10, 9, 2), nums(10, 1, 6),
               nums(10**12, 1, 10**12), nums(7, 6, 1), nums(100, 10, 30)],
        gen=lambda r: (lambda n: nums(n, r.randint(1, n), r.randint(1, n)))(r.randint(2, 10**12)),
    ),
    dict(
        slug="as-jamgarma", title="Jamg'arma", difficulty="Medium",
        statement="""
Aziza velosiped uchun pul yig'moqda. Birinchi kuni `a` so'm qo'yadi, har keyingi kuni oldingi kundagidan `d` so'm ko'p qo'yadi.

Jamg'arma kamida `s` so'mga **qaysi kuni** yetadi?
""",
        input_format="Bitta qatorda uch butun son: `a`, `d`, `s` (1 ≤ a ≤ 10^9, 0 ≤ d ≤ 10^9, 1 ≤ s ≤ 10^18).",
        output_format="Bitta son — kun raqami.",
        solution="""
a, d, s = map(int, input().split())
lo, hi = 0, s
while hi - lo > 1:
    mid = (lo + hi) // 2
    if mid * a + d * mid * (mid - 1) // 2 >= s:
        hi = mid
    else:
        lo = mid
print(hi)
""",
        brute="""
a, d, s = map(int, input().split())
day = total = 0
while total < s:
    total += a + d * day
    day += 1
print(day)
""",
        wrong=["""
a, d, s = map(int, input().split())
print((s + a - 1) // a)
""", """
a, d, s = map(int, input().split())
day = total = 0
while total <= s and day < 10**6:
    total += a + d * day
    day += 1
print(day)
"""],
        tests=[nums(100, 50, 1000), nums(1, 0, 1), nums(5, 0, 100), nums(10, 1, 10), nums(10, 1, 11),
               nums(1, 1, 500500), nums(7, 3, 1000000)],
        gen=lambda r: nums(r.randint(1, 1000), r.randint(0, 1000), r.randint(1, 10**7)),
        big=[lambda r: nums(1, 0, 10**18), lambda r: nums(1, 1, 10**18)],
    ),
    dict(
        slug="as-parol", title="Parol mustahkamligi", difficulty="Easy",
        statement="""
Parolda quyidagi to'rt turdagi belgilar bo'lishi mumkin: kichik lotin harfi, katta lotin harfi, raqam va boshqa belgi.

- Uzunligi kamida 8 va kamida **3 turdagi** belgi bo'lsa — `Kuchli`;
- uzunligi kamida 6 va kamida **2 turdagi** belgi bo'lsa — `O'rta`;
- aks holda — `Zaif`.
""",
        input_format="Bitta qatorda parol (1 ≤ uzunlik ≤ 100, bo'sh joysiz).",
        output_format="`Kuchli`, `O'rta` yoki `Zaif`.",
        solution="""
p = input().strip()
kinds = 0
kinds += any(c.islower() for c in p)
kinds += any(c.isupper() for c in p)
kinds += any(c.isdigit() for c in p)
kinds += any(not c.isalnum() for c in p)
if len(p) >= 8 and kinds >= 3:
    print("Kuchli")
elif len(p) >= 6 and kinds >= 2:
    print("O'rta")
else:
    print("Zaif")
""",
        brute="""
import string
p = input().strip()
seen = set()
for c in p:
    if c in string.ascii_lowercase:
        seen.add(1)
    elif c in string.ascii_uppercase:
        seen.add(2)
    elif c in string.digits:
        seen.add(3)
    else:
        seen.add(4)
n, k = len(p), len(seen)
print("Kuchli" if n >= 8 and k >= 3 else "O'rta" if n >= 6 and k >= 2 else "Zaif")
""",
        wrong=["""
p = input().strip()
k = any(c.islower() for c in p) + any(c.isupper() for c in p) + any(c.isdigit() for c in p)
print("Kuchli" if len(p) >= 8 and k >= 3 else "O'rta" if len(p) >= 6 and k >= 2 else "Zaif")
""", """
p = input().strip()
k = any(c.islower() for c in p) + any(c.isupper() for c in p) + any(c.isdigit() for c in p) + any(not c.isalnum() for c in p)
print("Kuchli" if len(p) > 8 and k >= 3 else "O'rta" if len(p) > 6 and k >= 2 else "Zaif")
"""],
        tests=[lines("Salom123"), lines("a"), lines("abcdefgh"), lines("abc123"), lines("Ab1!"),
               lines("abcd!@#$"), lines("ABCdef!!"), lines("abc12"), lines("12345678"), lines("Aa1aaa")],
        gen=lambda r: lines(word(r, r.randint(1, 14), r.choice(["ab", "abAB", "ab12", "aB1!", "a!#"]))),
    ),
    dict(
        slug="as-issiq-kunlar", title="Issiq kunlar", difficulty="Easy",
        statement="""
`n` kunlik harorat berilgan. Harorat `t` dan **qat'iy yuqori** bo'lgan ketma-ket kunlarning eng uzun davri necha kun davom etgan?
""",
        input_format="Birinchi qatorda `n` va `t` (1 ≤ n ≤ 100000, -100 ≤ t ≤ 100). Ikkinchi qatorda `n` ta harorat (-100 dan 100 gacha).",
        output_format="Bitta son — eng uzun davr uzunligi.",
        solution="""
n, t = map(int, input().split())
best = cur = 0
for x in map(int, input().split()):
    cur = cur + 1 if x > t else 0
    best = max(best, cur)
print(best)
""",
        brute="""
n, t = map(int, input().split())
a = list(map(int, input().split()))
best = 0
for i in range(n):
    j = i
    while j < n and a[j] > t:
        j += 1
    best = max(best, j - i)
print(best)
""",
        wrong=["""
n, t = map(int, input().split())
print(sum(x > t for x in map(int, input().split())))
""", """
n, t = map(int, input().split())
best = cur = 0
for x in map(int, input().split()):
    cur = cur + 1 if x >= t else 0
    best = max(best, cur)
print(best)
"""],
        tests=[lines("7 30", "31 33 30 35 36 37 20"), lines("1 0", "1"), lines("1 0", "0"),
               lines("4 -5", "-1 -2 -10 0"), lines("5 10", "11 11 11 11 11"), lines("3 100", "100 100 100"),
               lines("6 20", "21 19 22 23 19 24")],
        gen=lambda r: with_list(r, r.randint(1, 30), -5, 5, 0),
        big=[lambda r: with_list(r, 80000, -100, 100, -90)],
    ),
    dict(
        slug="as-bozor", title="Bozorda xarid", difficulty="Medium",
        statement="""
Bozorda `n` ta mahsulot bor, har birining narxi ma'lum. Sizda `k` so'm bor va har bir mahsulotdan ko'pi bilan bittadan olasiz.

Eng ko'pi bilan nechta mahsulot olish mumkin?
""",
        input_format="Birinchi qatorda `n` va `k` (1 ≤ n ≤ 100000, 0 ≤ k ≤ 10^15). Ikkinchi qatorda `n` ta narx (1 dan 10^9 gacha).",
        output_format="Bitta son — mahsulotlar soni.",
        solution="""
n, k = map(int, input().split())
count = 0
for price in sorted(map(int, input().split())):
    if price > k:
        break
    k -= price
    count += 1
print(count)
""",
        brute="""
from itertools import combinations
n, k = map(int, input().split())
a = list(map(int, input().split()))
best = 0
for size in range(1, n + 1):
    if any(sum(c) <= k for c in combinations(a, size)):
        best = size
print(best)
""",
        wrong=["""
n, k = map(int, input().split())
count = 0
for price in map(int, input().split()):
    if price > k:
        break
    k -= price
    count += 1
print(count)
""", """
n, k = map(int, input().split())
count = 0
for price in sorted(map(int, input().split())):
    if price >= k:
        break
    k -= price
    count += 1
print(count)
"""],
        tests=[lines("5 100", "50 20 90 10 30"), lines("1 0", "5"), lines("1 5", "5"), lines("3 2", "3 4 5"),
               lines("4 1000", "1 2 3 4"), lines("4 10", "9 1 2 3"), lines("5 7", "7 7 1 1 1")],
        gen=lambda r: with_list(r, r.randint(1, 10), 1, 30, r.randint(0, 100)),
        big=[lambda r: with_list(r, 35000, 1, 10**9, 10**13)],
    ),
    dict(
        slug="as-koshin", title="Koshin terish", difficulty="Medium",
        statement="""
Usta `a × b` santimetrli devorni bir xil **kvadrat** koshinlar bilan qoplamoqchi. Koshinlar kesilmaydi va devor to'liq qoplanishi kerak.

Eng katta koshinning tomoni necha santimetr bo'ladi va nechta koshin ketadi?
""",
        input_format="Bitta qatorda ikki butun son: `a` va `b` (1 ≤ a, b ≤ 10^12).",
        output_format="Ikki son: koshin tomoni va koshinlar soni.",
        solution="""
from math import gcd
a, b = map(int, input().split())
g = gcd(a, b)
print(g, (a // g) * (b // g))
""",
        brute="""
a, b = map(int, input().split())
x, y = a, b
while y:
    x, y = y, x % y
print(x, a * b // (x * x))
""",
        wrong=["""
a, b = map(int, input().split())
g = min(a, b)
print(g, (a // g) * (b // g))
""", """
from math import gcd
a, b = map(int, input().split())
g = gcd(a, b)
print(g, a // g + b // g)
"""],
        tests=[nums(600, 400), nums(1, 1), nums(7, 13), nums(100, 100), nums(10**12, 10**12),
               nums(10**12, 1), nums(999999999989, 999999999961), nums(360, 250)],
        gen=lambda r: (lambda g: nums(g * r.randint(1, 1000), g * r.randint(1, 1000)))(r.randint(1, 10**6)),
    ),
    dict(
        slug="as-bank-navbati", title="Bank navbati", difficulty="Medium",
        statement="""
Bankda `m` ta darcha ishlaydi. `n` ta mijoz bitta navbatda turibdi, `i`-mijozga xizmat ko'rsatish `t_i` daqiqa davom etadi. Navbatdagi mijoz birinchi bo'shagan darchaga boradi.

Oxirgi mijoz necha daqiqadan keyin bankdan chiqadi?
""",
        input_format="Birinchi qatorda `n` va `m` (1 ≤ n, m ≤ 100000). Ikkinchi qatorda `n` ta son `t_i` (1 ≤ t_i ≤ 10^9).",
        output_format="Bitta son — daqiqalar soni.",
        solution="""
import heapq
n, m = map(int, input().split())
free = [0] * min(n, m)
for t in map(int, input().split()):
    heapq.heappush(free, heapq.heappop(free) + t)
print(max(free))
""",
        brute="""
n, m = map(int, input().split())
w = [0] * min(n, m)
for t in map(int, input().split()):
    i = w.index(min(w))
    w[i] += t
print(max(w))
""",
        wrong=["""
n, m = map(int, input().split())
w = [0] * m
for i, t in enumerate(map(int, input().split())):
    w[i % m] += t
print(max(w))
""", """
n, m = map(int, input().split())
t = list(map(int, input().split()))
print((sum(t) + m - 1) // m)
"""],
        tests=[lines("5 2", "4 2 3 1 5"), lines("1 1", "7"), lines("3 10", "5 9 2"), lines("4 1", "1 2 3 4"),
               lines("4 2", "10 1 1 1"), lines("6 3", "3 3 3 3 3 3"), lines("5 2", "1 10 1 1 1")],
        gen=lambda r: with_list(r, r.randint(1, 30), 1, 50, r.randint(1, 6)),
        big=[lambda r: with_list(r, 35000, 1, 10**9, 5000)],
        time_limit_ms=2000,
    ),
    dict(
        slug="as-javon", title="Kitob javoni", difficulty="Medium",
        statement="""
`n` ta kitobni javonlarga **berilgan tartibda** terish kerak. Har bir javonning eni `w`. Kitoblar qalinligi ma'lum; joriy javonga sig'magan kitobdan yangi javon boshlanadi.

Nechta javon kerak bo'ladi?
""",
        input_format="Birinchi qatorda `n` va `w` (1 ≤ n ≤ 100000, 1 ≤ w ≤ 10^9). Ikkinchi qatorda `n` ta qalinlik (1 dan `w` gacha).",
        output_format="Bitta son — javonlar soni.",
        solution="""
n, w = map(int, input().split())
shelves, used = 1, 0
for x in map(int, input().split()):
    if used + x > w:
        shelves += 1
        used = 0
    used += x
print(shelves)
""",
        brute="""
n, w = map(int, input().split())
a = list(map(int, input().split()))
best = [0] + [n] * n
for i in range(1, n + 1):
    total = 0
    for j in range(i - 1, -1, -1):
        total += a[j]
        if total > w:
            break
        best[i] = min(best[i], best[j] + 1)
print(best[n])
""",
        wrong=["""
n, w = map(int, input().split())
print((sum(map(int, input().split())) + w - 1) // w)
""", """
n, w = map(int, input().split())
shelves, used = 1, 0
for x in map(int, input().split()):
    if used + x >= w:
        shelves += 1
        used = 0
    used += x
print(shelves)
"""],
        tests=[lines("5 10", "4 6 3 3 5"), lines("1 1", "1"), lines("3 5", "3 3 3"), lines("4 8", "4 4 4 4"),
               lines("3 100", "1 2 3"), lines("5 7", "7 7 7 7 7"), lines("4 10", "6 6 2 2")],
        gen=lambda r: (lambda w: with_list(r, r.randint(1, 30), 1, w, w))(r.randint(1, 20)),
        big=[lambda r: with_list(r, 80000, 1, 1000, 1500)],
    ),
    dict(
        slug="as-qavslar", title="Yetishmagan qavslar", difficulty="Medium",
        statement="""
Faqat `(` va `)` belgilaridan iborat satr berilgan. Uni **to'g'ri qavsli ketma-ketlikka** aylantirish uchun kamida nechta qavs qo'shish kerak? Qavsni istalgan joyga qo'shish mumkin.
""",
        input_format="Bitta qatorda satr (1 ≤ uzunlik ≤ 200000).",
        output_format="Bitta son — qo'shiladigan qavslar soni.",
        solution="""
open_count = missing = 0
for c in input().strip():
    if c == "(":
        open_count += 1
    elif open_count:
        open_count -= 1
    else:
        missing += 1
print(missing + open_count)
""",
        brute="""
s = input().strip()
while "()" in s:
    s = s.replace("()", "")
print(len(s))
""",
        wrong=["""
s = input().strip()
print(abs(s.count("(") - s.count(")")))
""", """
bal = 0
for c in input().strip():
    bal += 1 if c == "(" else -1
    bal = max(bal, 0)
print(bal)
"""],
        tests=[lines("())("), lines("("), lines(")"), lines("()"), lines("(((("), lines("))))"),
               lines("(()())"), lines(")()(")],
        gen=lambda r: lines(word(r, r.randint(1, 20), "()")),
        big=[lambda r: lines(word(r, 200000, "()"))],
    ),
    dict(
        slug="as-juft-yigindi", title="Bo'linadigan juftliklar", difficulty="Medium",
        statement="""
`n` ta butun son va `k` soni berilgan. Yig'indisi `k` ga qoldiqsiz bo'linadigan `(i, j)`, `i < j` juftliklar sonini toping.
""",
        input_format="Birinchi qatorda `n` va `k` (1 ≤ n ≤ 100000, 1 ≤ k ≤ 10^9). Ikkinchi qatorda `n` ta son (0 dan 10^9 gacha).",
        output_format="Bitta son — juftliklar soni.",
        solution="""
n, k = map(int, input().split())
seen = {}
total = 0
for x in map(int, input().split()):
    r = x % k
    total += seen.get((k - r) % k, 0)
    seen[r] = seen.get(r, 0) + 1
print(total)
""",
        brute="""
n, k = map(int, input().split())
a = list(map(int, input().split()))
print(sum((a[i] + a[j]) % k == 0 for i in range(n) for j in range(i + 1, n)))
""",
        wrong=["""
n, k = map(int, input().split())
seen = {}
total = 0
for x in map(int, input().split()):
    r = x % k
    total += seen.get(k - r, 0)
    seen[r] = seen.get(r, 0) + 1
print(total)
""", """
n, k = map(int, input().split())
seen = {}
for x in map(int, input().split()):
    seen[x % k] = seen.get(x % k, 0) + 1
print(sum(c * seen.get((k - r) % k, 0) for r, c in seen.items()) // 2)
"""],
        tests=[lines("5 3", "1 2 3 4 5"), lines("1 5", "5"), lines("4 1", "1 2 3 4"), lines("4 5", "5 10 15 20"),
               lines("6 4", "2 2 2 1 3 0"), lines("3 1000000000", "500000000 500000000 0")],
        gen=lambda r: with_list(r, r.randint(2, 30), 0, 40, r.randint(1, 7)),
        big=[lambda r: with_list(r, 35000, 0, 10**9, 2)],
        time_limit_ms=2000,
    ),
    dict(
        slug="as-tanga-yoli", title="Tanga yig'ish", difficulty="Hard",
        statement="""
`n × m` jadvalning har bir katagida bir nechta tanga bor. Robot yuqori chap katakdan boshlab, faqat **o'ngga** yoki **pastga** yurib, pastki o'ng katakka boradi va yo'lidagi barcha tangalarni yig'adi.

Eng ko'pi bilan nechta tanga yig'ish mumkin?
""",
        input_format="Birinchi qatorda `n` va `m` (1 ≤ n, m ≤ 300). Keyingi `n` qatorda `m` tadan son (0 dan 1000 gacha).",
        output_format="Bitta son — eng ko'p tangalar.",
        solution="""
n, m = map(int, input().split())
best = [0] * m
for i in range(n):
    row = list(map(int, input().split()))
    for j in range(m):
        if j:
            best[j] = max(best[j], best[j - 1])
        best[j] += row[j]
print(best[-1])
""",
        brute="""
from itertools import combinations
n, m = map(int, input().split())
g = [list(map(int, input().split())) for _ in range(n)]
best = 0
for downs in combinations(range(n + m - 2), n - 1):
    i = j = 0
    total = g[0][0]
    for step in range(n + m - 2):
        if step in downs:
            i += 1
        else:
            j += 1
        total += g[i][j]
    best = max(best, total)
print(best)
""",
        wrong=["""
n, m = map(int, input().split())
g = [list(map(int, input().split())) for _ in range(n)]
i = j = 0
s = g[0][0]
while i < n - 1 or j < m - 1:
    if i == n - 1 or (j < m - 1 and g[i][j + 1] >= g[i + 1][j]):
        j += 1
    else:
        i += 1
    s += g[i][j]
print(s)
""", """
n, m = map(int, input().split())
print(sum(max(map(int, input().split())) for _ in range(n)))
"""],
        tests=[lines("3 3", "1 2 3", "4 5 6", "7 8 9"), lines("1 1", "5"), lines("1 4", "1 2 3 4"),
               lines("4 1", "1", "2", "3", "4"), lines("2 3", "0 9 0", "1 1 9"), lines("3 3", "1 9 1", "2 1 1", "9 9 1"),
               lines("2 2", "0 0", "0 0")],
        gen=lambda r: grid(r, r.randint(2, 6), r.randint(2, 6), 0, 20),
        big=[lambda r: grid(r, 300, 300, 0, 1000)],
        time_limit_ms=2000,
    ),
    dict(
        slug="as-turli-mevalar", title="Ikki savat", difficulty="Hard",
        statement="""
Bog' yo'li bo'ylab `n` ta daraxt bir qatorda turibdi, har birida bitta turdagi meva bor. Sizda `k` ta savat bor va har bir savatga faqat bitta turdagi meva solinadi.

Istalgan daraxtdan boshlab ketma-ket yurasiz va har daraxtdan bitta meva olasiz. Savatga sig'maydigan yangi tur uchrasa, to'xtaysiz. Eng ko'pi bilan nechta meva yig'ish mumkin?
""",
        input_format="Birinchi qatorda `n` va `k` (1 ≤ n ≤ 100000, 1 ≤ k ≤ n). Ikkinchi qatorda `n` ta meva turi (1 dan 10^9 gacha).",
        output_format="Bitta son — eng ko'p mevalar soni.",
        solution="""
n, k = map(int, input().split())
a = input().split()
count = {}
left = best = 0
for right, x in enumerate(a):
    count[x] = count.get(x, 0) + 1
    while len(count) > k:
        y = a[left]
        count[y] -= 1
        if not count[y]:
            del count[y]
        left += 1
    best = max(best, right - left + 1)
print(best)
""",
        brute="""
n, k = map(int, input().split())
a = input().split()
best = 0
for i in range(n):
    seen = set()
    for j in range(i, n):
        seen.add(a[j])
        if len(seen) > k:
            break
        best = max(best, j - i + 1)
print(best)
""",
        wrong=["""
n, k = map(int, input().split())
a = input().split()
best = cur = 0
seen = set()
for x in a:
    seen.add(x)
    cur += 1
    if len(seen) > k:
        seen = {x}
        cur = 1
    best = max(best, cur)
print(best)
""", """
n, k = map(int, input().split())
from collections import Counter
c = Counter(input().split())
print(sum(v for _, v in c.most_common(k)))
"""],
        tests=[lines("8 2", "1 2 1 3 3 3 1 1"), lines("1 1", "5"), lines("5 5", "1 2 3 4 5"), lines("5 1", "1 2 3 4 5"),
               lines("7 2", "1 1 2 2 2 3 3"), lines("9 2", "1 2 3 2 2 1 1 3 1"), lines("6 3", "4 4 4 4 4 4")],
        gen=lambda r: (lambda n: with_list(r, n, 1, 4, r.randint(1, min(3, n))))(r.randint(1, 30)),
        big=[lambda r: with_list(r, 100000, 1, 100, 50)],
        time_limit_ms=2000,
    ),
    dict(
        slug="as-labirint", title="Bog' labirinti", difficulty="Hard",
        statement="""
Bog' `n × m` kataklardan iborat: `.` — yo'lak, `#` — buta. Bir qadamda yuqori, past, chap yoki o'ngdagi qo'shni yo'lakka o'tish mumkin.

Yuqori chap katakdan pastki o'ng katakkacha eng kamida necha qadam kerak? Yetib bo'lmasa, `-1` chiqaring.
""",
        input_format="Birinchi qatorda `n` va `m` (1 ≤ n, m ≤ 300). Keyingi `n` qatorda `m` tadan belgi. Boshlang'ich va oxirgi katak har doim `.`.",
        output_format="Bitta son — qadamlar soni yoki `-1`.",
        solution="""
from collections import deque
n, m = map(int, input().split())
g = [input() for _ in range(n)]
dist = [[-1] * m for _ in range(n)]
dist[0][0] = 0
q = deque([(0, 0)])
while q:
    i, j = q.popleft()
    for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
        if 0 <= a < n and 0 <= b < m and g[a][b] == "." and dist[a][b] < 0:
            dist[a][b] = dist[i][j] + 1
            q.append((a, b))
print(dist[n - 1][m - 1])
""",
        brute="""
n, m = map(int, input().split())
g = [input() for _ in range(n)]
INF = 10 ** 9
d = [[INF] * m for _ in range(n)]
d[0][0] = 0
changed = True
while changed:
    changed = False
    for i in range(n):
        for j in range(m):
            if g[i][j] != ".":
                continue
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < n and 0 <= b < m and d[a][b] + 1 < d[i][j]:
                    d[i][j] = d[a][b] + 1
                    changed = True
print(d[n - 1][m - 1] if d[n - 1][m - 1] < INF else -1)
""",
        wrong=["""
n, m = map(int, input().split())
g = [input() for _ in range(n)]
ok = [[False] * m for _ in range(n)]
for i in range(n):
    for j in range(m):
        if g[i][j] == "." and (i == j == 0 or (i and ok[i-1][j]) or (j and ok[i][j-1])):
            ok[i][j] = True
print(n + m - 2 if ok[n-1][m-1] else -1)
""", """
n, m = map(int, input().split())
print(n + m - 2)
"""],
        tests=[lines("3 4", "..#.", ".#..", "...."), lines("1 1", "."), lines("2 2", ".#", "#."),
               lines("5 5", ".....", "####.", ".....", ".####", "....."), lines("1 5", "..#.."),
               lines("3 3", "...", "...", "..."), lines("5 3", "...", "##.", "...", ".##", "...")],
        gen=lambda r: maze(r, r.randint(2, 7), r.randint(2, 7), 0.25),
        big=[lambda r: maze(r, 300, 300, 0.2)],
        time_limit_ms=2000,
    ),
]
