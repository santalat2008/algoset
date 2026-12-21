---
slug: py-maxsus-metodlar
title: "Maxsus metodlar: __str__, __eq__, __lt__"
track: python
module: 12
order: 4
---

# Maxsus metodlar: __str__, __eq__, __lt__

> **Bu darsda nimani o'rganasiz:** o'z obyektlaringizni chiroyli chiqarishni, ularni solishtirish va saralashni hamda `+` va `len()` kabi amallarni o'z klassingizga "o'rgatishni".

## Nima bu?

**Maxsus metodlar** (*dunder methods*: "double underscore", ya'ni ikki tomonida ikkitadan pastki chiziq bor metodlar) — Python **avtomatik** chaqiradigan metodlar. Siz `__init__` bilan allaqachon tanishsiz: u obyekt yaratilganda chaqiriladi.

Xuddi shunday:
- `print(obj)` → `obj.__str__()` chaqiriladi
- `a == b` → `a.__eq__(b)` chaqiriladi
- `a < b` → `a.__lt__(b)` chaqiriladi
- `a + b` → `a.__add__(b)` chaqiriladi
- `len(obj)` → `obj.__len__()` chaqiriladi

## __str__ — chiroyli chiqarish

Maxsus metod yozilmasa, obyekt chiqarilganda tushunarsiz yozuv paydo bo'ladi:

```python
class Nuqta:
    def __init__(self, x, y):
        self.x = x
        self.y = y

print(Nuqta(3, 4))
```

Ekranda `<__main__.Nuqta object at 0x7f...>` kabi yozuv chiqadi. `__str__` qo'shamiz:

```python
class Nuqta:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

p = Nuqta(3, 4)
print(p)
print("Nuqta:", p)
print(str(p))
```

**Natija:**

```text
(3, 4)
Nuqta: (3, 4)
(3, 4)
```

`__str__` **satr qaytarishi** kerak (`print` qilish emas!).

## __eq__ — tenglikni tekshirish

Odatda ikki **har xil** obyekt, qiymatlari bir xil bo'lsa ham, teng hisoblanmaydi:

```python
class Nuqta:
    def __init__(self, x, y):
        self.x, self.y = x, y

print(Nuqta(1, 2) == Nuqta(1, 2))
```

**Natija:**

```text
False
```

`__eq__` yozamiz:

```python
class Nuqta:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, boshqa):
        return self.x == boshqa.x and self.y == boshqa.y

print(Nuqta(1, 2) == Nuqta(1, 2))
print(Nuqta(1, 2) == Nuqta(2, 1))
```

**Natija:**

```text
True
False
```

## __lt__ — solishtirish va saralash

`__lt__` (*less than*, "kichik") yozilsa, obyektlarni `<` bilan solishtirish mumkin bo'ladi. Shu bilan birga `sorted()`, `min()` va `max()` ham ishlay boshlaydi:

```python
class Talaba:
    def __init__(self, ism, ball):
        self.ism = ism
        self.ball = ball

    def __lt__(self, boshqa):
        return self.ball < boshqa.ball

    def __str__(self):
        return f"{self.ism}({self.ball})"

t = [Talaba("Ali", 85), Talaba("Vali", 92), Talaba("Laylo", 78)]
print(*sorted(t))
print(max(t), min(t))
```

**Natija:**

```text
Laylo(78) Ali(85) Vali(92)
Vali(92) Laylo(78)
```

> Olimpiada masalalarida murakkab saralash uchun `__lt__` yozish yoki `key=lambda ...` ishlatish mumkin. Ko'pincha `key` qisqaroq bo'ladi.

## __add__ va __len__

```python
class Vektor:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, b):
        return Vektor(self.x + b.x, self.y + b.y)

    def __mul__(self, k):
        return Vektor(self.x * k, self.y * k)

    def __str__(self):
        return f"Vektor({self.x}, {self.y})"

a = Vektor(1, 2)
b = Vektor(3, 4)
print(a + b)
print(a * 3)
```

**Natija:**

```text
Vektor(4, 6)
Vektor(3, 6)
```

```python
class Pleylist:
    def __init__(self):
        self.qoshiqlar = []

    def qosh(self, nom):
        self.qoshiqlar.append(nom)

    def __len__(self):
        return len(self.qoshiqlar)

p = Pleylist()
p.qosh("Bahor qo'shig'i")
p.qosh("Kuz qo'shig'i")
print(len(p))
```

**Natija:**

```text
2
```

## Boshqa maxsus metodlar (tanishuv uchun)

| Metod | Qachon chaqiriladi |
|---|---|
| `__repr__` | obyekt ro'yxat ichida yoki interaktiv rejimda chiqarilganda |
| `__le__`, `__gt__`, `__ge__` | `<=`, `>`, `>=` |
| `__sub__` | `-` |
| `__getitem__` | `obj[i]` |
| `__contains__` | `x in obj` |
| `__hash__` | obyekt `set` ga yoki `dict` kaliti sifatida qo'yilganda |

## Ko'p uchraydigan xatolar

- ❌ `__str__` ichida `print` qilish → `TypeError: __str__ returned non-string`. ✅ `return f"..."`.
- ❌ `__str__` yozib, ro'yxatni chiqarish: `print([p1, p2])`. Ro'yxat ichidagi obyektlar uchun `__repr__` ishlatiladi. ✅ `print(*royxat)` yoki `__repr__` ni ham yozing.
- ❌ `__eq__` yozib, obyektni `set` ga qo'yish → `TypeError: unhashable type`. Buning uchun `__hash__` ham kerak.
- ❌ Bir tomonda bitta, ikkinchi tomonda ikkita pastki chiziq yozish: `_str__`. Har ikki tomonda **ikkitadan** bo'lishi shart.

## Xulosa

- Maxsus metodlar `__nom__` ko'rinishida yoziladi va Python ularni avtomatik chaqiradi.
- `__str__` → `print`, `__eq__` → `==`, `__lt__` → `<` hamda `sorted`, `min`, `max`.
- `__add__`, `__mul__`, `__len__` — o'z klassingizni `+`, `*` va `len()` bilan ishlatish imkonini beradi.

## Mashqlar

### 1. Oson — Kasr
`Kasr(surat, maxraj)` klassini yozing. `print(Kasr(3, 4))` → `3/4` chiqsin.

<details><summary>Yechim</summary>

```python
class Kasr:
    def __init__(self, s, m):
        self.s = s
        self.m = m
    def __str__(self):
        return f"{self.s}/{self.m}"

print(Kasr(3, 4))
```

</details>

### 2. O'rta — Kasrlarni qo'shish
`Kasr` klassiga `__add__` qo'shing. Natija **qisqartirilgan** bo'lsin: `1/2 + 1/3 = 5/6`, `1/4 + 1/4 = 1/2`. Qisqartirish uchun `math.gcd` dan foydalaning.

<details><summary>Yechim</summary>

```python
import math

class Kasr:
    def __init__(self, s, m):
        g = math.gcd(s, m)
        self.s = s // g
        self.m = m // g
    def __add__(self, b):
        return Kasr(self.s * b.m + b.s * self.m, self.m * b.m)
    def __str__(self):
        return f"{self.s}/{self.m}"

print(Kasr(1, 2) + Kasr(1, 3))
print(Kasr(1, 4) + Kasr(1, 4))
```

</details>

### 3. Qiyin — Vaqt
`Vaqt(soat, daqiqa)` klassini yozing. Unda `__str__` (`09:05` ko'rinishida), `__add__` (ikki vaqtni qo'shish, sutka 24 soatdan keyin aylansin), `__lt__` va `__eq__` bo'lsin. Vaqtlar ro'yxatini saralang.

<details><summary>Yechim</summary>

```python
class Vaqt:
    def __init__(self, soat, daqiqa):
        jami = (soat * 60 + daqiqa) % (24 * 60)
        self.soat = jami // 60
        self.daqiqa = jami % 60
    def _jami(self):
        return self.soat * 60 + self.daqiqa
    def __add__(self, b):
        return Vaqt(0, self._jami() + b._jami())
    def __lt__(self, b):
        return self._jami() < b._jami()
    def __eq__(self, b):
        return self._jami() == b._jami()
    def __str__(self):
        return f"{self.soat:02}:{self.daqiqa:02}"

print(Vaqt(22, 50) + Vaqt(2, 20))
print(*sorted([Vaqt(9, 5), Vaqt(7, 30), Vaqt(12, 0)]))
```

</details>
