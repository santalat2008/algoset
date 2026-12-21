---
slug: py-klass-obyekt
title: "Klass va obyekt"
track: python
module: 12
order: 1
---

# Klass va obyekt

> **Bu darsda nimani o'rganasiz:** obyektga yo'naltirilgan dasturlash (OOP) nima ekanini, klass va obyekt tushunchalarini hamda atributlarni.

## Nima bu?

Hozirgacha ma'lumotlar (o'zgaruvchilar) va amallar (funksiyalar) alohida-alohida edi. Haqiqiy dunyoda esa narsalarning **xususiyatlari** ham, **harakatlari** ham bo'ladi:

- **Mashina**: xususiyatlari — rangi, markasi, tezligi; harakatlari — yurish, to'xtash, signal berish.
- **Talaba**: xususiyatlari — ismi, sinfi, baholari; harakatlari — o'qish, imtihon topshirish.

**OOP** (*Object-Oriented Programming*, obyektga yo'naltirilgan dasturlash) — ma'lumot va amallarni bitta "narsa" ichida birlashtirish usuli.

- **Klass** (*class*) — **chizma** yoki **qolip**. Masalan, "Mashina" chizmasi: har bir mashinaning rangi va markasi bo'ladi.
- **Obyekt** (*object*) — shu chizma asosida yasalgan **aniq narsa**: "qizil Nexia", "oq Malibu".

Bitta chizmadan istalgancha obyekt yasash mumkin.

> Aslida siz OOP'dan allaqachon foydalanib kelyapsiz: `"salom".upper()` — bu `str` klassining obyekti va uning metodi. `[1, 2].append(3)` — bu `list` klassining obyekti.

## Birinchi klass

```python
class Mashina:
    pass

m1 = Mashina()
m2 = Mashina()
print(type(m1))
print(m1 is m2)
```

**Natija:**

```text
<class '__main__.Mashina'>
False
```

- `class Mashina:` — klass yaratish. Klass nomlari an'anaga ko'ra **bosh harf** bilan yoziladi.
- `pass` — "hech narsa qilma" (hozircha klass bo'sh).
- `Mashina()` — klassdan **yangi obyekt** yasash.
- `m1` va `m2` — ikki xil obyekt (`is` — "aynan bitta obyektmi?" degan savol).

## Atributlar — obyektning xususiyatlari

**Atribut** — obyektga tegishli o'zgaruvchi. U nuqta orqali yoziladi: `obyekt.atribut`.

```python
class Mashina:
    pass

m = Mashina()
m.rang = "qizil"
m.marka = "Nexia"
m.tezlik = 0
print(m.marka, m.rang, m.tezlik)
```

**Natija:**

```text
Nexia qizil 0
```

Bu usul ishlaydi, lekin noqulay: har bir obyekt uchun atributlarni qo'lda yozib chiqish kerak va biror atributni unutib qo'yish oson. Keyingi darsda **`__init__`** yordamida buni avtomatlashtiramiz.

## Klass atributi — hamma obyektlar uchun umumiy

Klass ichida to'g'ridan-to'g'ri yozilgan o'zgaruvchi **barcha** obyektlar uchun umumiy bo'ladi:

```python
class Mashina:
    gildiraklar = 4

a = Mashina()
b = Mashina()
print(a.gildiraklar, b.gildiraklar, Mashina.gildiraklar)
```

**Natija:**

```text
4 4 4
```

## Nima uchun OOP kerak?

- **Tartib**: katta dasturda ma'lumot va unga tegishli amallar bitta joyda turadi.
- **Qayta ishlatish**: bitta klassdan minglab obyekt yasash mumkin.
- **Haqiqiy dunyoni modellashtirish**: o'yinlar (qahramon, dushman), do'kon (mahsulot, savat), maktab (o'quvchi, sinf).

Olimpiada masalalarida OOP kam ishlatiladi, lekin dasturchilik ishida u har kuni kerak bo'ladi.

## Ko'p uchraydigan xatolar

- ❌ `m = Mashina` (qavssiz) — bunda obyekt yaratilmaydi, `m` klassning o'zi bo'lib qoladi. ✅ `m = Mashina()`.
- ❌ Mavjud bo'lmagan atributni o'qish: `m.yil` → `AttributeError: 'Mashina' object has no attribute 'yil'`.
- ❌ Klass va obyektni chalkashtirish. Klass — chizma, obyekt — undan yasalgan narsa.

## Xulosa

- Klass — qolip, obyekt — undan yasalgan nusxa.
- `class Nom:` — klass yaratish, `Nom()` — obyekt yaratish.
- `obyekt.atribut` — obyektga tegishli ma'lumot.
- Klass atributi barcha obyektlar uchun umumiy.

## Mashqlar

### 1. Oson — Kitob
`Kitob` klassini yarating. Ikkita obyekt yasab, ularning `nomi` va `muallif` atributlarini belgilang va chiqaring.

<details><summary>Yechim</summary>

```python
class Kitob:
    pass

k1 = Kitob()
k1.nomi = "O'tkan kunlar"
k1.muallif = "Abdulla Qodiriy"
k2 = Kitob()
k2.nomi = "Kecha va kunduz"
k2.muallif = "Cho'lpon"
print(k1.nomi, "-", k1.muallif)
print(k2.nomi, "-", k2.muallif)
```

</details>

### 2. O'rta — Umumiy hisoblagich
`Talaba` klassida `maktab = "1-maktab"` klass atributini yarating. Ikkita obyekt yasab, ikkalasining maktabini chiqaring. Keyin `Talaba.maktab` ni o'zgartirib, ikkalasini qayta chiqaring.

<details><summary>Yechim</summary>

```python
class Talaba:
    maktab = "1-maktab"

a = Talaba()
b = Talaba()
print(a.maktab, b.maktab)
Talaba.maktab = "Prezident maktabi"
print(a.maktab, b.maktab)
```

</details>

### 3. Qiyin — Obyektlar ro'yxati
`Mahsulot` klassini yarating. Uchta mahsulot obyektini (`nomi`, `narx`) yasab, ularni ro'yxatga joylang. Eng qimmat mahsulot nomini `max(..., key=lambda m: m.narx)` bilan toping.

<details><summary>Yechim</summary>

```python
class Mahsulot:
    pass

mahsulotlar = []
for nomi, narx in [("non", 3000), ("go'sht", 90000), ("sut", 12000)]:
    m = Mahsulot()
    m.nomi = nomi
    m.narx = narx
    mahsulotlar.append(m)
print(max(mahsulotlar, key=lambda m: m.narx).nomi)
```

</details>
