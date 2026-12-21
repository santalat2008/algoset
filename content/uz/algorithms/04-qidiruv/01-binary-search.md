---
slug: algo-binary-search
title: "Chiziqli va ikkilik qidiruv (binary search)"
track: algorithms
module: 4
order: 1
---

# Chiziqli va ikkilik qidiruv (binary search)

> **Bu darsda nimani o'rganasiz:** saralangan ro'yxatda elementni `O(log n)` vaqtda topishni, `bisect` modulini va ikkilik qidiruvni xatosiz yozishni.

## Chiziqli qidiruv

Eng oddiy usul — elementlarni boshidan oxirigacha birma-bir tekshirish:

```python
def chiziqli(a, x):
    for i in range(len(a)):
        if a[i] == x:
            return i
    return -1

print(chiziqli([4, 2, 7, 1], 7))
```

**Natija:**

```text
2
```

Murakkabligi `O(n)`. Bitta qidiruv uchun bu yaxshi. Lekin `10⁵` ta ro'yxatda `10⁵` ta qidiruv kerak bo'lsa, `10¹⁰` ta amal bo'ladi ❌.

## Ikkilik qidiruv — g'oya

"Men 1 dan 100 gacha son o'yladim, toping" o'yinini eslang. Eng yaxshi strategiya: **o'rtadagi** sonni so'rash. "50 mi?" — "Kattaroq". Endi qidiruv oralig'i 51–100 bo'ldi. "75 mi?" — "Kichikroq". Endi 51–74...

Har bir savol oraliqni **ikki baravar** qisqartiradi. 100 ta sondan 7 ta savolda, 1 000 000 ta sondan esa 20 ta savolda topish mumkin!

**Muhim shart:** ro'yxat **saralangan** bo'lishi kerak.

## Kod

```python
def binary_search(a, x):
    chap, ong = 0, len(a) - 1
    while chap <= ong:
        orta = (chap + ong) // 2
        if a[orta] == x:
            return orta
        elif a[orta] < x:
            chap = orta + 1      # x o'ng yarmida
        else:
            ong = orta - 1       # x chap yarmida
    return -1

a = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(a, 9))
print(binary_search(a, 4))
```

**Natija:**

```text
4
-1
```

`9` ni qidirish jarayoni:
- `chap=0, ong=6, orta=3` → `a[3]=7 < 9` → `chap=4`
- `chap=4, ong=6, orta=5` → `a[5]=11 > 9` → `ong=4`
- `chap=4, ong=4, orta=4` → `a[4]=9` ✅

Murakkabligi: **`O(log n)`**.

## bisect — Python'ning tayyor ikkilik qidiruvi

Amalda `bisect` modulidan foydalaniladi:

- `bisect_left(a, x)` — `x` ni saralanganlikni buzmasdan qo'yish mumkin bo'lgan **eng chap** o'rin. Boshqacha aytganda, `x` dan **kichik** elementlar soni.
- `bisect_right(a, x)` — **eng o'ng** o'rin, ya'ni `x` dan **kichik yoki teng** elementlar soni.

```python
from bisect import bisect_left, bisect_right
a = [1, 2, 4, 4, 4, 7, 9]
print(bisect_left(a, 4), bisect_right(a, 4))
print(bisect_right(a, 4) - bisect_left(a, 4))   # 4 nechta?
print(bisect_left(a, 5))                         # 5 dan kichiklar soni
```

**Natija:**

```text
2 5
3
5
```

Element bormi, yo'qmi?

```python
from bisect import bisect_left
def bormi(a, x):
    i = bisect_left(a, x)
    return i < len(a) and a[i] == x

a = [1, 3, 5, 7]
print(bormi(a, 5), bormi(a, 6))
```

**Natija:**

```text
True False
```

## Klassik masala: oraliqdagi elementlar soni

`n` ta son va `q` ta so'rov berilgan. Har bir so'rovda `[l, r]` oralig'idagi sonlar sonini toping.

**Kiritish:**

```text
6
5 1 9 3 7 3
3
2 6
1 10
8 8
```

```python
from bisect import bisect_left, bisect_right
n = int(input())
a = sorted(map(int, input().split()))
q = int(input())
for _ in range(q):
    l, r = map(int, input().split())
    print(bisect_right(a, r) - bisect_left(a, l))
```

**Natija:**

```text
3
6
0
```

Saralash bir marta `O(n log n)`, har bir so'rov esa `O(log n)`.

## Ko'p uchraydigan xatolar

- ❌ Saralanmagan ro'yxatda ikkilik qidiruv → noto'g'ri natija beradi, lekin xato chiqarmaydi.
- ❌ `chap = orta` yoki `ong = orta` deb yozish (`±1` siz) → cheksiz sikl.
- ❌ `while chap < ong` va `while chap <= ong` ni chalkashtirish. Bitta shablonni tanlang va doim o'shandan foydalaning.
- ❌ `bisect_left` va `bisect_right` ni chalkashtirish. Kichik misolda tekshirib ko'ring.

## Xulosa

- Ikkilik qidiruv har qadamda oraliqni ikkiga bo'ladi: `O(log n)`.
- Faqat **saralangan** ma'lumotlarda ishlaydi.
- `bisect_left(a, x)` — `x` dan kichiklar soni, `bisect_right(a, x)` — `x` dan kichik yoki tenglar soni.
- `[l, r]` oraliqdagi elementlar soni: `bisect_right(a, r) - bisect_left(a, l)`.

## Mashqlar

### 1. Oson — Birinchi uchrash
Saralangan ro'yxatda `x` ning **birinchi** uchragan indeksini toping (yo'q bo'lsa `-1`).

<details><summary>Yechim</summary>

```python
from bisect import bisect_left
a = [1, 2, 2, 2, 3]
x = 2
i = bisect_left(a, x)
print(i if i < len(a) and a[i] == x else -1)
```

</details>

### 2. O'rta — Eng yaqin son
Saralangan ro'yxat va `x` berilgan. Ro'yxatdagi `x` ga eng yaqin sonni toping.

<details><summary>Maslahat</summary>

`i = bisect_left(a, x)`. Javob `a[i-1]` yoki `a[i]` dan biri bo'ladi (agar ular mavjud bo'lsa).

</details>

<details><summary>Yechim</summary>

```python
from bisect import bisect_left
a = [1, 4, 8, 15]
x = 10
i = bisect_left(a, x)
nomzodlar = []
if i > 0:
    nomzodlar.append(a[i - 1])
if i < len(a):
    nomzodlar.append(a[i])
print(min(nomzodlar, key=lambda v: abs(v - x)))
```

</details>

### 3. Qiyin — Kvadrat ildiz
Butun son `n` (`0 ≤ n ≤ 10¹⁸`) berilgan. `k² ≤ n` shartini qanoatlantiradigan eng katta butun `k` ni ikkilik qidiruv bilan toping (`math` modulidan foydalanmang).

<details><summary>Yechim</summary>

```python
n = 10 ** 18 - 1
chap, ong = 0, 10 ** 9 + 1
while chap < ong:
    orta = (chap + ong + 1) // 2
    if orta * orta <= n:
        chap = orta
    else:
        ong = orta - 1
print(chap)
```

> `(chap + ong + 1) // 2` — "yuqoriga yaxlitlangan o'rta". Usiz `chap = orta` qatori cheksiz siklga olib keladi. Bu shablon keyingi darsda batafsil tushuntiriladi.

</details>
