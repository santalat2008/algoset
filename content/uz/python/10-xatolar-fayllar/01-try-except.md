---
slug: py-try-except
title: "try / except — xatolarni ushlash"
track: python
module: 10
order: 1
---

# try / except — xatolarni ushlash

> **Bu darsda nimani o'rganasiz:** dastur xato tufayli "yiqilib" qolmasligi uchun xatolarni ushlab, ularni to'g'ri qayta ishlashni.

## Nima bu?

Oldingi darslarda xato yuz berganda dastur **to'xtab qolishini** ko'rdik. Masalan, foydalanuvchi son o'rniga "salom" deb yozsa, `int("salom")` **`ValueError`** beradi.

**Istisno** (*exception*) — dastur ishlayotgan vaqtda yuz bergan xato. **`try / except`** — bunday xatoni **ushlab olib**, dasturni to'xtatmasdan boshqa ish qilish imkonini beradi.

```python
try:
    x = int("salom")
    print("Bu qator bajarilmaydi")
except ValueError:
    print("Bu son emas!")
print("Dastur davom etmoqda")
```

**Natija:**

```text
Bu son emas!
Dastur davom etmoqda
```

Qanday ishlaydi:
1. `try` blokidagi kod bajariladi.
2. Xato yuz bersa, `try` ning qolgan qismi **tashlab ketiladi** va mos `except` blokiga o'tiladi.
3. Xato bo'lmasa, `except` bloki umuman bajarilmaydi.

## Bir nechta xato turini ushlash

```python
def bol(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Nolga bo'lib bo'lmaydi"
    except TypeError:
        return "Faqat sonlarni bo'lish mumkin"

print(bol(10, 2))
print(bol(10, 0))
print(bol(10, "a"))
```

**Natija:**

```text
5.0
Nolga bo'lib bo'lmaydi
Faqat sonlarni bo'lish mumkin
```

## Xato xabarini olish

```python
try:
    a = [1, 2, 3]
    print(a[10])
except IndexError as e:
    print("Xato:", e)
```

**Natija:**

```text
Xato: list index out of range
```

`as e` — xato obyektini `e` o'zgaruvchisiga saqlaydi. Uni chiqarsangiz, xato matni ko'rinadi.

## else va finally

- **`else`** — `try` da xato **bo'lmagan** holatdagina bajariladi.
- **`finally`** — xato bo'lsa ham, bo'lmasa ham **har doim** bajariladi (masalan, faylni yopish yoki ishni yakunlash uchun).

```python
for qiymat in ["42", "abc"]:
    try:
        n = int(qiymat)
    except ValueError:
        print(qiymat, "-> son emas")
    else:
        print(qiymat, "-> son:", n)
    finally:
        print("tekshiruv tugadi")
```

**Natija:**

```text
42 -> son: 42
tekshiruv tugadi
abc -> son emas
tekshiruv tugadi
```

## To'g'ri son kiritilguncha so'rash

```python
kiritishlar = ["o'n", "-", "10"]   # foydalanuvchi yozgan qiymatlar
for k in kiritishlar:
    try:
        n = int(k)
        print("Rahmat! Siz", n, "kiritdingiz")
        break
    except ValueError:
        print(f"'{k}' son emas, qaytadan kiriting")
```

**Natija:**

```text
'o'n' son emas, qaytadan kiriting
'-' son emas, qaytadan kiriting
Rahmat! Siz 10 kiritdingiz
```

Haqiqiy dasturda `kiritishlar` o'rniga `while True:` va `input()` ishlatiladi.

## raise — o'zingiz xato yaratish

Ba'zan **o'zingiz** xato "otishingiz" (yaratishingiz) kerak bo'ladi:

```python
def yosh_tekshir(yosh):
    if yosh < 0:
        raise ValueError("Yosh manfiy bo'la olmaydi")
    return yosh

try:
    yosh_tekshir(-5)
except ValueError as e:
    print("Xato:", e)
```

**Natija:**

```text
Xato: Yosh manfiy bo'la olmaydi
```

## Ko'p uchraydigan xatolar

- ❌ Hamma xatoni "yutib yuborish":

```text
try:
    ...
except:
    pass
```

Bunday kod haqiqiy xatolarni (masalan, o'zgaruvchi nomidagi xatoni) ham yashirib qo'yadi va keyin muammoni topish juda qiyin bo'ladi. ✅ Aniq xato turini yozing: `except ValueError:`.
- ❌ `try` ichiga juda ko'p kod yozish. ✅ Faqat xato berishi mumkin bo'lgan qatorlarni o'rang.
- ❌ Olimpiada masalalarida `try/except` bilan xatoni "yashirish". Bu masalani yechmaydi, xatoning sababini topish kerak.

## Xulosa

- `try:` — xato berishi mumkin bo'lgan kod, `except Tur:` — xato yuz berganda nima qilish kerakligi.
- `as e` — xato matnini olish uchun.
- `else` — xato bo'lmaganda, `finally` — har doim bajariladi.
- `raise` — o'zingiz xato yaratish uchun.
- Doim aniq xato turini ushlang.

## Mashqlar

### 1. Oson — Xavfsiz bo'lish
Ikki son berilgan. `a / b` ni chiqaring, `b = 0` bo'lsa esa `cheksiz` chiqaring. `if` dan emas, `try/except` dan foydalaning.

<details><summary>Yechim</summary>

```python
a, b = map(int, input().split())
try:
    print(a / b)
except ZeroDivisionError:
    print("cheksiz")
```

</details>

### 2. O'rta — Faqat sonlarni yig'ish
Bo'sh joy bilan ajratilgan qiymatlar berilgan (masalan, `5 abc 3 7x 2`). Ulardan faqat butun songa aylanadiganlarini qo'shib chiqing (`10`).

<details><summary>Yechim</summary>

```python
s = 0
for q in input().split():
    try:
        s += int(q)
    except ValueError:
        pass
print(s)
```

> Bu yerda `pass` ("hech narsa qilma") ishlatildi, lekin aniq xato turi (`ValueError`) ko'rsatilgan.

</details>

### 3. Qiyin — Bank hisobi
`yech(balans, summa)` funksiyasini yozing. `summa <= 0` bo'lsa, `ValueError("Summa musbat bo'lishi kerak")` xatosini otsin. `summa > balans` bo'lsa, `ValueError("Mablag' yetarli emas")` xatosini otsin. Aks holda yangi balansni qaytarsin. Funksiyani uch xil holat uchun sinab ko'ring.

<details><summary>Yechim</summary>

```python
def yech(balans, summa):
    if summa <= 0:
        raise ValueError("Summa musbat bo'lishi kerak")
    if summa > balans:
        raise ValueError("Mablag' yetarli emas")
    return balans - summa

for s in [30, -5, 500]:
    try:
        print(yech(100, s))
    except ValueError as e:
        print("Xato:", e)
```

</details>
