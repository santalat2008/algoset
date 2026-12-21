---
slug: algo-ekub-tub
title: "EKUB, EKUK va tub sonlar"
track: algorithms
module: 8
order: 1
---

# EKUB, EKUK va tub sonlar

> **Bu darsda nimani o'rganasiz:** Evklid algoritmini, tub sonlarni tez tekshirishni, Eratosfen g'alvirini va sonni tub ko'paytuvchilarga ajratishni.

## EKUB — eng katta umumiy bo'luvchi

**EKUB** (inglizcha *GCD*) — ikkala sonni ham qoldiqsiz bo'ladigan eng katta son. Masalan, `EKUB(12, 18) = 6`.

**Evklid algoritmi:** `EKUB(a, b) = EKUB(b, a % b)`, `EKUB(a, 0) = a`.

```python
def ekub(a, b):
    while b:
        a, b = b, a % b
    return a

print(ekub(12, 18), ekub(17, 5), ekub(100, 75))
```

**Natija:**

```text
6 1 25
```

**Nega to'g'ri?** `a` va `b` ning har qanday umumiy bo'luvchisi `a - b` ni ham, demak `a % b` ni ham bo'ladi. Shuning uchun umumiy bo'luvchilar to'plami o'zgarmaydi, sonlar esa tez kichrayadi.

Murakkablik: `O(log min(a, b))`. Bu juda tez, hatto `10¹⁸` uchun ham.

Python'da tayyor funksiya bor: `math.gcd(a, b)`.

## EKUK — eng kichik umumiy karrali

**EKUK** (inglizcha *LCM*) — ikkala songa ham qoldiqsiz bo'linadigan eng kichik musbat son.

`EKUK(a, b) = a · b / EKUB(a, b)`

```python
from math import gcd
def ekuk(a, b):
    return a // gcd(a, b) * b     # avval bo'lamiz, shunda oraliq qiymat kichik bo'ladi

print(ekuk(4, 6), ekuk(21, 6))
```

**Natija:**

```text
12 42
```

Python 3.9 dan boshlab `math.lcm` ham mavjud.

## Tub sonni tekshirish: O(√n)

**Tub son** — 1 dan katta, faqat 1 ga va o'ziga bo'linadigan son.

Agar `n = a · b` bo'lsa, `a` va `b` dan biri albatta `√n` dan kichik yoki unga teng. Shuning uchun bo'luvchini faqat `√n` gacha qidirish yetarli:

```python
def tubmi(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

print([x for x in range(1, 30) if tubmi(x)])
print(tubmi(1_000_000_007))
```

**Natija:**

```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
True
```

## Eratosfen g'alviri: O(n log log n)

1 dan `n` gacha bo'lgan **barcha** tub sonlar kerak bo'lsa, har birini alohida tekshirish sekin. **Eratosfen g'alviri** (*sieve*) usuli:

1. Barcha sonlarni "tub" deb belgilaymiz.
2. 2 dan boshlaymiz: 2 tub, demak uning barcha karralilari (4, 6, 8, ...) tub emas.
3. Keyingi belgilangan son (3) tub. Uning karralilarini o'chiramiz va hokazo.

```python
def galvir(n):
    tub = [True] * (n + 1)
    tub[0] = tub[1] = False
    i = 2
    while i * i <= n:
        if tub[i]:
            for j in range(i * i, n + 1, i):   # i*i dan boshlaymiz: kichikroqlari allaqachon o'chirilgan
                tub[j] = False
        i += 1
    return tub

t = galvir(50)
print([i for i in range(51) if t[i]])
print(sum(galvir(1_000_000)))
```

**Natija:**

```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
78498
```

1 000 000 gacha 78 498 ta tub son bor.

## Tub ko'paytuvchilarga ajratish

Har qanday son tub sonlar ko'paytmasi ko'rinishida yagona usulda yoziladi: `360 = 2³ · 3² · 5`.

```python
def ajrat(n):
    natija = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            natija[d] = natija.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:                   # qolgan katta tub ko'paytuvchi
        natija[n] = natija.get(n, 0) + 1
    return natija

print(ajrat(360))
print(ajrat(97))
```

**Natija:**

```text
{2: 3, 3: 2, 5: 1}
{97: 1}
```

**Bo'luvchilar soni** ajratishdan oson topiladi: `(3 + 1) · (2 + 1) · (1 + 1) = 24`. Har bir tub ko'paytuvchining darajasi 0 dan maksimal darajasigacha tanlanadi.

## Barcha bo'luvchilar

```python
def bovuvchilar(n):
    kichik, katta = [], []
    d = 1
    while d * d <= n:
        if n % d == 0:
            kichik.append(d)
            if d != n // d:
                katta.append(n // d)
        d += 1
    return kichik + katta[::-1]

print(bovuvchilar(36))
```

**Natija:**

```text
[1, 2, 3, 4, 6, 9, 12, 18, 36]
```

## Ko'p uchraydigan xatolar

- ❌ `1` ni tub son deb hisoblash.
- ❌ `while d <= n` (`d * d` o'rniga) → `O(n)` bo'ladi va katta sonlarda TLE oladi.
- ❌ Ajratishda oxiridagi `if n > 1` ni unutish → katta tub ko'paytuvchi yo'qolib qoladi.
- ❌ Bo'luvchilarni yig'ishda to'liq kvadrat holatini (`d == n // d`) hisobga olmaslik → `6` ikki marta qo'shiladi.

## Xulosa

- EKUB: Evklid algoritmi, `O(log n)`. EKUK = `a // ekub * b`.
- Tubni tekshirish va ko'paytuvchilarga ajratish uchun `√n` gacha borish yetarli.
- Ko'p tub sonlar kerak bo'lsa, Eratosfen g'alviridan foydalaning.

## Mashqlar

### 1. Oson — Kasrni qisqartirish
`a/b` kasrini qisqartiring: `12/18` → `2/3`.

<details><summary>Yechim</summary>

```python
from math import gcd
a, b = 12, 18
g = gcd(a, b)
print(f"{a // g}/{b // g}")
```

</details>

### 2. O'rta — Ro'yxat EKUBi
`n` ta sonning EKUBini va EKUKini toping.

<details><summary>Yechim</summary>

```python
from math import gcd
from functools import reduce
a = [12, 18, 24]
g = reduce(gcd, a)
l = reduce(lambda x, y: x // gcd(x, y) * y, a)
print(g, l)
```

`reduce(f, a)` funksiyani ro'yxat elementlariga ketma-ket qo'llaydi: `f(f(a0, a1), a2)...`

</details>

### 3. Qiyin — Oraliqdagi tub sonlar
`q` ta so'rov berilgan, har biri `[l, r]` (`r ≤ 10⁶`). Har bir oraliqdagi tub sonlar sonini toping.

<details><summary>Maslahat</summary>

G'alvir + prefiks yig'indi.

</details>

<details><summary>Yechim</summary>

```python
N = 10 ** 6
tub = bytearray([1]) * (N + 1)
tub[0] = tub[1] = 0
i = 2
while i * i <= N:
    if tub[i]:
        tub[i * i::i] = bytearray(len(range(i * i, N + 1, i)))
    i += 1
p = [0] * (N + 2)
for k in range(N + 1):
    p[k + 1] = p[k] + tub[k]
for l, r in [(1, 10), (10, 30), (1, 1000000)]:
    print(p[r + 1] - p[l])
```

`bytearray` va kesish orqali o'chirish oddiy ro'yxatdan ancha tez va kam xotira ishlatadi.

</details>
