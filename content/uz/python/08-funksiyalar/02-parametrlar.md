---
slug: py-parametrlar
title: "Parametrlar turlari"
track: python
module: 8
order: 2
---

# Parametrlar turlari

> **Bu darsda nimani o'rganasiz:** standart qiymatli parametrlarni, argumentlarni nomi bilan berishni va istalgancha argument qabul qiladigan funksiyalarni (`*args`).

## Standart (default) qiymat

Parametrga **oldindan qiymat** berib qo'yish mumkin. Agar chaqirishda u berilmasa, ana shu qiymat ishlatiladi:

```python
def salom(ism, salomlashuv="Salom"):
    print(f"{salomlashuv}, {ism}!")

salom("Ali")
salom("Ali", "Assalomu alaykum")
```

**Natija:**

```text
Salom, Ali!
Assalomu alaykum, Ali!
```

Siz bunday parametrlarni allaqachon ko'rgansiz: `print(..., sep=" ", end="\n")` da `sep` va `end` standart qiymatli parametrlar.

> Qoida: standart qiymatli parametrlar **oxirida** turadi. `def f(a=1, b):` yozuvi `SyntaxError` beradi.

## Pozitsion va kalit so'zli argumentlar

- **Pozitsion argument** — tartib bo'yicha beriladi: birinchi qiymat birinchi parametrga, ikkinchisi ikkinchisiga.
- **Kalit so'zli argument** — parametr **nomi** bilan beriladi. Bunda tartib muhim emas.

```python
def tanishtir(ism, yosh, shahar):
    print(f"{ism}, {yosh} yosh, {shahar}")

tanishtir("Laylo", 15, "Buxoro")
tanishtir(shahar="Xiva", ism="Bekzod", yosh=17)
tanishtir("Dilnoza", shahar="Nukus", yosh=16)
```

**Natija:**

```text
Laylo, 15 yosh, Buxoro
Bekzod, 17 yosh, Xiva
Dilnoza, 16 yosh, Nukus
```

Kalit so'zli argumentlar kodni **tushunarliroq** qiladi: `hisobla(narx=5000, soni=3)` yozuvi `hisobla(5000, 3)` dan ancha aniq.

## *args — istalgancha argument

Ba'zan funksiyaga nechta argument berilishi oldindan noma'lum bo'ladi. Shunda parametr nomi oldiga **yulduzcha** `*` qo'yiladi. Barcha argumentlar **tuple** ga yig'iladi:

```python
def yigindi(*sonlar):
    print(sonlar)
    return sum(sonlar)

print(yigindi(1, 2))
print(yigindi(5, 10, 15, 20))
```

**Natija:**

```text
(1, 2)
3
(5, 10, 15, 20)
50
```

`args` (*arguments*) degan nom an'anaga ko'ra ishlatiladi, lekin istalgan nomni berish mumkin.

## **kwargs — istalgancha kalit so'zli argument (tanishuv uchun)

Ikki yulduzcha `**` esa kalit so'zli argumentlarni **lug'atga** yig'adi:

```python
def profil(**malumot):
    for k, v in malumot.items():
        print(f"{k}: {v}")

profil(ism="Ali", yosh=15, sinf="9-A")
```

**Natija:**

```text
ism: Ali
yosh: 15
sinf: 9-A
```

## Xavfli tuzoq: o'zgaruvchan standart qiymat

```python
def qosh(x, royxat=[]):
    royxat.append(x)
    return royxat

print(qosh(1))
print(qosh(2))
```

**Natija:**

```text
[1]
[1, 2]
```

Ikkinchi chaqiruvda `[2]` kutilgan edi! Standart qiymat (`[]`) funksiya yaratilganda **bir marta** hosil qilinadi va keyingi barcha chaqiruvlarda **o'sha bitta ro'yxat** ishlatiladi.

✅ To'g'ri usul:

```python
def qosh(x, royxat=None):
    if royxat is None:
        royxat = []
    royxat.append(x)
    return royxat

print(qosh(1))
print(qosh(2))
```

**Natija:**

```text
[1]
[2]
```

## Ko'p uchraydigan xatolar

- ❌ Standart qiymatli parametrni majburiy parametrdan oldin yozish → `SyntaxError`.
- ❌ Kalit so'zli argumentdan keyin pozitsion argument yozish: `f(a=1, 2)` → `SyntaxError`.
- ❌ Ro'yxat yoki lug'atni standart qiymat qilish. ✅ `None` dan foydalaning.
- ❌ Argumentlar sonini noto'g'ri berish → `TypeError: ... missing 1 required positional argument`.

## Xulosa

- `def f(a, b=10):` — `b` standart qiymatga ega.
- `f(b=5, a=1)` — kalit so'zli argumentlarda tartib muhim emas.
- `*args` → tuple, `**kwargs` → lug'at.
- Standart qiymat sifatida `[]` yoki `{}` ishlatmang, uning o'rniga `None` yozing.

## Mashqlar

### 1. Oson — Daraja
`daraja(x, n=2)` funksiyasini yozing: u `x` ning `n`-darajasini qaytarsin. `daraja(5)` → `25`, `daraja(2, 10)` → `1024`.

<details><summary>Yechim</summary>

```python
def daraja(x, n=2):
    return x ** n

print(daraja(5), daraja(2, 10))
```

</details>

### 2. O'rta — O'rtacha
`ortacha(*sonlar)` funksiyasini yozing: u istalgancha sonning o'rtachasini qaytarsin, son berilmasa `0` qaytarsin.

<details><summary>Yechim</summary>

```python
def ortacha(*sonlar):
    if len(sonlar) == 0:
        return 0
    return sum(sonlar) / len(sonlar)

print(ortacha(2, 4, 9), ortacha())
```

</details>

### 3. Qiyin — Chiroyli chiqarish
`chiqar(*sozlar, ajratuvchi=" ", katta=False)` funksiyasini yozing. U so'zlarni ajratuvchi bilan ulab qaytarsin, `katta=True` bo'lsa esa natijani katta harflarda qaytarsin.

<details><summary>Yechim</summary>

```python
def chiqar(*sozlar, ajratuvchi=" ", katta=False):
    natija = ajratuvchi.join(sozlar)
    if katta:
        natija = natija.upper()
    return natija

print(chiqar("men", "python", "sevaman"))
print(chiqar("a", "b", "c", ajratuvchi="-", katta=True))
```

</details>
