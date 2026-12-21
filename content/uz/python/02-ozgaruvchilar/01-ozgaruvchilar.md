---
slug: py-ozgaruvchilar
title: "O'zgaruvchilar"
track: python
module: 2
order: 1
---

# O'zgaruvchilar

> **Bu darsda nimani o'rganasiz:** o'zgaruvchi nima ekanini, unga qanday qiymat berishni, qiymatini qanday o'zgartirishni va o'zgaruvchilarga qanday nom qo'yishni.

## Nima bu?

**O'zgaruvchi** — ichida biror qiymat saqlanadigan, nomi yozilgan **quti**. Qutining ustiga yorliq yopishtirdik deylik: `yosh`. Ichiga `15` sonini soldik. Endi "yosh" desak, qutidagi qiymat — `15` tushuniladi.

Python'da shunday yoziladi:

```python
yosh = 15
print(yosh)
```

**Natija:**

```text
15
```

Bu yerda `=` belgisi **tenglik emas**, balki **"qiymat berish"** (*assignment*) amali. `yosh = 15` qatorini shunday o'qing: *"`yosh` qutisiga 15 ni sol"*.

## Nima uchun kerak?

- Qiymatni bir marta yozib, keyin uni ko'p joyda ishlatish uchun.
- Dastur davomida qiymatni o'zgartirib borish uchun (masalan, o'yindagi ochkolar).
- Kodni tushunarli qilish uchun: `narx * soni` yozuvi `5000 * 3` dan ancha tushunarli.

## Qiymatni o'zgartirish

O'zgaruvchiga yangi qiymat bersangiz, eski qiymat **o'chib ketadi**:

```python
ochko = 10
print(ochko)
ochko = 25
print(ochko)
```

**Natija:**

```text
10
25
```

O'zgaruvchining yangi qiymatini **uning eski qiymatidan** hisoblash ham mumkin:

```python
ochko = 10
ochko = ochko + 5
print(ochko)
```

**Natija:**

```text
15
```

`ochko = ochko + 5` qatori: *"`ochko`ning hozirgi qiymatini ol, unga 5 qo'sh va natijani yana `ochko`ga sol"*.

Buni qisqaroq ham yozish mumkin: `ochko += 5`. Xuddi shunday `-=`, `*=`, `/=` ham bor.

```python
pul = 100
pul -= 30
pul *= 2
print(pul)
```

**Natija:**

```text
140
```

## Bir o'zgaruvchidan ikkinchisiga

```python
a = 7
b = a
a = 100
print(a, b)
```

**Natija:**

```text
100 7
```

`b = a` qatori bajarilgan paytda `a` ning qiymati, ya'ni 7, `b` ga **nusxalandi**. Keyinchalik `a` o'zgargani `b` ga ta'sir qilmadi.

## Bir qatorda bir nechta qiymat berish

```python
x, y = 3, 8
print(x, y)
x, y = y, x   # qiymatlarni almashtirish
print(x, y)
```

**Natija:**

```text
3 8
8 3
```

`x, y = y, x` — Python'ning qulay usuli. U ikki o'zgaruvchining qiymatlarini o'rnini almashtiradi.

## O'zgaruvchiga nom berish qoidalari

Majburiy qoidalar:
- Nomda faqat **lotin harflari**, **raqamlar** va **pastki chiziq** `_` bo'lishi mumkin.
- Nom **raqam bilan boshlanmaydi**: `1son` ❌, `son1` ✅.
- Nomda **bo'sh joy bo'lmaydi**: `mening yoshim` ❌, `mening_yoshim` ✅.
- Python'ning maxsus so'zlari (`if`, `for`, `while`, `print` va boshqalar) nom sifatida ishlatilmaydi.
- `Yosh` va `yosh` — **ikki xil** o'zgaruvchi.

Yaxshi odatlar:
- Nom **ma'noli** bo'lsin: `x` emas, `narx`.
- So'zlarni pastki chiziq bilan ajrating: `talabalar_soni`.

## Ko'p uchraydigan xatolar

- ❌ `15 = yosh` → ✅ `yosh = 15`. Chap tomonda doim o'zgaruvchi turadi.
- ❌ Qiymat bermasdan ishlatish:

```python
print(baho)
```

Natija: `NameError: name 'baho' is not defined`. Avval `baho = 5` kabi qiymat berish kerak.
- ❌ Nomni har xil yozish: `Narx = 5`, keyin `print(narx)`. Bu ham `NameError` beradi.

## Chegaraviy holatlar

- O'zgaruvchi istalgan turdagi qiymatni saqlay oladi. Bir xil nomga avval son, keyin matn berish mumkin, lekin bunday qilish chalkashlikka olib keladi.

## Xulosa

- O'zgaruvchi — nomlangan quti, `=` esa "qiymat berish" degani.
- Yangi qiymat berilsa, eski qiymat yo'qoladi.
- `+=`, `-=`, `*=` — qisqa yozuvlar.
- Nomlar ma'noli bo'lsin, raqam bilan boshlanmasin va ichida bo'sh joy bo'lmasin.

## Mashqlar

### 1. Oson — Mahsulot
`nomi` o'zgaruvchisiga `"olma"`, `narxi` o'zgaruvchisiga `5000` qiymatini bering va ikkalasini bitta `print` bilan chiqaring.

<details><summary>Yechim</summary>

```python
nomi = "olma"
narxi = 5000
print(nomi, narxi)
```

</details>

### 2. O'rta — Natijani toping
Kompyuterda ishga tushirmasdan, qog'ozda hisoblang: dastur nima chiqaradi?

```text
a = 4
b = a * 2
a = a + b
b -= 1
print(a, b)
```

<details><summary>Maslahat</summary>

Har bir qatordan keyin `a` va `b` qiymatlarini jadvalga yozib boring.

</details>

<details><summary>Yechim</summary>

`a=4`, keyin `b=8`, keyin `a=12`, keyin `b=7`. Javob: `12 7`.

</details>

### 3. Qiyin — Uch o'zgaruvchini aylantirish
`a, b, c = 1, 2, 3` berilgan. Shunday qilingki, natijada `a=2`, `b=3`, `c=1` bo'lsin. Buni avval bir qatorda, keyin esa yordamchi `t` o'zgaruvchisi bilan qiling.

<details><summary>Maslahat</summary>

Yordamchi o'zgaruvchi bilan qilganda: avval `a` ning qiymatini `t` ga saqlab qo'ying.

</details>

<details><summary>Yechim</summary>

```python
a, b, c = 1, 2, 3
a, b, c = b, c, a
print(a, b, c)

a, b, c = 1, 2, 3
t = a
a = b
b = c
c = t
print(a, b, c)
```

</details>
