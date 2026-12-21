---
slug: py-for-range
title: "for sikli va range()"
track: python
module: 4
order: 2
---

# for sikli va range()

> **Bu darsda nimani o'rganasiz:** `for` sikli bilan aniq sonda takrorlashni, `range()` ning barcha shakllarini va satr harflari bo'ylab yurishni.

## Nima bu?

**`for`** — biror **ketma-ketlikning har bir elementi uchun** amal bajaradigan sikl. Takrorlanishlar soni oldindan ma'lum bo'lsa, `for` sikli `while` dan qulayroq.

```python
for i in range(5):
    print("Salom", i)
```

**Natija:**

```text
Salom 0
Salom 1
Salom 2
Salom 3
Salom 4
```

Buni shunday o'qing: *"`range(5)` dagi har bir `i` uchun, blokni bajar."*

## range() — sonlar ketma-ketligi

`range` uch xil shaklda ishlatiladi:

| Yozuv | Qaysi sonlar | Misol |
|---|---|---|
| `range(n)` | `0, 1, ..., n-1` | `range(4)` → 0 1 2 3 |
| `range(a, b)` | `a, a+1, ..., b-1` | `range(2, 6)` → 2 3 4 5 |
| `range(a, b, qadam)` | `a, a+qadam, ...` (`b` gacha, `b` kirmaydi) | `range(1, 10, 3)` → 1 4 7 |

> **Eng muhim qoida:** oxirgi son (`b`) **hech qachon kirmaydi**.

```python
for i in range(2, 6):
    print(i, end=" ")
print()
for i in range(10, 0, -2):
    print(i, end=" ")
print()
```

**Natija:**

```text
2 3 4 5 
10 8 6 4 2 
```

Qadam **manfiy** bo'lsa, sonlar kamayib boradi.

## Yig'indi — for bilan

1 dan `n` gacha bo'lgan sonlar yig'indisi `while` ga qaraganda ancha qisqa yoziladi:

**Kiritish:**

```text
100
```

```python
n = int(input())
s = 0
for i in range(1, n + 1):
    s += i
print(s)
```

**Natija:**

```text
5050
```

`range(1, n + 1)` — `n` ning o'zini ham olish uchun `n + 1` yozdik.

## n ta sonni o'qish

Masalalarda ko'pincha avval `n`, keyin `n` ta qatorda sonlar beriladi:

**Kiritish:**

```text
4
10
-3
7
2
```

```python
n = int(input())
jami = 0
for _ in range(n):
    x = int(input())
    jami += x
print(jami)
```

**Natija:**

```text
16
```

`_` (pastki chiziq) — "bu o'zgaruvchi menga kerak emas" degan belgi. Bu yerda bizga faqat `n` marta takrorlash kerak, `i` ning qiymati esa kerak emas.

## Satr bo'ylab yurish

`for` faqat sonlar bo'ylab emas, satrning **har bir harfi** bo'ylab ham yura oladi:

```python
for harf in "Salom":
    print(harf)
```

**Natija:**

```text
S
a
l
o
m
```

Satrdagi unli harflarni sanash:

```python
soz = "dasturlash"
unlilar = 0
for h in soz:
    if h in "aeiou":
        unlilar += 1
print(unlilar)
```

**Natija:**

```text
3
```

`h in "aeiou"` — "`h` harfi shu satrning ichida bormi?" degan savol.

## while yoki for?

- **Nechta takrorlanishi ma'lum** (n marta, a dan b gacha, har bir harf uchun) → `for`.
- **Shart bajarilguncha** (son 0 bo'lguncha, pul yetguncha) → `while`.

## Ko'p uchraydigan xatolar

- ❌ `range(1, n)` bilan 1 dan `n` gacha olishga urinish. Bunda `n` ning o'zi kirmaydi. ✅ `range(1, n + 1)`.
- ❌ `range(10, 1)` — hech narsa bermaydi, chunki qadam musbat. ✅ `range(10, 0, -1)`.
- ❌ Sikl o'zgaruvchisini ichkarida o'zgartirish: `for` da `i += 5` yozilsa ham, keyingi aylanishda `i` baribir keyingi qiymatni oladi.
- ❌ `range(2.5)` → `TypeError`. `range` faqat butun sonlar bilan ishlaydi.

## Chegaraviy holatlar

- `range(0)` bo'sh bo'ladi, shuning uchun sikl bir marta ham bajarilmaydi.
- `range(5, 5)` ham bo'sh.

## Xulosa

- `for x in ...:` — ketma-ketlikning har bir elementi uchun takrorlaydi.
- `range(a, b, qadam)` — `b` hech qachon kirmaydi.
- `for _ in range(n):` — shunchaki `n` marta takrorlash.
- `for h in satr:` — har bir harf bo'ylab yurish.

## Mashqlar

### 1. Oson — Ko'paytirish jadvali
`n` berilgan. `n` ning 1 dan 10 gacha ko'paytirish jadvalini `n x i = natija` ko'rinishida chiqaring.

<details><summary>Yechim</summary>

```python
n = int(input())
for i in range(1, 11):
    print(n, "x", i, "=", n * i)
```

</details>

### 2. O'rta — Juft sonlar yig'indisi
`a` va `b` berilgan (`a ≤ b`). `[a, b]` oralig'idagi barcha juft sonlar yig'indisini chiqaring.

<details><summary>Yechim</summary>

```python
a, b = map(int, input().split())
s = 0
for x in range(a, b + 1):
    if x % 2 == 0:
        s += x
print(s)
```

</details>

### 3. Qiyin — Eng katta va eng kichik
Birinchi qatorda `n`, keyingi `n` ta qatorda butun sonlar berilgan. Eng katta va eng kichik sonni chiqaring. `max()` va `min()` funksiyalaridan foydalanmang.

<details><summary>Maslahat</summary>

Birinchi sonni ham "eng katta", ham "eng kichik" deb oling. Qolganlarini u bilan solishtiring.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
x = int(input())
katta = x
kichik = x
for _ in range(n - 1):
    x = int(input())
    if x > katta:
        katta = x
    if x < kichik:
        kichik = x
print(katta, kichik)
```

</details>
