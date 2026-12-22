FILE = "python/bonus/03-shartlar-bonus.toml"
HEADER = "Python yo'nalishi — 03-shartlar. Bonus masalalar (sikllarsiz)."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


def nums(*xs):
    return " ".join(str(x) for x in xs) + "\n"


PROBLEMS = [
    # ---------------- py-taqqoslash-bool ----------------
    dict(
        lesson="py-taqqoslash-bool", slug="py-b-karralimi", title="Karralimi?", difficulty="Easy",
        statement="""
Ikki butun son `a` va `b` berilgan (`b ≠ 0`). `a` soni `b` ga qoldiqsiz bo'linsa `True`, aks holda `False` chiqaring.
""",
        input_format="Bitta qatorda `a b` (|a|, |b| ≤ 10^18, b ≠ 0).",
        output_format="`True` yoki `False`.",
        checker="exact",
        solution="""
a, b = map(int, input().split())
print(a % b == 0)
""",
        brute="""
a, b = map(int, input().split())
q = a // b
print(q * b == a)
""",
        wrong=["""
a, b = map(int, input().split())
print(b % a == 0)
""", """
a, b = map(int, input().split())
print(a / b == a // b)
"""],
        tests=[nums(12, 4), nums(13, 4), nums(0, 7), nums(-12, 4), nums(12, -5), nums(7, 12),
               nums(10**18, 10**9 + 7), nums(999999999999999999, 3), nums(1, 1), nums(10**18 - 1, 2)],
        gen=lambda r: (lambda b: nums(b * r.randint(-10**6, 10**6) + r.choice([0, 0, r.randint(0, abs(b) - 1)]), b))(
            r.choice([-1, 1]) * r.randint(1, 10**9)),
    ),
    dict(
        lesson="py-taqqoslash-bool", slug="py-b-alifbo-tartibi", title="Alifbo tartibi", difficulty="Medium",
        statement="""
Ikkita so'z berilgan (faqat kichik lotin harflari). Lug'atda birinchi so'z ikkinchisidan **oldin** kelsa `True`, aks holda `False` chiqaring. Bir xil so'zlar uchun `False`.
""",
        input_format="Ikki qator, har birida bitta so'z (1 dan 20 gacha kichik lotin harfi).",
        output_format="`True` yoki `False`.",
        checker="exact",
        solution="""
a = input()
b = input()
print(a < b)
""",
        brute="""
a = input()
b = input()
print(sorted([a, b])[0] == a and a != b)
""",
        wrong=["""
a = input()
b = input()
print(a <= b)
""", """
a = input()
b = input()
print(len(a) < len(b))
"""],
        tests=[lines("olma", "uzum"), lines("uzum", "olma"), lines("kitob", "kitob"), lines("kit", "kitob"),
               lines("kitob", "kit"), lines("b", "aaaa"), lines("abc", "abd")],
        gen=lambda r: lines(*("".join(r.choice("abc") for _ in range(r.randint(1, 4))) for _ in range(2))),
    ),
    dict(
        lesson="py-taqqoslash-bool", slug="py-b-uchburchak-bormi", title="Uchburchak bormi?", difficulty="Hard",
        statement="""
Uchta kesma uzunligi `a`, `b`, `c` berilgan. Ulardan (yuzasi noldan katta) uchburchak yasash mumkinmi? Har bir tomon qolgan ikkitasining yig'indisidan **qat'iy kichik** bo'lishi kerak.

`True` yoki `False` chiqaring.
""",
        input_format="Bitta qatorda `a b c` (1 ≤ a, b, c ≤ 10^18).",
        output_format="`True` yoki `False`.",
        checker="exact",
        solution="""
a, b, c = map(int, input().split())
print(a < b + c and b < a + c and c < a + b)
""",
        brute="""
x = sorted(map(int, input().split()))
print(x[2] < x[0] + x[1])
""",
        wrong=["""
a, b, c = map(int, input().split())
print(a <= b + c and b <= a + c and c <= a + b)
""", """
a, b, c = map(int, input().split())
print(a < b + c)
""", """
a, b, c = map(float, input().split())
print(a < b + c and b < a + c and c < a + b)
"""],
        tests=[nums(3, 4, 5), nums(1, 2, 3), nums(1, 1, 1), nums(10, 1, 1), nums(1, 10, 1), nums(1, 1, 10),
               nums(2, 2, 3), nums(10**18, 10**18, 1), nums(10**18, 5 * 10**17, 5 * 10**17),
               nums(10**18, 5 * 10**17, 5 * 10**17 + 1), nums(999999999999999999, 1, 999999999999999999)],
        gen=lambda r: nums(*(r.randint(1, 20) for _ in range(3))),
        random=8,
    ),
    # ---------------- py-if-elif-else ----------------
    dict(
        lesson="py-if-elif-else", slug="py-b-kabisa-yil", title="Kabisa yili", difficulty="Easy",
        statement="""
Yil berilgan. U kabisa yili bo'lsa `Kabisa`, aks holda `Oddiy` chiqaring.

Qoida: 400 ga bo'linadigan yillar — kabisa; 100 ga bo'linib, 400 ga bo'linmaydiganlari — oddiy; qolganlardan 4 ga bo'linadiganlari — kabisa.
""",
        input_format="Bitta butun son `y` (1 ≤ y ≤ 10^9).",
        output_format="`Kabisa` yoki `Oddiy`.",
        solution="""
y = int(input())
if y % 400 == 0:
    print("Kabisa")
elif y % 100 == 0:
    print("Oddiy")
elif y % 4 == 0:
    print("Kabisa")
else:
    print("Oddiy")
""",
        brute="""
import calendar
y = int(input())
print("Kabisa" if calendar.isleap(y) else "Oddiy")
""",
        wrong=["""
y = int(input())
if y % 4 == 0:
    print("Kabisa")
else:
    print("Oddiy")
""", """
y = int(input())
if y % 4 == 0 and y % 100 != 0:
    print("Kabisa")
else:
    print("Oddiy")
"""],
        tests=[lines(2024), lines(2023), lines(1900), lines(2000), lines(2100), lines(2400), lines(1), lines(4),
               lines(10**9), lines(999999996)],
        gen=lambda r: lines(r.randint(1, 10**9)),
    ),
    dict(
        lesson="py-if-elif-else", slug="py-b-tarif", title="Taksi tarifi", difficulty="Medium",
        statement="""
Taksi narxi masofa `d` (km) ga qarab hisoblanadi:

* birinchi 3 km uchun — qat'iy 10000 so'm (hatto `d = 0` bo'lsa ham);
* 3 km dan 10 km gacha bo'lgan har bir km uchun — 3000 so'm;
* 10 km dan keyingi har bir km uchun — 2000 so'm.

Masalan, `d = 12` uchun: 10000 + 7·3000 + 2·2000 = 35000. Umumiy narxni chiqaring.
""",
        input_format="Bitta butun son `d` (0 ≤ d ≤ 10^6).",
        output_format="Bitta son — narx (so'mda).",
        solution="""
d = int(input())
if d <= 3:
    narx = 10000
elif d <= 10:
    narx = 10000 + (d - 3) * 3000
else:
    narx = 10000 + 7 * 3000 + (d - 10) * 2000
print(narx)
""",
        brute="""
d = int(input())
narx = 10000
for km in range(4, d + 1):
    narx += 3000 if km <= 10 else 2000
print(narx)
""",
        wrong=["""
d = int(input())
if d <= 3:
    narx = 10000
elif d <= 10:
    narx = 10000 + (d - 3) * 3000
else:
    narx = 10000 + (d - 10) * 2000
print(narx)
""", """
d = int(input())
if d < 3:
    narx = 10000
elif d < 10:
    narx = 10000 + (d - 3) * 3000
else:
    narx = 10000 + 7 * 3000 + (d - 11) * 2000
print(narx)
""", """
d = int(input())
print(10000 + max(0, d - 3) * 3000)
"""],
        tests=[lines(12), lines(0), lines(3), lines(4), lines(10), lines(11), lines(1), lines(10**6)],
        gen=lambda r: lines(r.randint(0, 50)),
    ),
    dict(
        lesson="py-if-elif-else", slug="py-b-kvadrat-tenglama", title="Kvadrat tenglama ildizlari", difficulty="Hard",
        statement="""
`a·x² + b·x + c = 0` tenglamasi berilgan (`a ≠ 0`, koeffitsientlar butun). Uning nechta **haqiqiy** ildizi borligini aniqlang va chiqaring:

* ikkita har xil ildiz bo'lsa — `2`;
* bitta (ikki karrali) ildiz bo'lsa — `1`;
* haqiqiy ildiz bo'lmasa — `0`.

Eslatma: diskriminant `D = b² − 4ac`. Butun sonlar bilan hisoblang (kasr son ishlatmang).
""",
        input_format="Bitta qatorda `a b c` (|a|, |b|, |c| ≤ 10^9, a ≠ 0).",
        output_format="Bitta son: `0`, `1` yoki `2`.",
        solution="""
a, b, c = map(int, input().split())
d = b * b - 4 * a * c
if d > 0:
    print(2)
elif d == 0:
    print(1)
else:
    print(0)
""",
        brute="""
from fractions import Fraction
a, b, c = map(int, input().split())
d = Fraction(b) ** 2 - 4 * Fraction(a) * c
print(2 if d > 0 else (1 if d == 0 else 0))
""",
        wrong=["""
a, b, c = map(int, input().split())
d = b * b - 4 * a * c
if d >= 0:
    print(2)
else:
    print(0)
""", """
a, b, c = map(float, input().split())
d = b * b - 4 * a * c
if d > 0:
    print(2)
elif d == 0:
    print(1)
else:
    print(0)
"""],
        tests=[nums(1, -3, 2), nums(1, 2, 1), nums(1, 0, 1), nums(-1, 0, 1), nums(2, 4, 2),
               nums(10**9, 2 * 10**9, 10**9), nums(999999999, 999999998, 250000000),
               nums(999999937, 999999999, 250000001), nums(1, 1999999999, 999999999000000000 // 10**9),
               nums(4, 4, 1), nums(-4, 4, -1), nums(499999999, 999999999, 500000000),
               nums(-499999999, 999999999, -500000000)],
        gen=lambda r: (lambda a, k: nums(a, 2 * a * k, a * k * k + r.choice([-1, 0, 1])))(
            r.choice([-1, 1]) * r.randint(1, 30000), r.randint(-30000, 30000)),
        random=8,
    ),
    # ---------------- py-mantiqiy-amallar ----------------
    dict(
        lesson="py-mantiqiy-amallar", slug="py-b-dam-olish", title="Dam olish kuni", difficulty="Easy",
        statement="""
Hafta kuni `d` (1 — dushanba, …, 7 — yakshanba) va bayram belgisi `b` (1 — bayram, 0 — oddiy kun) berilgan. Shanba, yakshanba yoki bayram bo'lsa — `Dam olish`, aks holda `Ish kuni` chiqaring.
""",
        input_format="Bitta qatorda `d b` (1 ≤ d ≤ 7, b ∈ {0, 1}).",
        output_format="`Dam olish` yoki `Ish kuni`.",
        solution="""
d, b = map(int, input().split())
if d == 6 or d == 7 or b == 1:
    print("Dam olish")
else:
    print("Ish kuni")
""",
        brute="""
d, b = map(int, input().split())
print(["Ish kuni", "Dam olish"][int(d >= 6 or b == 1)])
""",
        wrong=["""
d, b = map(int, input().split())
if d == 6 or d == 7 and b == 1:
    print("Dam olish")
else:
    print("Ish kuni")
""", """
d, b = map(int, input().split())
if d > 6 or b == 1:
    print("Dam olish")
else:
    print("Ish kuni")
"""],
        tests=[nums(1, 0), nums(6, 0), nums(7, 0), nums(3, 1), nums(5, 0), nums(7, 1), nums(6, 1), nums(1, 1),
               nums(2, 0), nums(4, 0)],
        random=0,
    ),
    dict(
        lesson="py-mantiqiy-amallar", slug="py-b-parol-kuchi", title="Parol talablari", difficulty="Medium",
        statement="""
Parolning uzunligi `n`, undagi raqamlar soni `r` va katta harflar soni `k` berilgan. Parol **kuchli** hisoblanadi, agar:

* uzunligi kamida 8 bo'lsa, **va**
* kamida bitta raqam **yoki** kamida bitta katta harf bo'lsa, **va**
* uzunligi 64 dan oshmasa.

`Kuchli` yoki `Kuchsiz` chiqaring.
""",
        input_format="Bitta qatorda `n r k` (0 ≤ r, k; r + k ≤ n ≤ 1000).",
        output_format="`Kuchli` yoki `Kuchsiz`.",
        solution="""
n, r, k = map(int, input().split())
if n >= 8 and (r >= 1 or k >= 1) and n <= 64:
    print("Kuchli")
else:
    print("Kuchsiz")
""",
        brute="""
n, r, k = map(int, input().split())
ok = 8 <= n <= 64
ok = ok and r + k > 0
print("Kuchli" if ok else "Kuchsiz")
""",
        wrong=["""
n, r, k = map(int, input().split())
if n >= 8 and r >= 1 or k >= 1 and n <= 64:
    print("Kuchli")
else:
    print("Kuchsiz")
""", """
n, r, k = map(int, input().split())
if n > 8 and (r >= 1 or k >= 1) and n < 64:
    print("Kuchli")
else:
    print("Kuchsiz")
""", """
n, r, k = map(int, input().split())
if n >= 8 and r >= 1 and k >= 1 and n <= 64:
    print("Kuchli")
else:
    print("Kuchsiz")
"""],
        tests=[nums(10, 2, 1), nums(8, 0, 1), nums(8, 1, 0), nums(7, 3, 3), nums(64, 1, 0), nums(65, 5, 5),
               nums(20, 0, 0), nums(3, 0, 3), nums(0, 0, 0), nums(1000, 1, 1)],
        gen=lambda r: (lambda n: (lambda a: nums(n, a, r.randint(0, n - a)))(r.randint(0, n)))(r.randint(0, 80)),
    ),
    dict(
        lesson="py-mantiqiy-amallar", slug="py-b-tortburchak-kesishuv", title="To'rtburchaklar kesishadimi?", difficulty="Hard",
        statement="""
Tekislikda tomonlari o'qlarga parallel ikkita to'rtburchak berilgan. Har biri chap-pastki `(x1, y1)` va o'ng-yuqori `(x2, y2)` burchaklari bilan beriladi (`x1 < x2`, `y1 < y2`).

Ular **musbat yuzali** umumiy qismga ega bo'lsa `Ha`, aks holda `Yo'q` chiqaring. Faqat chegarasi yoki burchagi tegib turgan to'rtburchaklar kesishmaydi deb hisoblanadi.
""",
        input_format="Ikki qator, har birida `x1 y1 x2 y2` (|koordinata| ≤ 10^9).",
        output_format="`Ha` yoki `Yo'q`.",
        solution="""
ax1, ay1, ax2, ay2 = map(int, input().split())
bx1, by1, bx2, by2 = map(int, input().split())
if ax1 < bx2 and bx1 < ax2 and ay1 < by2 and by1 < ay2:
    print("Ha")
else:
    print("Yo'q")
""",
        brute="""
a = list(map(int, input().split()))
b = list(map(int, input().split()))
w = min(a[2], b[2]) - max(a[0], b[0])
h = min(a[3], b[3]) - max(a[1], b[1])
print("Ha" if w > 0 and h > 0 else "Yo'q")
""",
        wrong=["""
ax1, ay1, ax2, ay2 = map(int, input().split())
bx1, by1, bx2, by2 = map(int, input().split())
if ax1 <= bx2 and bx1 <= ax2 and ay1 <= by2 and by1 <= ay2:
    print("Ha")
else:
    print("Yo'q")
""", """
ax1, ay1, ax2, ay2 = map(int, input().split())
bx1, by1, bx2, by2 = map(int, input().split())
if ax1 < bx2 and bx1 < ax2 or ay1 < by2 and by1 < ay2:
    print("Ha")
else:
    print("Yo'q")
""", """
ax1, ay1, ax2, ay2 = map(int, input().split())
bx1, by1, bx2, by2 = map(int, input().split())
if bx1 < ax2 and by1 < ay2:
    print("Ha")
else:
    print("Yo'q")
"""],
        tests=[lines("0 0 4 4", "2 2 6 6"), lines("0 0 2 2", "2 0 4 2"), lines("0 0 2 2", "2 2 3 3"),
               lines("0 0 10 10", "3 3 4 4"), lines("3 3 4 4", "0 0 10 10"), lines("0 0 1 1", "5 5 6 6"),
               lines("0 0 4 1", "1 -5 2 5"), lines("5 5 6 6", "0 0 1 1"), lines("0 0 3 3", "0 5 3 8"),
               lines("-1000000000 -1000000000 1000000000 1000000000", "999999999 999999999 1000000000 1000000000")],
        gen=lambda r: lines(*((lambda x, y: f"{x} {y} {x + r.randint(1, 6)} {y + r.randint(1, 6)}")(
            r.randint(0, 8), r.randint(0, 8)) for _ in range(2))),
        random=10,
    ),
]
