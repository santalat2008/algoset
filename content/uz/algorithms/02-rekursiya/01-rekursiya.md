---
slug: algo-rekursiya
title: "Rekursiya asoslari"
track: algorithms
module: 2
order: 1
---

# Rekursiya asoslari

> **Bu darsda nimani o'rganasiz:** o'zini o'zi chaqiradigan funksiyalarni, rekursiyaning ikki majburiy qismini va rekursiv fikrlashni.

## Nima bu?

**Rekursiya** — funksiyaning **o'zini o'zi chaqirishi**.

Hayotiy misol: siz kinoteatrda o'tiribsiz va qaysi qatorda o'tirganingizni bilmoqchisiz. Oldingizdagi odamdan so'raysiz: "Siz nechanchi qatordasiz?" U ham o'z oldidagidan so'raydi va hokazo. Birinchi qatordagi odam "1-qatordaman" deb javob beradi (u boshqa hech kimdan so'ramaydi). Keyin javob orqaga qaytadi: har kim olgan javobiga 1 qo'shib, orqasidagiga aytadi.

Bu yerda ikkita muhim qism bor:
1. **Asosiy holat** (*base case*) — rekursiya **to'xtaydigan** joy: "Men 1-qatordaman".
2. **Rekursiv qadam** — masalani **kichikroq** shunday masalaga keltirish: "Men oldingidan bitta orqadaman".

## Birinchi misol: faktorial

`n! = n · (n-1)!`, bunda `0! = 1`.

```python
def faktorial(n):
    if n == 0:          # asosiy holat
        return 1
    return n * faktorial(n - 1)   # rekursiv qadam

print(faktorial(5))
```

**Natija:**

```text
120
```

Qanday ishlaydi:

```text
faktorial(5) = 5 * faktorial(4)
                   = 4 * faktorial(3)
                         = 3 * faktorial(2)
                               = 2 * faktorial(1)
                                     = 1 * faktorial(0)
                                           = 1          ← asosiy holat
             = 5 * 4 * 3 * 2 * 1 * 1 = 120
```

## Chaqiruvlar steki

Har bir chaqiruv o'z o'zgaruvchilari bilan **"stek"**ka (bir-birining ustiga qo'yilgan likopchalar kabi) qo'yiladi. Asosiy holatga yetganda chaqiruvlar teskari tartibda yopiladi:

```python
def sana(n):
    if n == 0:
        print("Asosiy holat!")
        return
    print("kirish", n)
    sana(n - 1)
    print("chiqish", n)

sana(3)
```

**Natija:**

```text
kirish 3
kirish 2
kirish 1
Asosiy holat!
chiqish 1
chiqish 2
chiqish 3
```

## Ko'proq misollar

Raqamlar yig'indisi:

```python
def raqam_yig(n):
    if n < 10:
        return n
    return n % 10 + raqam_yig(n // 10)

print(raqam_yig(9875))
```

**Natija:**

```text
29
```

Darajaga ko'tarish:

```python
def daraja(a, n):
    if n == 0:
        return 1
    return a * daraja(a, n - 1)

print(daraja(2, 10))
```

**Natija:**

```text
1024
```

Satrni teskari aylantirish:

```python
def teskari(s):
    if len(s) <= 1:
        return s
    return teskari(s[1:]) + s[0]

print(teskari("salom"))
```

**Natija:**

```text
molas
```

## Rekursiv fikrlash usuli

Rekursiya yozishda **"ishonch sakrashi"** qiling: funksiya kichikroq masalani **allaqachon to'g'ri yechadi** deb faraz qiling. Sizga faqat ikkita savolga javob berish qoladi:
1. Eng kichik (asosiy) holatda javob nima?
2. Kichikroq masalaning javobidan kattasining javobini qanday hosil qilish mumkin?

## Fibonachchi: rekursiyaning tuzog'i

`F(n) = F(n-1) + F(n-2)`, bunda `F(0) = 0`, `F(1) = 1`.

```python
chaqiruvlar = 0
def fib(n):
    global chaqiruvlar
    chaqiruvlar += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(20), chaqiruvlar)
```

**Natija:**

```text
6765 21891
```

`fib(20)` ni hisoblash uchun 21 891 ta chaqiruv kerak bo'ldi! Sababi, bir xil qiymatlar **qayta-qayta** hisoblanyapti: `fib(18)` 2 marta, `fib(17)` 3 marta va hokazo. Murakkablik `O(2ⁿ)` ga yaqin. Buni 9-bo'limda (**dinamik dasturlash**) tuzatamiz.

## Rekursiya chuqurligi

Python odatda rekursiya chuqurligini **~1000** bilan cheklaydi. `faktorial(5000)` → `RecursionError`. Uni oshirish mumkin:

```python
import sys
sys.setrecursionlimit(10000)
```

Lekin juda chuqur rekursiya (10⁵ va undan ko'p) baribir dasturni qulatishi mumkin. Bunday hollarda **sikl** ishlatgan ma'qul.

## Ko'p uchraydigan xatolar

- ❌ Asosiy holatni unutish → cheksiz rekursiya → `RecursionError: maximum recursion depth exceeded`.
- ❌ Rekursiv chaqiruvda masalani kichraytirmaslik: `f(n)` ichida yana `f(n)` chaqirish.
- ❌ Natijani `return` qilmaslik: `faktorial(n - 1)` ni hisoblab, natijasini qaytarmaslik.
- ❌ Fibonachchi kabi takroriy hisob-kitoblarni sezmaslik.

## Xulosa

- Rekursiya — funksiyaning o'zini o'zi chaqirishi.
- Ikki majburiy qism bor: asosiy holat va masalani kichraytiruvchi rekursiv qadam.
- Har bir chaqiruv stekka qo'yiladi va Python'da chuqurlik ~1000 bilan cheklangan.
- Takroriy hisob-kitoblar rekursiyani juda sekin qilishi mumkin.

## Mashqlar

### 1. Oson — 1 dan n gacha yig'indi
`yig(n)` rekursiv funksiyasini yozing: `1 + 2 + ... + n`.

<details><summary>Yechim</summary>

```python
def yig(n):
    if n == 0:
        return 0
    return n + yig(n - 1)

print(yig(100))
```

</details>

### 2. O'rta — EKUB
Ikki sonning EKUB'ini (eng katta umumiy bo'luvchisini) Evklid algoritmi bilan rekursiv toping: `ekub(a, b) = ekub(b, a % b)`, `ekub(a, 0) = a`.

<details><summary>Yechim</summary>

```python
def ekub(a, b):
    if b == 0:
        return a
    return ekub(b, a % b)

print(ekub(48, 18))
```

</details>

### 3. Qiyin — Hanoy minorasi
Uchta qoziq va birinchi qoziqda `n` ta disk bor (kattasi pastda). Disklarni 3-qoziqqa o'tkazish kerak. Bir vaqtda faqat bitta diskni ko'chirish mumkin va katta disk kichigining ustiga qo'yilmaydi. Barcha ko'chirishlarni `a -> b` ko'rinishida chiqaring.

<details><summary>Maslahat</summary>

`n` ta diskni A dan C ga o'tkazish uchun: `n-1` ta diskni A dan B ga o'tkazing, eng kattasini A dan C ga o'tkazing, keyin `n-1` ta diskni B dan C ga o'tkazing.

</details>

<details><summary>Yechim</summary>

```python
def hanoy(n, a, b, c):
    if n == 0:
        return
    hanoy(n - 1, a, c, b)
    print(a, "->", c)
    hanoy(n - 1, b, a, c)

hanoy(3, 1, 2, 3)
```

Ko'chirishlar soni `2ⁿ - 1` ga teng.

</details>
