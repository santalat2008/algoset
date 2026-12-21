---
slug: algo-fenwick
title: "Fenvik daraxti (BIT)"
track: algorithms
module: 12
order: 1
---

# Fenvik daraxti (BIT)

> **Bu darsda nimani o'rganasiz:** massiv elementlari o'zgarib turganda ham prefiks yig'indini tez hisoblaydigan Fenvik daraxtini.

## Muammo

Prefiks yig'indilar darsida oraliq yig'indisini `O(1)` vaqtda topgan edik. Lekin u faqat massiv **o'zgarmaganda** ishlaydi. Agar so'rovlar aralash bo'lsa:
- `1 i x` — `a[i]` ga `x` qo'shish,
- `2 l r` — `a[l..r]` yig'indisi,

u holda:
- Oddiy massivda yangilash `O(1)`, yig'indi esa `O(n)`.
- Prefiks massivda yig'indi `O(1)`, yangilash esa `O(n)`.

`n, q = 2·10⁵` bo'lganda ikkalasi ham sekin. **Fenvik daraxti** (*Fenwick tree*, *BIT — Binary Indexed Tree*) ikkala amalni ham **`O(log n)`** vaqtda bajaradi.

## G'oya

Fenvik daraxti 1-indeksli `t` massivida saqlanadi. `t[i]` element `a` massivining **ma'lum bir oralig'i** yig'indisini saqlaydi. Bu oraliq uzunligi `i` ning ikkilik yozuvidagi **eng kichik 1-bitga** teng.

**Eng kichik bit** `i & (-i)` ifodasi bilan topiladi:

```python
for i in [1, 2, 3, 4, 6, 8, 12]:
    print(i, bin(i), i & (-i))
```

**Natija:**

```text
1 0b1 1
2 0b10 2
3 0b11 1
4 0b100 4
6 0b110 2
8 0b1000 8
12 0b1100 4
```

Demak `t[12]` 4 ta elementni saqlaydi: `a[9..12]`. `t[8]` esa 8 ta: `a[1..8]`.

- **Prefiks yig'indi `sum(i)`**: `t[i]` ni qo'shamiz va `i` dan eng kichik bitni ayiramiz. Masalan, `sum(13)` = `t[13] + t[12] + t[8]`, ya'ni `a[13] + a[9..12] + a[1..8]`.
- **Yangilash `add(i, x)`**: `i` ni o'z ichiga olgan barcha `t[j]` larga `x` qo'shamiz: `j += j & (-j)`.

Ikkala sikl ham ko'pi bilan `log n` qadam qiladi.

## Kod

```python
class Fenvik:
    def __init__(self, n):
        self.n = n
        self.t = [0] * (n + 1)

    def add(self, i, x):          # a[i] += x   (1-indeks)
        while i <= self.n:
            self.t[i] += x
            i += i & (-i)

    def sum(self, i):             # a[1] + ... + a[i]
        s = 0
        while i > 0:
            s += self.t[i]
            i -= i & (-i)
        return s

    def oraliq(self, l, r):       # a[l] + ... + a[r]
        return self.sum(r) - self.sum(l - 1)

a = [5, 2, 9, -3, 7, 1]
f = Fenvik(len(a))
for i, x in enumerate(a, start=1):
    f.add(i, x)
print(f.oraliq(2, 4))
print(f.sum(6))
f.add(3, -9)          # a[3]: 9 → 0
print(f.oraliq(2, 4))
```

**Natija:**

```text
8
21
-1
```

## Qiymatni almashtirish

Agar `a[i] = x` (qo'shish emas, **almashtirish**) kerak bo'lsa, farqni qo'shamiz: `add(i, x - a[i])` va `a[i] = x`. Buning uchun asl massivni alohida saqlab borish kerak.

## Qo'llanish: inversiyalar soni

**Inversiya** — `i < j`, lekin `a[i] > a[j]` bo'lgan juftlik. Inversiyalar soni ro'yxat saralanganlikdan qanchalik uzoq ekanini ko'rsatadi. Chapdan o'ngga yuramiz. Har bir `x` uchun **oldin uchragan va `x` dan katta** sonlarni Fenvik bilan sanaymiz:

```python
class Fenvik:
    def __init__(self, n):
        self.n = n
        self.t = [0] * (n + 1)
    def add(self, i, x):
        while i <= self.n:
            self.t[i] += x
            i += i & (-i)
    def sum(self, i):
        s = 0
        while i > 0:
            s += self.t[i]
            i -= i & (-i)
        return s

a = [3, 1, 4, 2, 5]           # qiymatlar 1..n oralig'ida
f = Fenvik(len(a))
inv = 0
for j, x in enumerate(a):
    inv += j - f.sum(x)       # oldingilar soni - x dan kichik yoki tenglar
    f.add(x, 1)
print(inv)
```

**Natija:**

```text
3
```

Inversiyalar: `(3,1)`, `(3,2)`, `(4,2)`. Murakkablik: `O(n log n)`.

> Qiymatlar katta bo'lsa (masalan, `10⁹`), avval ularni **siqish** kerak: qiymatlarni saralab, har biriga 1 dan boshlab o'rin raqamini bering.

## Ko'p uchraydigan xatolar

- ❌ 0-indeks ishlatish → `add(0, x)` cheksiz siklga tushadi, chunki `0 & -0 = 0`. ✅ Fenvik **1-indeksli** bo'ladi.
- ❌ `oraliq(l, r)` da `sum(l)` ni ayirish. ✅ `sum(l - 1)` ni ayirish kerak.
- ❌ Almashtirish o'rniga qo'shib yuborish (asl qiymatni saqlamaslik).

## Xulosa

- Fenvik daraxti: nuqtaviy yangilash va prefiks yig'indi `O(log n)` vaqtda, `O(n)` xotira bilan.
- Asosiy hiyla: `i & (-i)` — eng kichik bit.
- Qo'llanishi: o'zgaruvchan massivda oraliq yig'indilari, inversiyalar soni, "chapda nechta kichik son bor".

## Mashqlar

### 1. Oson — So'rovlar
`a = [1, 2, 3, 4, 5]`. So'rovlar: `a[2] += 10`, keyin `[1, 3]` yig'indisi, keyin `a[5] += -5`, keyin `[1, 5]` yig'indisi.

<details><summary>Yechim</summary>

```python
n = 5
t = [0] * (n + 1)
def add(i, x):
    while i <= n:
        t[i] += x
        i += i & (-i)
def s(i):
    r = 0
    while i > 0:
        r += t[i]
        i -= i & (-i)
    return r
for i, x in enumerate([1, 2, 3, 4, 5], 1):
    add(i, x)
add(2, 10)
print(s(3) - s(0))
add(5, -5)
print(s(5))
```

</details>

### 2. O'rta — Chapdagi kichiklar
Har bir element uchun **o'ng** tomonida undan kichik nechta element borligini toping. `[5, 2, 6, 1]` → `[2, 1, 1, 0]`.

<details><summary>Maslahat</summary>

O'ngdan chapga yuring. Har bir `x` uchun `sum(x - 1)` ni oling, keyin `add(x, 1)` qiling. Qiymatlarni avval siqing.

</details>

<details><summary>Yechim</summary>

```python
a = [5, 2, 6, 1]
orin = {v: i + 1 for i, v in enumerate(sorted(set(a)))}
n = len(orin)
t = [0] * (n + 1)
def add(i):
    while i <= n:
        t[i] += 1
        i += i & (-i)
def s(i):
    r = 0
    while i > 0:
        r += t[i]
        i -= i & (-i)
    return r
javob = []
for x in reversed(a):
    javob.append(s(orin[x] - 1))
    add(orin[x])
print(javob[::-1])
```

</details>

### 3. Qiyin — Oraliqqa qo'shish, nuqtani so'rash
So'rovlar: "`a[l..r]` ga `x` qo'shish" va "`a[i]` nechaga teng?". Ikkalasini ham `O(log n)` vaqtda bajaring.

<details><summary>Maslahat</summary>

Farqlar massivi g'oyasi: `add(l, x)` va `add(r + 1, -x)`. Shunda `a[i] = sum(i)`.

</details>

<details><summary>Yechim</summary>

```python
n = 6
t = [0] * (n + 2)
def add(i, x):
    while i <= n:
        t[i] += x
        i += i & (-i)
def s(i):
    r = 0
    while i > 0:
        r += t[i]
        i -= i & (-i)
    return r
def oraliq_qosh(l, r, x):
    add(l, x)
    add(r + 1, -x)
oraliq_qosh(2, 4, 5)
oraliq_qosh(3, 6, 1)
print([s(i) for i in range(1, n + 1)])
```

</details>
