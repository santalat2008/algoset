---
slug: py-mantiqiy-amallar
title: "and, or, not — murakkab shartlar"
track: python
module: 3
order: 3
---

# and, or, not — murakkab shartlar

> **Bu darsda nimani o'rganasiz:** bir nechta shartni bitta shartga birlashtirishni.

## Nima bu?

Ba'zan qaror bir nechta shartga bog'liq bo'ladi: *"Agar uyga vazifa tayyor **va** havo yaxshi bo'lsa, sayrga chiqaman."*

Python'da shartlarni birlashtirish uchun uchta **mantiqiy amal** bor:

| Amal | Ma'nosi | Qachon `True` bo'ladi |
|---|---|---|
| `and` | va | **ikkala** shart ham rost bo'lsa |
| `or` | yoki | **kamida bittasi** rost bo'lsa |
| `not` | emas | shart **yolg'on** bo'lsa (natijani teskarisiga aylantiradi) |

## and — "va"

```python
vazifa = True
havo = False
print(vazifa and havo)
print(vazifa and True)
```

**Natija:**

```text
False
True
```

`and` faqat **ikkala tomon ham** `True` bo'lganda `True` qaytaradi.

## or — "yoki"

```python
shanba = False
yakshanba = True
if shanba or yakshanba:
    print("Dam olish kuni")
```

**Natija:**

```text
Dam olish kuni
```

`or` uchun **bittasining** rost bo'lishi kifoya.

## not — "emas"

```python
yomgir = False
if not yomgir:
    print("Sayrga chiqamiz")
```

**Natija:**

```text
Sayrga chiqamiz
```

## Barcha variantlar jadvali

| A | B | A and B | A or B | not A |
|---|---|---|---|---|
| True | True | True | True | False |
| True | False | False | True | False |
| False | True | False | True | True |
| False | False | False | False | True |

## Amallar tartibi

Birinchi `not` bajariladi, keyin `and`, eng oxirida `or`. Chalkashmaslik uchun **qavs** qo'yish tavsiya qilinadi:

```python
yosh = 25
talaba = False
nafaqaxor = False
chegirma = yosh < 18 or talaba or nafaqaxor
print(chegirma)
print((yosh >= 18) and not talaba)
```

**Natija:**

```text
False
True
```

## Amaliy misol: imtihon

Talaba imtihondan o'tishi uchun matematikadan **va** fizikadan kamida 60 ball to'plashi kerak:

**Kiritish:**

```text
75 58
```

```python
mat, fiz = map(int, input().split())
if mat >= 60 and fiz >= 60:
    print("O'tdi")
else:
    print("O'tmadi")
```

**Natija:**

```text
O'tmadi
```

## Qisqa tutashuv (short-circuit)

Python natija aniq bo'lishi bilan qolgan qismni **tekshirmaydi**:
- `False and ...` → natija albatta `False`, shuning uchun o'ng tomon hisoblanmaydi.
- `True or ...` → natija albatta `True`, o'ng tomon hisoblanmaydi.

Bu xatolardan saqlanish uchun foydali:

```python
x = 0
if x != 0 and 10 / x > 2:
    print("Katta")
else:
    print("Tekshirib bo'lmaydi")
```

**Natija:**

```text
Tekshirib bo'lmaydi
```

`x != 0` yolg'on bo'lgani uchun `10 / x` umuman hisoblanmadi, shuning uchun nolga bo'lish xatosi ham yuz bermadi.

## Ko'p uchraydigan xatolar

- ❌ `if x == 1 or 2:` — bu yozuv doim rost bo'ladi! Python uni `(x == 1) or 2` deb tushunadi, `2` esa doim `True`. ✅ `if x == 1 or x == 2:`.
- ❌ `&&`, `||`, `!` (boshqa tillardagi belgilar) → ✅ `and`, `or`, `not`.
- ❌ `and` va `or` ni chalkashtirish. "Ikkalasi ham kerak" bo'lsa `and`, "bittasi yetarli" bo'lsa `or` ishlating.

## Chegaraviy holatlar

"5 dan 10 gacha **emas**" sharti: `not (5 <= x <= 10)` yoki `x < 5 or x > 10`. Ikkalasi bir xil ma'noni beradi.

## Xulosa

- `and` — ikkala shart ham rost bo'lishi kerak.
- `or` — bittasining rost bo'lishi yetarli.
- `not` — natijani teskarisiga o'zgartiradi.
- Shubha bo'lsa, qavs qo'ying. `x == 1 or 2` xatosiga tushmang.

## Mashqlar

### 1. Oson — Dam olish kuni
Haftaning kun raqami `d` (1–7) berilgan. 6 yoki 7 bo'lsa `dam`, aks holda `ish` chiqaring.

<details><summary>Yechim</summary>

```python
d = int(input())
if d == 6 or d == 7:
    print("dam")
else:
    print("ish")
```

</details>

### 2. O'rta — Bir vaqtda 3 ga va 5 ga
Butun son berilgan. 3 ga ham, 5 ga ham bo'linsa `FizzBuzz`, faqat 3 ga bo'linsa `Fizz`, faqat 5 ga bo'linsa `Buzz`, aks holda sonning o'zini chiqaring.

<details><summary>Maslahat</summary>

Eng qattiq shartni, ya'ni "ikkalasiga ham bo'linadi" shartini birinchi tekshiring.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)
```

</details>

### 3. Qiyin — Shaxmat taxtasi
Shaxmat taxtasidagi ikkita katakning koordinatalari `x1 y1 x2 y2` (har biri 1 dan 8 gacha) berilgan. Ikkala katak bir xil rangda bo'lsa `YES`, aks holda `NO` chiqaring.

<details><summary>Maslahat</summary>

Katakning rangi `(x + y) % 2` ga bog'liq.

</details>

<details><summary>Yechim</summary>

```python
x1, y1, x2, y2 = map(int, input().split())
if (x1 + y1) % 2 == (x2 + y2) % 2:
    print("YES")
else:
    print("NO")
```

</details>
