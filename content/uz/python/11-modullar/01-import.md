---
slug: py-import
title: "import va standart kutubxona (math, random)"
track: python
module: 11
order: 1
---

# import va standart kutubxona (math, random)

> **Bu darsda nimani o'rganasiz:** tayyor kod to'plamlaridan — modullardan — foydalanishni, `math` va `random` modullarini hamda o'z modulingizni yaratishni.

## Nima bu?

**Modul** — tayyor funksiyalar va qiymatlar saqlanadigan Python fayli. Uni asboblar qutisiga o'xshatish mumkin: kerakli qutini olib kelasiz va ichidagi asboblardan foydalanasiz.

Python bilan birga yuzlab modul keladi. Ular birgalikda **standart kutubxona** deb ataladi. Ulardan foydalanish uchun avval **`import`** qilish (dasturga ulash) kerak.

```python
import math
print(math.sqrt(16))
print(math.pi)
```

**Natija:**

```text
4.0
3.141592653589793
```

`math.sqrt` — `math` modulidagi `sqrt` (kvadrat ildiz) funksiyasi. Modul nomi va nuqta orqali murojaat qilinadi.

## import qilishning usullari

```python
import math                  # 1) butun modul: math.sqrt(...)
from math import sqrt, pi    # 2) faqat keraklilarini: sqrt(...)
import math as m             # 3) qisqa nom bilan: m.sqrt(...)

print(math.floor(3.7), sqrt(25), m.ceil(3.2))
```

**Natija:**

```text
3 5.0 4
```

> `from math import *` (hammasini import qilish) yozuvidan qoching: bunda qaysi nom qayerdan kelgani noma'lum bo'lib qoladi.

## math moduli

| Funksiya | Nima qiladi | Misol | Natija |
|---|---|---|---|
| `math.sqrt(x)` | kvadrat ildiz | `math.sqrt(2)` | `1.414...` |
| `math.isqrt(x)` | butun kvadrat ildiz | `math.isqrt(17)` | `4` |
| `math.floor(x)` | pastga yaxlitlash | `math.floor(2.9)` | `2` |
| `math.ceil(x)` | yuqoriga yaxlitlash | `math.ceil(2.1)` | `3` |
| `math.gcd(a, b)` | EKUB (eng katta umumiy bo'luvchi) | `math.gcd(12, 18)` | `6` |
| `math.factorial(n)` | n! | `math.factorial(5)` | `120` |
| `math.pi` | π soni | | `3.14159...` |

```python
import math
print(math.isqrt(17), math.gcd(12, 18), math.factorial(5))
print(math.ceil(7 / 2))
```

**Natija:**

```text
4 6 120
4
```

`math.ceil(a / b)` — "nechta avtobus kerak?" turidagi masalalar uchun juda qulay: 7 kishi, avtobusda 2 o'rin bo'lsa → 4 ta avtobus.

## random moduli — tasodifiy sonlar

```python
import random
random.seed(1)                  # natija har safar bir xil chiqishi uchun
print(random.randint(1, 6))     # 1 dan 6 gacha (6 ham kiradi) tasodifiy son
print(random.choice(["tosh", "qaychi", "qog'oz"]))
a = [1, 2, 3, 4, 5]
random.shuffle(a)               # ro'yxatni aralashtiradi
print(a)
```

**Natija (sizda boshqacha bo'lishi mumkin):**

```text
2
qog'oz
[4, 2, 5, 3, 1]
```

> `random.seed(son)` — tasodifiy sonlar ketma-ketligini "qayd qiladi". Odatda o'yinlarda `seed` yozilmaydi, shunda har safar boshqa natija chiqadi. `seed` bir xil bo'lsa, natija ham bir xil chiqadi. Lekin Python versiyasiga qarab u yuqoridagidan farq qilishi mumkin.

## Boshqa foydali modullar

- `datetime` — sana va vaqt.
- `collections` — maxsus tuzilmalar (keyingi dars).
- `itertools` — kombinatsiyalar va o'rin almashtirishlar.
- `sys` — tizim bilan ishlash (tez kiritish uchun, 13-bo'limda ko'ramiz).

```python
from itertools import permutations
for p in permutations("abc"):
    print("".join(p), end=" ")
print()
```

**Natija:**

```text
abc acb bac bca cab cba 
```

## O'z modulingizni yaratish

`yordamchi.py` faylini yarating:

```python
# yordamchi.py
def kvadrat(x):
    return x * x
```

Xuddi shu papkadagi boshqa faylda uni import qiling:

```text
# main.py
import yordamchi
print(yordamchi.kvadrat(9))   # 81
```

## Ko'p uchraydigan xatolar

- ❌ `import` qilmasdan ishlatish: `math.sqrt(4)` → `NameError: name 'math' is not defined`.
- ❌ O'z faylingizga `math.py` yoki `random.py` deb nom berish. Bunda Python standart modul o'rniga **sizning** faylingizni import qiladi va hech narsa ishlamay qoladi!
- ❌ `random.randint(1, 6)` da 6 kirmaydi deb o'ylash. `randint` da ikkala chegara ham kiradi (`range` dan farqli).
- ❌ Katta butun sonlar uchun `int(math.sqrt(n))` ishlatish. Bunda kasr son aniqligi yetmay, xato natija chiqishi mumkin. ✅ `math.isqrt(n)`.

## Xulosa

- `import modul` → `modul.funksiya()`, `from modul import f` → `f()`.
- `math`: `sqrt`, `isqrt`, `floor`, `ceil`, `gcd`, `factorial`, `pi`.
- `random`: `randint`, `choice`, `shuffle`.
- Fayllaringizga standart modullar nomini bermang.

## Mashqlar

### 1. Oson — Gipotenuza
To'g'ri burchakli uchburchakning katetlari `a` va `b` berilgan. Gipotenuzani `math.sqrt` bilan hisoblab, 3 xona aniqlikda chiqaring.

<details><summary>Yechim</summary>

```python
import math
a, b = map(int, input().split())
print(f"{math.sqrt(a * a + b * b):.3f}")
```

</details>

### 2. O'rta — Liftlar
`n` kishi va liftga sig'adigan `k` kishi berilgan. Hammani olib chiqish uchun lift necha marta yurishi kerak?

<details><summary>Yechim</summary>

```python
import math
n, k = map(int, input().split())
print(math.ceil(n / k))
```

> Faqat butun sonlar bilan ham hisoblash mumkin: `(n + k - 1) // k`. Bu usul juda katta sonlarda ham aniq ishlaydi.

</details>

### 3. Qiyin — Zar tashlash statistikasi
`random.seed(42)` qilib, zarni (1–6) 6000 marta tashlang. Har bir son necha marta tushganini lug'atda sanab chiqaring. Har bir son taxminan 1000 marta tushishi kerak.

<details><summary>Yechim</summary>

```python
import random
random.seed(42)
sanoq = {}
for _ in range(6000):
    x = random.randint(1, 6)
    sanoq[x] = sanoq.get(x, 0) + 1
for k in sorted(sanoq):
    print(k, sanoq[k])
```

</details>
