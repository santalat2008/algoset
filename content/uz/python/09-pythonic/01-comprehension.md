---
slug: py-comprehension
title: "Comprehension — bir qatorda ro'yxat yaratish"
track: python
module: 9
order: 1
---

# Comprehension — bir qatorda ro'yxat yaratish

> **Bu darsda nimani o'rganasiz:** ro'yxat, to'plam va lug'atlarni bitta qatorda, qisqa va tushunarli qilib yaratishni.

## Nima bu?

Siz bunday kodni ko'p marta yozgansiz:

```python
kvadratlar = []
for x in range(1, 6):
    kvadratlar.append(x * x)
print(kvadratlar)
```

**Natija:**

```text
[1, 4, 9, 16, 25]
```

**List comprehension** (ro'yxatni "tushunib" yaratish) — xuddi shu ishni **bitta qatorda** bajarish usuli:

```python
kvadratlar = [x * x for x in range(1, 6)]
print(kvadratlar)
```

**Natija:**

```text
[1, 4, 9, 16, 25]
```

Uni shunday o'qing: *"`range(1, 6)` dagi har bir `x` uchun `x * x` dan iborat ro'yxat."*

Tuzilishi: `[ifoda for o'zgaruvchi in ketma-ketlik]`.

## Shart bilan (filtrlash)

Oxiriga `if` qo'shilsa, faqat shartga mos elementlar olinadi:

```python
juftlar = [x for x in range(1, 21) if x % 2 == 0]
print(juftlar)
sozlar = ["olma", "u", "nok", "ha", "anjir"]
print([s for s in sozlar if len(s) > 2])
```

**Natija:**

```text
[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
['olma', 'nok', 'anjir']
```

## if-else bilan (o'zgartirish)

Har bir elementni shartga qarab **o'zgartirish** kerak bo'lsa, `if-else` **oldinga** yoziladi:

```python
a = [3, -1, 4, -5]
print([x if x > 0 else 0 for x in a])
print(["juft" if x % 2 == 0 else "toq" for x in range(1, 5)])
```

**Natija:**

```text
[3, 0, 4, 0]
['toq', 'juft', 'toq', 'juft']
```

Farqni eslab qoling:
- `[x for x in a if shart]` — elementlarni **saralab oladi** (filtr).
- `[A if shart else B for x in a]` — **har bir** elementni o'zgartiradi.

## Kiritishni o'qishda

```python
satr = "5 12 7"
a = [int(x) for x in satr.split()]
print(a, sum(a))
```

**Natija:**

```text
[5, 12, 7] 24
```

Bu yozuv `list(map(int, satr.split()))` bilan bir xil.

Jadvalni o'qish va bo'sh jadval yaratish:

```python
n, m = 2, 3
jadval = [[0] * m for _ in range(n)]
jadval[0][0] = 9
print(jadval)
```

**Natija:**

```text
[[9, 0, 0], [0, 0, 0]]
```

Bu — 6-bo'limda ko'rilgan muammoning (`[[0] * m] * n`) to'g'ri va qisqa yechimi. Har bir qator alohida yaratiladi.

## Ichma-ich comprehension

```python
juftliklar = [(i, j) for i in range(1, 3) for j in range(1, 4)]
print(juftliklar)
jadval = [[1, 2], [3, 4], [5, 6]]
print([x for qator in jadval for x in qator])
```

**Natija:**

```text
[(1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3)]
[1, 2, 3, 4, 5, 6]
```

`for` lar oddiy ichma-ich sikllardagi tartibda yoziladi: avval tashqisi, keyin ichkisi.

## Set va dict comprehension

```python
sozlar = ["olma", "nok", "olma", "uzum"]
print(sorted({len(s) for s in sozlar}))
print({s: len(s) for s in sozlar})
```

**Natija:**

```text
[3, 4]
{'olma': 4, 'nok': 3, 'uzum': 4}
```

- `{ifoda for ...}` — **to'plam** yaratadi.
- `{kalit: qiymat for ...}` — **lug'at** yaratadi.

## Ko'p uchraydigan xatolar

- ❌ `[x for x in a if x > 0 else 0]` → `SyntaxError`. `else` bo'lsa, shart **oldinga** yoziladi: ✅ `[x if x > 0 else 0 for x in a]`.
- ❌ Juda murakkab comprehension yozish. Uni tushunish uchun 30 soniyadan ko'proq vaqt kerak bo'lsa, oddiy sikl yozing.
- ❌ Comprehension'ni faqat "yon ta'sir" uchun ishlatish: `[print(x) for x in a]`. Bunday holatda oddiy `for` dan foydalaning.

## Xulosa

- `[ifoda for x in ... if shart]` — yangi ro'yxat yaratishning qisqa usuli.
- `if` oxirida bo'lsa filtrlaydi, `A if shart else B` boshida bo'lsa elementlarni o'zgartiradi.
- `[[0] * m for _ in range(n)]` — bo'sh jadval yaratishning to'g'ri usuli.
- `{...}` bilan to'plam va lug'at ham shu tarzda yaratiladi.

## Mashqlar

### 1. Oson — Kublar
1 dan 10 gacha bo'lgan sonlarning kublaridan iborat ro'yxatni bitta qatorda yarating.

<details><summary>Yechim</summary>

```python
print([x ** 3 for x in range(1, 11)])
```

</details>

### 2. O'rta — Unlilarni olib tashlash
So'z berilgan. Undagi unli harflarni (`aeiou`) olib tashlab chiqaring. Comprehension va `join` dan foydalaning.

<details><summary>Yechim</summary>

```python
s = input()
print("".join([h for h in s if h not in "aeiou"]))
```

</details>

### 3. Qiyin — Pifagor uchliklari
`a ≤ b ≤ c ≤ 20` shartini qanoatlantiradigan va `a² + b² = c²` bo'ladigan barcha `(a, b, c)` uchliklarini bitta comprehension bilan toping.

<details><summary>Yechim</summary>

```python
t = [(a, b, c) for a in range(1, 21) for b in range(a, 21) for c in range(b, 21) if a * a + b * b == c * c]
print(t)
```

</details>
