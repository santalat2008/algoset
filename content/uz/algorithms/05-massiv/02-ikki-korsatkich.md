---
slug: algo-ikki-korsatkich
title: "Ikki ko'rsatkich (two pointers)"
track: algorithms
module: 5
order: 2
---

# Ikki ko'rsatkich (two pointers)

> **Bu darsda nimani o'rganasiz:** ikki indeks yordamida ro'yxatni bir marta aylanib chiqib, `O(n²)` yechimni `O(n)` ga tushirishni.

## G'oya

**Ko'rsatkich** — ro'yxatdagi biror o'rinni ko'rsatib turadigan indeks. **Ikki ko'rsatkich** usulida ikkita indeks bir vaqtda harakatlanadi. Ular hech qachon **orqaga qaytmaydi**, shuning uchun ikkalasi jami `O(n)` qadam bosadi.

Ikki xil asosiy ko'rinishi bor:
1. **Qarama-qarshi tomonlardan** — biri boshdan, biri oxirdan, bir-biriga qarab yuradi.
2. **Bir yo'nalishda** — ikkalasi chapdan o'ngga yuradi, biri tezroq, biri sekinroq.

## 1. Qarama-qarshi tomonlardan: yig'indisi k bo'lgan juftlik

**Saralangan** ro'yxatda yig'indisi `k` bo'lgan ikki elementni topish:

```python
def juftlik(a, k):
    i, j = 0, len(a) - 1
    while i < j:
        s = a[i] + a[j]
        if s == k:
            return a[i], a[j]
        elif s < k:
            i += 1          # yig'indi kichik → chapdagini kattaroq songa almashtiramiz
        else:
            j -= 1          # yig'indi katta → o'ngdagini kichikroq songa almashtiramiz
    return None

print(juftlik([1, 3, 4, 6, 8, 11], 10))
print(juftlik([1, 2, 3], 100))
```

**Natija:**

```text
(4, 6)
None
```

**Nega to'g'ri?** Agar `a[i] + a[j] < k` bo'lsa, `a[i]` ni **hech qaysi** qolgan element bilan juftlab `k` ga yetib bo'lmaydi, chunki `a[j]` ulardan eng kattasi. Shuning uchun `a[i]` ni xotirjam tashlab yuboramiz. Teskari holat ham xuddi shunday.

Murakkablik: `O(n)` (saralash bilan birga `O(n log n)`).

## Palindrom tekshirish

```python
def palindrommi(s):
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            return False
        i += 1
        j -= 1
    return True

print(palindrommi("qazaq"), palindrommi("salom"))
```

**Natija:**

```text
True False
```

## 2. Bir yo'nalishda: takrorlarni olib tashlash

Saralangan ro'yxatdan takrorlarni **joyida** olib tashlash. `yoz` — keyingi noyob element yoziladigan joy, `i` — hozir ko'rilayotgan element:

```python
a = [1, 1, 2, 2, 2, 3, 5, 5]
yoz = 1
for i in range(1, len(a)):
    if a[i] != a[yoz - 1]:
        a[yoz] = a[i]
        yoz += 1
print(a[:yoz])
```

**Natija:**

```text
[1, 2, 3, 5]
```

## 3. Ikki saralangan ro'yxatni birlashtirish

Buni merge sort darsida ko'rgansiz: har bir ro'yxatda bittadan ko'rsatkich bo'ladi. Bu ham ikki ko'rsatkich usuli.

## Klassik masala: eng ko'p suv sig'adigan idish

`n` ta vertikal chiziq berilgan, `a[i]` — ularning balandliklari. Ikkita chiziqni tanlab, ular orasiga suv quyiladi. Eng ko'p qancha suv sig'adi? Suv miqdori: `min(a[i], a[j]) · (j - i)`.

```python
def idish(a):
    i, j = 0, len(a) - 1
    eng = 0
    while i < j:
        eng = max(eng, min(a[i], a[j]) * (j - i))
        if a[i] < a[j]:
            i += 1          # pastroq devorni almashtiramiz
        else:
            j -= 1
    return eng

print(idish([1, 8, 6, 2, 5, 4, 8, 3, 7]))
```

**Natija:**

```text
49
```

**Nega pastroq devor siljitiladi?** Suv miqdori pastroq devorga bog'liq. Balandroq devorni siljitsak, kenglik kamayadi, balandlik esa baribir oshmaydi. Shuning uchun natija faqat yomonlashishi mumkin.

## Ko'p uchraydigan xatolar

- ❌ Saralanmagan ro'yxatda "qarama-qarshi tomonlardan" usulini qo'llash.
- ❌ `while i <= j` va `while i < j` ni chalkashtirish. Bitta elementni o'zi bilan juftlash mumkinmi? Shartni o'qing.
- ❌ Ko'rsatkichni hech qachon siljitmaslik natijasida cheksiz sikl.

## Xulosa

- Ikki ko'rsatkich hech qachon orqaga qaytmaydi, shuning uchun jami `O(n)` qadam bo'ladi.
- Qarama-qarshi tomonlardan: saralangan ro'yxatda juftliklar, palindromlar, idish masalasi.
- Bir yo'nalishda: joyida filtrlash, birlashtirish.
- Har safar o'zingizga savol bering: **qaysi ko'rsatkichni siljitish xavfsiz va nega?**

## Mashqlar

### 1. Oson — Kvadratlar saralangan holda
Saralangan ro'yxat berilgan (manfiy sonlar ham bor). Elementlar kvadratlarini saralangan holda `O(n)` vaqtda qaytaring. `[-4, -1, 0, 3, 10]` → `[0, 1, 9, 16, 100]`.

<details><summary>Maslahat</summary>

Eng katta kvadrat chetlardan birida turadi. Ro'yxatni oxiridan boshlab to'ldiring.

</details>

<details><summary>Yechim</summary>

```python
a = [-4, -1, 0, 3, 10]
n = len(a)
r = [0] * n
i, j = 0, n - 1
for k in range(n - 1, -1, -1):
    if abs(a[i]) > abs(a[j]):
        r[k] = a[i] ** 2; i += 1
    else:
        r[k] = a[j] ** 2; j -= 1
print(r)
```

</details>

### 2. O'rta — Uchliklar
Ro'yxatda yig'indisi `0` bo'lgan barcha **har xil** uchliklarni toping. `[-1, 0, 1, 2, -1, -4]` → `[-1, -1, 2]`, `[-1, 0, 1]`.

<details><summary>Maslahat</summary>

Saralang. Har bir `i` uchun qolgan qismda yig'indisi `-a[i]` bo'lgan juftlikni ikki ko'rsatkich bilan qidiring. Takrorlarni o'tkazib yuboring. Jami `O(n²)`.

</details>

<details><summary>Yechim</summary>

```python
a = sorted([-1, 0, 1, 2, -1, -4])
n = len(a)
natija = []
for i in range(n - 2):
    if i > 0 and a[i] == a[i - 1]:
        continue
    l, r = i + 1, n - 1
    while l < r:
        s = a[i] + a[l] + a[r]
        if s == 0:
            natija.append([a[i], a[l], a[r]])
            while l < r and a[l] == a[l + 1]:
                l += 1
            l += 1
            r -= 1
        elif s < 0:
            l += 1
        else:
            r -= 1
print(natija)
```

</details>

### 3. Qiyin — Qayiqlar
Har bir qayiqqa ko'pi bilan **ikki** kishi sig'adi va ularning umumiy og'irligi `L` dan oshmasligi kerak. `n` kishining og'irliklari berilgan. Eng kam nechta qayiq kerak?

<details><summary>Maslahat</summary>

Saralang. Eng og'ir odamni eng yengil odam bilan birga qo'yishga harakat qiling. Sig'masa, og'ir odam yolg'iz ketadi.

</details>

<details><summary>Yechim</summary>

```python
w = sorted([3, 5, 3, 4])
L = 5
i, j = 0, len(w) - 1
qayiq = 0
while i <= j:
    if w[i] + w[j] <= L:
        i += 1
    j -= 1
    qayiq += 1
print(qayiq)
```

</details>
