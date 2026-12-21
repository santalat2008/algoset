---
slug: py-tuple
title: "Tuple (o'zgarmas ro'yxat)"
track: python
module: 7
order: 1
---

# Tuple (o'zgarmas ro'yxat)

> **Bu darsda nimani o'rganasiz:** tuple nima ekanini, uning ro'yxatdan farqini va qiymatlarni "yoyish" (unpacking) usulini.

## Nima bu?

**Tuple** (o'qilishi: "tapl") — ro'yxatga juda o'xshaydi, lekin **o'zgarmas**: yaratilgandan keyin uning elementlarini o'zgartirib, qo'shib yoki o'chirib bo'lmaydi. Tuple **oddiy qavs** `( )` bilan yoziladi:

```python
nuqta = (3, 5)
rang = (255, 128, 0)
print(nuqta[0], nuqta[1])
print(len(rang))
print(type(nuqta))
```

**Natija:**

```text
3 5
3
<class 'tuple'>
```

Indekslash, kesish, `len`, `in`, `for` — hammasi ro'yxatdagidek ishlaydi.

## Nima uchun kerak?

- **O'zgarmasligi kerak bo'lgan ma'lumotlar uchun**: nuqta koordinatalari, sana (kun, oy, yil), RGB rang.
- **Funksiyadan bir nechta qiymat qaytarish uchun** (funksiyalar bo'limida ko'ramiz).
- **Lug'at kaliti yoki to'plam elementi sifatida**. Ro'yxat bunday ishlatila olmaydi, tuple esa ishlatila oladi (keyingi darslarda ko'ramiz).

## O'zgartirib bo'lmaydi

```text
nuqta = (3, 5)
nuqta[0] = 10   # TypeError: 'tuple' object does not support item assignment
```

## Yoyish (unpacking)

**Yoyish** — tuple elementlarini bir nechta o'zgaruvchiga birdaniga taqsimlash:

```python
sana = (1, 9, 2025)
kun, oy, yil = sana
print(kun, oy, yil)
```

**Natija:**

```text
1 9 2025
```

Siz bu usulni avvalroq ham ishlatgansiz: `a, b = b, a` yozuvining o'ng tomoni aslida tuple. Qavslarni yozmasa ham bo'ladi: `t = 1, 2, 3` — bu ham tuple.

## Tuple'lar ro'yxati

Juda ko'p uchraydigan usul — juftliklar ro'yxati:

```python
talabalar = [("Ali", 85), ("Vali", 92), ("Gulnora", 78)]
for ism, ball in talabalar:
    print(f"{ism}: {ball}")
```

**Natija:**

```text
Ali: 85
Vali: 92
Gulnora: 78
```

`for ism, ball in ...` — har bir tuple sikl ichida darhol ikkita o'zgaruvchiga yoyiladi.

## Tuple'larni taqqoslash va saralash

Tuple'lar **birinchi elementdan** boshlab solishtiriladi. Birinchi elementlar teng bo'lsa, ikkinchisiga o'tiladi va hokazo:

```python
print((1, 5) < (2, 0))
print((1, 5) < (1, 7))
juftlar = [(3, "c"), (1, "z"), (3, "a")]
print(sorted(juftlar))
```

**Natija:**

```text
True
True
[(1, 'z'), (3, 'a'), (3, 'c')]
```

Bu xususiyat murakkab saralashlarda juda foydali.

## Bitta elementli tuple

```python
a = (5)
b = (5,)
print(type(a), type(b))
```

**Natija:**

```text
<class 'int'> <class 'tuple'>
```

Bitta elementli tuple uchun **vergul** shart: `(5,)`. Busiz `(5)` shunchaki qavs ichidagi son bo'lib qoladi.

## Ko'p uchraydigan xatolar

- ❌ Tuple elementini o'zgartirishga urinish → `TypeError`. O'zgartirish kerak bo'lsa, ro'yxatdan foydalaning yoki yangi tuple yarating.
- ❌ `kun, oy = (1, 9, 2025)` → `ValueError: too many values to unpack`. O'zgaruvchilar soni elementlar soniga teng bo'lishi kerak.
- ❌ `(5)` ni tuple deb o'ylash. ✅ `(5,)`.

## Xulosa

- Tuple `( )` bilan yoziladi va o'zgarmas.
- Yoyish: `a, b, c = t`.
- `for x, y in juftlar:` — juftliklar ro'yxatini aylanib chiqishning qulay usuli.
- Tuple'lar element-ma-element taqqoslanadi.

## Mashqlar

### 1. Oson — Masofa
Ikki nuqta `(x1, y1)` va `(x2, y2)` bitta qatorda berilgan. Ular orasidagi masofani 2 xona aniqlikda chiqaring: `((x2-x1)**2 + (y2-y1)**2) ** 0.5`.

<details><summary>Yechim</summary>

```python
x1, y1, x2, y2 = map(int, input().split())
d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print(f"{d:.2f}")
```

</details>

### 2. O'rta — Eng yaxshi talaba
`n` va `n` qatorda "ism ball" berilgan. Eng yuqori ball to'plagan talabaning ismini chiqaring.

<details><summary>Yechim</summary>

```python
n = int(input())
talabalar = []
for _ in range(n):
    ism, ball = input().split()
    talabalar.append((int(ball), ism))
eng = max(talabalar)
print(eng[1])
```

> Tuple'ni `(ball, ism)` tartibida saqlaganimiz uchun `max` birinchi navbatda ballarni solishtiradi.

</details>

### 3. Qiyin — Saralash
`n` va `n` qatorda "ism ball" berilgan. Talabalarni ball bo'yicha **kamayish** tartibida, ballari teng bo'lsa esa ism bo'yicha **alifbo** tartibida chiqaring.

<details><summary>Maslahat</summary>

`(-ball, ism)` tuple'lari bo'yicha saralang: manfiy ball kamayish tartibini beradi.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
a = []
for _ in range(n):
    ism, ball = input().split()
    a.append((-int(ball), ism))
a.sort()
for minus_ball, ism in a:
    print(ism, -minus_ball)
```

</details>
