---
slug: py-satrlar-asoslari
title: "Satrlar (matnlar) bilan tanishuv"
track: python
module: 2
order: 3
---

# Satrlar (matnlar) bilan tanishuv

> **Bu darsda nimani o'rganasiz:** satr nima ekanini, satrlarni qo'shish va ko'paytirishni, satr uzunligini topishni va maxsus belgilarni.

## Nima bu?

**Satr** (inglizcha *string*, Python'da turi `str`) — tirnoq ichida yozilgan **matn**. Satr bitta harf, so'z, gap yoki umuman bo'sh bo'lishi mumkin.

```python
ism = "Malika"
shahar = 'Samarqand'
bosh = ""
print(ism, shahar)
print(type(ism))
```

**Natija:**

```text
Malika Samarqand
<class 'str'>
```

`""` — **bo'sh satr**: ichida birorta ham belgi yo'q.

## Nima uchun kerak?

Ismlar, xabarlar, parollar, javoblar — foydalanuvchi bilan bog'liq deyarli hamma narsa matn ko'rinishida bo'ladi.

## Satrlarni qo'shish (birlashtirish)

Satrlarga qo'llangan `+` belgisi ularni **ketma-ket ulaydi**. Bu amal *konkatenatsiya* deyiladi.

```python
ism = "Ali"
salom = "Salom, " + ism + "!"
print(salom)
```

**Natija:**

```text
Salom, Ali!
```

E'tibor bering: `+` o'zidan bo'sh joy qo'shmaydi. Bo'sh joy kerak bo'lsa, uni o'zingiz yozasiz (`"Salom, "` ichidagi bo'sh joy kabi).

## Satrni ko'paytirish

`satr * son` satrni shuncha marta takrorlaydi:

```python
print("ha" * 3)
print("-" * 20)
```

**Natija:**

```text
hahaha
--------------------
```

## Uzunlik: len()

`len()` satrdagi **belgilar sonini** qaytaradi. Bo'sh joy va tinish belgilari ham belgi hisoblanadi.

```python
print(len("Python"))
print(len("Salom dunyo"))
print(len(""))
```

**Natija:**

```text
6
11
0
```

## "5" va 5 — boshqa-boshqa narsalar

```python
print("5" + "5")
print(5 + 5)
```

**Natija:**

```text
55
10
```

`"5"` — matn (belgi), `5` esa son. Matnlar qo'shilganda ulanadi, sonlar qo'shilganda esa hisoblanadi.

Matn va sonni to'g'ridan-to'g'ri qo'shib bo'lmaydi:

```python
yosh = 15
# print("Yoshim " + yosh)   ← TypeError beradi
print("Yoshim " + str(yosh))
print("Yoshim", yosh)
```

**Natija:**

```text
Yoshim 15
Yoshim 15
```

`str(yosh)` — sonni satrga aylantiradi. Yoki `print` ichida vergul ishlatish mumkin.

## Maxsus belgilar

Satr ichida `\` (teskari chiziq) belgisi bilan maxsus belgilar yoziladi:

- `\n` — yangi qatorga o'tish
- `\t` — tabulyatsiya (katta bo'sh joy)
- `\"` yoki `\'` — satr ichida tirnoq
- `\\` — teskari chiziqning o'zi

```python
print("Birinchi\nIkkinchi")
print("Ism:\tVali")
print("U \"Salom\" dedi")
```

**Natija:**

```text
Birinchi
Ikkinchi
Ism:	Vali
U "Salom" dedi
```

## Ko'p qatorli satr

Uchta tirnoq `"""..."""` ichida matnni bir necha qatorga yozish mumkin:

```python
matn = """Birinchi qator
Ikkinchi qator"""
print(matn)
```

**Natija:**

```text
Birinchi qator
Ikkinchi qator
```

## Ko'p uchraydigan xatolar

- ❌ `"Yosh: " + 15` → `TypeError`. ✅ `"Yosh: " + str(15)`.
- ❌ Tirnoq ichida tirnoq: `'Men o'qiyman'`. Bunda satr `o` dan keyin tugab qoladi. ✅ `"Men o'qiyman"`.
- ❌ `len` ni so'zlar soni deb o'ylash. `len("salom dunyo")` → `11`, ya'ni belgilar soni, so'zlar soni emas.

## Xulosa

- Satr — tirnoq ichidagi matn, turi `str`.
- `+` satrlarni ulaydi, `*` takrorlaydi.
- `len()` belgilar sonini beradi.
- Son va satrni birlashtirish uchun `str()` dan foydalaning.
- `\n` yangi qator, `\t` tabulyatsiya.

## Mashqlar

### 1. Oson — To'liq ism
`ism = "Dilnoza"` va `familiya = "Karimova"` berilgan. `Dilnoza Karimova` ni chiqaring, so'ng to'liq ismning uzunligini chiqaring.

<details><summary>Yechim</summary>

```python
ism = "Dilnoza"
familiya = "Karimova"
toliq = ism + " " + familiya
print(toliq)
print(len(toliq))
```

</details>

### 2. O'rta — Ramka
`soz = "Python"` uchun, so'z uzunligiga moslashgan holda, quyidagi ramkani chiqaring:

```text
**********
* Python *
**********
```

<details><summary>Maslahat</summary>

Yuqori qatordagi yulduzchalar soni `len(soz) + 4` ga teng.

</details>

<details><summary>Yechim</summary>

```python
soz = "Python"
print("*" * (len(soz) + 4))
print("* " + soz + " *")
print("*" * (len(soz) + 4))
```

</details>

### 3. Qiyin — Bitta print bilan
Faqat **bitta** `print` va `\n` dan foydalanib, uch qatorga `1`, `22`, `333` ni chiqaring. Bunda `"2" * 2` kabi takrorlashdan foydalaning.

<details><summary>Yechim</summary>

```python
print("1" + "\n" + "2" * 2 + "\n" + "3" * 3)
```

</details>
