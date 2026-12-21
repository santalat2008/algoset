---
slug: py-lambda
title: "lambda, sorted(key=...), map va filter"
track: python
module: 8
order: 4
---

# lambda, sorted(key=...), map va filter

> **Bu darsda nimani o'rganasiz:** bir qatorli kichik funksiyalarni, ma'lumotlarni istalgan mezon bo'yicha saralashni va `map` hamda `filter` funksiyalarini.

## lambda nima?

**`lambda`** — nomsiz, **bir qatorli** kichik funksiya. Uni boshqa funksiyaga "tezkor yordamchi" sifatida berish uchun ishlatiladi.

```python
kvadrat = lambda x: x * x
print(kvadrat(6))
```

**Natija:**

```text
36
```

Bu yozuv quyidagi bilan bir xil:

```python
def kvadrat(x):
    return x * x
print(kvadrat(6))
```

**Natija:**

```text
36
```

Tuzilishi: `lambda parametrlar: ifoda`. `return` yozilmaydi, chunki ifodaning qiymati avtomatik qaytariladi.

## Eng muhim joyi: sorted(key=...)

**`key`** — saralashda har bir element **nimasiga qarab** solishtirilishini aytadigan funksiya.

So'zlarni **uzunligi** bo'yicha saralash:

```python
sozlar = ["olma", "anjir", "nok", "o'rik"]
print(sorted(sozlar))
print(sorted(sozlar, key=len))
```

**Natija:**

```text
['anjir', 'nok', "o'rik", 'olma']
['nok', 'olma', 'anjir', "o'rik"]
```

Bu yerda `key=len` — "har bir so'zni uning `len` qiymati bo'yicha solishtir" degani.

> Qiziq holat: oddiy saralashda `"o'rik"` so'zi `"olma"` dan **oldin** keldi. Kompyuter belgilarni kodlari bo'yicha solishtiradi, `'` belgisining kodi esa har qanday harfnikidan kichik. Uzunligi teng so'zlar (`"anjir"` va `"o'rik"`) esa asl tartibda qoladi.

Talabalarni **ball** bo'yicha saralash:

```python
talabalar = [("Ali", 85), ("Vali", 92), ("Laylo", 78)]
print(sorted(talabalar, key=lambda t: t[1]))
print(sorted(talabalar, key=lambda t: t[1], reverse=True))
```

**Natija:**

```text
[('Laylo', 78), ('Ali', 85), ('Vali', 92)]
[('Vali', 92), ('Ali', 85), ('Laylo', 78)]
```

`lambda t: t[1]` — "har bir tuple'ning 1-elementi, ya'ni balli bo'yicha solishtir".

## Bir nechta mezon bo'yicha saralash

Avval ball bo'yicha **kamayish** tartibida, ballar teng bo'lsa ism bo'yicha **alifbo** tartibida saralash:

```python
t = [("Ali", 85), ("Vali", 92), ("Bobur", 85)]
print(sorted(t, key=lambda x: (-x[1], x[0])))
```

**Natija:**

```text
[('Vali', 92), ('Ali', 85), ('Bobur', 85)]
```

`key` tuple qaytarsa, saralash avval birinchi element bo'yicha, keyin ikkinchisi bo'yicha bajariladi. Minus belgisi kamayish tartibini beradi.

## Lug'atni qiymat bo'yicha saralash

```python
sanoq = {"olma": 3, "nok": 5, "uzum": 1}
for meva, soni in sorted(sanoq.items(), key=lambda p: p[1], reverse=True):
    print(meva, soni)
```

**Natija:**

```text
nok 5
olma 3
uzum 1
```

`max` va `min` ham `key` ni qabul qiladi:

```python
sanoq = {"olma": 3, "nok": 5, "uzum": 1}
print(max(sanoq, key=sanoq.get))
print(min(["salom", "hi", "assalomu"], key=len))
```

**Natija:**

```text
nok
hi
```

## map — har bir elementga funksiya qo'llash

`map(funksiya, ro'yxat)` ro'yxatning har bir elementiga funksiyani qo'llaydi. Siz uni `map(int, input().split())` da allaqachon ishlatgansiz.

```python
a = [1, 2, 3, 4]
print(list(map(lambda x: x * 10, a)))
print(list(map(str, a)))
```

**Natija:**

```text
[10, 20, 30, 40]
['1', '2', '3', '4']
```

## filter — shartga mos elementlarni ajratish

`filter(funksiya, ro'yxat)` faqat funksiya `True` qaytargan elementlarni qoldiradi:

```python
a = [5, 12, 7, 20, 3]
print(list(filter(lambda x: x > 6, a)))
```

**Natija:**

```text
[12, 7, 20]
```

> Keyingi bo'limda `map` va `filter` dan ko'ra ko'pincha qulayroq bo'lgan **comprehension** usulini o'rganamiz.

## Ko'p uchraydigan xatolar

- ❌ `key=len()` → `TypeError`. `key` ga funksiyaning **o'zi** beriladi, uni chaqirish kerak emas. ✅ `key=len`.
- ❌ `lambda` ichida `return` yozish → `SyntaxError`.
- ❌ `map(...)` natijasini to'g'ridan-to'g'ri chiqarish: `print(map(...))` → `<map object at ...>`. ✅ `list(map(...))`.
- ❌ Murakkab mantiqni lambdaga tiqishtirish. Bir qatorga sig'masa, oddiy `def` yozing.

## Xulosa

- `lambda x: ifoda` — kichik, nomsiz funksiya.
- `sorted(a, key=...)` — istalgan mezon bo'yicha saralash, `key` tuple qaytarsa, bir nechta mezon bo'yicha saralanadi.
- `max/min(..., key=...)` — mezon bo'yicha eng katta yoki eng kichik element.
- `map` — har bir elementni o'zgartiradi, `filter` — elementlarni saralab ajratadi.

## Mashqlar

### 1. Oson — Oxirgi raqam bo'yicha
`a = [23, 51, 18, 40, 37]` ro'yxatini sonlarning oxirgi raqami bo'yicha saralang.

<details><summary>Yechim</summary>

```python
a = [23, 51, 18, 40, 37]
print(sorted(a, key=lambda x: x % 10))
```

</details>

### 2. O'rta — Eng uzun so'z (bir qatorda)
Gap berilgan. Eng uzun so'zni `max` va `key` yordamida chiqaring.

<details><summary>Yechim</summary>

```python
print(max(input().split(), key=len))
```

</details>

### 3. Qiyin — Chastota bo'yicha saralash
So'zlar qatori berilgan. Har bir so'zni necha marta uchraganini sanab chiqing. So'zlarni avval uchrash soni bo'yicha **kamayish** tartibida, teng bo'lsa alifbo tartibida chiqaring: `so'z son`.

<details><summary>Yechim</summary>

```python
sanoq = {}
for s in input().split():
    sanoq[s] = sanoq.get(s, 0) + 1
for soz, n in sorted(sanoq.items(), key=lambda p: (-p[1], p[0])):
    print(soz, n)
```

</details>
