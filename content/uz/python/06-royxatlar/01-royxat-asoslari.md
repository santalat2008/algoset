---
slug: py-royxat-asoslari
title: "Ro'yxat yaratish va indekslar"
track: python
module: 6
order: 1
---

# Ro'yxat yaratish va indekslar

> **Bu darsda nimani o'rganasiz:** ko'p qiymatni bitta o'zgaruvchida saqlashni, ro'yxat elementlarini olish va o'zgartirishni.

## Nima bu?

Tasavvur qiling, sinfdagi 30 ta o'quvchining baholarini saqlash kerak. 30 ta alohida o'zgaruvchi (`baho1`, `baho2`, ...) yaratish juda noqulay bo'lardi.

**Ro'yxat** (inglizcha *list*) — bir nechta qiymatni **tartib bilan** saqlaydigan bitta o'zgaruvchi. U kvadrat qavs `[ ]` ichida yoziladi, elementlar esa vergul bilan ajratiladi:

```python
baholar = [5, 4, 3, 5, 5]
mevalar = ["olma", "nok", "uzum"]
aralash = [1, "ikki", 3.0, True]
bosh = []
print(baholar)
print(mevalar)
print(len(baholar), len(bosh))
```

**Natija:**

```text
[5, 4, 3, 5, 5]
['olma', 'nok', 'uzum']
5 0
```

Ro'yxatdagi har bir qiymat **element** deyiladi. `len()` elementlar sonini beradi.

## Indekslar — xuddi satrlardagidek

```python
mevalar = ["olma", "nok", "uzum", "anor"]
print(mevalar[0])
print(mevalar[-1])
print(mevalar[1:3])
print(mevalar[::-1])
```

**Natija:**

```text
olma
anor
['nok', 'uzum']
['anor', 'uzum', 'nok', 'olma']
```

Indekslash va kesish qoidalari satrlardagi bilan **aynan bir xil**.

## Ro'yxatni o'zgartirish mumkin!

Satrdan farqli ravishda, ro'yxat **o'zgaruvchan** (*mutable*). Uning elementini almashtirish mumkin:

```python
baholar = [5, 4, 3]
baholar[2] = 5
print(baholar)
```

**Natija:**

```text
[5, 4, 5]
```

## Ro'yxat ustida amallar

```python
a = [1, 2]
b = [3, 4]
print(a + b)       # ulash
print(a * 3)       # takrorlash
print(3 in b)      # bormi?
print(5 not in b)  # yo'qmi?
```

**Natija:**

```text
[1, 2, 3, 4]
[1, 2, 1, 2, 1, 2]
True
True
```

## Ro'yxat uchun foydali funksiyalar

```python
sonlar = [7, 2, 9, 4]
print(sum(sonlar))
print(max(sonlar), min(sonlar))
print(sorted(sonlar))
print(sonlar)
```

**Natija:**

```text
22
9 2
[2, 4, 7, 9]
[7, 2, 9, 4]
```

`sorted()` **yangi**, saralangan ro'yxat qaytaradi, asl ro'yxat esa o'zgarmaydi.

## Satrdan ro'yxat va aksincha

```python
print(list("salom"))
print(list(range(5)))
```

**Natija:**

```text
['s', 'a', 'l', 'o', 'm']
[0, 1, 2, 3, 4]
```

## Diqqat: nusxa ko'chirish

Bu — boshlovchilarning eng ko'p qiladigan xatolaridan biri:

```python
a = [1, 2, 3]
b = a
b[0] = 99
print(a)
```

**Natija:**

```text
[99, 2, 3]
```

`b = a` **nusxa yaratmaydi**! `a` va `b` **bitta ro'yxatning** ikki xil nomi bo'lib qoladi. Haqiqiy nusxa kerak bo'lsa:

```python
a = [1, 2, 3]
b = a.copy()     # yoki b = a[:]
b[0] = 99
print(a, b)
```

**Natija:**

```text
[1, 2, 3] [99, 2, 3]
```

## Ko'p uchraydigan xatolar

- ❌ `royxat[len(royxat)]` → `IndexError: list index out of range`.
- ❌ `b = a` qilib, nusxa oldim deb o'ylash. ✅ `b = a.copy()`.
- ❌ Bo'sh ro'yxatda `max([])` → `ValueError`. Avval ro'yxat bo'sh emasligini tekshiring.

## Xulosa

- Ro'yxat `[ ]` ichida yoziladi va ichida ko'p qiymatni tartib bilan saqlaydi.
- Indekslar 0 dan boshlanadi, kesish satrlardagidek ishlaydi.
- Ro'yxatni o'zgartirish mumkin: `a[i] = qiymat`.
- `sum`, `max`, `min`, `sorted`, `len` — eng foydali funksiyalar.
- `b = a` nusxa emas, nusxa olish uchun `a.copy()` dan foydalaning.

## Mashqlar

### 1. Oson — Haftaning kuni
`kunlar = ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"]` ro'yxati berilgan. Kun raqami `d` (1–7) kiritiladi, kun nomini chiqaring.

<details><summary>Maslahat</summary>

Indeks 0 dan boshlanadi, demak `d - 1`.

</details>

<details><summary>Yechim</summary>

```python
kunlar = ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"]
d = int(input())
print(kunlar[d - 1])
```

</details>

### 2. O'rta — O'rtacha baho
`baholar = [5, 3, 4, 4, 5, 2]`. O'rtacha bahoni 2 xona aniqlikda chiqaring.

<details><summary>Yechim</summary>

```python
baholar = [5, 3, 4, 4, 5, 2]
print(f"{sum(baholar) / len(baholar):.2f}")
```

</details>

### 3. Qiyin — Birinchi va oxirgini almashtirish
`a = [10, 20, 30, 40, 50]` ro'yxatining birinchi va oxirgi elementlarini o'rnini almashtiring va ro'yxatni chiqaring.

<details><summary>Yechim</summary>

```python
a = [10, 20, 30, 40, 50]
a[0], a[-1] = a[-1], a[0]
print(a)
```

</details>
