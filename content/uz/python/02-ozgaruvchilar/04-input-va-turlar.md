---
slug: py-input-va-turlar
title: "input() va turlarni o'zgartirish"
track: python
module: 2
order: 4
---

# input() va turlarni o'zgartirish

> **Bu darsda nimani o'rganasiz:** foydalanuvchidan ma'lumot o'qishni, matnni songa va sonni matnga aylantirishni hamda bir qatordan bir nechta sonni o'qishni.

## Nima bu?

**`input()`** — dastur ishlayotgan paytda foydalanuvchidan (klaviaturadan) ma'lumot o'qiydigan funksiya. Dastur shu joyda **to'xtab turadi** va siz biror narsa yozib, **Enter** ni bosishingizni kutadi.

**Kiritish:**

```text
Bobur
```

```python
ism = input()
print("Salom,", ism)
```

**Natija:**

```text
Salom, Bobur
```

`input()` qavslari ichiga **savol matnini** ham yozish mumkin:

```python
ism = input("Ismingiz nima? ")
```

> Algo Set'dagi masalalarda savol matni **yozilmaydi**. Javob faqat masala shartida so'ralgan narsadan iborat bo'lishi kerak, ortiqcha matn javobni xato qiladi.

## Eng muhim qoida: input() doim matn qaytaradi

Foydalanuvchi `5` deb yozsa ham, `input()` uni **`"5"` satri** sifatida qaytaradi:

**Kiritish:**

```text
5
```

```python
x = input()
print(x * 3)
print(type(x))
```

**Natija:**

```text
555
<class 'str'>
```

`x` son emas, satr bo'lgani uchun `x * 3` uni uch marta takrorladi.

## Turlarni o'zgartirish

| Funksiya | Nima qiladi | Misol | Natija |
|---|---|---|---|
| `int(x)` | butun songa aylantiradi | `int("42")` | `42` |
| `float(x)` | kasr songa aylantiradi | `float("2.5")` | `2.5` |
| `str(x)` | satrga aylantiradi | `str(42)` | `"42"` |

Shuning uchun son o'qish uchun shunday yoziladi:

**Kiritish:**

```text
7
```

```python
n = int(input())
print(n * 3)
```

**Natija:**

```text
21
```

`int(input())` — avval `input()` satrni o'qiydi, keyin `int(...)` uni butun songa aylantiradi.

`int()` kasr sonni ham butun songa aylantira oladi, bunda kasr qismi shunchaki **tashlab yuboriladi** (yaxlitlanmaydi):

```python
print(int(3.99))
print(int(-3.99))
```

**Natija:**

```text
3
-3
```

## Har bir qatordan bittadan son o'qish

**Kiritish:**

```text
12
30
```

```python
a = int(input())
b = int(input())
print(a + b)
```

**Natija:**

```text
42
```

Har bir `input()` **bitta qatorni** o'qiydi.

## Bitta qatordan bir nechta son o'qish

Ko'pincha sonlar bitta qatorda bo'sh joy bilan ajratilib beriladi: `3 8`. Ularni shunday o'qiymiz:

**Kiritish:**

```text
3 8
```

```python
a, b = map(int, input().split())
print(a * b)
```

**Natija:**

```text
24
```

Bu qatorni qismlarga ajratib tushuntiramiz:
1. `input()` → `"3 8"` (bitta satr).
2. `.split()` → `["3", "8"]`. Satrni bo'sh joylar bo'yicha bo'laklarga ajratadi.
3. `map(int, ...)` → har bir bo'lakka `int` ni qo'llaydi.
4. `a, b = ...` → birinchi sonni `a` ga, ikkinchisini `b` ga beradi.

Hozircha bu qatorni **tayyor shablon** sifatida yodlab oling. `split`, `map` va ro'yxatlarni keyingi darslarda batafsil o'rganamiz.

## Ko'p uchraydigan xatolar

- ❌ `n = input()` keyin `n + 1` → `TypeError: can only concatenate str (not "int") to str`. ✅ `n = int(input())`.
- ❌ `int("3.5")` → `ValueError`. Kasr sonni avval `float` ga aylantiring: `float("3.5")`.
- ❌ `int("12 5")` → `ValueError`. Bitta qatorda ikkita son bor. ✅ `map(int, input().split())`.
- ❌ Masala javobiga ortiqcha matn qo'shish: `print("Javob:", s)`. Masala faqat sonni so'rasa, ✅ `print(s)`.

## Chegaraviy holatlar

- `int(" 7 ")` → `7`. Boshidagi va oxiridagi bo'sh joylar e'tiborsiz qoldiriladi.
- `int("-15")` → `-15`. Manfiy sonlar ham to'g'ri o'qiladi.
- Qatorda 2 ta o'rniga 3 ta son bo'lsa, `a, b = map(...)` yozuvi `ValueError: too many values to unpack` xatosini beradi.

## Xulosa

- `input()` doim **satr** qaytaradi.
- Son kerak bo'lsa: `int(input())` yoki `float(input())`.
- Bir qatordagi bir nechta son: `a, b = map(int, input().split())`.
- Masala javobida faqat so'ralgan narsani chiqaring.

## Mashqlar

### 1. Oson — Ikki barobar
Bitta butun son `n` berilgan. `n` ning ikki barobarini chiqaring.

**Kiritish:** `21` → **Natija:** `42`

<details><summary>Yechim</summary>

```python
n = int(input())
print(n * 2)
```

</details>

### 2. O'rta — O'rtacha qiymat
Bitta qatorda uchta butun son berilgan. Ularning o'rta arifmetigini chiqaring.

**Kiritish:** `4 5 9` → **Natija:** `6.0`

<details><summary>Maslahat</summary>

`a, b, c = map(int, input().split())`, so'ng `(a + b + c) / 3`.

</details>

<details><summary>Yechim</summary>

```python
a, b, c = map(int, input().split())
print((a + b + c) / 3)
```

</details>

### 3. Qiyin — Tovar hisobi
Birinchi qatorda mahsulot nomi, ikkinchi qatorda narxi va soni (bo'sh joy bilan ajratilgan) berilgan. `nomi: jami` ko'rinishida chiqaring.

**Kiritish:**

```text
non
3000 4
```

**Natija:** `non: 12000`

<details><summary>Yechim</summary>

```python
nomi = input()
narx, soni = map(int, input().split())
print(nomi + ": " + str(narx * soni))
```

</details>
