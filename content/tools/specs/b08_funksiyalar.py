import string

FILE = "python/bonus/08-funksiyalar-bonus.toml"
HEADER = "Python yo'nalishi — 08-funksiyalar. Bonus masalalar."


def lines(*xs):
    return "\n".join(str(x) for x in xs) + "\n"


def row(xs):
    return " ".join(str(x) for x in xs)


def word(r, lo, hi, alphabet=string.ascii_lowercase):
    return "".join(r.choice(alphabet) for _ in range(r.randint(lo, hi)))


def linear_queries(r, q):
    out = []
    for _ in range(q):
        k = r.randint(1, 3)
        out.append(row(r.randint(-10**6, 10**6) for _ in range(k)))
    return lines(q, *out)


def ops_queries(r, q, maxlen, lo, hi):
    out = []
    for _ in range(q):
        op = r.choice(["yigindi", "kopaytma", "eng_katta", "eng_kichik"])
        out.append(op + " " + row(r.randint(lo, hi) for _ in range(r.randint(1, maxlen))))
    return lines(q, *out)


def scope_cmds(r, q):
    out = []
    for _ in range(q):
        c = r.random()
        out.append("?" if c < 0.3 else ("0" if c < 0.35 else f"{r.choice('+-')} {r.randint(1, 10**9)}"))
    return lines(q, *out)


PROBLEMS = [
    # ---------------- py-def-return ----------------
    dict(
        lesson="py-def-return", slug="py-b-raqamli-ildiz", title="Raqamli ildiz", difficulty="Easy",
        statement="""
`raqamlar_yigindisi(n)` funksiyasini yozing — u sonning raqamlari yig'indisini **qaytarsin** (`return`). So'ng shu funksiyani qayta-qayta qo'llab, son bitta xonali bo'lguncha davom eting va natijani chiqaring.

Masalan, `9875 → 29 → 11 → 2`.
""",
        input_format="Bitta butun son `n` (0 ≤ n ≤ 10^18).",
        output_format="Bitta raqam.",
        solution="""
def raqamlar_yigindisi(n):
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    return s


n = int(input())
while n >= 10:
    n = raqamlar_yigindisi(n)
print(n)
""",
        brute="""
n = int(input())
print(0 if n == 0 else 1 + (n - 1) % 9)
""",
        wrong=["""
def raqamlar_yigindisi(n):
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    return s


n = int(input())
print(raqamlar_yigindisi(n))
""", """
n = int(input())
print(n % 9)
"""],
        tests=[lines(9875), lines(0), lines(9), lines(10), lines(18), lines(999999999999999999), lines(10**18)],
        gen=lambda r: lines(r.randint(0, 10**18)),
    ),
    dict(
        lesson="py-def-return", slug="py-b-palindrom-sonlar", title="Palindrom sonlar", difficulty="Medium",
        statement="""
`palindrommi(x)` funksiyasini yozing: u son palindrom bo'lsa (`121`, `7`, `4554`) `True`, aks holda `False` qaytarsin. Shu funksiya yordamida `[a, b]` oraliqdagi palindrom sonlar sonini toping.
""",
        input_format="Bitta qatorda `a b` (1 ≤ a ≤ b ≤ 10^12, b − a ≤ 10^5).",
        output_format="Bitta son.",
        solution="""
def palindrommi(x):
    s = str(x)
    return s == s[::-1]


a, b = map(int, input().split())
soni = 0
for x in range(a, b + 1):
    if palindrommi(x):
        soni += 1
print(soni)
""",
        brute="""
a, b = map(int, input().split())
def rev(x):
    r = 0
    while x:
        r = r * 10 + x % 10
        x //= 10
    return r
print(sum(1 for x in range(a, b + 1) if rev(x) == x))
""",
        wrong=["""
def palindrommi(x):
    s = str(x)
    return s == s[::-1]


a, b = map(int, input().split())
print(sum(1 for x in range(a, b) if palindrommi(x)))
""", """
def palindrommi(x):
    s = str(x)
    return s[0] == s[-1]


a, b = map(int, input().split())
print(sum(1 for x in range(a, b + 1) if palindrommi(x)))
"""],
        tests=[lines("1 100"), lines("1 1"), lines("10 10"), lines("121 121"), lines("100 200"),
               lines("999999999999 1000000000000"), lines("999999900000 1000000000000")],
        gen=lambda r: (lambda a: lines(f"{a} {a + r.randint(0, 10**5)}"))(r.randint(1, 10**r.randint(1, 11))),
    ),
    dict(
        lesson="py-def-return", slug="py-b-dost-sonlar", title="Do'st sonlar", difficulty="Hard",
        statement="""
`d(n)` — `n` ning o'zidan kichik musbat bo'luvchilari yig'indisi. Masalan, `d(220) = 1 + 2 + 4 + 5 + 10 + 11 + 20 + 22 + 44 + 55 + 110 = 284`.

Agar `d(n) = m`, `d(m) = n` va `m ≠ n` bo'lsa, `n` va `m` **do'st sonlar** deyiladi (`220` va `284` — eng kichik juftlik).

`d(x)` ni hisoblaydigan funksiya yozing (bo'luvchilarni `√x` gacha qidiring). `n` ning do'sti `m` bo'lsa, uni chiqaring, aks holda `Yo'q`.
""",
        input_format="Bitta butun son `n` (1 ≤ n ≤ 10^9).",
        output_format="`m` yoki `Yo'q`.",
        time_limit_ms=2000,
        solution="""
def d(x):
    if x == 1:
        return 0
    s = 1
    i = 2
    while i * i <= x:
        if x % i == 0:
            s += i
            if i != x // i:
                s += x // i
        i += 1
    return s


n = int(input())
m = d(n)
if m != n and m > 0 and d(m) == n:
    print(m)
else:
    print("Yo'q")
""",
        brute="""
def d(x):
    s = 0
    i = 1
    while i * i <= x:
        if x % i == 0:
            s += i
            s += x // i
        i += 1
        if (i - 1) * (i - 1) == x:
            s -= i - 1
    return s - x


n = int(input())
m = d(n)
print(m if m != n and m > 0 and d(m) == n else "Yo'q")
""",
        wrong=["""
def d(x):
    s = 0
    for i in range(1, x // 2 + 1):
        if x % i == 0:
            s += i
    return s


n = int(input())
m = d(n)
print(m if m != n and d(m) == n else "Yo'q")
""", """
def d(x):
    if x == 1:
        return 0
    s = 1
    i = 2
    while i * i <= x:
        if x % i == 0:
            s += i
            if i != x // i:
                s += x // i
        i += 1
    return s


n = int(input())
m = d(n)
print(m if d(m) == n else "Yo'q")
"""],
        tests=[lines(220), lines(284), lines(1), lines(6), lines(28), lines(1184), lines(1210), lines(2620),
               lines(12285), lines(17296), lines(18416), lines(100), lines(999999937), lines(735134400), lines(1000000000),
               lines(66928), lines(66992), lines(5020)],
        gen=lambda r: lines(r.randint(1, 10**9)),
        random=4,
    ),
    # ---------------- py-parametrlar ----------------
    dict(
        lesson="py-parametrlar", slug="py-b-chiziqli-funksiya", title="Standart parametrlar", difficulty="Easy",
        statement="""
`f(x, k=1, b=0)` funksiyasini yozing: u `k * x + b` ni qaytarsin. Har bir so'rovda 1, 2 yoki 3 ta son beriladi: `x`, `x k` yoki `x k b` — berilmagan parametrlar standart qiymatini oladi.

Maslahat: `f(*map(int, input().split()))` — ro'yxatni argumentlarga yoyadi.
""",
        input_format="Birinchi qatorda `q` (1 ≤ q ≤ 10^4). Keyingi `q` qatorda 1 dan 3 tagacha butun son (|son| ≤ 10^6).",
        output_format="Har bir so'rov uchun `f` ning qiymati, alohida qatorda.",
        solution="""
def f(x, k=1, b=0):
    return k * x + b


q = int(input())
for _ in range(q):
    print(f(*map(int, input().split())))
""",
        brute="""
q = int(input())
for _ in range(q):
    v = list(map(int, input().split())) + [None, None]
    x, k, b = v[0], v[1], v[2]
    print((1 if k is None else k) * x + (0 if b is None else b))
""",
        wrong=["""
def f(x, k=0, b=0):
    return k * x + b


q = int(input())
for _ in range(q):
    print(f(*map(int, input().split())))
""", """
def f(x, b=0, k=1):
    return k * x + b


q = int(input())
for _ in range(q):
    print(f(*map(int, input().split())))
"""],
        tests=[lines(3, "5", "5 2", "5 2 3"), lines(1, "0"), lines(2, "-7 3", "1000000 1000000 1000000"), lines(1, "4 0")],
        gen=lambda r: linear_queries(r, r.randint(1, 10)),
        big=[lambda r: linear_queries(r, 10**4)],
    ),
    dict(
        lesson="py-parametrlar", slug="py-b-args-hisoblagich", title="Istalgancha son bilan amallar", difficulty="Medium",
        statement="""
To'rtta funksiya yozing, har biri istalgancha argument qabul qilsin (`*args`):

* `yigindi(*sonlar)` — yig'indi;
* `kopaytma(*sonlar)` — ko'paytma;
* `eng_katta(*sonlar)` va `eng_kichik(*sonlar)`.

Har bir so'rov qatori amal nomi va sonlardan iborat; amal natijasini chiqaring.
""",
        input_format="Birinchi qatorda `q` (1 ≤ q ≤ 1000). Keyingi `q` qatorda: amal nomi (`yigindi`, `kopaytma`, `eng_katta` yoki `eng_kichik`) va 1 dan 20 tagacha butun son (|son| ≤ 1000).",
        output_format="Har bir so'rov natijasi alohida qatorda.",
        solution="""
def yigindi(*sonlar):
    return sum(sonlar)


def kopaytma(*sonlar):
    p = 1
    for x in sonlar:
        p *= x
    return p


def eng_katta(*sonlar):
    return max(sonlar)


def eng_kichik(*sonlar):
    return min(sonlar)


amallar = {"yigindi": yigindi, "kopaytma": kopaytma, "eng_katta": eng_katta, "eng_kichik": eng_kichik}
q = int(input())
for _ in range(q):
    qism = input().split()
    sonlar = map(int, qism[1:])
    print(amallar[qism[0]](*sonlar))
""",
        brute="""
import math
q = int(input())
for _ in range(q):
    op, *xs = input().split()
    xs = [int(x) for x in xs]
    if op == "yigindi":
        print(sum(xs))
    elif op == "kopaytma":
        r = 1
        for x in xs:
            r = r * x
        print(r)
    elif op == "eng_katta":
        print(sorted(xs)[-1])
    else:
        print(sorted(xs)[0])
""",
        wrong=["""
def kopaytma(*sonlar):
    p = 0
    for x in sonlar:
        p *= x
    return p


amallar = {"yigindi": lambda *s: sum(s), "kopaytma": kopaytma, "eng_katta": lambda *s: max(s), "eng_kichik": lambda *s: min(s)}
q = int(input())
for _ in range(q):
    qism = input().split()
    print(amallar[qism[0]](*map(int, qism[1:])))
""", """
amallar = {"yigindi": lambda *s: sum(s), "kopaytma": lambda *s: sum(s), "eng_katta": lambda *s: max(s), "eng_kichik": lambda *s: min(s)}
q = int(input())
for _ in range(q):
    qism = input().split()
    print(amallar[qism[0]](*map(int, qism[1:])))
""", """
amallar = {"yigindi": lambda *s: sum(s), "kopaytma": lambda *s: s[0] * s[-1], "eng_katta": lambda *s: max(s), "eng_kichik": lambda *s: min(s)}
q = int(input())
for _ in range(q):
    qism = input().split()
    print(amallar[qism[0]](*map(str, qism[1:])) if qism[0] in ("eng_katta", "eng_kichik") else amallar[qism[0]](*map(int, qism[1:])))
"""],
        tests=[lines(4, "yigindi 1 2 3", "kopaytma 2 3 4", "eng_katta 5 -1 9", "eng_kichik 5 -1 9"), lines(1, "kopaytma 7"),
               lines(2, "eng_katta 9 10", "eng_kichik 10 9 100"), lines(1, "kopaytma 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 -1000")],
        gen=lambda r: ops_queries(r, r.randint(1, 8), 6, -20, 20),
        big=[lambda r: ops_queries(r, 1000, 20, -1000, 1000)],
    ),
    # ---------------- py-scope ----------------
    dict(
        lesson="py-scope", slug="py-b-global-hisob", title="Umumiy hisob", difficulty="Medium",
        statement="""
Dasturda global o'zgaruvchi `hisob = 0` bor. Uni faqat funksiyalar orqali o'zgartiring:

* `qosh(x)` — hisobga `x` qo'shadi (`global` kalit so'zi kerak bo'ladi);
* `ayir(x)` — hisobdan `x` ayiradi;
* `nolla()` — hisobni 0 ga tenglaydi.

Buyruqlar: `+ x`, `- x`, `0` (nollash) va `?` (joriy hisobni chiqarish). Har bir `?` uchun hisobni chiqaring.
""",
        input_format="Birinchi qatorda `q` (1 ≤ q ≤ 2·10^4). Keyingi `q` qatorda bittadan buyruq (1 ≤ x ≤ 10^9). Kamida bitta `?` bor.",
        output_format="Har bir `?` uchun bitta qator.",
        solution="""
hisob = 0


def qosh(x):
    global hisob
    hisob += x


def ayir(x):
    global hisob
    hisob -= x


def nolla():
    global hisob
    hisob = 0


q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "+":
        qosh(int(b[1]))
    elif b[0] == "-":
        ayir(int(b[1]))
    elif b[0] == "0":
        nolla()
    else:
        print(hisob)
""",
        brute="""
q = int(input())
cmds = [input().split() for _ in range(q)]
for i, c in enumerate(cmds):
    if c[0] == "?":
        s = 0
        for d in cmds[:i]:
            if d[0] == "+":
                s += int(d[1])
            elif d[0] == "-":
                s -= int(d[1])
            elif d[0] == "0":
                s = 0
        print(s)
""",
        wrong=["""
hisob = 0
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "+":
        hisob += int(b[1])
    elif b[0] == "-":
        hisob += int(b[1])
    elif b[0] == "0":
        hisob = 0
    else:
        print(hisob)
""", """
hisob = 0
q = int(input())
for _ in range(q):
    b = input().split()
    if b[0] == "+":
        hisob += int(b[1])
    elif b[0] == "-":
        hisob -= int(b[1])
    else:
        print(hisob)
"""],
        tests=[lines(5, "+ 5", "- 2", "?", "0", "?"), lines(1, "?"), lines(3, "- 7", "?", "?"), lines(4, "+ 1000000000", "+ 1000000000", "+ 1000000000", "?")],
        gen=lambda r: (lambda s: s if "?" in s.split("\n", 1)[1] else s.rstrip("\n").rsplit("\n", 1)[0] + "\n?\n")(scope_cmds(r, r.randint(2, 12))),
        big=[lambda r: scope_cmds(r, 20000)],
    ),
    # ---------------- py-lambda ----------------
    dict(
        lesson="py-lambda", slug="py-b-oxirgi-raqam-saralash", title="Oxirgi raqam bo'yicha", difficulty="Easy",
        statement="""
Manfiy bo'lmagan sonlarni **oxirgi raqami** bo'yicha o'sish tartibida saralang; oxirgi raqami teng sonlar o'z qiymati bo'yicha o'sish tartibida tursin.

Maslahat: `sorted(a, key=lambda x: (x % 10, x))`.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 3·10^4), ikkinchi qatorda `n` ta butun son (0 ≤ x ≤ 10^9).",
        output_format="Saralangan sonlar, bir qatorda.",
        solution="""
n = int(input())
a = list(map(int, input().split()))
print(*sorted(a, key=lambda x: (x % 10, x)))
""",
        brute="""
n = int(input())
a = list(map(int, input().split()))
out = []
for d in range(10):
    out += sorted(x for x in a if x % 10 == d)
print(*out)
""",
        wrong=["""
n = int(input())
a = list(map(int, input().split()))
print(*sorted(a, key=lambda x: x % 10))
""", """
n = int(input())
a = input().split()
print(*sorted(a, key=lambda x: (x[-1], x)))
"""],
        tests=[lines(6, "21 11 9 30 5 105"), lines(1, "0"), lines(3, "100 10 0"), lines(4, "19 9 29 99")],
        gen=lambda r: (lambda n: lines(n, row(r.randint(0, 200) for _ in range(n))))(r.randint(1, 20)),
        big=[lambda r: lines(30000, row(r.randint(0, 10**9) for _ in range(30000)))],
    ),
    dict(
        lesson="py-lambda", slug="py-b-uch-mezon", title="Uch mezon bo'yicha saralash", difficulty="Medium",
        statement="""
Musobaqa qatnashchilari ro'yxatini saralang:

1. ball bo'yicha **kamayish** tartibida;
2. ball teng bo'lsa — yoshi bo'yicha **o'sish** tartibida (yoshrog'i oldin);
3. ular ham teng bo'lsa — ismi bo'yicha alifbo tartibida.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 10^4). Keyingi `n` qatorda `ism yosh ball` (10 ≤ yosh ≤ 99, 0 ≤ ball ≤ 1000).",
        output_format="`n` qator: `ism yosh ball`.",
        solution="""
n = int(input())
q = []
for _ in range(n):
    ism, yosh, ball = input().split()
    q.append((ism, int(yosh), int(ball)))
q.sort(key=lambda t: (-t[2], t[1], t[0]))
for ism, yosh, ball in q:
    print(ism, yosh, ball)
""",
        brute="""
n = int(input())
q = [input().split() for _ in range(n)]
q.sort(key=lambda t: t[0])
q.sort(key=lambda t: int(t[1]))
q.sort(key=lambda t: int(t[2]), reverse=True)
for t in q:
    print(*t)
""",
        wrong=["""
n = int(input())
q = [input().split() for _ in range(n)]
q.sort(key=lambda t: (-int(t[2]), t[0]))
for t in q:
    print(*t)
""", """
n = int(input())
q = [input().split() for _ in range(n)]
q.sort(key=lambda t: (int(t[2]), int(t[1]), t[0]), reverse=True)
for t in q:
    print(*t)
""", """
n = int(input())
q = [input().split() for _ in range(n)]
q.sort(key=lambda t: (-int(t[2]), int(t[1])))
for t in q:
    print(*t)
"""],
        tests=[lines(4, "vali 20 90", "ali 25 90", "soli 18 100", "bek 20 90"), lines(1, "a 10 0"),
               lines(3, "zara 30 5", "anna 30 5", "bobur 12 5"), lines(3, "c 50 9", "b 40 10", "a 99 100")],
        gen=lambda r: (lambda n: lines(n, *(f"{word(r, 1, 3, 'abz')} {r.randint(10, 13)} {r.randint(0, 3)}" for _ in range(n))))(
            r.randint(1, 15)),
        random=8,
        big=[lambda r: lines(10**4, *(f"{word(r, 1, 8)} {r.randint(10, 99)} {r.randint(0, 1000)}" for _ in range(10**4)))],
    ),
    dict(
        lesson="py-lambda", slug="py-b-map-filter", title="map va filter zanjiri", difficulty="Hard",
        statement="""
Sonlar ro'yxati berilgan. Quyidagi amallarni ketma-ket bajaring:

1. `filter` bilan faqat 3 ga **bo'linmaydigan** sonlarni qoldiring;
2. `map` bilan har birini `x * x - 1` ga almashtiring;
3. natijalar orasidan raqamlari yig'indisi **juft** bo'lganlarini qoldiring;
4. qolganlarini kamayish tartibida chiqaring.

Hech narsa qolmasa, `Bo'sh` chiqaring. Manfiy sonning raqamlari yig'indisi minus belgisisiz hisoblanadi.
""",
        input_format="Birinchi qatorda `n` (1 ≤ n ≤ 2·10^4), ikkinchi qatorda `n` ta butun son (|x| ≤ 10^9).",
        output_format="Sonlar bir qatorda yoki `Bo'sh`.",
        solution="""
n = int(input())
a = list(map(int, input().split()))
b = filter(lambda x: x % 3 != 0, a)
c = map(lambda x: x * x - 1, b)
d = filter(lambda y: sum(map(int, str(abs(y)))) % 2 == 0, c)
natija = sorted(d, reverse=True)
if natija:
    print(*natija)
else:
    print("Bo'sh")
""",
        brute="""
n = int(input())
a = list(map(int, input().split()))
out = []
for x in a:
    if x % 3 == 0:
        continue
    y = x * x - 1
    s = 0
    t = abs(y)
    while t:
        s += t % 10
        t //= 10
    if s % 2 == 0:
        out.append(y)
out.sort()
out.reverse()
print(" ".join(map(str, out)) if out else "Bo'sh")
""",
        wrong=["""
n = int(input())
a = list(map(int, input().split()))
c = map(lambda x: x * x - 1, a)
d = filter(lambda y: sum(map(int, str(abs(y)))) % 2 == 0, c)
natija = sorted(d, reverse=True)
print(*natija if natija else ["Bo'sh"])
""", """
n = int(input())
a = list(map(int, input().split()))
b = filter(lambda x: x % 3 != 0, a)
c = map(lambda x: x * x - 1, b)
d = filter(lambda y: y % 2 == 0, c)
natija = sorted(d, reverse=True)
print(*natija if natija else ["Bo'sh"])
""", """
n = int(input())
a = list(map(int, input().split()))
b = filter(lambda x: x % 3 != 0, a)
c = map(lambda x: x * x - 1, b)
d = filter(lambda y: sum(map(int, str(abs(y)))) % 2 == 0, c)
natija = sorted(d)
print(*natija if natija else ["Bo'sh"])
"""],
        tests=[lines(6, "1 2 3 4 5 7"), lines(1, "3"), lines(1, "0"), lines(3, "-4 4 6"), lines(2, "1 1"),
               lines(4, "1000000000 -999999999 999999998 2")],
        gen=lambda r: (lambda n: lines(n, row(r.randint(-30, 30) for _ in range(n))))(r.randint(1, 12)),
        random=8,
        big=[lambda r: lines(20000, row(r.randint(-10**9, 10**9) for _ in range(20000)))],
    ),
]
