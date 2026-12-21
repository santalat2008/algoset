---
slug: py-vorislik
title: "Vorislik (inheritance)"
track: python
module: 12
order: 3
---

# Vorislik (inheritance)

> **Bu darsda nimani o'rganasiz:** bitta klassdan boshqa klass "meros" olishini, metodlarni qayta yozishni va `super()` funksiyasini.

## Nima bu?

**Vorislik** (*inheritance*, meros olish) — yangi klassni mavjud klass **asosida** yaratish. Bunda yangi klass eski klassning barcha atribut va metodlarini **meros qilib oladi** va ularga o'zining yangi imkoniyatlarini qo'shadi.

Hayotdan misol: "Hayvon"ning hammasi ovqat yeydi va uxlaydi. "It" — hayvon, u ham yeydi va uxlaydi, lekin qo'shimcha ravishda **hurishi** ham mumkin. "Mushuk" esa **miyovlaydi**.

- **Ota klass** (*parent*, *base*) — asosiy klass: `Hayvon`.
- **Bola klass** (*child*, *subclass*) — undan meros olgan klass: `It`, `Mushuk`.

```python
class Hayvon:
    def __init__(self, ism):
        self.ism = ism

    def ye(self):
        print(f"{self.ism} ovqat yemoqda")

class It(Hayvon):
    def hur(self):
        print(f"{self.ism}: Vov-vov!")

it = It("Bars")
it.ye()     # Hayvon'dan meros
it.hur()    # It'ning o'z metodi
```

**Natija:**

```text
Bars ovqat yemoqda
Bars: Vov-vov!
```

`class It(Hayvon):` — "`It` klassi `Hayvon` klassidan meros oladi". `It` da `__init__` yozilmagan bo'lsa ham, u `Hayvon` niki bilan ishladi.

## Nima uchun kerak?

- **Takrorlanmaslik**: umumiy kod faqat ota klassda yoziladi.
- **Tartib**: "har bir it — hayvon" degan tabiiy bog'lanish kodda ham aks etadi.

## Metodni qayta yozish (overriding)

Bola klass ota klassdagi metodni **o'zicha qayta yozishi** mumkin:

```python
class Hayvon:
    def __init__(self, ism):
        self.ism = ism

    def ovoz(self):
        return "..."

class It(Hayvon):
    def ovoz(self):
        return "Vov"

class Mushuk(Hayvon):
    def ovoz(self):
        return "Miyov"

hayvonlar = [It("Bars"), Mushuk("Momiq"), Hayvon("Noma'lum")]
for h in hayvonlar:
    print(h.ism, "->", h.ovoz())
```

**Natija:**

```text
Bars -> Vov
Momiq -> Miyov
Noma'lum -> ...
```

Bir xil `h.ovoz()` chaqiruvi har bir obyektda **o'ziga mos** ishladi. Bu xususiyat **polimorfizm** (*ko'p shakllilik*) deyiladi.

## super() — ota klass metodini chaqirish

Bola klassga yangi atribut kerak bo'lsa, u o'z `__init__` ini yozadi. Lekin ota klassning `__init__` ini ham chaqirish kerak bo'ladi. Buning uchun **`super()`** ishlatiladi:

```python
class Xodim:
    def __init__(self, ism, maosh):
        self.ism = ism
        self.maosh = maosh

    def tavsif(self):
        return f"{self.ism}, maosh: {self.maosh}"

class Dasturchi(Xodim):
    def __init__(self, ism, maosh, til):
        super().__init__(ism, maosh)   # ota klass ism va maoshni o'rnatadi
        self.til = til

    def tavsif(self):
        return super().tavsif() + f", tili: {self.til}"

d = Dasturchi("Sardor", 15000000, "Python")
print(d.tavsif())
```

**Natija:**

```text
Sardor, maosh: 15000000, tili: Python
```

- `super().__init__(...)` — ota klassning konstruktorini chaqiradi.
- `super().tavsif()` — ota klassning metodini chaqirib, natijasiga yangi qism qo'shadi.

## isinstance — turini tekshirish

```python
class Hayvon: pass
class It(Hayvon): pass

it = It()
print(isinstance(it, It))
print(isinstance(it, Hayvon))
print(isinstance(5, int))
```

**Natija:**

```text
True
True
True
```

It — `It` ham, `Hayvon` ham hisoblanadi.

## Inkapsulyatsiya haqida qisqacha

**Inkapsulyatsiya** — obyektning ichki ma'lumotini tashqaridan to'g'ridan-to'g'ri o'zgartirishdan himoyalash. Python'da an'anaga ko'ra **pastki chiziq** bilan boshlangan atribut "ichki, tegmang" degani:

```python
class Hisob:
    def __init__(self):
        self._balans = 0     # ichki atribut

    def toldir(self, s):
        if s > 0:
            self._balans += s

    def balans(self):
        return self._balans

h = Hisob()
h.toldir(100)
h.toldir(-50)   # rad etiladi
print(h.balans())
```

**Natija:**

```text
100
```

OOP'ning to'rt tamoyili: **inkapsulyatsiya** (yashirish), **vorislik** (meros olish), **polimorfizm** (ko'p shakllilik), **abstraksiya** (keraksiz tafsilotlarni yashirib, faqat muhimini ko'rsatish).

## Ko'p uchraydigan xatolar

- ❌ Bola klass `__init__` ida `super().__init__(...)` ni unutish → ota klass atributlari yaratilmaydi va `AttributeError` chiqadi.
- ❌ `class It(Hayvon())` (qavs bilan) → bu xato. Ota klass **nomi** yoziladi: `class It(Hayvon):`.
- ❌ Vorislikni haddan tashqari ishlatish. Agar "B — bu A" degan gap mantiqan to'g'ri bo'lmasa, vorislik kerak emas.

## Xulosa

- `class Bola(Ota):` — vorislik: bola klass otasining barcha imkoniyatlariga ega bo'ladi.
- Bola klass metodni qayta yozishi mumkin (polimorfizm).
- `super()` — ota klass metodlarini chaqirish uchun.
- `isinstance(obj, Klass)` — obyekt turini tekshirish uchun.

## Mashqlar

### 1. Oson — Shakllar
`Shakl` klassida `yuza()` metodi `0` qaytarsin. Undan `Kvadrat(a)` va `Doira(r)` klasslarini meros qilib oling va `yuza()` ni har birida qayta yozing. Ro'yxatdagi barcha shakllar yuzalarining yig'indisini chiqaring.

<details><summary>Yechim</summary>

```python
class Shakl:
    def yuza(self):
        return 0

class Kvadrat(Shakl):
    def __init__(self, a):
        self.a = a
    def yuza(self):
        return self.a * self.a

class Doira(Shakl):
    def __init__(self, r):
        self.r = r
    def yuza(self):
        return 3.14159 * self.r ** 2

shakllar = [Kvadrat(2), Doira(1), Kvadrat(3)]
print(round(sum(s.yuza() for s in shakllar), 2))
```

</details>

### 2. O'rta — Talaba va O'qituvchi
`Odam(ism, yosh)` klassida `tanishtir()` metodi bo'lsin. `Talaba` klassiga `sinf`, `Oqituvchi` klassiga `fan` atributini qo'shing va ularning `tanishtir()` metodlarini `super()` bilan kengaytiring.

<details><summary>Yechim</summary>

```python
class Odam:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh
    def tanishtir(self):
        return f"Men {self.ism}, {self.yosh} yoshdaman"

class Talaba(Odam):
    def __init__(self, ism, yosh, sinf):
        super().__init__(ism, yosh)
        self.sinf = sinf
    def tanishtir(self):
        return super().tanishtir() + f", {self.sinf}-sinfda o'qiyman"

class Oqituvchi(Odam):
    def __init__(self, ism, yosh, fan):
        super().__init__(ism, yosh)
        self.fan = fan
    def tanishtir(self):
        return super().tanishtir() + f", {self.fan} fanidan dars beraman"

print(Talaba("Ali", 15, 9).tanishtir())
print(Oqituvchi("Nodira", 34, "matematika").tanishtir())
```

</details>

### 3. Qiyin — Jamg'arma hisobi
`Hisob` klassida `toldir` va `yech` metodlari bo'lsin. Undan `JamgarmaHisob` klassini meros qilib oling. Unda `foiz` atributi va `foiz_qosh()` metodi bo'lsin, metod balansni foizga oshirsin. Bundan tashqari, `JamgarmaHisob` da `yech` metodi qayta yozilsin: bir martada balansning yarmidan ko'pini yechishga ruxsat berilmasin.

<details><summary>Yechim</summary>

```python
class Hisob:
    def __init__(self, balans=0):
        self.balans = balans
    def toldir(self, s):
        self.balans += s
    def yech(self, s):
        if s <= self.balans:
            self.balans -= s
            return True
        return False

class JamgarmaHisob(Hisob):
    def __init__(self, balans=0, foiz=10):
        super().__init__(balans)
        self.foiz = foiz
    def foiz_qosh(self):
        self.balans += self.balans * self.foiz / 100
    def yech(self, s):
        if s > self.balans / 2:
            return False
        return super().yech(s)

j = JamgarmaHisob(1000, 10)
j.foiz_qosh()
print(j.balans, j.yech(600), j.yech(500), j.balans)
```

</details>
