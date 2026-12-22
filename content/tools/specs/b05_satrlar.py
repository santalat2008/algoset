import string

FILE = "python/bonus/05-satrlar-bonus.toml"
HEADER = "Python yo'nalishi — 05-satrlar. Bonus masalalar."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


def word(r, lo, hi, alphabet=string.ascii_lowercase):
    return "".join(r.choice(alphabet) for _ in range(r.randint(lo, hi)))


def pal_prefix_case(r):
    core = word(r, 1, 6, "ab")
    return lines(core + core[::-1][r.randint(0, 1):] + word(r, 0, 6, "abc"))


PROBLEMS = [
    # ---------------- py-indeks-kesish ----------------
    dict(
        lesson="py-indeks-kesish", slug="py-b-boshi-oxiri", title="Boshi va oxiri", difficulty="Easy",
        statement="""
So'z berilgan. Uning birinchi va oxirgi harfini yonma-yon chiqaring. Bitta harfli so'zda o'sha harf ikki marta chiqadi.
""",
        input_format="Bitta so'z (1 dan 100 gacha belgi, bo'sh joysiz).",
        output_format="Ikki belgidan iborat satr.",
        solution="""
s = input()
print(s[0] + s[-1])
""",
        brute="""
s = input()
print(s[:1] + s[len(s) - 1:])
""",
        wrong=["""
s = input()
print(s[0] + s[len(s)])
""", """
s = input()
print(s[0] + s[-2])
""", """
s = input()
print(s[1] + s[-1])
"""],
        tests=[lines("python"), lines("a"), lines("ab"), lines("salom"), lines("x" * 99 + "y")],
        gen=lambda r: lines(word(r, 1, 100)),
    ),
    dict(
        lesson="py-indeks-kesish", slug="py-b-juft-toq-orin", title="Juft va toq o'rinlar", difficulty="Medium",
        statement="""
Satr berilgan. Birinchi qatorda uning juft indeksli belgilarini (0, 2, 4, …), ikkinchi qatorda toq indeksli belgilarini (1, 3, 5, …) chiqaring. Toq indeksli belgi bo'lmasa, ikkinchi qator bo'sh qoladi.

Qadam bilan kesish (`s[::2]`) yordam beradi.
""",
        input_format="Bitta so'z (1 dan 1000 gacha belgi, bo'sh joysiz).",
        output_format="Ikki qator.",
        checker="exact",
        solution="""
s = input()
print(s[::2])
print(s[1::2])
""",
        brute="""
s = input()
a = ""
b = ""
for i in range(len(s)):
    if i % 2 == 0:
        a += s[i]
    else:
        b += s[i]
print(a)
print(b)
""",
        wrong=["""
s = input()
print(s[1::2])
print(s[::2])
""", """
s = input()
print(s[::2])
print(s[2::2])
"""],
        tests=[lines("abcdefg"), lines("a"), lines("ab"), lines("abc"), lines("0123456789")],
        gen=lambda r: lines(word(r, 1, 1000, string.ascii_letters + string.digits)),
    ),
    dict(
        lesson="py-indeks-kesish", slug="py-b-palindrom-prefiks", title="Eng uzun palindrom boshlanma", difficulty="Hard",
        statement="""
Satr berilgan. Uning **boshidan** boshlanadigan eng uzun palindrom bo'lakni toping (palindrom — teskarisiga teng satr). Bitta harf ham palindrom, shuning uchun javob doim kamida 1 uzunlikda.

Masalan, `abacaba` → `abacaba`, `abcbaxx` → `abcba`, `abc` → `a`.
""",
        input_format="Bitta so'z (1 dan 2000 gacha kichik lotin harfi).",
        output_format="Topilgan palindrom bo'lak.",
        solution="""
s = input()
for k in range(len(s), 0, -1):
    t = s[:k]
    if t == t[::-1]:
        print(t)
        break
""",
        brute="""
s = input()
best = s[0]
for k in range(1, len(s) + 1):
    t = s[:k]
    ok = True
    for i in range(k // 2):
        if t[i] != t[k - 1 - i]:
            ok = False
    if ok:
        best = t
print(best)
""",
        wrong=["""
s = input()
for k in range(len(s), 0, -1):
    t = s[-k:]
    if t == t[::-1]:
        print(t)
        break
""", """
s = input()
for k in range(len(s) - 1, 0, -1):
    t = s[:k]
    if t == t[::-1]:
        print(t)
        break
else:
    print(s[0])
""", """
s = input()
for k in range(1, len(s) + 1):
    t = s[:k]
    if t == t[::-1]:
        print(t)
        break
"""],
        tests=[lines("abacaba"), lines("abcbaxx"), lines("abc"), lines("a"), lines("aa"), lines("xyzzyxq"),
               lines("ab" * 1000), lines("a" * 2000)],
        gen=pal_prefix_case,
        random=10,
    ),
    # ---------------- py-satr-metodlari ----------------
    dict(
        lesson="py-satr-metodlari", slug="py-b-bosh-harflar", title="Har bir so'z bosh harf bilan", difficulty="Easy",
        statement="""
Kichik harflardan iborat so'zlar bitta bo'sh joy bilan ajratilgan. Har bir so'zning birinchi harfini katta qiling.

Masalan: `toshkent davlat universiteti` → `Toshkent Davlat Universiteti`.
""",
        input_format="Bitta qator: 1 dan 50 gacha so'z, har biri 1 dan 20 gacha kichik lotin harfi.",
        output_format="O'zgartirilgan qator.",
        solution="""
s = input()
print(s.title())
""",
        brute="""
words = input().split()
print(" ".join(w[0].upper() + w[1:] for w in words))
""",
        wrong=["""
print(input().capitalize())
""", """
print(input().upper())
"""],
        tests=[lines("toshkent davlat universiteti"), lines("a"), lines("salom"), lines("a b c d"),
               lines(" ".join(["python"] * 50))],
        gen=lambda r: lines(" ".join(word(r, 1, 20) for _ in range(r.randint(1, 50)))),
    ),
    dict(
        lesson="py-satr-metodlari", slug="py-b-sozlar-teskari", title="So'zlar tartibini teskari qilish", difficulty="Medium",
        statement="""
Gapdagi so'zlar tartibini teskari qiling: oxirgi so'z birinchi bo'lsin. So'zlarning o'zi o'zgarmaydi. Kirishda so'zlar orasida bir nechta bo'sh joy bo'lishi mumkin; chiqishda ular bitta bo'sh joy bilan ajratilsin.

Masalan: `men   python  o'rganaman` → `o'rganaman python men`.
""",
        input_format="Bitta qator: kamida bitta so'z, uzunligi 10^5 dan oshmaydi.",
        output_format="So'zlari teskari tartibda yozilgan qator.",
        solution="""
words = input().split()
words.reverse()
print(" ".join(words))
""",
        brute="""
words = input().split()
out = []
for i in range(len(words) - 1, -1, -1):
    out.append(words[i])
print(" ".join(out))
""",
        wrong=["""
print(input()[::-1])
""", """
words = input().split()
print(" ".join(sorted(words, reverse=True)))
"""],
        tests=[lines("men   python  o'rganaman"), lines("salom"), lines("  a b  "), lines("bir ikki"),
               lines("z y x"), lines("1 2 3 4 5 6 7 8 9 10")],
        gen=lambda r: lines((" " * r.randint(1, 3)).join(word(r, 1, 8) for _ in range(r.randint(1, 20)))),
        big=[lambda r: lines(" ".join(word(r, 1, 8) for _ in range(15000))[:99999])],
    ),
    dict(
        lesson="py-satr-metodlari", slug="py-b-sezar", title="Sezar shifri", difficulty="Hard",
        statement="""
Matndagi har bir lotin harfini alifbo bo'yicha `k` qadam oldinga suring (aylanma: `z` dan keyin `a`). Katta harflar katta, kichik harflar kichik bo'lib qoladi; harf bo'lmagan belgilar o'zgarmaydi. `k` manfiy yoki juda katta bo'lishi mumkin.

Masalan, `k = 3`: `Salom, Dunyo!` → `Vdorp, Gxqbr!`.

Yordam: `ord()`, `chr()`, `isupper()`, `islower()` va `% 26`.
""",
        input_format="Birinchi qatorda `k` (|k| ≤ 10^9). Ikkinchi qatorda matn (1 dan 10^4 gacha ASCII belgi).",
        output_format="Shifrlangan matn.",
        checker="exact",
        solution="""
k = int(input())
s = input()
k %= 26
natija = ""
for ch in s:
    if ch.islower():
        natija += chr((ord(ch) - ord("a") + k) % 26 + ord("a"))
    elif ch.isupper():
        natija += chr((ord(ch) - ord("A") + k) % 26 + ord("A"))
    else:
        natija += ch
print(natija)
""",
        brute="""
import string
k = int(input()) % 26
s = input()
lo = string.ascii_lowercase
up = string.ascii_uppercase
table = str.maketrans(lo + up, lo[k:] + lo[:k] + up[k:] + up[:k])
print(s.translate(table))
""",
        wrong=["""
k = int(input())
s = input()
natija = ""
for ch in s:
    if ch.isalpha():
        natija += chr((ord(ch) - ord("a") + k) % 26 + ord("a"))
    else:
        natija += ch
print(natija)
""", """
k = int(input())
s = input()
natija = ""
for ch in s:
    if ch.islower() or ch.isupper():
        natija += chr(ord(ch) + k)
    else:
        natija += ch
print(natija)
"""],
        tests=[lines(3, "Salom, Dunyo!"), lines(0, "abc XYZ"), lines(26, "Zz"), lines(-1, "abc ABC"),
               lines(1000000000, "Python 3.8"), lines(-1000000000, "Hello, World!"), lines(25, "a-z A-Z")],
        gen=lambda r: lines(r.randint(-10**9, 10**9),
                            "".join(r.choice(string.ascii_letters + string.digits + " .,!?-") for _ in range(r.randint(1, 200)))),
        big=[lambda r: lines(r.randint(-10**9, 10**9), "".join(r.choice(string.ascii_letters + " ") for _ in range(10**4)))],
    ),
    # ---------------- py-f-string ----------------
    dict(
        lesson="py-f-string", slug="py-b-narx-yorliq", title="Narx yorlig'i", difficulty="Easy",
        statement="""
Mahsulot nomi va narxi (kasr son) berilgan. Quyidagi ko'rinishda chiqaring (narx 2 xona aniqlikda):

```
Mahsulot: non | Narxi: 3500.00 so'm
```
""",
        input_format="Birinchi qatorda nom (bo'sh joysiz so'z), ikkinchi qatorda narx `p` (0 ≤ p ≤ 10^6, ko'pi bilan 2 xona kasr qismi bilan).",
        output_format="Yuqoridagi ko'rinishdagi bitta qator.",
        solution="""
nom = input()
narx = float(input())
print(f"Mahsulot: {nom} | Narxi: {narx:.2f} so'm")
""",
        brute="""
nom = input()
narx = float(input())
print("Mahsulot: " + nom + " | Narxi: " + "%.2f" % narx + " so'm")
""",
        wrong=["""
nom = input()
narx = float(input())
print(f"Mahsulot: {nom} | Narxi: {narx} so'm")
""", """
nom = input()
narx = float(input())
print(f"Mahsulot: {nom} | Narxi: {narx:.1f} so'm")
"""],
        tests=[lines("non", "3500"), lines("olma", "12.5"), lines("suv", "0"), lines("choy", "0.05"),
               lines("televizor", "1000000"), lines("qalam", "999.99")],
        gen=lambda r: lines(word(r, 2, 10), r.choice([str(r.randint(0, 10**6)), f"{r.randint(0, 10**6)}.{r.randint(0, 99):02d}"])),
    ),
    dict(
        lesson="py-f-string", slug="py-b-ming-ajratgich", title="Katta sonni o'qish oson", difficulty="Medium",
        statement="""
Butun son berilgan. Uni har uch xonadan keyin vergul qo'yib chiqaring: `1234567` → `1,234,567`, `-1000` → `-1,000`.

Yordam: f-string'da `{n:,}` formati.
""",
        input_format="Bitta butun son `n` (|n| ≤ 10^18).",
        output_format="Vergullar bilan yozilgan son.",
        solution="""
n = int(input())
print(f"{n:,}")
""",
        brute="""
n = int(input())
s = str(abs(n))
guruhlar = []
while len(s) > 3:
    guruhlar.append(s[-3:])
    s = s[:-3]
guruhlar.append(s)
print(("-" if n < 0 else "") + ",".join(reversed(guruhlar)))
""",
        wrong=["""
n = int(input())
s = str(n)
out = ""
for i, ch in enumerate(s):
    if i > 0 and (len(s) - i) % 3 == 0:
        out += ","
    out += ch
print(out)
""", """
n = int(input())
print(f"{n:_}")
"""],
        tests=[lines(1234567), lines(0), lines(-1000), lines(999), lines(1000), lines(-100), lines(-999999),
               lines(10**18), lines(-10**18), lines(12)],
        gen=lambda r: lines(r.choice([-1, 1]) * r.randint(0, 10**r.randint(1, 18))),
    ),
    dict(
        lesson="py-f-string", slug="py-b-chek", title="Do'kon cheki", difficulty="Hard",
        statement="""
Xaridlar ro'yxati berilgan. Chek chiqaring: har bir xarid uchun bitta qator — mahsulot nomi **chapga** tekislangan holda 10 belgilik maydonda, so'ng soni × narxi (jami summa) **o'ngga** tekislangan holda 10 belgilik maydonda. Oxirida xuddi shunday qator: `JAMI` va umumiy summa.

Masalan:

```
non             7000
sut            12000
JAMI           19000
```

Bu masala **aniq** tekshiriladi: bo'sh joylar soni muhim. Yordam: `f"{nom:<10}{summa:>10}"`.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 100). Keyingi `n` qatorda `nom soni narx` (nom — 1 dan 10 gacha kichik harf, 1 ≤ soni ≤ 100, 1 ≤ narx ≤ 10^5).",
        output_format="`n + 1` qator, har biri aniq 20 belgi.",
        checker="exact",
        solution="""
n = int(input())
jami = 0
for _ in range(n):
    nom, soni, narx = input().split()
    summa = int(soni) * int(narx)
    jami += summa
    print(f"{nom:<10}{summa:>10}")
print(f"{'JAMI':<10}{jami:>10}")
""",
        brute="""
n = int(input())
jami = 0
for _ in range(n):
    p = input().split()
    s = int(p[1]) * int(p[2])
    jami += s
    print(p[0].ljust(10) + str(s).rjust(10))
print("JAMI".ljust(10) + str(jami).rjust(10))
""",
        wrong=["""
n = int(input())
jami = 0
for _ in range(n):
    nom, soni, narx = input().split()
    summa = int(soni) * int(narx)
    jami += summa
    print(nom, summa)
print("JAMI", jami)
""", """
n = int(input())
jami = 0
for _ in range(n):
    nom, soni, narx = input().split()
    summa = int(soni) * int(narx)
    jami += summa
    print(f"{nom:>10}{summa:>10}")
print(f"{'JAMI':>10}{jami:>10}")
""", """
n = int(input())
jami = 0
for _ in range(n):
    nom, soni, narx = input().split()
    summa = int(soni) * int(narx)
    jami += summa
    print(f"{nom:<10}{summa:>10}")
print(f"{'JAMI':<10}{summa:>10}")
"""],
        tests=[lines(2, "non 2 3500", "sut 1 12000"), lines(1, "a 1 1"), lines(1, "abcdefghij 100 100000"),
               lines(3, "olma 3 15000", "anor 2 20000", "uzum 1 30000")],
        gen=lambda r: (lambda n: lines(n, *(f"{word(r, 1, 10)} {r.randint(1, 100)} {r.randint(1, 10**5)}" for _ in range(n))))(
            r.randint(1, 10)),
        big=[lambda r: lines(100, *(f"{word(r, 1, 10)} {r.randint(1, 100)} {r.randint(1, 10**5)}" for _ in range(100)))],
    ),
]
