---
slug: py-def-return
title: "Funksiya yaratish: def va return"
track: python
module: 8
order: 1
---

# Funksiya yaratish: def va return

> **Bu darsda nimani o'rganasiz:** o'z funksiyalaringizni yaratishni, ularga ma'lumot berishni va natija qaytarishni hamda `print` va `return` orasidagi farqni.

## Nima bu?

Siz allaqachon ko'p funksiyalardan foydalandingiz: `print`, `len`, `input`, `max`. Endi **o'zimiz** funksiya yaratamiz.

**Funksiya** — nom berilgan, qayta-qayta chaqirish mumkin bo'lgan kod bo'lagi. Uni oshxonadagi **blenderga** o'xshatish mumkin: ichiga meva solasiz (**kirish**), tugmani bosasiz va sharbat olasiz (**natija**). Blender ichida nima bo'layotganini har safar o'ylab o'tirmaysiz.

```python
def salomlash():
    print("Assalomu alaykum!")
    print("Xush kelibsiz!")

salomlash()
salomlash()
```

**Natija:**

```text
Assalomu alaykum!
Xush kelibsiz!
Assalomu alaykum!
Xush kelibsiz!
```

- **`def`** (*define*, "aniqlash") — funksiya yaratish uchun kalit so'z.
- `salomlash` — funksiyaning nomi. Unga nom berish qoidalari o'zgaruvchilarnikidek.
- `()` va `:` — qavslar va ikki nuqta majburiy.
- Funksiya tanasi 4 ta bo'sh joy chekinish bilan yoziladi.
- `def` qatori funksiyani faqat **yaratadi**. Funksiya **chaqirilgandagina** (`salomlash()`) bajariladi.

## Nima uchun kerak?

- **Takrorlanishdan qutulish**: bir xil kodni 10 joyda yozish o'rniga, uni bir marta funksiyaga solib, 10 marta chaqirish.
- **Tartib**: katta dasturni kichik, tushunarli bo'laklarga ajratish.
- **Xatoni tuzatish osonlashadi**: xatoni faqat bitta joyda tuzatasiz.

## Parametrlar — funksiyaga ma'lumot berish

```python
def salom(ism):
    print(f"Salom, {ism}!")

salom("Aziz")
salom("Madina")
```

**Natija:**

```text
Salom, Aziz!
Salom, Madina!
```

- **Parametr** — funksiya yaratilganda qavs ichida yozilgan nom (`ism`).
- **Argument** — chaqirilganda beriladigan aniq qiymat (`"Aziz"`).

Bir nechta parametr ham bo'lishi mumkin:

```python
def toliq_ism(ism, familiya):
    print(ism + " " + familiya)

toliq_ism("Sardor", "Rahimov")
```

**Natija:**

```text
Sardor Rahimov
```

## return — natija qaytarish

**`return`** — funksiyadan natijani **qaytaradi**, ya'ni natijani chaqirilgan joyga "yuboradi". Keyin uni o'zgaruvchiga saqlash yoki hisob-kitobda ishlatish mumkin.

```python
def kvadrat(x):
    return x * x

a = kvadrat(5)
print(a)
print(kvadrat(3) + kvadrat(4))
```

**Natija:**

```text
25
25
```

## print va return — eng muhim farq

```python
def p_kvadrat(x):
    print(x * x)

def r_kvadrat(x):
    return x * x

natija1 = p_kvadrat(4)
natija2 = r_kvadrat(4)
print(natija1, natija2)
```

**Natija:**

```text
16
None 16
```

Bu natijani diqqat bilan ko'rib chiqaylik:

- Birinchi qatordagi `16` ni `p_kvadrat(4)` **ekranga chiqardi**. Lekin u hech narsa **qaytarmadi**, chunki `return` yo'q funksiya `None` qaytaradi. Shuning uchun `natija1` ning qiymati `None` bo'ldi.
- `r_kvadrat(4)` ekranga hech narsa chiqarmadi, lekin `16` ni **qaytardi**. Bu qiymat `natija2` ga saqlandi.

`print` — faqat odam ko'rishi uchun ekranga yozadi. `return` esa qiymatni dasturga qaytarib beradi, keyin bu qiymat bilan ishlash mumkin bo'ladi.

> Qoida: funksiya **hisoblasin va `return` qilsin**, chiqarishni esa funksiyadan tashqarida qiling. Shunda funksiyani istalgan joyda qayta ishlatish mumkin bo'ladi.

## return funksiyani to'xtatadi

`return` bajarilishi bilan funksiya **darhol tugaydi**. Undan keyingi qatorlar bajarilmaydi:

```python
def juftmi(n):
    if n % 2 == 0:
        return True
    return False

print(juftmi(10), juftmi(7))
```

**Natija:**

```text
True False
```

Qisqaroq yozish ham mumkin: `return n % 2 == 0`.

## Bir nechta qiymat qaytarish

```python
def min_max(a):
    return min(a), max(a)

kichik, katta = min_max([4, 9, 1, 7])
print(kichik, katta)
```

**Natija:**

```text
1 9
```

Aslida bunda bitta **tuple** qaytariladi, biz esa uni ikki o'zgaruvchiga yoydik.

## Ko'p uchraydigan xatolar

- ❌ Funksiyani yaratib, chaqirishni unutish. ✅ `nomi()` deb chaqiring.
- ❌ Chaqirishni `def` dan **oldin** yozish → `NameError`. Funksiya avval yaratilishi kerak.
- ❌ `return` o'rniga `print` ishlatish, keyin natija bilan hisoblashga urinish → `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`.
- ❌ `return` ni sikl ichida noto'g'ri joyga qo'yish: funksiya birinchi aylanishdayoq tugab qoladi.

## Xulosa

- `def nom(parametrlar):` — funksiya yaratish, `nom(argumentlar)` — uni chaqirish.
- `return` natijani qaytaradi va funksiyani to'xtatadi.
- `return` yo'q funksiya `None` qaytaradi.
- Funksiya hisoblasin, chiqarish esa tashqarida bo'lsin.

## Mashqlar

### 1. Oson — Kattasi
`katta(a, b)` funksiyasini yozing: u ikki sondan kattasini qaytarsin (`max` ishlatmang).

<details><summary>Yechim</summary>

```python
def katta(a, b):
    if a > b:
        return a
    return b

print(katta(3, 8))
```

</details>

### 2. O'rta — Raqamlar yig'indisi
`raqam_yigindi(n)` funksiyasini yozing: u musbat butun son raqamlarining yig'indisini qaytarsin. So'ng 1 dan 100 gacha bo'lgan sonlardan qaysilarining raqamlari yig'indisi 10 ga teng ekanini chiqaring.

<details><summary>Yechim</summary>

```python
def raqam_yigindi(n):
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    return s

for x in range(1, 101):
    if raqam_yigindi(x) == 10:
        print(x, end=" ")
print()
```

</details>

### 3. Qiyin — Tub sonmi?
`tubmi(n)` funksiyasini yozing: `n` tub son bo'lsa `True`, aks holda `False` qaytarsin. 1 tub emasligini unutmang. So'ng 1 dan 50 gacha bo'lgan tub sonlarni chiqaring.

<details><summary>Yechim</summary>

```python
def tubmi(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

for x in range(1, 51):
    if tubmi(x):
        print(x, end=" ")
print()
```

</details>
