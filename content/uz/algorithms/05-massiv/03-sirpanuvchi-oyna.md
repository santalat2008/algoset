---
slug: algo-sirpanuvchi-oyna
title: "Sirpanuvchi oyna (sliding window)"
track: algorithms
module: 5
order: 3
---

# Sirpanuvchi oyna (sliding window)

> **Bu darsda nimani o'rganasiz:** ketma-ket elementlardan iborat "oyna"ni ro'yxat bo'ylab surib, qism-massivlarga oid masalalarni `O(n)` vaqtda yechishni.

## Nima bu?

**Oyna** — ro'yxatning ketma-ket elementlaridan iborat qismi, ya'ni `[chap, o'ng]` oralig'i. **Sirpanuvchi oyna** usulida bu oyna ro'yxat bo'ylab suriladi. Har safar oynaning hammasini qayta hisoblamaymiz: faqat **kirgan** va **chiqqan** elementlarni hisobga olamiz.

Ikki turi bor:
1. **Qat'iy o'lchamli oyna** — uzunligi doim `k`.
2. **O'zgaruvchan o'lchamli oyna** — shartga qarab kengayadi va qisqaradi.

## 1. Qat'iy o'lchamli oyna

**Masala:** uzunligi `k` bo'lgan ketma-ket qismlarning eng katta yig'indisi.

Har bir oyna uchun `sum()` hisoblansa, `O(n · k)` bo'ladi. Buning o'rniga oyna o'ngga bir qadam surilganda: **yangi elementni qo'shamiz va chiqib ketganini ayiramiz**.

```python
def eng_katta_oyna(a, k):
    s = sum(a[:k])
    eng = s
    for i in range(k, len(a)):
        s += a[i] - a[i - k]     # a[i] kirdi, a[i-k] chiqdi
        eng = max(eng, s)
    return eng

print(eng_katta_oyna([2, 1, 5, 1, 3, 2], 3))
```

**Natija:**

```text
9
```

Oynalar: `[2,1,5]=8`, `[1,5,1]=7`, `[5,1,3]=9`, `[1,3,2]=6`.

## 2. O'zgaruvchan o'lchamli oyna

**Shablon:** o'ng chegara har qadamda bittaga suriladi. Oyna shartni buzsa, chap chegara shart qayta bajarilguncha suriladi.

```text
chap = 0
for ong in range(n):
    a[ong] ni oynaga qo'sh
    while oyna shartni buzsa:
        a[chap] ni oynadan chiqar
        chap += 1
    javobni yangila (oyna: chap..ong)
```

Har bir element oynaga **bir marta kiradi** va **bir marta chiqadi**, shuning uchun jami `O(n)`.

**Masala:** yig'indisi `S` dan oshmaydigan eng uzun qism-massiv (barcha sonlar musbat).

```python
def eng_uzun(a, S):
    chap = 0
    s = 0
    eng = 0
    for ong in range(len(a)):
        s += a[ong]
        while s > S:
            s -= a[chap]
            chap += 1
        eng = max(eng, ong - chap + 1)
    return eng

print(eng_uzun([1, 2, 1, 0, 1, 1, 0], 4))
print(eng_uzun([3, 1, 2, 7, 4, 2, 1, 1, 5], 8))
```

**Natija:**

```text
5
4
```

## Klassik masala: takrorlanmaydigan eng uzun qism-satr

`"abcabcbb"` → `"abc"`, uzunligi 3. Oynada har bir harf ko'pi bilan bir marta bo'lishi kerak.

```python
def takrorsiz(s):
    oynada = set()
    chap = 0
    eng = 0
    for ong in range(len(s)):
        while s[ong] in oynada:
            oynada.remove(s[chap])
            chap += 1
        oynada.add(s[ong])
        eng = max(eng, ong - chap + 1)
    return eng

print(takrorsiz("abcabcbb"), takrorsiz("bbbbb"), takrorsiz("pwwkew"))
```

**Natija:**

```text
3 1 3
```

## Oynadagi eng katta element (deque bilan)

**Masala:** uzunligi `k` bo'lgan har bir oyna uchun eng katta elementni toping.

**G'oya:** `deque` da indekslarni shunday saqlaymizki, ularga mos qiymatlar **kamayish** tartibida bo'lsin. Yangi element kelganda, undan kichik elementlar oxiridan olib tashlanadi, chunki ular endi hech qachon maksimum bo'la olmaydi.

```python
from collections import deque

def oyna_maks(a, k):
    q = deque()       # indekslar
    natija = []
    for i, x in enumerate(a):
        while q and a[q[-1]] <= x:
            q.pop()
        q.append(i)
        if q[0] <= i - k:       # oynadan chiqib ketgan
            q.popleft()
        if i >= k - 1:
            natija.append(a[q[0]])
    return natija

print(oyna_maks([1, 3, -1, -3, 5, 3, 6, 7], 3))
```

**Natija:**

```text
[3, 3, 5, 5, 6, 7]
```

Bu **monoton navbat** deyiladi. Murakkabligi `O(n)`.

## Ko'p uchraydigan xatolar

- ❌ Manfiy sonlar bo'lganda "yig'indi `S` dan oshmasin" shabloni ishlamaydi, chunki chap chegarani surish yig'indini kamaytirishi kafolatlanmaydi. Bunday hollarda prefiks yig'indi va lug'atdan foydalaning.
- ❌ Oyna uzunligini `ong - chap` deb hisoblash. To'g'risi: `ong - chap + 1`.
- ❌ Oynadan chiqqan elementni sanoqdan/to'plamdan olib tashlashni unutish.

## Xulosa

- Qat'iy oyna: `s += a[i] - a[i - k]`.
- O'zgaruvchan oyna: o'ngni kengaytir, shart buzilsa chapni qisqartir. Jami `O(n)`.
- Monoton deque — oynadagi maksimum yoki minimumni `O(n)` vaqtda beradi.

## Mashqlar

### 1. Oson — O'rtacha
Uzunligi `k` bo'lgan barcha oynalarning o'rtachalarini chiqaring (2 xona aniqlikda).

<details><summary>Yechim</summary>

```python
a = [1, 3, 2, 6, -1, 4, 1, 8, 2]
k = 5
s = sum(a[:k])
natija = [s / k]
for i in range(k, len(a)):
    s += a[i] - a[i - k]
    natija.append(s / k)
print(*(f"{x:.2f}" for x in natija))
```

</details>

### 2. O'rta — Eng qisqa qism-massiv
Musbat sonlar va `S` berilgan. Yig'indisi **kamida** `S` bo'lgan eng qisqa qism-massiv uzunligini toping (bo'lmasa `0`).

<details><summary>Yechim</summary>

```python
a = [2, 3, 1, 2, 4, 3]
S = 7
chap = s = 0
eng = float("inf")
for ong in range(len(a)):
    s += a[ong]
    while s >= S:
        eng = min(eng, ong - chap + 1)
        s -= a[chap]
        chap += 1
print(0 if eng == float("inf") else eng)
```

</details>

### 3. Qiyin — Ko'pi bilan k xil harf
Satr va `k` berilgan. Ko'pi bilan `k` ta **har xil** harfdan iborat eng uzun qism-satr uzunligini toping.

<details><summary>Maslahat</summary>

Oynadagi harflarni lug'atda sanang. `len(lugat) > k` bo'lsa, chapni suring. Sanog'i 0 ga tushgan harfni lug'atdan o'chiring.

</details>

<details><summary>Yechim</summary>

```python
from collections import defaultdict
s = "eceba"
k = 2
c = defaultdict(int)
chap = eng = 0
for ong, h in enumerate(s):
    c[h] += 1
    while len(c) > k:
        c[s[chap]] -= 1
        if c[s[chap]] == 0:
            del c[s[chap]]
        chap += 1
    eng = max(eng, ong - chap + 1)
print(eng)
```

</details>
