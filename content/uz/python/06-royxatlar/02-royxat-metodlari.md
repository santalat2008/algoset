---
slug: py-royxat-metodlari
title: "Ro'yxat metodlari"
track: python
module: 6
order: 2
---

# Ro'yxat metodlari

> **Bu darsda nimani o'rganasiz:** ro'yxatga element qo'shish, o'chirish, qidirish va ro'yxatni saralashni.

## Element qo'shish

| Metod | Nima qiladi |
|---|---|
| `append(x)` | `x` ni **oxiriga** qo'shadi |
| `insert(i, x)` | `x` ni `i` o'ringa qo'yadi |
| `extend(boshqa)` | boshqa ro'yxatning barcha elementlarini oxiriga qo'shadi |

```python
a = [1, 2]
a.append(3)
print(a)
a.insert(0, 100)
print(a)
a.extend([7, 8])
print(a)
```

**Natija:**

```text
[1, 2, 3]
[100, 1, 2, 3]
[100, 1, 2, 3, 7, 8]
```

Satr metodlaridan farqli ravishda, ro'yxat metodlari ro'yxatning **o'zini o'zgartiradi** va natija sifatida hech narsa qaytarmaydi (aniqrog'i, `None` qaytaradi).

## Bo'sh ro'yxatni to'ldirish

Bu eng ko'p ishlatiladigan usul: sikl ichida `append` qilish.

```python
kvadratlar = []
for i in range(1, 6):
    kvadratlar.append(i * i)
print(kvadratlar)
```

**Natija:**

```text
[1, 4, 9, 16, 25]
```

## Element o'chirish

| Metod | Nima qiladi |
|---|---|
| `pop()` | **oxirgi** elementni o'chiradi va uni qaytaradi |
| `pop(i)` | `i` o'rindagi elementni o'chiradi va qaytaradi |
| `remove(x)` | birinchi uchragan `x` qiymatini o'chiradi |
| `clear()` | barcha elementlarni o'chiradi |

```python
a = [10, 20, 30, 20]
oxirgi = a.pop()
print(oxirgi, a)
a.remove(20)
print(a)
birinchi = a.pop(0)
print(birinchi, a)
```

**Natija:**

```text
20 [10, 20, 30]
[10, 30]
10 [30]
```

`del a[i]` yozuvi ham `i` o'rindagi elementni o'chiradi.

## Qidirish

```python
a = [3, 7, 3, 9, 3]
print(a.count(3))   # nechta?
print(a.index(9))   # birinchi uchragan o'rni
```

**Natija:**

```text
3
3
```

## Saralash va teskari aylantirish

| | Asl ro'yxatni o'zgartiradimi? |
|---|---|
| `a.sort()` | **Ha**, `a` ning o'zi saralanadi |
| `sorted(a)` | Yo'q, **yangi** ro'yxat qaytaradi |
| `a.reverse()` | **Ha**, `a` ning o'zi teskari aylanadi |
| `a[::-1]` | Yo'q, yangi ro'yxat qaytaradi |

```python
a = [5, 1, 4, 2]
a.sort()
print(a)
a.sort(reverse=True)
print(a)
sozlar = ["nok", "olma", "anor"]
sozlar.sort()
print(sozlar)
```

**Natija:**

```text
[1, 2, 4, 5]
[5, 4, 2, 1]
['anor', 'nok', 'olma']
```

`reverse=True` — kamayish tartibida saralash.

## Ko'p uchraydigan xatolar

- ❌ `a = a.append(5)` → endi `a` ning qiymati `None` bo'lib qoladi! ✅ Shunchaki `a.append(5)`.
- ❌ `a = a.sort()` — xuddi shu xato. ✅ `a.sort()` yoki `a = sorted(a)`.
- ❌ `a.remove(x)` da `x` ro'yxatda yo'q bo'lsa → `ValueError`. Avval `if x in a:` deb tekshiring.
- ❌ `a.append([7, 8])` → `[..., [7, 8]]`, ya'ni ro'yxat ichida ro'yxat paydo bo'ladi. Elementlarni alohida qo'shish kerak bo'lsa → ✅ `a.extend([7, 8])`.
- ❌ Bo'sh ro'yxatda `pop()` → `IndexError`.

## Chegaraviy holatlar

- Sikl ichida ro'yxatdan element o'chirish xavfli: bunda elementlar "siljiydi" va ba'zilari o'tkazib yuboriladi. Buning o'rniga keraklilarini **yangi ro'yxatga** yig'ing.

## Xulosa

- Qo'shish: `append`, `insert`, `extend`. O'chirish: `pop`, `remove`, `clear`.
- Ro'yxat metodlari ro'yxatning o'zini o'zgartiradi. Natijani `a = ...` ga qayta yozmang.
- `a.sort()` asl ro'yxatni o'zgartiradi, `sorted(a)` esa yangi ro'yxat beradi.

## Mashqlar

### 1. Oson — Juftlarni yig'ish
1 dan 20 gacha bo'lgan juft sonlarni `append` bilan ro'yxatga yig'ib, ro'yxatni chiqaring.

<details><summary>Yechim</summary>

```python
juft = []
for i in range(1, 21):
    if i % 2 == 0:
        juft.append(i)
print(juft)
```

</details>

### 2. O'rta — Ikkinchi eng katta
`a = [4, 9, 1, 9, 7]`. Ikkinchi eng katta **har xil** qiymatni toping (bu yerda `7`).

<details><summary>Maslahat</summary>

Ro'yxatni kamayish tartibida saralang va eng katta qiymatdan farq qiladigan birinchi elementni qidiring.

</details>

<details><summary>Yechim</summary>

```python
a = [4, 9, 1, 9, 7]
b = sorted(a, reverse=True)
for x in b:
    if x != b[0]:
        print(x)
        break
```

</details>

### 3. Qiyin — Takrorlanmas elementlar
`a = [3, 1, 3, 2, 1, 5]`. Takrorlanuvchi elementlarni olib tashlab, **birinchi uchragan tartibni saqlagan holda** yangi ro'yxat hosil qiling: `[3, 1, 2, 5]`.

<details><summary>Yechim</summary>

```python
a = [3, 1, 3, 2, 1, 5]
natija = []
for x in a:
    if x not in natija:
        natija.append(x)
print(natija)
```

</details>
