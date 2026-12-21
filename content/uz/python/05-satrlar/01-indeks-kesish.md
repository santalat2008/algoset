---
slug: py-indeks-kesish
title: "Indekslar va kesish (slicing)"
track: python
module: 5
order: 1
---

# Indekslar va kesish (slicing)

> **Bu darsda nimani o'rganasiz:** satrdagi alohida belgini olishni, satrning bir qismini kesib olishni va satrni teskari aylantirishni.

## Indeks nima?

Satrdagi har bir belgining o'z **tartib raqami** bor. Bu raqam **indeks** deyiladi. Python'da sanash **0 dan** boshlanadi!

```text
 belgi:   P   y   t   h   o   n
 indeks:  0   1   2   3   4   5
manfiy:  -6  -5  -4  -3  -2  -1
```

Belgini olish uchun kvadrat qavs `[ ]` ishlatiladi:

```python
s = "Python"
print(s[0])
print(s[3])
print(s[-1])
print(s[-2])
```

**Natija:**

```text
P
h
n
o
```

**Manfiy indeks** satrni oxiridan boshlab sanaydi: `-1` — oxirgi belgi, `-2` — oxiridan ikkinchi belgi.

> Oxirgi belgining indeksi `len(s) - 1` ga teng. `s[len(s)]` esa xato beradi.

## Kesish (slicing)

`s[a:b]` — `a` indeksdan boshlab `b` indeksgacha bo'lgan qismni oladi. Bunda **`b` kirmaydi**, xuddi `range` dagidek.

```python
s = "dasturlash"
print(s[0:6])
print(s[6:10])
print(s[:3])
print(s[3:])
```

**Natija:**

```text
dastur
lash
das
turlash
```

- `a` yozilmasa, boshidan olinadi.
- `b` yozilmasa, oxirigacha olinadi.

## Qadam bilan kesish

`s[a:b:qadam]` — har `qadam` ta belgidan bittasini oladi:

```python
s = "0123456789"
print(s[::2])
print(s[1::2])
print(s[::-1])
```

**Natija:**

```text
02468
13579
9876543210
```

**`s[::-1]`** — satrni **teskari** aylantirishning eng oson yo'li. Buni yodlab oling!

## Palindrom tekshirish

**Palindrom** — oldindan ham, orqadan ham bir xil o'qiladigan so'z (masalan, "kiyik", "ana").

**Kiritish:**

```text
kiyik
```

```python
s = input()
if s == s[::-1]:
    print("Palindrom")
else:
    print("Palindrom emas")
```

**Natija:**

```text
Palindrom
```

## Indeks bilan sikl

Ba'zan belgining **o'zi** bilan birga uning **o'rni** ham kerak bo'ladi:

```python
s = "salom"
for i in range(len(s)):
    print(i, s[i])
```

**Natija:**

```text
0 s
1 a
2 l
3 o
4 m
```

## Satrlar o'zgarmas (immutable)

**O'zgarmas** (*immutable*) — yaratilgandan keyin ichini o'zgartirib bo'lmaydi degani:

```text
s = "kitob"
s[0] = "K"     # TypeError: 'str' object does not support item assignment
```

O'zgartirish kerak bo'lsa, **yangi satr** yaratiladi:

```python
s = "kitob"
s = "K" + s[1:]
print(s)
```

**Natija:**

```text
Kitob
```

## Ko'p uchraydigan xatolar

- ❌ Birinchi belgini `s[1]` deb olish → ✅ `s[0]`.
- ❌ `s[len(s)]` → `IndexError: string index out of range`. ✅ `s[-1]` yoki `s[len(s) - 1]`.
- ❌ `s[2:5]` 5-belgini ham oladi deb o'ylash. Aslida 2, 3, 4-belgilarni oladi.

## Chegaraviy holatlar

- Kesish **xato bermaydi**, hatto chegaradan chiqib ketsa ham: `"abc"[1:100]` → `"bc"`, `"abc"[5:]` → `""`.
- Bo'sh satrda `s[0]` → `IndexError`. Avval `len(s) > 0` ekanini tekshiring.

## Xulosa

- Indekslar 0 dan boshlanadi, `-1` esa oxirgi belgi.
- `s[a:b]` — `a` dan `b-1` gacha, `s[::-1]` — teskari satr.
- Satrni o'zgartirib bo'lmaydi, faqat yangisini yaratish mumkin.

## Mashqlar

### 1. Oson — Birinchi va oxirgi
So'z berilgan. Uning birinchi va oxirgi harfini bo'sh joy bilan ajratib chiqaring.

<details><summary>Yechim</summary>

```python
s = input()
print(s[0], s[-1])
```

</details>

### 2. O'rta — O'rtadagi harf
Toq uzunlikdagi so'z berilgan. Uning o'rtadagi harfini chiqaring (`"olma"` emas, `"kitob"` → `t`).

<details><summary>Maslahat</summary>

O'rtadagi indeks — `len(s) // 2`.

</details>

<details><summary>Yechim</summary>

```python
s = input()
print(s[len(s) // 2])
```

</details>

### 3. Qiyin — Juft o'rindagilar teskari
Satr berilgan. Uning juft indeksdagi belgilarini (0, 2, 4, ...) olib, **teskari** tartibda chiqaring. `"abcdefg"` → `"geca"`.

<details><summary>Yechim</summary>

```python
s = input()
print(s[::2][::-1])
```

</details>
