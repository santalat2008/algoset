---
slug: py-metodlar
title: "Metodlar, __init__ va self"
track: python
module: 12
order: 2
---

# Metodlar, __init__ va self

> **Bu darsda nimani o'rganasiz:** obyekt yaratilayotganda unga boshlang'ich qiymat berishni (`__init__`), `self` nima ekanini va obyektning o'z metodlarini.

## __init__ — konstruktor

**`__init__`** (o'qilishi: "init", *initialize* — boshlash) — obyekt **yaratilayotgan paytda avtomatik** chaqiriladigan maxsus metod. U **konstruktor** deb ham ataladi. Uning vazifasi — obyektga boshlang'ich atributlarni berish.

```python
class Talaba:
    def __init__(self, ism, sinf):
        self.ism = ism
        self.sinf = sinf
        self.baholar = []

t = Talaba("Aziza", "9-A")
print(t.ism, t.sinf, t.baholar)
```

**Natija:**

```text
Aziza 9-A []
```

`Talaba("Aziza", "9-A")` yozilganda:
1. Yangi bo'sh obyekt yaratiladi.
2. `__init__(o'sha_obyekt, "Aziza", "9-A")` avtomatik chaqiriladi.
3. Atributlar o'rnatiladi va tayyor obyekt `t` ga beriladi.

Ikki tomondagi ikkitadan pastki chiziq (`__`) — Python'ning maxsus metodlari belgisi.

## self nima?

**`self`** — "**men o'zim**", ya'ni hozir ishlayotgan **aynan shu obyekt**. Klass bitta, obyektlar esa ko'p. `self` qaysi obyekt haqida gap ketayotganini bildiradi.

- `self.ism = ism` — "**mening** `ism` atributimga berilgan `ism` qiymatini yoz".
- Har bir metodning birinchi parametri `self` bo'ladi.
- Metodni chaqirishda `self` **yozilmaydi**, Python uni o'zi qo'yadi.

## Metodlar — obyektning harakatlari

**Metod** — klass ichida yozilgan funksiya. U obyektning atributlari bilan ishlaydi:

```python
class Talaba:
    def __init__(self, ism):
        self.ism = ism
        self.baholar = []

    def baho_qosh(self, baho):
        self.baholar.append(baho)

    def ortacha(self):
        if not self.baholar:
            return 0
        return sum(self.baholar) / len(self.baholar)

t = Talaba("Bekzod")
t.baho_qosh(5)
t.baho_qosh(4)
t.baho_qosh(5)
print(t.ism, t.baholar, round(t.ortacha(), 2))
```

**Natija:**

```text
Bekzod [5, 4, 5] 4.67
```

`t.baho_qosh(5)` yozuvini Python ichida `Talaba.baho_qosh(t, 5)` deb tushunadi. Shuning uchun `self` ga `t` ning o'zi tushadi.

## Har bir obyekt o'z ma'lumotiga ega

```python
class Hisob:
    def __init__(self, egasi, balans=0):
        self.egasi = egasi
        self.balans = balans

    def toldir(self, summa):
        self.balans += summa

    def yech(self, summa):
        if summa > self.balans:
            print(f"{self.egasi}: mablag' yetarli emas")
            return
        self.balans -= summa

a = Hisob("Ali", 100)
b = Hisob("Vali")
a.toldir(50)
b.toldir(30)
a.yech(120)
b.yech(100)
print(a.egasi, a.balans)
print(b.egasi, b.balans)
```

**Natija:**

```text
Vali: mablag' yetarli emas
Ali 30
Vali 30
```

`a` va `b` bitta klassdan yasalgan, lekin ularning balanslari **alohida**.

## Metod boshqa metodni chaqirishi

> Klass va o'zgaruvchi nomlarida `'` yoki `ʻ` kabi belgilarni ishlatmang, faqat lotin harflari va raqamlardan foydalaning. Shuning uchun quyidagi klass nomi "To'rtburchak" emas, `Turtburchak` deb yozilgan.

```python
class Turtburchak:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def yuza(self):
        return self.a * self.b

    def kvadratmi(self):
        return self.a == self.b

    def tavsif(self):
        tur = "kvadrat" if self.kvadratmi() else "to'rtburchak"
        return f"{self.a}x{self.b} {tur}, yuzasi {self.yuza()}"

print(Turtburchak(3, 4).tavsif())
print(Turtburchak(5, 5).tavsif())
```

**Natija:**

```text
3x4 to'rtburchak, yuzasi 12
5x5 kvadrat, yuzasi 25
```

Bir metod ichidan boshqa metod ham `self.` orqali chaqiriladi.

## Ko'p uchraydigan xatolar

- ❌ Metodda `self` ni unutish: `def yuza():` → chaqirilganda `TypeError: yuza() takes 0 positional arguments but 1 was given`.
- ❌ `self.` ni unutish: `ism = ism` — bunda faqat lokal o'zgaruvchi yaratiladi va atribut saqlanmaydi.
- ❌ `__init__` ni `_init_` yoki `__int__` deb yozish. Bunda konstruktor chaqirilmaydi.
- ❌ Metodni qavssiz chaqirish: `t.ortacha` → metod bajarilmaydi. ✅ `t.ortacha()`.

## Xulosa

- `__init__(self, ...)` — obyekt yaratilganda avtomatik chaqiriladi.
- `self` — joriy obyekt, `self.atribut` — uning ma'lumotlari.
- Metodlar obyektning harakatlari bo'lib, birinchi parametri doim `self`.
- Har bir obyekt o'z atributlariga ega.

## Mashqlar

### 1. Oson — Doira
`Doira` klassini yozing: `__init__(self, r)`, `yuza()` (`3.14159 * r * r`) va `perimetr()` (`2 * 3.14159 * r`) metodlari bo'lsin.

<details><summary>Yechim</summary>

```python
class Doira:
    def __init__(self, r):
        self.r = r

    def yuza(self):
        return 3.14159 * self.r * self.r

    def perimetr(self):
        return 2 * 3.14159 * self.r

d = Doira(2)
print(f"{d.yuza():.2f} {d.perimetr():.2f}")
```

</details>

### 2. O'rta — Savat
`Savat` klassini yozing. Unda `qosh(nomi, narx, soni=1)` metodi mahsulotni ro'yxatga qo'shsin, `jami()` metodi esa umumiy summani qaytarsin.

<details><summary>Yechim</summary>

```python
class Savat:
    def __init__(self):
        self.mahsulotlar = []

    def qosh(self, nomi, narx, soni=1):
        self.mahsulotlar.append((nomi, narx, soni))

    def jami(self):
        return sum(narx * soni for _, narx, soni in self.mahsulotlar)

s = Savat()
s.qosh("non", 3000, 2)
s.qosh("sut", 12000)
print(s.jami())
```

</details>

### 3. Qiyin — Stek klassi
`Stek` klassini yozing. Uning metodlari: `push(x)` — tepaga qo'shadi, `pop()` — tepadagini olib qaytaradi (stek bo'sh bo'lsa `None`), `peek()` — tepadagini o'chirmasdan qaytaradi, `bosh()` — stek bo'shligini tekshiradi, `hajm()` — elementlar soni.

<details><summary>Yechim</summary>

```python
class Stek:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        if self.bosh():
            return None
        return self.items.pop()

    def peek(self):
        return None if self.bosh() else self.items[-1]

    def bosh(self):
        return len(self.items) == 0

    def hajm(self):
        return len(self.items)

s = Stek()
s.push(1)
s.push(2)
print(s.pop(), s.peek(), s.hajm(), s.bosh())
```

</details>
