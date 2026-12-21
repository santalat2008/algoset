---
slug: py-while
title: "while sikli"
track: python
module: 4
order: 1
---

# while sikli

> **Bu darsda nimani o'rganasiz:** kodni shart rost bo'lib turguncha qayta-qayta bajarishni, hisoblagich va yig'indi tushunchalarini hamda cheksiz sikldan qochishni.

## Nima bu?

**Sikl** (inglizcha *loop*) — bir xil ishni **ko'p marta takrorlash**. Ekranga 1 dan 100 gacha sonlarni chiqarish uchun 100 ta `print` yozish o'rniga, bitta sikl yozamiz.

**`while`** — "**toki** shart rost ekan, takrorla" degani:

```python
i = 1
while i <= 5:
    print(i)
    i += 1
print("Tugadi")
```

**Natija:**

```text
1
2
3
4
5
Tugadi
```

## Qanday ishlaydi?

1. Shart tekshiriladi: `i <= 5`?
2. Agar `True` bo'lsa, blok bajariladi va 1-qadamga qaytiladi.
3. Agar `False` bo'lsa, sikl tugaydi va dastur sikldan keyingi qatorga o'tadi.

Siklning har bir aylanishi **iteratsiya** deyiladi. Yuqoridagi misolda 5 ta iteratsiya bo'ldi.

| Iteratsiya | `i` | `i <= 5` | chiqdi |
|---|---|---|---|
| 1 | 1 | True | 1 |
| 2 | 2 | True | 2 |
| ... | ... | ... | ... |
| 5 | 5 | True | 5 |
| — | 6 | **False** | sikl tugadi |

## Hisoblagich va yig'indi

**Yig'indi** (akkumulyator) — sikl davomida qiymat qo'shib boriladigan o'zgaruvchi. U sikldan **oldin** `0` qilib olinadi.

1 dan `n` gacha bo'lgan sonlar yig'indisi:

**Kiritish:**

```text
10
```

```python
n = int(input())
s = 0
i = 1
while i <= n:
    s += i
    i += 1
print(s)
```

**Natija:**

```text
55
```

## Raqamlar bilan ishlash

`while` sikli son raqamlarini birma-bir "ajratib olish" uchun juda qulay:

**Kiritish:**

```text
4096
```

```python
n = int(input())
yigindi = 0
soni = 0
while n > 0:
    yigindi += n % 10   # oxirgi raqamni qo'shamiz
    n //= 10            # oxirgi raqamni olib tashlaymiz
    soni += 1
print(soni, yigindi)
```

**Natija:**

```text
4 19
```

Har bir aylanishda: `4096 → 409 → 40 → 4 → 0`. `n` nolga teng bo'lganda sikl to'xtaydi.

## Oldindan nechta takrorlanishi noma'lum bo'lganda

`while` ayniqsa takrorlanishlar soni **oldindan noma'lum** bo'lganda kerak. Masalan, 1000 so'm 10% dan o'sib borsa, necha yilda 2000 dan oshadi?

```python
pul = 1000
yil = 0
while pul <= 2000:
    pul = pul * 1.1
    yil += 1
print(yil)
```

**Natija:**

```text
8
```

## Cheksiz sikl — ehtiyot bo'ling!

Agar shart **hech qachon** `False` bo'lmasa, sikl abadiy davom etadi:

```text
i = 1
while i <= 5:
    print(i)
    # i += 1 unutildi!
```

Bu dastur `1` ni cheksiz chiqarib turaveradi. To'xtatish uchun terminalda **Ctrl + C** ni bosing. Algo Set'da esa bunday kod **"Vaqt chegarasidan oshdi"** (*Time Limit Exceeded*) xatosini oladi.

✅ Har doim tekshiring: sikl ichida shartdagi o'zgaruvchi o'zgaryaptimi va u oxir-oqibat shartni `False` ga aylantiradimi?

## Ko'p uchraydigan xatolar

- ❌ Yig'indini sikl **ichida** nolga tenglash: har aylanishda u qaytadan 0 bo'lib qoladi. ✅ `s = 0` ni sikldan **oldin** yozing.
- ❌ `print` ni sikl ichida qoldirish. Bunda natija har aylanishda chiqadi, bir marta emas. Chekinishga qarang.
- ❌ `<` va `<=` ni chalkashtirish natijasida bitta ortiq yoki bitta kam aylanish. Bu xato "**birga xato**" (*off-by-one*) deyiladi. Kichik misolda qo'lda tekshirib ko'ring.

## Chegaraviy holatlar

- `n = 0` bo'lsa, raqamlarni sanash dasturi `0` chiqaradi, aslida esa 0 sonida 1 ta raqam bor. Bunday holatni alohida tekshiring.
- Shart boshidanoq `False` bo'lsa, sikl **bir marta ham** bajarilmaydi.

## Xulosa

- `while shart:` — shart rost ekan, blok takrorlanadi.
- Shartdagi o'zgaruvchi sikl ichida o'zgarishi shart, aks holda sikl cheksiz bo'ladi.
- Yig'indi va hisoblagich sikldan oldin `0` qilib olinadi.
- `n % 10` va `n //= 10` — raqamlarni ajratishning klassik usuli.

## Mashqlar

### 1. Oson — Teskari sanash
`n` berilgan. `n` dan 1 gacha bo'lgan sonlarni har birini alohida qatorga chiqaring.

<details><summary>Yechim</summary>

```python
n = int(input())
while n >= 1:
    print(n)
    n -= 1
```

</details>

### 2. O'rta — Faktorial
`n` berilgan (`0 ≤ n ≤ 20`). `n! = 1 · 2 · ... · n` ni hisoblang. Eslatma: `0! = 1`.

<details><summary>Maslahat</summary>

Ko'paytma uchun boshlang'ich qiymat `0` emas, `1` bo'ladi.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
f = 1
i = 2
while i <= n:
    f *= i
    i += 1
print(f)
```

</details>

### 3. Qiyin — Sonni teskari aylantirish
Musbat butun son `n` berilgan. Uni teskari tartibda chiqaring (`1230` → `321`). Satrlardan foydalanmang.

<details><summary>Maslahat</summary>

Yangi son `r = 0` dan boshlanadi. Har qadamda `r = r * 10 + n % 10`.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
r = 0
while n > 0:
    r = r * 10 + n % 10
    n //= 10
print(r)
```

</details>
