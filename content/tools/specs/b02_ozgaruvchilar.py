FILE = "python/bonus/02-ozgaruvchilar-bonus.toml"
HEADER = "Python yo'nalishi — 02-ozgaruvchilar. Bonus masalalar (shart va sikllarsiz)."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


PROBLEMS = [
    # ---------------- py-ozgaruvchilar ----------------
    dict(
        lesson="py-ozgaruvchilar", slug="py-b-yosh", title="Yoshni hisoblash", difficulty="Easy",
        statement="""
Odamning tug'ilgan yili `t` va joriy yil `y` berilgan. Shu yilgi tug'ilgan kunidan keyin u necha yoshga to'lishini chiqaring.
""",
        input_format="Birinchi qatorda `t`, ikkinchi qatorda `y` (1900 ≤ t ≤ y ≤ 2100).",
        output_format="Bitta son — yosh.",
        solution="""
t = int(input())
y = int(input())
yosh = y - t
print(yosh)
""",
        brute="""
t = int(input())
y = int(input())
print(len(range(t, y)))
""",
        wrong=["""
t = int(input())
y = int(input())
print(y - t + 1)
""", """
t = input()
y = input()
print(y + t)
"""],
        tests=[lines(2008, 2026), lines(2026, 2026), lines(1900, 2100), lines(1999, 2000)],
        gen=lambda r: (lambda t: lines(t, r.randint(t, 2100)))(r.randint(1900, 2100)),
    ),
    dict(
        lesson="py-ozgaruvchilar", slug="py-b-uch-almashtirish", title="Uchta qiymatni aylantirish", difficulty="Medium",
        statement="""
Uchta o'zgaruvchi berilgan: `a`, `b`, `c`. Ularning qiymatlarini aylantiring: `a` ga `b` ning, `b` ga `c` ning, `c` ga esa `a` ning **eski** qiymati yozilsin. So'ng `a`, `b`, `c` ni har birini alohida qatorda chiqaring.
""",
        input_format="Uch qatorda `a`, `b`, `c` butun sonlari (|a|, |b|, |c| ≤ 10^9).",
        output_format="Uch qator: yangi `a`, `b`, `c`.",
        solution="""
a = int(input())
b = int(input())
c = int(input())
a, b, c = b, c, a
print(a)
print(b)
print(c)
""",
        brute="""
x = [int(input()) for _ in range(3)]
print(x[1]); print(x[2]); print(x[0])
""",
        wrong=["""
a = int(input())
b = int(input())
c = int(input())
a = b
b = c
c = a
print(a)
print(b)
print(c)
""", """
a = int(input())
b = int(input())
c = int(input())
a, b, c = c, a, b
print(a)
print(b)
print(c)
"""],
        tests=[lines(1, 2, 3), lines(5, 5, 5), lines(-7, 0, 7), lines(10**9, -10**9, 0)],
        gen=lambda r: lines(*(r.randint(-10**9, 10**9) for _ in range(3))),
    ),
    dict(
        lesson="py-ozgaruvchilar", slug="py-b-hamyon", title="Hamyondagi pul", difficulty="Hard",
        statement="""
Do'konda bitta daftar `p` so'm turadi. Hamyonda `m` so'm bor. Eng ko'pi bilan nechta daftar sotib olish mumkin va qancha pul qaytim (ortib) qoladi?
""",
        input_format="Birinchi qatorda `p`, ikkinchi qatorda `m` (1 ≤ p ≤ 10^6, 0 ≤ m ≤ 10^18).",
        output_format="Ikki qator: daftarlar soni va ortib qolgan pul.",
        solution="""
p = int(input())
m = int(input())
soni = m // p
qoldiq = m % p
print(soni)
print(qoldiq)
""",
        brute="""
p = int(input())
m = int(input())
q, r = divmod(m, p)
print(q)
print(m - q * p)
""",
        wrong=["""
p = int(input())
m = int(input())
print(int(m / p))
print(m % p)
""", """
p = int(input())
m = int(input())
print(m // p)
print(m - p)
"""],
        tests=[lines(7, 50), lines(5, 0), lines(1, 10**12), lines(1000000, 999999), lines(3, 999999999999),
               lines(999983, 10**12 - 1), lines(2, 10**18 - 1), lines(7, 10**18)],
        gen=lambda r: lines(r.randint(1, 10**6), r.randint(0, 10**18)),
    ),
    # ---------------- py-sonlar ----------------
    dict(
        lesson="py-sonlar", slug="py-b-kun-soat-daqiqa", title="Kun, soat, daqiqa", difficulty="Easy",
        statement="""
`n` daqiqa berilgan. Uni kun, soat va daqiqaga ajrating (1 kun = 24 soat, 1 soat = 60 daqiqa). Soat 24 dan, daqiqa 60 dan kichik bo'lishi kerak.
""",
        input_format="Bitta butun son `n` (0 ≤ n ≤ 10^9).",
        output_format="Bitta qatorda uchta son: kun, soat va daqiqa (bo'sh joy bilan ajratilgan).",
        solution="""
n = int(input())
kun = n // 1440
soat = n % 1440 // 60
daqiqa = n % 60
print(kun, soat, daqiqa)
""",
        brute="""
n = int(input())
d, rest = divmod(n, 24 * 60)
h, m = divmod(rest, 60)
print(d, h, m)
""",
        wrong=["""
n = int(input())
print(n // 1440, n // 60, n % 60)
""", """
n = int(input())
print(n // 1440, n % 1440 // 60, n % 1440)
"""],
        tests=[lines(1500), lines(0), lines(59), lines(60), lines(1439), lines(1440), lines(10**9)],
        gen=lambda r: lines(r.randint(0, 10**9)),
    ),
    dict(
        lesson="py-sonlar", slug="py-b-oxirgi-ikki-raqam", title="Oxirgi ikki raqam yig'indisi", difficulty="Medium",
        statement="""
Kamida ikki xonali musbat butun son `n` berilgan. Uning oxirgi ikki raqami yig'indisini toping. Masalan, `1234` uchun `3 + 4 = 7`.
""",
        input_format="Bitta butun son `n` (10 ≤ n ≤ 10^18).",
        output_format="Bitta son — oxirgi ikki raqam yig'indisi.",
        solution="""
n = int(input())
birlar = n % 10
onlar = n // 10 % 10
print(birlar + onlar)
""",
        brute="""
s = input().strip()
print(int(s[-1]) + int(s[-2]))
""",
        wrong=["""
n = int(input())
print(n % 100)
""", """
n = int(input())
print(n % 10 + n // 10)
"""],
        tests=[lines(1234), lines(10), lines(99), lines(100), lines(10**18), lines(10**18 - 1), lines(505)],
        gen=lambda r: lines(r.randint(10, 10**18)),
    ),
    dict(
        lesson="py-sonlar", slug="py-b-avtobuslar", title="Nechta avtobus kerak?", difficulty="Hard",
        statement="""
Ekskursiyaga `n` ta o'quvchi boradi. Bitta avtobusga `k` ta o'quvchi sig'adi. Hamma o'quvchini olib ketish uchun eng kamida nechta avtobus kerak?

Bu masalani `if` ishlatmasdan, faqat arifmetik amallar bilan yeching.
""",
        input_format="Birinchi qatorda `n`, ikkinchi qatorda `k` (0 ≤ n ≤ 10^18, 1 ≤ k ≤ 10^9).",
        output_format="Bitta son — avtobuslar soni.",
        solution="""
n = int(input())
k = int(input())
print((n + k - 1) // k)
""",
        brute="""
n = int(input())
k = int(input())
print(-(-n // k))
""",
        wrong=["""
n = int(input())
k = int(input())
print(n // k + 1)
""", """
import math
n = int(input())
k = int(input())
print(math.ceil(n / k))
"""],
        tests=[lines(25, 10), lines(30, 10), lines(0, 5), lines(1, 1), lines(1, 10**9),
               lines(10**18, 3), lines(10**18 - 1, 10**9), lines(999999999999999999, 7)],
        gen=lambda r: lines(r.randint(0, 10**18), r.randint(1, 10**9)),
    ),
    # ---------------- py-satrlar-asoslari ----------------
    dict(
        lesson="py-satrlar-asoslari", slug="py-b-aks-sado", title="Aks-sado", difficulty="Easy",
        statement="""
Tog'da so'z aytilsa, aks-sado uni uch marta qaytaradi. So'z berilgan; uni uch marta, orasiga chiziqcha `-` qo'yib chiqaring. Masalan: `salom-salom-salom`.
""",
        input_format="Bitta so'z (1 dan 50 gacha belgi, bo'sh joysiz).",
        output_format="So'z uch marta, `-` bilan ajratilgan.",
        solution="""
s = input()
print(s + "-" + s + "-" + s)
""",
        brute="""
s = input()
print("-".join([s] * 3))
""",
        wrong=["""
s = input()
print(s * 3)
""", """
s = input()
print((s + "-") * 3)
"""],
        tests=[lines("salom"), lines("a"), lines("ha"), lines("x" * 50), lines("Python3")],
        gen=lambda r: lines("".join(r.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(r.randint(1, 50)))),
    ),
    dict(
        lesson="py-satrlar-asoslari", slug="py-b-chiziq-ostida", title="Sarlavha tagiga chiziq", difficulty="Medium",
        statement="""
Sarlavha berilgan. Uni chiqaring, keyingi qatorda esa aynan sarlavha uzunligidagi `=` belgilaridan iborat chiziq chiqaring.
""",
        input_format="Bitta qator — sarlavha (1 dan 100 gacha belgi, ichida bo'sh joy bo'lishi mumkin, boshida va oxirida bo'sh joy yo'q).",
        output_format="Ikki qator: sarlavha va `=` chizig'i.",
        solution="""
s = input()
print(s)
print("=" * len(s))
""",
        brute="""
s = input()
line = ""
for ch in s:
    line += "="
print(s)
print(line)
""",
        wrong=["""
s = input()
print(s)
print("=" * (len(s) - 1))
""", """
s = input()
print(s)
print("=" * len(s.split()))
"""],
        tests=[lines("Python asoslari"), lines("A"), lines("Bob 1. Kirish"), lines("x" * 100), lines("a b")],
        gen=lambda r: lines(" ".join("".join(r.choice("abcdefgh") for _ in range(r.randint(1, 8))) for _ in range(r.randint(1, 8)))),
    ),
    dict(
        lesson="py-satrlar-asoslari", slug="py-b-kvadrat-ramka", title="Uzunlik bo'yicha kvadrat", difficulty="Hard",
        statement="""
So'z berilgan, uning uzunligi `n`. `n` qator chiqaring, har bir qator `n` ta `#` belgisidan iborat bo'lsin (ya'ni `n × n` kvadrat).

Sikl ishlatmang: satrni ko'paytirish va `\\n` belgisi yetarli.
""",
        input_format="Bitta so'z (uzunligi 1 dan 30 gacha).",
        output_format="`n` qator, har birida `n` ta `#`.",
        solution="""
s = input()
n = len(s)
qator = "#" * n
print((qator + "\\n") * (n - 1) + qator)
""",
        brute="""
s = input()
for _ in range(len(s)):
    print("#" * len(s))
""",
        wrong=["""
s = input()
n = len(s)
print("#" * n * n)
""", """
s = input()
n = len(s)
print(("#" * n + "\\n") * n + "#" * n)
"""],
        tests=[lines("abc"), lines("a"), lines("ab"), lines("x" * 30), lines("salom")],
        gen=lambda r: lines("".join(r.choice("abcxyz") for _ in range(r.randint(1, 30)))),
    ),
    # ---------------- py-input-va-turlar ----------------
    dict(
        lesson="py-input-va-turlar", slug="py-b-tort-son-yigindi", title="To'rt son yig'indisi", difficulty="Easy",
        statement="""
Bitta qatorda bo'sh joy bilan ajratilgan to'rtta butun son berilgan. Ularning yig'indisini chiqaring.
""",
        input_format="Bitta qatorda 4 ta butun son (|x| ≤ 10^18).",
        output_format="Bitta son — yig'indi.",
        solution="""
a, b, c, d = map(int, input().split())
print(a + b + c + d)
""",
        brute="""
print(sum(int(x) for x in input().split()))
""",
        wrong=["""
a, b, c, d = input().split()
print(a + b + c + d)
""", """
a, b, c, d = map(float, input().split())
print(int(a + b + c + d))
"""],
        tests=[lines("1 2 3 4"), lines("0 0 0 0"), lines("-5 5 -5 5"),
               lines("1000000000000 999999999999 -1 1000000000000"), lines("123456789012 1 1 1"),
               lines("999999999999999999 1 0 0"), lines("-999999999999999999 999999999999999999 7 -3")],
        gen=lambda r: lines(" ".join(str(r.randint(-10**18, 10**18)) for _ in range(4))),
    ),
    dict(
        lesson="py-input-va-turlar", slug="py-b-ortacha-tezlik", title="O'rtacha tezlik", difficulty="Medium",
        statement="""
Mashina birinchi `t1` soatda `s1` km, keyingi `t2` soatda `s2` km yurdi. Butun yo'l bo'yicha o'rtacha tezlikni (umumiy masofa / umumiy vaqt) toping.

Javobni `round(x, 2)` bilan 2 xonagacha yaxlitlab chiqaring (masalan, `62.5`).
""",
        input_format="Bitta qatorda `s1 t1 s2 t2` butun sonlari (0 ≤ s1, s2 ≤ 10^6, 1 ≤ t1, t2 ≤ 1000).",
        output_format="Bitta son — o'rtacha tezlik (km/soat), 2 xonagacha yaxlitlangan.",
        checker="float_tolerance",
        solution="""
s1, t1, s2, t2 = map(int, input().split())
v = (s1 + s2) / (t1 + t2)
print(round(v, 2))
""",
        brute="""
s1, t1, s2, t2 = [int(x) for x in input().split()]
print("%.2f" % ((s1 + s2) / (t1 + t2)))
""",
        wrong=["""
s1, t1, s2, t2 = map(int, input().split())
print(round((s1 / t1 + s2 / t2) / 2, 2))
""", """
s1, t1, s2, t2 = map(int, input().split())
print((s1 + s2) // (t1 + t2))
"""],
        tests=[lines("100 2 150 2"), lines("120 2 60 2"), lines("0 1 0 1"), lines("100 1 0 3"),
               lines("1000000 1000 1 1"), lines("10 3 10 4")],
        gen=lambda r: lines(f"{r.randint(0, 10**6)} {r.randint(1, 1000)} {r.randint(0, 10**6)} {r.randint(1, 1000)}"),
    ),
    dict(
        lesson="py-input-va-turlar", slug="py-b-vaqt-farqi", title="Ikki vaqt orasidagi farq", difficulty="Hard",
        statement="""
Bir kun ichidagi ikkita vaqt `HH MM` ko'rinishida berilgan; ikkinchisi birinchisidan keyin keladi (yoki teng). Ular orasida necha soat va necha daqiqa o'tganini chiqaring.

Masalan, `08 45` dan `10 30` gacha `1 45` (1 soat 45 daqiqa) o'tadi.
""",
        input_format="Ikki qator, har birida `HH MM` (0 ≤ HH ≤ 23, 0 ≤ MM ≤ 59). Ikkinchi vaqt birinchisidan oldin emas.",
        output_format="Bitta qatorda ikki son: soatlar va daqiqalar.",
        solution="""
h1, m1 = map(int, input().split())
h2, m2 = map(int, input().split())
farq = (h2 * 60 + m2) - (h1 * 60 + m1)
print(farq // 60, farq % 60)
""",
        brute="""
a = input().split()
b = input().split()
x = int(a[0]) * 60 + int(a[1])
y = int(b[0]) * 60 + int(b[1])
d = y - x
h = 0
while d >= 60:
    d -= 60
    h += 1
print(h, d)
""",
        wrong=["""
h1, m1 = map(int, input().split())
h2, m2 = map(int, input().split())
print(h2 - h1, m2 - m1)
""", """
h1, m1 = map(int, input().split())
h2, m2 = map(int, input().split())
farq = (h2 * 60 + m2) - (h1 * 60 + m1)
print(farq // 60, farq)
"""],
        tests=[lines("08 45", "10 30"), lines("00 00", "23 59"), lines("12 00", "12 00"),
               lines("09 59", "10 00"), lines("07 05", "07 50"), lines("00 01", "01 00")],
        gen=lambda r: (lambda a, b: lines(f"{a // 60:02d} {a % 60:02d}", f"{b // 60:02d} {b % 60:02d}"))(
            *sorted([r.randint(0, 1439), r.randint(0, 1439)])),
    ),
]
