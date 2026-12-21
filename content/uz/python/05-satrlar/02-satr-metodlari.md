---
slug: py-satr-metodlari
title: "Satr metodlari"
track: python
module: 5
order: 2
---

# Satr metodlari

> **Bu darsda nimani o'rganasiz:** satrlar bilan ishlash uchun tayyor buyruqlarni — harf kattaligini o'zgartirish, qidirish, almashtirish, bo'lish va birlashtirishni.

## Metod nima?

**Metod** — ma'lum bir turdagi qiymatga "biriktirilgan" funksiya. U **nuqta** orqali chaqiriladi: `qiymat.metod()`.

```python
s = "salom"
print(s.upper())
print(s)
```

**Natija:**

```text
SALOM
salom
```

E'tibor bering: `s` o'zgarmadi! Satrlar o'zgarmas bo'lgani uchun metodlar **yangi satr qaytaradi**. Natijani saqlash kerak bo'lsa: `s = s.upper()`.

## Harf kattaligi

| Metod | Nima qiladi | `"salom Dunyo"` uchun |
|---|---|---|
| `upper()` | hammasini katta harf qiladi | `SALOM DUNYO` |
| `lower()` | hammasini kichik harf qiladi | `salom dunyo` |
| `capitalize()` | faqat birinchi harfni katta qiladi | `Salom dunyo` |
| `title()` | har bir so'zning birinchi harfini katta qiladi | `Salom Dunyo` |

```python
s = "salom Dunyo"
print(s.lower())
print(s.title())
```

**Natija:**

```text
salom dunyo
Salom Dunyo
```

## Bo'sh joylarni tozalash: strip()

`strip()` satrning **boshidagi va oxiridagi** bo'sh joylarni (va `\n` ni) olib tashlaydi:

```python
s = "   Salom!   "
print("[" + s.strip() + "]")
print("[" + s.lstrip() + "]")
print("[" + s.rstrip() + "]")
```

**Natija:**

```text
[Salom!]
[Salom!   ]
[   Salom!]
```

## Qidirish

```python
s = "banan"
print("nan" in s)       # bormi?
print(s.count("an"))    # nechta?
print(s.find("n"))      # birinchi uchragan joyi
print(s.find("x"))      # topilmasa -1
print(s.startswith("ba"), s.endswith("an"))
```

**Natija:**

```text
True
2
2
-1
True True
```

## Almashtirish: replace()

```python
s = "Men olma yeyman, olma shirin"
print(s.replace("olma", "nok"))
print(s.replace(" ", ""))
```

**Natija:**

```text
Men nok yeyman, nok shirin
Menolmayeyman,olmashirin
```

## Bo'lish: split()

**`split()`** satrni bo'laklarga ajratib, **ro'yxat** qaytaradi. Ro'yxatlarni 6-bo'limda batafsil o'rganamiz. Hozircha uni "kvadrat qavs ichidagi elementlar to'plami" deb tushuning.

```python
gap = "men python o'rganyapman"
print(gap.split())
sana = "2025-09-01"
print(sana.split("-"))
```

**Natija:**

```text
['men', 'python', "o'rganyapman"]
['2025', '09', '01']
```

- `split()` qavsi bo'sh bo'lsa, satr bo'sh joylar bo'yicha bo'linadi (ketma-ket kelgan bir nechta bo'sh joy ham bitta hisoblanadi).
- `split("-")` satrni aynan `-` belgisi bo'yicha bo'ladi.

So'zlar sonini topish:

```python
print(len("  bu   gapda   to'rtta so'z ".split()))
```

**Natija:**

```text
4
```

## Birlashtirish: join()

**`join()`** — `split()` ning teskarisi. U ro'yxatdagi satrlarni bitta satrga ulaydi:

```python
sozlar = ["olma", "nok", "uzum"]
print(", ".join(sozlar))
print("-".join("abc"))
```

**Natija:**

```text
olma, nok, uzum
a-b-c
```

Yozilish tartibiga e'tibor bering: avval **ajratuvchi**, keyin `.join(ro'yxat)`.

## Belgini tekshirish

```python
print("123".isdigit())     # faqat raqamlardanmi?
print("abc".isalpha())     # faqat harflardanmi?
print("A".isupper(), "a".islower())
```

**Natija:**

```text
True
True
True True
```

## Ko'p uchraydigan xatolar

- ❌ `s.upper()` deb yozib, `s` o'zgardi deb o'ylash. ✅ `s = s.upper()`.
- ❌ `s.upper` (qavssiz) — bunda metod chaqirilmaydi.
- ❌ `sozlar.join(", ")` → ✅ `", ".join(sozlar)`.
- ❌ Sonlar ro'yxatini `join` qilish: `" ".join([1, 2])` → `TypeError`. Avval sonlarni satrga aylantirish kerak (keyingi darslarda ko'ramiz).

## Chegaraviy holatlar

- `"".split()` → `[]` (bo'sh ro'yxat).
- `"a,,b".split(",")` → `['a', '', 'b']`. Ikki vergul orasida bo'sh satr hosil bo'ladi.

## Xulosa

- Metodlar `satr.metod()` ko'rinishida chaqiriladi va **yangi** satr qaytaradi.
- `upper/lower/strip/replace/find/count` — eng ko'p ishlatiladigan metodlar.
- `split()` satrni ro'yxatga ajratadi, `"ajratuvchi".join(ro'yxat)` esa ro'yxatni satrga ulaydi.

## Mashqlar

### 1. Oson — Ism-familiya
Kichik harflarda yozilgan ism va familiya berilgan (`"ali valiyev"`). Ularni `Ali Valiyev` ko'rinishida chiqaring.

<details><summary>Yechim</summary>

```python
print(input().title())
```

</details>

### 2. O'rta — Eng uzun so'z
Gap berilgan. Undagi eng uzun so'zni chiqaring. Bir xil uzunlikdagi so'zlar bo'lsa, birinchisini chiqaring.

<details><summary>Yechim</summary>

```python
eng = ""
for soz in input().split():
    if len(soz) > len(eng):
        eng = soz
print(eng)
```

</details>

### 3. Qiyin — Qisqartma
Bir necha so'zdan iborat nom berilgan. Har bir so'zning birinchi harfidan katta harfli qisqartma tuzing: `"birlashgan millatlar tashkiloti"` → `BMT`.

<details><summary>Maslahat</summary>

`split()` qiling, har bir so'zdan `soz[0]` ni oling va `upper()` qiling.

</details>

<details><summary>Yechim</summary>

```python
natija = ""
for soz in input().split():
    natija += soz[0]
print(natija.upper())
```

</details>
