---
slug: py-dekorator
title: "Dekoratorlar"
track: python
module: 13
order: 2
---

# Dekoratorlar

> **Bu darsda nimani o'rganasiz:** funksiyalar ham qiymat ekanini, funksiya ichida funksiya yozishni va mavjud funksiyaga uning kodini o'zgartirmasdan yangi imkoniyat qo'shadigan dekoratorlarni.

## Funksiya ham qiymat

Python'da funksiyani o'zgaruvchiga saqlash, boshqa funksiyaga argument qilib berish va funksiyadan qaytarish mumkin:

```python
def salom(ism):
    return f"Salom, {ism}"

f = salom              # qavssiz: funksiyaning o'zi
print(f("Ali"))

def ikki_marta(funk, x):
    return funk(funk(x))

print(ikki_marta(lambda n: n * 3, 2))
```

**Natija:**

```text
Salom, Ali
18
```

## Funksiya ichida funksiya

```python
def kopaytiruvchi(k):
    def ichki(x):
        return x * k
    return ichki

uch_barobar = kopaytiruvchi(3)
print(uch_barobar(10))
print(kopaytiruvchi(5)(4))
```

**Natija:**

```text
30
20
```

`ichki` funksiyasi tashqi funksiyadagi `k` ni **eslab qoladi**, hatto `kopaytiruvchi` ning ishi tugagandan keyin ham. Bunday funksiya **closure** ("yopilma") deyiladi.

## Dekorator nima?

**Dekorator** — funksiyani olib, unga **qo'shimcha xatti-harakat qo'shadigan** va yangi funksiya qaytaradigan funksiya. Uni sovg'aga o'xshatish mumkin: sovg'aning o'zi o'zgarmaydi, uni chiroyli qog'ozga o'raymiz xolos.

```python
def baland_ovozda(funk):
    def oram(*args):
        natija = funk(*args)
        return natija.upper() + "!"
    return oram

@baland_ovozda
def salom(ism):
    return f"salom, {ism}"

print(salom("vali"))
```

**Natija:**

```text
SALOM, VALI!
```

`@baland_ovozda` yozuvi `salom = baland_ovozda(salom)` bilan aynan bir xil. Bu shunchaki qisqa yozuv.

## Amaliy misol: vaqtni o'lchash

```python
import time

def vaqt_olchagich(funk):
    def oram(*args):
        boshi = time.perf_counter()
        natija = funk(*args)
        sarf = time.perf_counter() - boshi
        print(f"{funk.__name__} ishladi: {sarf < 1}")
        return natija
    return oram

@vaqt_olchagich
def yigindi(n):
    return sum(range(n))

print(yigindi(100000))
```

**Natija:**

```text
yigindi ishladi: True
4999950000
```

(Haqiqiy dasturda soniyalarning o'zi chiqariladi. Bu yerda natija har kompyuterda bir xil bo'lishi uchun faqat "1 soniyadan tezmi?" degan savol tekshirildi.)

## Eng foydali tayyor dekorator: lru_cache

**`functools.lru_cache`** — funksiya natijalarini **eslab qoladi**. Bir xil argument bilan qayta chaqirilsa, funksiya qaytadan hisoblanmaydi va saqlangan natija darhol qaytariladi.

Fibonachchi sonlarini rekursiv hisoblash (rekursiyani algoritmlar yo'nalishida batafsil o'rganamiz):

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(100))
```

**Natija:**

```text
354224848179261915075
```

`@lru_cache` bo'lmaganida, `fib(100)` ni hisoblash yuz yillar davom etardi! Kesh bilan esa natija bir zumda chiqadi. Bu g'oya **dinamik dasturlash** deyiladi va algoritmlar yo'nalishining eng muhim mavzularidan biri hisoblanadi.

## Ko'p uchraydigan xatolar

- ❌ Dekorator ichidagi `oram` funksiyasida `return natija` ni unutish → bezatilgan funksiya `None` qaytaradi.
- ❌ `@dekorator()` va `@dekorator` ni chalkashtirish. Ba'zi dekoratorlar qavs talab qiladi (`@lru_cache(maxsize=None)`), ba'zilari esa talab qilmaydi.
- ❌ `lru_cache` ni ro'yxat qabul qiladigan funksiyaga qo'llash → `TypeError: unhashable type: 'list'`. Argumentlar o'zgarmas bo'lishi kerak (son, satr, tuple).

## Xulosa

- Funksiyani o'zgaruvchiga saqlash, argument qilib berish va qaytarish mumkin.
- Dekorator — funksiyani o'rab, unga yangi xatti-harakat qo'shadi. `@dek` yozuvi `f = dek(f)` bilan bir xil.
- `@lru_cache` — natijalarni eslab qoladi va takroriy hisoblarni yo'qotadi.

## Mashqlar

### 1. Oson — Chaqiruvni e'lon qilish
`elon` dekoratorini yozing: u funksiya chaqirilishidan oldin `"<nom> chaqirildi"` deb chiqarsin.

<details><summary>Yechim</summary>

```python
def elon(funk):
    def oram(*args):
        print(f"{funk.__name__} chaqirildi")
        return funk(*args)
    return oram

@elon
def qosh(a, b):
    return a + b

print(qosh(2, 3))
```

</details>

### 2. O'rta — Takrorlovchi
`takrorla(n)` dekoratorini yozing: u funksiyani `n` marta chaqirsin. Bu yerda dekoratorning o'zi parametr oladi, shuning uchun funksiyalar uch qavat bo'ladi.

<details><summary>Yechim</summary>

```python
def takrorla(n):
    def dekorator(funk):
        def oram(*args):
            for _ in range(n):
                funk(*args)
        return oram
    return dekorator

@takrorla(3)
def salom():
    print("Salom")

salom()
```

</details>

### 3. Qiyin — Zinapoya
Zinapoyada `n` ta pog'ona bor. Har qadamda 1 yoki 2 pog'ona ko'tarilish mumkin. Tepaga chiqishning necha xil usuli bor? `n = 50` uchun `@lru_cache` bilan hisoblang.

<details><summary>Maslahat</summary>

`usul(n) = usul(n-1) + usul(n-2)`, bunda `usul(0) = usul(1) = 1`.

</details>

<details><summary>Yechim</summary>

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def usul(n):
    if n <= 1:
        return 1
    return usul(n - 1) + usul(n - 2)

print(usul(50))
```

</details>
