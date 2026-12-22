FILE = "python/bonus/06-royxatlar-bonus.toml"
HEADER = "Python yo'nalishi — 06-ro'yxatlar. Bonus masalalar."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


def row(xs):
    return " ".join(str(x) for x in xs)


def arr(r, n, lo, hi):
    return [r.randint(lo, hi) for _ in range(n)]


def n_and_list(r, n, lo, hi):
    return lines(n, row(arr(r, n, lo, hi)))


def matrix(r, n, m, lo, hi, header=True):
    rows = [row(arr(r, m, lo, hi)) for _ in range(n)]
    return lines(*(([f"{n} {m}"] if header else [n]) + rows))


PROBLEMS = [
    # ---------------- py-royxat-asoslari ----------------
    dict(
        lesson="py-royxat-asoslari", slug="py-b-chetlarni-almashtir", title="Chetlarni almashtirish", difficulty="Easy",
        statement="""
Ro'yxat berilgan. Uning birinchi va oxirgi elementlari o'rnini almashtiring va ro'yxatni bir qatorda chiqaring. Bitta elementli ro'yxat o'zgarmaydi.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 1000), ikkinchi qatorda `n` ta butun son (|x| ≤ 10^9).",
        output_format="`n` ta son, bo'sh joy bilan ajratilgan.",
        solution="""
n = int(input())
a = list(map(int, input().split()))
a[0], a[-1] = a[-1], a[0]
print(*a)
""",
        brute="""
n = int(input())
a = input().split()
if n == 1:
    print(a[0])
else:
    print(" ".join([a[-1]] + a[1:-1] + [a[0]]))
""",
        wrong=["""
n = int(input())
a = list(map(int, input().split()))
a[0] = a[-1]
a[-1] = a[0]
print(*a)
""", """
n = int(input())
a = list(map(int, input().split()))
a.reverse()
print(*a)
"""],
        tests=[lines(5, "1 2 3 4 5"), lines(1, "7"), lines(2, "1 2"), lines(3, "9 9 9"), lines(4, "-1 0 0 1")],
        gen=lambda r: n_and_list(r, r.randint(1, 1000), -10**9, 10**9),
    ),
    dict(
        lesson="py-royxat-asoslari", slug="py-b-aylantirish", title="Ro'yxatni aylantirish", difficulty="Medium",
        statement="""
Ro'yxatni `k` qadam **o'ngga** aylantiring: har bir aylantirishda oxirgi element boshiga o'tadi. Masalan, `[1, 2, 3, 4, 5]` ni `k = 2` ga aylantirsak, `[4, 5, 1, 2, 3]` bo'ladi.

`k` ro'yxat uzunligidan ancha katta bo'lishi mumkin — `k % n` dan foydalaning va kesish (slicing) bilan yeching.
""",
        input_format="Birinchi qatorda `n k` (1 ≤ n ≤ 10^4, 0 ≤ k ≤ 10^18), ikkinchi qatorda `n` ta butun son.",
        output_format="Aylantirilgan ro'yxat, bir qatorda.",
        solution="""
n, k = map(int, input().split())
a = input().split()
k %= n
print(" ".join(a[n - k:] + a[:n - k]))
""",
        brute="""
n, k = map(int, input().split())
a = input().split()
b = [None] * n
for i in range(n):
    b[(i + k) % n] = a[i]
print(" ".join(b))
""",
        wrong=["""
n, k = map(int, input().split())
a = input().split()
print(" ".join(a[-k:] + a[:-k]))
""", """
n, k = map(int, input().split())
a = input().split()
k %= n
print(" ".join(a[k:] + a[:k]))
"""],
        tests=[lines("5 2", "1 2 3 4 5"), lines("5 0", "1 2 3 4 5"), lines("5 5", "1 2 3 4 5"), lines("1 999", "42"),
               lines("3 1000000000000000000", "1 2 3"), lines("4 7", "10 20 30 40")],
        gen=lambda r: (lambda n: lines(f"{n} {r.choice([r.randint(0, 2 * n), r.randint(0, 10**18)])}", row(arr(r, n, -99, 99))))(
            r.randint(1, 20)),
        random=8,
    ),
    dict(
        lesson="py-royxat-asoslari", slug="py-b-navbatma-navbat", title="Navbatma-navbat birlashtirish", difficulty="Hard",
        statement="""
Ikkita ro'yxat berilgan. Ulardan yangi ro'yxat tuzing: birinchisidan bitta, ikkinchisidan bitta, yana birinchisidan bitta va hokazo. Ro'yxatlardan biri tugasa, ikkinchisining qolgan elementlari oxiriga qo'shiladi.

Masalan, `[1, 2, 3, 4]` va `[10, 20]` → `1 10 2 20 3 4`.
""",
        input_format="Birinchi qatorda birinchi ro'yxat, ikkinchi qatorda ikkinchi ro'yxat (har birida 1 dan 1000 gacha butun son).",
        output_format="Yangi ro'yxat, bir qatorda.",
        solution="""
a = input().split()
b = input().split()
c = []
for i in range(max(len(a), len(b))):
    if i < len(a):
        c.append(a[i])
    if i < len(b):
        c.append(b[i])
print(" ".join(c))
""",
        brute="""
a = input().split()
b = input().split()
c = []
while a or b:
    if a:
        c.append(a.pop(0))
    if b:
        c.append(b.pop(0))
print(" ".join(c))
""",
        wrong=["""
a = input().split()
b = input().split()
c = []
for x, y in zip(a, b):
    c += [x, y]
print(" ".join(c))
""", """
a = input().split()
b = input().split()
c = []
for i in range(max(len(a), len(b))):
    if i < len(b):
        c.append(b[i])
    if i < len(a):
        c.append(a[i])
print(" ".join(c))
"""],
        tests=[lines("1 2 3 4", "10 20"), lines("1", "2"), lines("5", "1 2 3"), lines("1 2", "3 4"), lines("7 7 7", "8")],
        gen=lambda r: lines(row(arr(r, r.randint(1, 1000), -99, 99)), row(arr(r, r.randint(1, 1000), -99, 99))),
    ),
    # ---------------- py-royxat-metodlari ----------------
    dict(
        lesson="py-royxat-metodlari", slug="py-b-tartibli-qoshish", title="Tartibni buzmay qo'shish", difficulty="Easy",
        statement="""
O'sish tartibida saralangan ro'yxat va bitta son `x` berilgan. `x` ni ro'yxatga qo'shing va ro'yxat yana o'sish tartibida bo'lsin. Natijani bir qatorda chiqaring.
""",
        input_format="Birinchi qatorda `n x` (1 ≤ n ≤ 1000, |x| ≤ 10^9), ikkinchi qatorda o'sish tartibidagi `n` ta butun son.",
        output_format="`n + 1` ta son, bir qatorda.",
        solution="""
n, x = map(int, input().split())
a = list(map(int, input().split()))
a.append(x)
a.sort()
print(*a)
""",
        brute="""
n, x = map(int, input().split())
a = list(map(int, input().split()))
i = 0
while i < n and a[i] < x:
    i += 1
a.insert(i, x)
print(*a)
""",
        wrong=["""
n, x = map(int, input().split())
a = list(map(int, input().split()))
a.append(x)
print(*a)
""", """
n, x = map(int, input().split())
a = list(map(int, input().split()))
a.insert(0, x)
print(*a)
""", """
n, x = map(int, input().split())
a = input().split()
a.append(str(x))
a.sort()
print(*a)
"""],
        tests=[lines("4 5", "1 3 7 9"), lines("1 0", "5"), lines("1 9", "5"), lines("3 2", "2 2 2"),
               lines("3 -5", "-10 -1 100"), lines("5 10", "1 2 3 4 100")],
        gen=lambda r: (lambda n: lines(f"{n} {r.randint(-100, 100)}", row(sorted(arr(r, n, -100, 100)))))(r.randint(1, 30)),
    ),
    dict(
        lesson="py-royxat-metodlari", slug="py-b-hammasini-ochir", title="Hammasini o'chirish", difficulty="Medium",
        statement="""
Ro'yxat va son `x` berilgan. Ro'yxatdan `x` ga teng **barcha** elementlarni o'chiring va qolganlarini avvalgi tartibda chiqaring. Hech narsa qolmasa, `Bo'sh` chiqaring.

Eslatma: `remove()` faqat birinchi uchragan elementni o'chiradi.
""",
        input_format="Birinchi qatorda `n x` (1 ≤ n ≤ 3000), ikkinchi qatorda `n` ta butun son (|son| ≤ 100).",
        output_format="Qolgan elementlar bir qatorda yoki `Bo'sh`.",
        solution="""
n, x = map(int, input().split())
a = list(map(int, input().split()))
qolgan = []
for v in a:
    if v != x:
        qolgan.append(v)
if qolgan:
    print(*qolgan)
else:
    print("Bo'sh")
""",
        brute="""
n, x = map(int, input().split())
a = [v for v in input().split() if int(v) != x]
print(" ".join(a) if a else "Bo'sh")
""",
        wrong=["""
n, x = map(int, input().split())
a = list(map(int, input().split()))
if x in a:
    a.remove(x)
print(*a if a else ["Bo'sh"])
""", """
n, x = map(int, input().split())
a = list(map(int, input().split()))
for v in a:
    if v == x:
        a.remove(v)
print(*a if a else ["Bo'sh"])
""", """
n, x = map(int, input().split())
a = list(map(int, input().split()))
while x in a:
    a.remove(x)
print(*a)
"""],
        tests=[lines("6 2", "1 2 3 2 2 4"), lines("3 5", "5 5 5"), lines("3 9", "1 2 3"), lines("1 1", "1"),
               lines("4 0", "0 0 1 0"), lines("5 -1", "-1 -1 2 -1 -1")],
        gen=lambda r: (lambda n: lines(f"{n} {r.randint(-3, 3)}", row(arr(r, n, -3, 3))))(r.randint(1, 15)),
        big=[lambda r: lines("3000 7", row(arr(r, 3000, 6, 8)))],
    ),
    dict(
        lesson="py-royxat-metodlari", slug="py-b-top-k", title="Eng katta k tasi", difficulty="Hard",
        statement="""
`n` ta sondan eng katta `k` tasini kamayish tartibida chiqaring. Bir xil qiymatlar alohida hisoblanadi: `5 5 3` dan eng katta 2 tasi — `5 5`.
""",
        input_format="Birinchi qatorda `n k` (1 ≤ k ≤ n ≤ 3·10^4), ikkinchi qatorda `n` ta butun son (|x| ≤ 10^9).",
        output_format="`k` ta son, kamayish tartibida, bir qatorda.",
        solution="""
n, k = map(int, input().split())
a = list(map(int, input().split()))
a.sort(reverse=True)
print(*a[:k])
""",
        brute="""
import heapq
n, k = map(int, input().split())
a = list(map(int, input().split()))
print(*heapq.nlargest(k, a))
""",
        wrong=["""
n, k = map(int, input().split())
a = sorted(set(map(int, input().split())), reverse=True)
print(*a[:k])
""", """
n, k = map(int, input().split())
a = input().split()
a.sort(reverse=True)
print(*a[:k])
""", """
n, k = map(int, input().split())
a = list(map(int, input().split()))
a.sort()
print(*a[-k:])
"""],
        tests=[lines("3 2", "5 3 5"), lines("1 1", "-7"), lines("5 5", "1 2 3 4 5"), lines("4 2", "9 10 100 2"),
               lines("6 3", "-1 -5 -3 -2 -4 -6")],
        gen=lambda r: (lambda n: lines(f"{n} {r.randint(1, n)}", row(arr(r, n, -1000, 1000))))(r.randint(1, 50)),
        big=[lambda r: lines("30000 15000", row(arr(r, 30000, -10**9, 10**9)))],
    ),
    # ---------------- py-royxat-va-sikl ----------------
    dict(
        lesson="py-royxat-va-sikl", slug="py-b-ortachadan-katta", title="O'rtachadan kattalar", difficulty="Easy",
        statement="""
`n` ta butun son berilgan. Nechtasi o'rta arifmetik qiymatdan **qat'iy katta**?

Maslahat: kasr sonlar bilan ishlamaslik uchun `x > s / n` o'rniga `x * n > s` tekshirish mumkin.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 10^4), ikkinchi qatorda `n` ta butun son (|x| ≤ 10^9).",
        output_format="Bitta son.",
        solution="""
n = int(input())
a = list(map(int, input().split()))
s = sum(a)
soni = 0
for x in a:
    if x * n > s:
        soni += 1
print(soni)
""",
        brute="""
from fractions import Fraction
n = int(input())
a = list(map(int, input().split()))
o = Fraction(sum(a), n)
print(len([x for x in a if x > o]))
""",
        wrong=["""
n = int(input())
a = list(map(int, input().split()))
o = int(sum(a) / n)
print(len([x for x in a if x > o]))
""", """
n = int(input())
a = list(map(int, input().split()))
s = sum(a)
print(len([x for x in a if x * n >= s]))
"""],
        tests=[lines(4, "1 2 3 4"), lines(1, "5"), lines(3, "7 7 7"), lines(3, "1 2 4"), lines(2, "-3 -4"),
               lines(3, "-1 0 0"), lines(2, "-3 -2")],
        gen=lambda r: n_and_list(r, r.randint(1, 30), -20, 20),
        big=[lambda r: n_and_list(r, 10**4, -10**9, 10**9)],
    ),
    dict(
        lesson="py-royxat-va-sikl", slug="py-b-tepaliklar", title="Tepaliklar", difficulty="Medium",
        statement="""
Ro'yxatdagi element **tepalik** deyiladi, agar u ikki qo'shnisidan ham qat'iy katta bo'lsa. Birinchi va oxirgi elementlarning bitta qo'shnisi bor, shuning uchun ular tepalik hisoblanmaydi. Tepaliklar sonini toping.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 3·10^4), ikkinchi qatorda `n` ta butun son (|x| ≤ 10^9).",
        output_format="Bitta son.",
        solution="""
n = int(input())
a = list(map(int, input().split()))
soni = 0
for i in range(1, n - 1):
    if a[i] > a[i - 1] and a[i] > a[i + 1]:
        soni += 1
print(soni)
""",
        brute="""
n = int(input())
a = list(map(int, input().split()))
print(sum(1 for x, y, z in zip(a, a[1:], a[2:]) if y > x and y > z))
""",
        wrong=["""
n = int(input())
a = list(map(int, input().split()))
soni = 0
for i in range(1, n - 1):
    if a[i] >= a[i - 1] and a[i] >= a[i + 1]:
        soni += 1
print(soni)
""", """
n = int(input())
a = list(map(int, input().split()))
soni = 0
for i in range(n - 1):
    if a[i] > a[i - 1] and a[i] > a[i + 1]:
        soni += 1
print(soni)
"""],
        tests=[lines(7, "1 3 2 5 4 4 6"), lines(1, "5"), lines(2, "1 2"), lines(3, "1 2 1"), lines(3, "2 2 2"),
               lines(5, "5 1 5 1 5")],
        gen=lambda r: n_and_list(r, r.randint(1, 30), 0, 5),
        big=[lambda r: n_and_list(r, 30000, -10**9, 10**9)],
    ),
    dict(
        lesson="py-royxat-va-sikl", slug="py-b-max-bolak-yigindi", title="Eng katta yig'indili bo'lak", difficulty="Hard",
        statement="""
Ro'yxatning ketma-ket keladigan elementlaridan iborat **bo'sh bo'lmagan** bo'lagini tanlang, uning yig'indisi eng katta bo'lsin. Shu yig'indini chiqaring.

Masalan, `-2 1 -3 4 -1 2 1 -5 4` uchun eng yaxshi bo'lak `4 -1 2 1`, yig'indisi `6`.

`n` katta: barcha bo'laklarni tekshirish sekin. Bitta sikl yetarli — joriy yig'indi manfiy bo'lib qolsa, uni tashlab, yangidan boshlang.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 3·10^4), ikkinchi qatorda `n` ta butun son (|x| ≤ 10^9).",
        output_format="Bitta son.",
        solution="""
n = int(input())
a = list(map(int, input().split()))
eng_yaxshi = a[0]
joriy = 0
for x in a:
    joriy = max(x, joriy + x)
    eng_yaxshi = max(eng_yaxshi, joriy)
print(eng_yaxshi)
""",
        brute="""
n = int(input())
a = list(map(int, input().split()))
best = a[0]
for i in range(n):
    s = 0
    for j in range(i, n):
        s += a[j]
        best = max(best, s)
print(best)
""",
        wrong=["""
n = int(input())
a = list(map(int, input().split()))
eng_yaxshi = 0
joriy = 0
for x in a:
    joriy = max(0, joriy + x)
    eng_yaxshi = max(eng_yaxshi, joriy)
print(eng_yaxshi)
""", """
n = int(input())
a = list(map(int, input().split()))
print(sum(x for x in a if x > 0) or max(a))
""", """
n = int(input())
a = list(map(int, input().split()))
best = a[0]
for i in range(n):
    s = 0
    for j in range(i, n):
        s += a[j]
        best = max(best, s)
print(best)
"""],
        tests=[lines(9, "-2 1 -3 4 -1 2 1 -5 4"), lines(1, "-5"), lines(3, "-3 -1 -2"), lines(4, "1 2 3 4"),
               lines(5, "5 -10 5 -10 5"), lines(3, "1000000000 1000000000 1000000000")],
        gen=lambda r: n_and_list(r, r.randint(1, 40), -10, 10),
        random=10,
        big=[lambda r: n_and_list(r, 30000, -10**9, 10**9), lambda r: n_and_list(r, 30000, -10**9, -1)],
    ),
    # ---------------- py-ikki-olchovli ----------------
    dict(
        lesson="py-ikki-olchovli", slug="py-b-diagonallar", title="Ikki diagonal", difficulty="Easy",
        statement="""
`n × n` jadval berilgan. Asosiy diagonal (chap-yuqoridan o'ng-pastga) va yordamchi diagonal (o'ng-yuqoridan chap-pastga) elementlari yig'indisini toping. Ikkala diagonalda turgan markaziy element (toq `n` da) **bir marta** qo'shiladi.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 100). Keyingi `n` qatorda `n` tadan butun son (|x| ≤ 10^6).",
        output_format="Bitta son.",
        solution="""
n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]
s = 0
for i in range(n):
    s += a[i][i]
    if i != n - 1 - i:
        s += a[i][n - 1 - i]
print(s)
""",
        brute="""
n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]
cells = set((i, i) for i in range(n)) | set((i, n - 1 - i) for i in range(n))
print(sum(a[i][j] for i, j in cells))
""",
        wrong=["""
n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]
print(sum(a[i][i] + a[i][n - 1 - i] for i in range(n)))
""", """
n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]
print(sum(a[i][i] for i in range(n)))
"""],
        tests=[lines(3, "1 2 3", "4 5 6", "7 8 9"), lines(1, "5"), lines(2, "1 2", "3 4"),
               lines(4, "1 0 0 1", "0 1 1 0", "0 1 1 0", "1 0 0 1")],
        gen=lambda r: (lambda n: matrix(r, n, n, -10**6, 10**6, header=False))(r.randint(1, 100)),
    ),
    dict(
        lesson="py-ikki-olchovli", slug="py-b-burish", title="Jadvalni 90° burish", difficulty="Medium",
        statement="""
`n × m` jadvalni soat strelkasi bo'yicha 90° buring. Natija `m × n` jadval bo'ladi: uning birinchi qatori — asl jadvalning birinchi ustuni pastdan yuqoriga o'qilgani.

Masalan:

```
1 2 3        4 1
4 5 6   →    5 2
             6 3
```
""",
        input_format="Birinchi qatorda `n m` (1 ≤ n, m ≤ 100). Keyingi `n` qatorda `m` tadan butun son.",
        output_format="`m` qator, har birida `n` ta son.",
        solution="""
n, m = map(int, input().split())
a = [input().split() for _ in range(n)]
for j in range(m):
    qator = []
    for i in range(n - 1, -1, -1):
        qator.append(a[i][j])
    print(" ".join(qator))
""",
        brute="""
n, m = map(int, input().split())
a = [input().split() for _ in range(n)]
for r in zip(*a[::-1]):
    print(" ".join(r))
""",
        wrong=["""
n, m = map(int, input().split())
a = [input().split() for _ in range(n)]
for j in range(m):
    print(" ".join(a[i][j] for i in range(n)))
""", """
n, m = map(int, input().split())
a = [input().split() for _ in range(n)]
for j in range(m - 1, -1, -1):
    print(" ".join(a[i][j] for i in range(n)))
"""],
        tests=[lines("2 3", "1 2 3", "4 5 6"), lines("1 1", "7"), lines("1 4", "1 2 3 4"), lines("3 1", "1", "2", "3"),
               lines("2 2", "1 2", "3 4")],
        gen=lambda r: matrix(r, r.randint(1, 100), r.randint(1, 100), -99, 99),
    ),
    dict(
        lesson="py-ikki-olchovli", slug="py-b-egar-nuqta", title="Egar nuqtalari", difficulty="Hard",
        statement="""
Jadval elementi **egar nuqta** deyiladi, agar u o'z qatoridagi eng kichik qiymatga va o'z ustunidagi eng katta qiymatga teng bo'lsa. Egar nuqtalar sonini toping.

Masalan, quyidagi jadvalda faqat `(2, 1)` katakdagi `7` egar nuqta (qatorida eng kichigi, ustunida eng kattasi):

```
1 2 3
7 8 9
5 6 4
```

Har bir qator minimumi va har bir ustun maksimumini oldindan hisoblab oling — shunda yechim ancha tez ishlaydi.
""",
        input_format="Birinchi qatorda `n m` (1 ≤ n, m ≤ 150). Keyingi `n` qatorda `m` tadan butun son (|x| ≤ 10^9).",
        output_format="Bitta son — egar nuqtalar soni.",
        solution="""
n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]
qator_min = [min(q) for q in a]
ustun_max = [max(a[i][j] for i in range(n)) for j in range(m)]
soni = 0
for i in range(n):
    for j in range(m):
        if a[i][j] == qator_min[i] and a[i][j] == ustun_max[j]:
            soni += 1
print(soni)
""",
        brute="""
n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]
soni = 0
for i in range(n):
    for j in range(m):
        ok = all(a[i][j] <= a[i][t] for t in range(m)) and all(a[i][j] >= a[t][j] for t in range(n))
        soni += ok
print(soni)
""",
        wrong=["""
n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]
qator_min = [min(q) for q in a]
ustun_max = [max(a[i][j] for i in range(n)) for j in range(m)]
soni = 0
for i in range(n):
    for j in range(m):
        if a[i][j] == qator_min[i] or a[i][j] == ustun_max[j]:
            soni += 1
print(soni)
""", """
n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]
qator_max = [max(q) for q in a]
ustun_min = [min(a[i][j] for i in range(n)) for j in range(m)]
soni = 0
for i in range(n):
    for j in range(m):
        if a[i][j] == qator_max[i] and a[i][j] == ustun_min[j]:
            soni += 1
print(soni)
"""],
        tests=[lines("3 3", "1 2 3", "7 8 9", "5 6 4"), lines("1 1", "5"), lines("2 2", "1 1", "1 1"),
               lines("2 3", "3 1 2", "4 5 6"), lines("1 3", "2 1 1"), lines("3 1", "1", "3", "3")],
        gen=lambda r: matrix(r, r.randint(1, 6), r.randint(1, 6), 0, 3),
        random=10,
        big=[lambda r: matrix(r, 150, 150, 1, 1), lambda r: matrix(r, 150, 150, -10**9, 10**9)],
    ),
]
