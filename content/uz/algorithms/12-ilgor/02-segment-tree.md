---
slug: algo-segment-tree
title: "Segmentlar daraxti"
track: algorithms
module: 12
order: 2
---

# Segmentlar daraxti

> **Bu darsda nimani o'rganasiz:** oraliqda yig'indi, minimum va maksimumni `O(log n)` vaqtda topadigan hamda yangilashga imkon beradigan universal tuzilmani.

## Nima uchun Fenvik yetmaydi?

Fenvik daraxti yig'indi uchun ajoyib ishlaydi. Lekin `[l, r]` oraliqdagi **minimum** kerak bo'lsa-chi? Minimumni "ayirib" bo'lmaydi: `min(1..r)` va `min(1..l-1)` dan `min(l..r)` ni topib bo'lmaydi.

**Segmentlar daraxti** (*segment tree*) istalgan **birlashtiriladigan** amal (yig'indi, min, max, EKUB...) uchun ishlaydi:
- Oraliq so'rovi — `O(log n)`.
- Nuqtani yangilash — `O(log n)`.

## G'oya

Massiv ikkiga bo'linadi, har bir yarmi yana ikkiga va hokazo, toki bitta element qolguncha. Daraxtning har bir uchi o'z **segmenti** (oralig'i) uchun javobni saqlaydi:

```text
a = [5, 2, 9, 3]   (yig'indi uchun)

               [0..3]=19
              /         \
       [0..1]=7        [2..3]=12
       /     \         /      \
   [0]=5   [1]=2    [2]=9    [3]=3
```

**So'rov `[l, r]`**: uchning segmenti so'rov ichida **to'liq** bo'lsa, uning qiymatini olamiz. Umuman kesishmasa, uni e'tiborga olmaymiz. Qisman kesishsa, ikkala bolasiga tushamiz. Har bir qavatda ko'pi bilan 4 ta uch ko'riladi, shuning uchun so'rov `O(log n)` vaqt oladi.

## Ixcham kod (pastdan yuqoriga)

Olimpiadalarda ko'pincha rekursiyasiz versiya ishlatiladi. Barglar `t[n..2n-1]` o'rinlarda, `i`-uchning bolalari esa `2i` va `2i+1` da turadi:

```python
class SegTree:
    def __init__(self, a, amal, neytral):
        self.n = len(a)
        self.amal = amal
        self.neytral = neytral          # amalga ta'sir qilmaydigan qiymat
        self.t = [neytral] * (2 * self.n)
        for i, x in enumerate(a):
            self.t[self.n + i] = x
        for i in range(self.n - 1, 0, -1):
            self.t[i] = amal(self.t[2 * i], self.t[2 * i + 1])

    def yangila(self, i, x):            # a[i] = x   (0-indeks)
        i += self.n
        self.t[i] = x
        while i > 1:
            i //= 2
            self.t[i] = self.amal(self.t[2 * i], self.t[2 * i + 1])

    def sorov(self, l, r):              # [l, r] oraliq (0-indeks, ikkalasi ham kiradi)
        chap = ong = self.neytral
        l += self.n
        r += self.n + 1
        while l < r:
            if l & 1:
                chap = self.amal(chap, self.t[l]); l += 1
            if r & 1:
                r -= 1; ong = self.amal(self.t[r], ong)
            l //= 2
            r //= 2
        return self.amal(chap, ong)

a = [5, 2, 9, 3, 7, 1]
yigindi = SegTree(a, lambda x, y: x + y, 0)
minimum = SegTree(a, min, float("inf"))
print(yigindi.sorov(1, 3), minimum.sorov(1, 3))
print(minimum.sorov(0, 5))
minimum.yangila(5, 10)
yigindi.yangila(5, 10)
print(minimum.sorov(0, 5), yigindi.sorov(0, 5))
```

**Natija:**

```text
14 2
1
2 36
```

**Neytral qiymat** — amalga ta'sir qilmaydigan qiymat: yig'indi uchun `0`, min uchun `∞`, max uchun `-∞`, EKUB uchun `0`.

## Rekursiv versiya (tushunish uchun)

Bu versiya sekinroq, lekin g'oyani aniqroq ko'rsatadi:

```python
def qur(t, a, v, l, r):
    if l == r:
        t[v] = a[l]
        return
    m = (l + r) // 2
    qur(t, a, 2 * v, l, m)
    qur(t, a, 2 * v + 1, m + 1, r)
    t[v] = t[2 * v] + t[2 * v + 1]

def sorov(t, v, l, r, ql, qr):
    if qr < l or r < ql:            # kesishmaydi
        return 0
    if ql <= l and r <= qr:         # to'liq ichida
        return t[v]
    m = (l + r) // 2
    return sorov(t, 2 * v, l, m, ql, qr) + sorov(t, 2 * v + 1, m + 1, r, ql, qr)

a = [5, 2, 9, 3]
t = [0] * (4 * len(a))              # 4n — xavfsiz o'lcham
qur(t, a, 1, 0, len(a) - 1)
print(t[1], sorov(t, 1, 0, 3, 1, 2))
```

**Natija:**

```text
19 11
```

## Qo'shimcha imkoniyatlar (keyingi qadam)

- **Lazy propagation** ("dangasa" yangilash) — **oraliqqa** qiymat qo'shish yoki oraliqni almashtirish amallarini `O(log n)` vaqtda bajaradi. Yangilash bolalarga darhol emas, faqat kerak bo'lganda "uzatiladi".
- **Uchda murakkab ma'lumot** saqlash — masalan, oraliqdagi eng katta qism-massiv yig'indisi uchun har bir uchda 4 ta son saqlanadi.

Bu mavzular olimpiada darajasidagi masalalarda uchraydi. Asosiy versiyani puxta o'zlashtirgach, ularga o'ting.

## Fenvik va segmentlar daraxti

| | Fenvik | Segmentlar daraxti |
|---|---|---|
| Kod hajmi | juda qisqa | uzunroq |
| Yig'indi | ✅ | ✅ |
| Min / max | ❌ (oddiy usulda) | ✅ |
| Oraliqqa yangilash | farqlar hiylasi bilan | lazy propagation bilan |
| Xotira | `n` | `2n` – `4n` |

## Ko'p uchraydigan xatolar

- ❌ Neytral qiymatni noto'g'ri tanlash (min uchun `0` → noto'g'ri javob).
- ❌ Rekursiv versiyada massivni `2n` o'lchamda yaratish → `IndexError`. ✅ `4n`.
- ❌ Yarim ochiq `[l, r)` va yopiq `[l, r]` oraliqlarni chalkashtirish.
- ❌ Yangilashdan keyin ota uchlarni qayta hisoblashni unutish.

## Xulosa

- Segmentlar daraxti: istalgan birlashtiriladigan amal uchun oraliq so'rovi va yangilash `O(log n)` vaqtda.
- Pastdan yuqoriga versiya qisqa va tez. Rekursiv versiya esa tushunish uchun qulay.
- Neytral qiymat: yig'indi uchun `0`, min uchun `∞`, max uchun `-∞`.
- Keyingi qadam — lazy propagation.

## Mashqlar

### 1. Oson — Oraliqdagi maksimum
`SegTree` klassidan foydalanib, `[3, 8, 1, 6, 4]` massivida `[1, 3]` oraliqning maksimumini toping. Keyin `a[2] = 10` qilib, yana so'rang.

<details><summary>Yechim</summary>

```python
class SegTree:
    def __init__(self, a, amal, neytral):
        self.n, self.amal, self.neytral = len(a), amal, neytral
        self.t = [neytral] * self.n + list(a)
        for i in range(self.n - 1, 0, -1):
            self.t[i] = amal(self.t[2 * i], self.t[2 * i + 1])
    def yangila(self, i, x):
        i += self.n
        self.t[i] = x
        while i > 1:
            i //= 2
            self.t[i] = self.amal(self.t[2 * i], self.t[2 * i + 1])
    def sorov(self, l, r):
        res = self.neytral
        l += self.n; r += self.n + 1
        while l < r:
            if l & 1: res = self.amal(res, self.t[l]); l += 1
            if r & 1: r -= 1; res = self.amal(res, self.t[r])
            l //= 2; r //= 2
        return res

s = SegTree([3, 8, 1, 6, 4], max, float("-inf"))
print(s.sorov(1, 3))
s.yangila(2, 10)
print(s.sorov(1, 3))
```

Eslatma: bu qisqa `sorov` faqat **o'rin almashtirsa ham natija o'zgarmaydigan** amallar (yig'indi, min, max, EKUB) uchun to'g'ri ishlaydi.

</details>

### 2. O'rta — Oraliq EKUBi
Massiv va so'rovlar berilgan: `[l, r]` oraliqdagi sonlar EKUBini toping.

<details><summary>Yechim</summary>

```python
from math import gcd
a = [12, 18, 24, 36, 10]
n = len(a)
t = [0] * n + a
for i in range(n - 1, 0, -1):
    t[i] = gcd(t[2 * i], t[2 * i + 1])
def sorov(l, r):
    res = 0
    l += n; r += n + 1
    while l < r:
        if l & 1: res = gcd(res, t[l]); l += 1
        if r & 1: r -= 1; res = gcd(res, t[r])
        l //= 2; r //= 2
    return res
print(sorov(0, 2), sorov(0, 4), sorov(2, 3))
```

</details>

### 3. Qiyin — Minimum va uning soni
Har bir so'rov uchun `[l, r]` oraliqdagi minimumni va u **necha marta** uchrashini toping. Har bir uchda `(min, soni)` juftligini saqlang.

<details><summary>Maslahat</summary>

Birlashtirish: kichik minimumni oling. Minimumlar teng bo'lsa, sonlarini qo'shing. Neytral qiymat: `(∞, 0)`.

</details>

<details><summary>Yechim</summary>

```python
def birlash(x, y):
    if x[0] < y[0]:
        return x
    if y[0] < x[0]:
        return y
    return (x[0], x[1] + y[1])

a = [3, 1, 4, 1, 5, 1]
n = len(a)
NEYTRAL = (float("inf"), 0)
t = [NEYTRAL] * n + [(x, 1) for x in a]
for i in range(n - 1, 0, -1):
    t[i] = birlash(t[2 * i], t[2 * i + 1])
def sorov(l, r):
    res = NEYTRAL
    l += n; r += n + 1
    while l < r:
        if l & 1: res = birlash(res, t[l]); l += 1
        if r & 1: r -= 1; res = birlash(res, t[r])
        l //= 2; r //= 2
    return res
print(sorov(0, 5), sorov(2, 4), sorov(0, 0))
```

</details>
