---
slug: py-ichki-funksiyalar
title: "Foydali ichki funksiyalar: enumerate, zip, sum, min, max, any, all"
track: python
module: 9
order: 2
---

# Foydali ichki funksiyalar

> **Bu darsda nimani o'rganasiz:** Python'ning kodni ancha qisqartiradigan tayyor funksiyalarini.

**Ichki funksiyalar** (*built-in functions*) — Python'da hech narsa import qilmasdan ishlatish mumkin bo'lgan tayyor funksiyalar. Siz ulardan ba'zilarini bilasiz: `print`, `len`, `sum`. Bu darsda yana bir nechta foydali funksiya bilan tanishamiz.

## enumerate — indeks va element birga

Oldin indeks kerak bo'lganda `for i in range(len(a))` deb yozardik. **`enumerate`** buni ancha chiroyli qiladi:

```python
mevalar = ["olma", "nok", "uzum"]
for i, meva in enumerate(mevalar):
    print(i, meva)
```

**Natija:**

```text
0 olma
1 nok
2 uzum
```

Sanashni 1 dan boshlash uchun:

```python
mevalar = ["olma", "nok", "uzum"]
for i, meva in enumerate(mevalar, start=1):
    print(f"{i}. {meva}")
```

**Natija:**

```text
1. olma
2. nok
3. uzum
```

## zip — bir nechta ro'yxatni parallel aylanish

**`zip`** bir nechta ro'yxatning elementlarini **juft-juft** qilib beradi, xuddi kiyimdagi zamok (molniya) kabi:

```python
ismlar = ["Ali", "Vali", "Laylo"]
ballar = [85, 92, 78]
for ism, ball in zip(ismlar, ballar):
    print(ism, ball)
```

**Natija:**

```text
Ali 85
Vali 92
Laylo 78
```

Ikki ro'yxatdan lug'at yasash:

```python
ismlar = ["Ali", "Vali"]
ballar = [85, 92]
print(dict(zip(ismlar, ballar)))
```

**Natija:**

```text
{'Ali': 85, 'Vali': 92}
```

Qo'shni elementlarni juftlash:

```python
a = [1, 4, 9, 16]
print([y - x for x, y in zip(a, a[1:])])
```

**Natija:**

```text
[3, 5, 7]
```

> `zip` eng **qisqa** ro'yxat tugaganda to'xtaydi.

## sum, min, max — kengaytirilgan imkoniyatlar

```python
a = [3, 8, 1]
print(sum(a), min(a), max(a))
print(sum(x * x for x in a))
print(max([], default=0))
```

**Natija:**

```text
12 1 8
74
0
```

- `sum(x * x for x in a)` — kvadratlar yig'indisi. Bu yerda kvadrat qavs ham kerak emas.
- `default=0` — ro'yxat bo'sh bo'lganda xato o'rniga `0` qaytaradi.

## any va all — "kamida bittasi" va "hammasi"

- **`any(...)`** — kamida bitta element `True` bo'lsa, `True` qaytaradi.
- **`all(...)`** — **barcha** elementlar `True` bo'lsa, `True` qaytaradi.

```python
a = [4, 8, 15, 16]
print(any(x > 10 for x in a))     # 10 dan kattasi bormi?
print(all(x % 2 == 0 for x in a)) # hammasi juftmi?
print(all(x > 0 for x in a))      # hammasi musbatmi?
```

**Natija:**

```text
True
False
True
```

Parol tekshiruvi:

```python
parol = "Salom2025"
print(any(h.isdigit() for h in parol) and any(h.isupper() for h in parol))
```

**Natija:**

```text
True
```

## sorted, reversed

```python
a = [3, 1, 2]
print(sorted(a, reverse=True))
print(list(reversed(a)))
```

**Natija:**

```text
[3, 2, 1]
[2, 1, 3]
```

## abs, round, divmod, pow

```python
print(abs(-7))
print(divmod(17, 5))     # (butun qism, qoldiq) birdaniga
print(pow(2, 10))
print(pow(2, 10, 1000))  # (2**10) % 1000 — tez hisoblanadi
```

**Natija:**

```text
7
(3, 2)
1024
24
```

## ord va chr — belgi va uning kodi

Har bir belgining o'z **raqamli kodi** bor:

```python
print(ord("a"), ord("b"), ord("A"))
print(chr(97), chr(65))
print(chr(ord("a") + 2))
```

**Natija:**

```text
97 98 65
a A
c
```

Bu shifrlash masalalarida juda foydali.

## Ko'p uchraydigan xatolar

- ❌ `for i, x in a:` (enumerate'siz) → `TypeError`. ✅ `for i, x in enumerate(a):`.
- ❌ `max([])` → `ValueError`. ✅ `max(a, default=...)`.
- ❌ `any`/`all` ni `and`/`or` bilan chalkashtirish. Ular ro'yxat yoki generator qabul qiladi.
- ❌ Bo'sh ro'yxatda `all([])` → `True`. Bu kutilmagan natija bo'lishi mumkin, lekin mantiqan to'g'ri: "barcha 0 ta element shartni qanoatlantiradi".

## Xulosa

- `enumerate` — indeks va element, `zip` — parallel ro'yxatlar.
- `any` — kamida bittasi, `all` — hammasi.
- `sum(... for ...)` — shartli yoki o'zgartirilgan yig'indi.
- `ord`/`chr` — belgi va uning kodi.

## Mashqlar

### 1. Oson — Raqamlangan ro'yxat
So'zlar qatori berilgan. Har bir so'zni `1) so'z` ko'rinishida alohida qatorga chiqaring.

<details><summary>Yechim</summary>

```python
for i, s in enumerate(input().split(), start=1):
    print(f"{i}) {s}")
```

</details>

### 2. O'rta — O'sib boruvchimi?
`n` va `n` ta son berilgan. Har bir son o'zidan oldingisidan **qat'iy katta** bo'lsa `YES`, aks holda `NO` chiqaring.

<details><summary>Yechim</summary>

```python
n = int(input())
a = list(map(int, input().split()))
print("YES" if all(x < y for x, y in zip(a, a[1:])) else "NO")
```

</details>

### 3. Qiyin — Sezar shifri
Kichik lotin harflaridan iborat so'z va `k` soni berilgan. Har bir harfni alifbo bo'yicha `k` ta o'ngga suring (`z` dan keyin yana `a` keladi). `abz`, `k=2` → `cdb`.

<details><summary>Maslahat</summary>

`(ord(h) - ord("a") + k) % 26` — yangi harfning alifbodagi o'rni.

</details>

<details><summary>Yechim</summary>

```python
s = input()
k = int(input())
print("".join(chr((ord(h) - ord("a") + k) % 26 + ord("a")) for h in s))
```

</details>
