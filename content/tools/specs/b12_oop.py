import string

FILE = "python/bonus/12-oop-bonus.toml"
HEADER = "Python yo'nalishi — 12-OOP. Bonus masalalar."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


def row(xs):
    return " ".join(str(x) for x in xs)


def word(r, lo, hi, alphabet=string.ascii_lowercase):
    return "".join(r.choice(alphabet) for _ in range(r.randint(lo, hi)))


def stack_cmds(r, q):
    out = []
    for _ in range(q):
        c = r.random()
        out.append(f"push {r.randint(-10**9, 10**9)}" if c < 0.45 else r.choice(["pop", "top", "size"]))
    return lines(q, *out)


def clock_cmds(r, q):
    out = []
    for _ in range(q):
        out.append(f"+ {r.randint(0, 10**9)}" if r.random() < 0.5 else (f"- {r.randint(0, 10**9)}" if r.random() < 0.6 else "?"))
    out[-1] = "?"
    return lines(f"{r.randint(0, 23):02d}:{r.randint(0, 59):02d}", q, *out)


def store_cmds(r, q, names):
    out = []
    for _ in range(q):
        c = r.random()
        if c < 0.45:
            out.append(f"keldi {r.choice(names)} {r.randint(1, 100)}")
        elif c < 0.9:
            out.append(f"ketdi {r.choice(names)} {r.randint(1, 100)}")
        else:
            out.append("hisobot")
    out[-1] = "hisobot"
    return lines(q, *out)


def shapes(r, n):
    out = []
    for _ in range(n):
        t = r.choice(["kvadrat", "tortburchak", "uchburchak"])
        if t == "kvadrat":
            out.append(f"kvadrat {word(r, 1, 5)} {r.randint(1, 1000)}")
        elif t == "tortburchak":
            out.append(f"tortburchak {word(r, 1, 5)} {r.randint(1, 1000)} {r.randint(1, 1000)}")
        else:
            a, b = r.randint(1, 1000), r.randint(1, 1000)
            out.append(f"uchburchak {word(r, 1, 5)} {a} {b} {r.randint(abs(a - b) + 1, a + b - 1)}")
    return lines(n, *out)


def animals(r, n):
    return lines(n, *(f"{r.choice(['yirtqich', 'qush', 'otxor'])} {word(r, 2, 6)} {r.randint(1, 5000)}" for _ in range(n)))


def times(r, n):
    return lines(n, *(f"{r.randint(0, 23):02d}:{r.randint(0, 59):02d}:{r.randint(0, 59):02d}" for _ in range(n)))


def poly(r, deg, lo, hi):
    return row(r.randint(lo, hi) for _ in range(deg + 1))


PROBLEMS = [
    # ---------------- py-klass-obyekt ----------------
    dict(
        lesson="py-klass-obyekt", slug="py-b-nuqta-klassi", title="Nuqta klassi", difficulty="Easy",
        statement="""
`Nuqta` klassini yarating: obyekt `x` va `y` atributlariga ega bo'lsin. Ikki nuqtani o'qib, obyektlar yarating va ular orasidagi **Manhetten masofasini** (`|x1 − x2| + |y1 − y2|`) hamda **masofa kvadratini** (`(x1 − x2)² + (y1 − y2)²`) chiqaring.
""",
        input_format="Ikki qator, har birida `x y` (|x|, |y| ≤ 10^9).",
        output_format="Bitta qatorda ikki son: Manhetten masofasi va masofa kvadrati.",
        solution="""
class Nuqta:
    def __init__(self, x, y):
        self.x = x
        self.y = y


p = Nuqta(*map(int, input().split()))
q = Nuqta(*map(int, input().split()))
dx = p.x - q.x
dy = p.y - q.y
print(abs(dx) + abs(dy), dx * dx + dy * dy)
""",
        brute="""
a, b = map(int, input().split())
c, d = map(int, input().split())
print(abs(a - c) + abs(b - d), (a - c) ** 2 + (b - d) ** 2)
""",
        wrong=["""
a, b = map(int, input().split())
c, d = map(int, input().split())
print(abs(a - c + b - d), (a - c) ** 2 + (b - d) ** 2)
""", """
a, b = map(int, input().split())
c, d = map(int, input().split())
print(abs(a - c) + abs(b - d), (a - c + b - d) ** 2)
"""],
        tests=[lines("1 2", "4 6"), lines("0 0", "0 0"), lines("-1000000000 1000000000", "1000000000 -1000000000"), lines("5 1", "1 5")],
        gen=lambda r: lines(*(f"{r.randint(-10**9, 10**9)} {r.randint(-10**9, 10**9)}" for _ in range(2))),
    ),
    dict(
        lesson="py-klass-obyekt", slug="py-b-stek-klassi", title="Stek klassi", difficulty="Medium",
        statement="""
`Stek` klassini yozing. Ichida ro'yxat saqlansin va quyidagi metodlar bo'lsin:

* `push(x)` — `x` ni tepaga qo'yadi;
* `pop()` — tepadagi elementni olib tashlaydi va qaytaradi;
* `top()` — tepadagi elementni qaytaradi (olib tashlamaydi);
* `size()` — elementlar soni.

Buyruqlarni bajaring: `pop`, `top` va `size` natijasini chiqaring. Stek bo'sh bo'lganda `pop` va `top` uchun `Bo'sh` chiqaring.
""",
        input_format="Birinchi qatorda `q` (1 ≤ q ≤ 2·10^4). Keyingi `q` qatorda buyruq: `push x`, `pop`, `top` yoki `size` (|x| ≤ 10^9).",
        output_format="`pop`, `top` va `size` buyruqlari uchun bittadan qator.",
        solution="""
class Stek:
    def __init__(self):
        self.elementlar = []

    def push(self, x):
        self.elementlar.append(x)

    def pop(self):
        return self.elementlar.pop()

    def top(self):
        return self.elementlar[-1]

    def size(self):
        return len(self.elementlar)


s = Stek()
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "push":
        s.push(int(b[1]))
    elif b[0] == "size":
        print(s.size())
    elif s.size() == 0:
        print("Bo'sh")
    elif b[0] == "pop":
        print(s.pop())
    else:
        print(s.top())
""",
        brute="""
q = int(input())
st = []
out = []
for _ in range(q):
    b = input().split()
    if b[0] == "push":
        st = st + [b[1]]
    elif b[0] == "size":
        out.append(str(len(st)))
    elif not st:
        out.append("Bo'sh")
    elif b[0] == "pop":
        out.append(st[-1])
        st = st[:-1]
    else:
        out.append(st[-1])
print("\\n".join(out))
""",
        wrong=["""
st = []
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "push":
        st.append(int(b[1]))
    elif b[0] == "size":
        print(len(st))
    elif not st:
        print("Bo'sh")
    elif b[0] == "pop":
        print(st.pop(0))
    else:
        print(st[-1])
""", """
st = []
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "push":
        st.append(int(b[1]))
    elif b[0] == "size":
        print(len(st))
    elif not st:
        print("Bo'sh")
    else:
        print(st.pop())
"""],
        tests=[lines(7, "push 1", "push 2", "top", "pop", "pop", "pop", "size"), lines(1, "top"), lines(2, "push -5", "size"),
               lines(4, "push 3", "top", "top", "size")],
        gen=lambda r: stack_cmds(r, r.randint(1, 15)),
        random=8,
        big=[lambda r: stack_cmds(r, 2000)],
    ),
    # ---------------- py-metodlar ----------------
    dict(
        lesson="py-metodlar", slug="py-b-soat-klassi", title="Soat klassi", difficulty="Easy",
        statement="""
`Soat` klassini yozing: `__init__(self, soat, daqiqa)`, `qosh(self, d)` — `d` daqiqa oldinga suradi, `ayir(self, d)` — `d` daqiqa orqaga suradi, `korsat(self)` — vaqtni `HH:MM` ko'rinishida qaytaradi. Soat 24 soatlik va aylanma: `23:59` dan keyin `00:00`.

Maslahat: ichida faqat kun boshidan o'tgan daqiqalarni saqlang va `% 1440` dan foydalaning.
""",
        input_format="Birinchi qatorda boshlang'ich vaqt `HH:MM`. Ikkinchi qatorda `q` (1 ≤ q ≤ 10^4). Keyingi `q` qatorda buyruq: `+ d`, `- d` (0 ≤ d ≤ 10^9) yoki `?`.",
        output_format="Har bir `?` uchun vaqt `HH:MM` ko'rinishida.",
        solution="""
class Soat:
    def __init__(self, soat, daqiqa):
        self.m = (soat * 60 + daqiqa) % 1440

    def qosh(self, d):
        self.m = (self.m + d) % 1440

    def ayir(self, d):
        self.m = (self.m - d) % 1440

    def korsat(self):
        return f"{self.m // 60:02d}:{self.m % 60:02d}"


h, m = map(int, input().split(":"))
s = Soat(h, m)
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "+":
        s.qosh(int(b[1]))
    elif b[0] == "-":
        s.ayir(int(b[1]))
    else:
        print(s.korsat())
""",
        brute="""
import datetime
h, m = map(int, input().split(":"))
t = datetime.datetime(2000, 1, 1, h, m)
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "+":
        t += datetime.timedelta(minutes=int(b[1]) % 1440)
    elif b[0] == "-":
        t -= datetime.timedelta(minutes=int(b[1]) % 1440)
    else:
        print(t.strftime("%H:%M"))
""",
        wrong=["""
h, m = map(int, input().split(":"))
t = h * 60 + m
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "+":
        t += int(b[1])
    elif b[0] == "-":
        t -= int(b[1])
    else:
        print(f"{t // 60 % 24:02d}:{abs(t) % 60:02d}")
""", """
h, m = map(int, input().split(":"))
t = h * 60 + m
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "+":
        t = (t + int(b[1])) % 1440
    elif b[0] == "-":
        t = (t - int(b[1])) % 1440
    else:
        print(f"{t // 60}:{t % 60}")
"""],
        tests=[lines("23:30", 4, "+ 45", "?", "- 1440", "?"), lines("00:00", 2, "- 1", "?"), lines("12:05", 1, "?"),
               lines("09:09", 3, "+ 1000000000", "?", "?"), lines("00:01", 2, "- 2", "?")],
        gen=lambda r: clock_cmds(r, r.randint(1, 10)),
        random=8,
    ),
    dict(
        lesson="py-metodlar", slug="py-b-ombor", title="Ombor hisobi", difficulty="Hard",
        statement="""
`Ombor` klassini yozing. U mahsulot qoldiqlarini lug'atda saqlasin va quyidagi metodlarga ega bo'lsin:

* `keldi(nom, soni)` — qoldiqni oshiradi;
* `ketdi(nom, soni)` — qoldiq yetarli bo'lsa kamaytiradi va `True` qaytaradi, yetarli bo'lmasa hech narsani o'zgartirmay `False` qaytaradi;
* `hisobot()` — qoldig'i noldan katta mahsulotlarni alifbo tartibida `nom:soni` ko'rinishida bitta qatorda qaytaradi (bo'sh bo'lsa — `Bo'sh`).

Har bir muvaffaqiyatsiz `ketdi` uchun `Yetarli emas: nom` chiqaring, `hisobot` buyrug'ida hisobotni chiqaring.
""",
        input_format="Birinchi qatorda `q` (1 ≤ q ≤ 10^4). Keyingi `q` qatorda: `keldi nom soni`, `ketdi nom soni` (1 ≤ soni ≤ 100) yoki `hisobot`. Oxirgi buyruq — `hisobot`.",
        output_format="Yuqorida aytilgan qatorlar.",
        solution="""
class Ombor:
    def __init__(self):
        self.qoldiq = {}

    def keldi(self, nom, soni):
        self.qoldiq[nom] = self.qoldiq.get(nom, 0) + soni

    def ketdi(self, nom, soni):
        if self.qoldiq.get(nom, 0) < soni:
            return False
        self.qoldiq[nom] -= soni
        return True

    def hisobot(self):
        qismlar = [f"{nom}:{soni}" for nom, soni in sorted(self.qoldiq.items()) if soni > 0]
        return " ".join(qismlar) if qismlar else "Bo'sh"


ombor = Ombor()
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "keldi":
        ombor.keldi(b[1], int(b[2]))
    elif b[0] == "ketdi":
        if not ombor.ketdi(b[1], int(b[2])):
            print("Yetarli emas:", b[1])
    else:
        print(ombor.hisobot())
""",
        brute="""
from collections import Counter
c = Counter()
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "keldi":
        c[b[1]] += int(b[2])
    elif b[0] == "ketdi":
        if c[b[1]] >= int(b[2]):
            c[b[1]] -= int(b[2])
        else:
            print("Yetarli emas: " + b[1])
    else:
        items = sorted((k, v) for k, v in c.items() if v)
        print(" ".join(k + ":" + str(v) for k, v in items) or "Bo'sh")
""",
        wrong=["""
qoldiq = {}
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "keldi":
        qoldiq[b[1]] = qoldiq.get(b[1], 0) + int(b[2])
    elif b[0] == "ketdi":
        qoldiq[b[1]] = qoldiq.get(b[1], 0) - int(b[2])
        if qoldiq[b[1]] < 0:
            print("Yetarli emas:", b[1])
    else:
        s = " ".join(f"{k}:{v}" for k, v in sorted(qoldiq.items()) if v > 0)
        print(s or "Bo'sh")
""", """
qoldiq = {}
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "keldi":
        qoldiq[b[1]] = qoldiq.get(b[1], 0) + int(b[2])
    elif b[0] == "ketdi":
        if qoldiq.get(b[1], 0) < int(b[2]):
            print("Yetarli emas:", b[1])
        else:
            qoldiq[b[1]] -= int(b[2])
    else:
        s = " ".join(f"{k}:{v}" for k, v in sorted(qoldiq.items()))
        print(s or "Bo'sh")
"""],
        tests=[lines(6, "keldi olma 10", "keldi nok 5", "ketdi olma 3", "ketdi nok 6", "ketdi olma 7", "hisobot"),
               lines(1, "hisobot"), lines(2, "ketdi uzum 1", "hisobot"), lines(4, "keldi a 1", "ketdi a 2", "ketdi a 1", "hisobot")],
        gen=lambda r: store_cmds(r, r.randint(1, 15), ["olma", "nok", "uzum", "anor"]),
        random=10,
        big=[lambda r: store_cmds(r, 10**4, [word(r, 2, 4, "abc") for _ in range(20)])],
    ),
    # ---------------- py-vorislik ----------------
    dict(
        lesson="py-vorislik", slug="py-b-perimetrlar", title="Shakllar perimetri", difficulty="Medium",
        statement="""
Ota klass `Shakl(nom)` va uning vorislari: `Kvadrat(nom, a)`, `Tortburchak(nom, a, b)`, `Uchburchak(nom, a, b, c)`. Har bir voris `perimetr()` metodini o'zicha qayta yozadi (overriding).

Shakllarni perimetri bo'yicha o'sish tartibida (perimetrlar teng bo'lsa — nomi bo'yicha alifbo tartibida) `nom perimetr` ko'rinishida chiqaring, oxirida — `Jami: S` (perimetrlar yig'indisi).
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 10^4). Keyingi `n` qatorda: `kvadrat nom a`, `tortburchak nom a b` yoki `uchburchak nom a b c` (1 ≤ tomonlar ≤ 1000).",
        output_format="`n` qator `nom perimetr` va `Jami: S`.",
        solution="""
class Shakl:
    def __init__(self, nom):
        self.nom = nom

    def perimetr(self):
        return 0


class Kvadrat(Shakl):
    def __init__(self, nom, a):
        super().__init__(nom)
        self.a = a

    def perimetr(self):
        return 4 * self.a


class Tortburchak(Shakl):
    def __init__(self, nom, a, b):
        super().__init__(nom)
        self.a = a
        self.b = b

    def perimetr(self):
        return 2 * (self.a + self.b)


class Uchburchak(Shakl):
    def __init__(self, nom, a, b, c):
        super().__init__(nom)
        self.tomonlar = (a, b, c)

    def perimetr(self):
        return sum(self.tomonlar)


turlar = {"kvadrat": Kvadrat, "tortburchak": Tortburchak, "uchburchak": Uchburchak}
n = int(input())
shakllar = []
for _ in range(n):
    b = input().split()
    shakllar.append(turlar[b[0]](b[1], *map(int, b[2:])))
shakllar.sort(key=lambda s: (s.perimetr(), s.nom))
for s in shakllar:
    print(s.nom, s.perimetr())
print("Jami:", sum(s.perimetr() for s in shakllar))
""",
        brute="""
n = int(input())
items = []
for _ in range(n):
    b = input().split()
    v = list(map(int, b[2:]))
    p = 4 * v[0] if b[0] == "kvadrat" else (2 * (v[0] + v[1]) if b[0] == "tortburchak" else sum(v))
    items.append((p, b[1]))
items.sort()
for p, name in items:
    print(name, p)
print("Jami: " + str(sum(p for p, _ in items)))
""",
        wrong=["""
n = int(input())
items = []
for _ in range(n):
    b = input().split()
    v = list(map(int, b[2:]))
    p = 4 * v[0] if b[0] == "kvadrat" else (v[0] + v[1] if b[0] == "tortburchak" else sum(v))
    items.append((p, b[1]))
items.sort()
for p, name in items:
    print(name, p)
print("Jami: " + str(sum(p for p, _ in items)))
""", """
n = int(input())
items = []
for _ in range(n):
    b = input().split()
    v = list(map(int, b[2:]))
    p = 4 * v[0] if b[0] == "kvadrat" else (2 * (v[0] + v[1]) if b[0] == "tortburchak" else sum(v))
    items.append((p, b[1]))
items.sort(key=lambda t: t[0])
for p, name in items:
    print(name, p)
print("Jami: " + str(sum(p for p, _ in items)))
"""],
        tests=[lines(3, "kvadrat k 5", "tortburchak t 3 7", "uchburchak u 3 4 5"), lines(1, "uchburchak a 1 1 1"),
               lines(3, "kvadrat zz 3", "uchburchak bb 4 4 4", "tortburchak aa 1 5")],
        gen=lambda r: shapes(r, r.randint(1, 12)),
        big=[lambda r: shapes(r, 10**4)],
    ),
    dict(
        lesson="py-vorislik", slug="py-b-hayvonot-bogi", title="Hayvonot bog'i ratsioni", difficulty="Hard",
        statement="""
Ota klass `Hayvon(ism, vazn)` ning `ovqat()` metodi kunlik ovqat miqdorini (kg) qaytaradi: `vazn // 10`. Vorislar uni qayta yozadi:

* `Yirtqich` — `vazn // 5 + 1`;
* `Qush` — `max(1, vazn // 20)`;
* `Otxor` — ota klass qoidasidan **ikki baravar** ko'p: `super().ovqat()` ni chaqirib, 2 ga ko'paytiring.

Har bir hayvon uchun kiritilgan tartibda `ism ovqat` chiqaring, oxirida jami miqdorni: `Jami: S`.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 10^4). Keyingi `n` qatorda `tur ism vazn`: tur — `yirtqich`, `qush` yoki `otxor` (1 ≤ vazn ≤ 5000).",
        output_format="`n` qator `ism ovqat` va `Jami: S`.",
        solution="""
class Hayvon:
    def __init__(self, ism, vazn):
        self.ism = ism
        self.vazn = vazn

    def ovqat(self):
        return self.vazn // 10


class Yirtqich(Hayvon):
    def ovqat(self):
        return self.vazn // 5 + 1


class Qush(Hayvon):
    def ovqat(self):
        return max(1, self.vazn // 20)


class Otxor(Hayvon):
    def ovqat(self):
        return super().ovqat() * 2


turlar = {"yirtqich": Yirtqich, "qush": Qush, "otxor": Otxor}
n = int(input())
jami = 0
for _ in range(n):
    tur, ism, vazn = input().split()
    h = turlar[tur](ism, int(vazn))
    print(h.ism, h.ovqat())
    jami += h.ovqat()
print("Jami:", jami)
""",
        brute="""
n = int(input())
tot = 0
for _ in range(n):
    t, name, w = input().split()
    w = int(w)
    f = {"yirtqich": w // 5 + 1, "qush": max(1, w // 20), "otxor": (w // 10) * 2}[t]
    tot += f
    print(name, f)
print("Jami: " + str(tot))
""",
        wrong=["""
n = int(input())
tot = 0
for _ in range(n):
    t, name, w = input().split()
    w = int(w)
    f = {"yirtqich": w // 5 + 1, "qush": max(1, w // 20), "otxor": w * 2 // 10}[t]
    tot += f
    print(name, f)
print("Jami: " + str(tot))
""", """
n = int(input())
tot = 0
for _ in range(n):
    t, name, w = input().split()
    w = int(w)
    f = {"yirtqich": w // 5 + 1, "qush": w // 20, "otxor": (w // 10) * 2}[t]
    tot += f
    print(name, f)
print("Jami: " + str(tot))
"""],
        tests=[lines(3, "yirtqich sher 190", "qush burgut 6", "otxor fil 5000"), lines(1, "otxor quyon 15"),
               lines(2, "qush chumchuq 1", "yirtqich mushuk 4")],
        gen=lambda r: animals(r, r.randint(1, 12)),
        big=[lambda r: animals(r, 10**4)],
    ),
    # ---------------- py-maxsus-metodlar ----------------
    dict(
        lesson="py-maxsus-metodlar", slug="py-b-vaqtlarni-saralash", title="Vaqtlarni saralash", difficulty="Medium",
        statement="""
`Vaqt` klassini yozing: `__init__(self, s, d, sek)`, `__lt__` (taqqoslash — saralash uchun kerak) va `__str__` (`HH:MM:SS` ko'rinishida, ikki xonali). So'ng vaqtlar ro'yxatini `sorted()` bilan saralab, har birini `print(obyekt)` bilan chiqaring.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 10^4). Keyingi `n` qatorda vaqt `HH:MM:SS`.",
        output_format="Saralangan vaqtlar, har biri alohida qatorda.",
        solution="""
class Vaqt:
    def __init__(self, s, d, sek):
        self.s = s
        self.d = d
        self.sek = sek

    def __lt__(self, other):
        return (self.s, self.d, self.sek) < (other.s, other.d, other.sek)

    def __str__(self):
        return f"{self.s:02d}:{self.d:02d}:{self.sek:02d}"


n = int(input())
vaqtlar = [Vaqt(*map(int, input().split(":"))) for _ in range(n)]
for v in sorted(vaqtlar):
    print(v)
""",
        brute="""
n = int(input())
ts = sorted(input().strip() for _ in range(n))
print("\\n".join(ts))
""",
        wrong=["""
n = int(input())
ts = [tuple(map(int, input().split(":"))) for _ in range(n)]
for t in sorted(ts):
    print(*t, sep=":")
""", """
n = int(input())
ts = [tuple(map(int, input().split(":"))) for _ in range(n)]
for t in sorted(ts, key=lambda x: (x[1], x[0], x[2])):
    print(f"{t[0]:02d}:{t[1]:02d}:{t[2]:02d}")
"""],
        tests=[lines(3, "12:00:00", "09:30:15", "23:59:59"), lines(1, "00:00:00"), lines(3, "10:05:00", "09:59:59", "10:04:59")],
        gen=lambda r: times(r, r.randint(1, 12)),
        big=[lambda r: times(r, 10**4)],
    ),
    dict(
        lesson="py-maxsus-metodlar", slug="py-b-polinom", title="Ko'phadlar klassi", difficulty="Hard",
        statement="""
`Kophad` klassini yozing: koeffitsientlar **yuqori darajadan pastga** qarab saqlansin (`[2, 0, -1]` → `2x² − 1`). Klass quyidagilarga ega bo'lsin:

* `__add__` — ikki ko'phad yig'indisi;
* `__mul__` — ikki ko'phad ko'paytmasi;
* `__str__` — koeffitsientlarni bo'sh joy bilan, yuqori darajadan boshlab qaytaradi; boshidagi nollar olib tashlanadi (hammasi nol bo'lsa — `0`).

Ikki ko'phad `P` va `Q` berilgan. Birinchi qatorda `P + Q`, ikkinchi qatorda `P * Q` ni chiqaring.
""",
        input_format="Ikki qator: `P` va `Q` koeffitsientlari, yuqori darajadan pastga (har biri 1 dan 300 tagacha butun son, |k| ≤ 10^6).",
        output_format="Ikki qator: `P + Q` va `P * Q` koeffitsientlari.",
        solution="""
class Kophad:
    def __init__(self, k):
        i = 0
        while i < len(k) - 1 and k[i] == 0:
            i += 1
        self.k = k[i:]

    def __add__(self, other):
        a = self.k[::-1]
        b = other.k[::-1]
        n = max(len(a), len(b))
        c = [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
        return Kophad(c[::-1])

    def __mul__(self, other):
        c = [0] * (len(self.k) + len(other.k) - 1)
        for i, x in enumerate(self.k):
            for j, y in enumerate(other.k):
                c[i + j] += x * y
        return Kophad(c)

    def __str__(self):
        return " ".join(map(str, self.k))


p = Kophad(list(map(int, input().split())))
q = Kophad(list(map(int, input().split())))
print(p + q)
print(p * q)
""",
        brute="""
a = list(map(int, input().split()))[::-1]
b = list(map(int, input().split()))[::-1]
def trim(c):
    c = c[::-1]
    while len(c) > 1 and c[0] == 0:
        c = c[1:]
    return " ".join(map(str, c))
s = [0] * max(len(a), len(b))
for i, x in enumerate(a):
    s[i] += x
for i, x in enumerate(b):
    s[i] += x
m = [0] * (len(a) + len(b))
for i, x in enumerate(a):
    for j, y in enumerate(b):
        m[i + j] += x * y
print(trim(s))
print(trim(m))
""",
        wrong=["""
a = list(map(int, input().split()))
b = list(map(int, input().split()))
n = max(len(a), len(b))
a = a + [0] * (n - len(a))
b = b + [0] * (n - len(b))
s = [x + y for x, y in zip(a, b)]
m = [0] * (2 * n - 1)
for i, x in enumerate(a):
    for j, y in enumerate(b):
        m[i + j] += x * y
print(*s)
print(*m)
""", """
a = list(map(int, input().split()))
b = list(map(int, input().split()))
ra, rb = a[::-1], b[::-1]
n = max(len(a), len(b))
s = [(ra[i] if i < len(ra) else 0) + (rb[i] if i < len(rb) else 0) for i in range(n)][::-1]
m = [0] * (len(a) + len(b) - 1)
for i, x in enumerate(a):
    for j, y in enumerate(b):
        m[i + j] += x * y
print(*s)
print(*m)
"""],
        tests=[lines("2 0 -1", "1 3"), lines("1 2", "-1 -2"), lines("0", "0"), lines("5", "1 0 0"), lines("1 -1", "1 1"),
               lines("0 0 3", "0 1")],
        gen=lambda r: lines(poly(r, r.randint(0, 5), -3, 3), poly(r, r.randint(0, 5), -3, 3)),
        random=10,
        big=[lambda r: lines(poly(r, 299, -10**6, 10**6), poly(r, 299, -10**6, 10**6))],
    ),
]
