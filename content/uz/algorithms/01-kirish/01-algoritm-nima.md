---
slug: algo-algoritm-nima
title: "Algoritm nima va masalani qanday yechish kerak"
track: algorithms
module: 1
order: 1
---

# Algoritm nima va masalani qanday yechish kerak

> **Bu darsda nimani o'rganasiz:** algoritm nima ekanini, olimpiada masalasining tuzilishini va har qanday masalani yechishda qo'llaniladigan 6 qadamli usulni.

## Algoritm nima?

**Algoritm** — masalani yechish uchun **aniq, cheklangan va tartiblangan** qadamlar ketma-ketligi.

Yaxshi algoritmning xususiyatlari:
1. **To'g'ri** — barcha mumkin bo'lgan kiritishlar uchun to'g'ri javob beradi.
2. **Tugaydi** — cheksiz ishlamaydi.
3. **Samarali** — vaqt va xotirani tejab ishlatadi.

Python yo'nalishida siz **tilni** o'rgandingiz, ya'ni kompyuterga qanday gapirishni. Endi **nima deyish kerakligini**, ya'ni masalani **tez** va **to'g'ri** yechadigan g'oyalarni o'rganamiz.

## Bitta masala — ikki xil algoritm

**Masala:** 1 dan `n` gacha bo'lgan sonlar yig'indisini toping.

**1-algoritm** — hammasini birma-bir qo'shish:

```python
def yigindi1(n):
    s = 0
    for i in range(1, n + 1):
        s += i
    return s

print(yigindi1(100))
```

**Natija:**

```text
5050
```

**2-algoritm** — Gauss formulasi: `n · (n + 1) / 2`.

```python
def yigindi2(n):
    return n * (n + 1) // 2

print(yigindi2(100))
print(yigindi2(10 ** 18))
```

**Natija:**

```text
5050
500000000000000000500000000000000000
```

Ikkalasi ham to'g'ri ishlaydi. Lekin `n = 10¹⁸` bo'lsa, birinchi algoritm **minglab yil** ishlaydi, ikkinchisi esa natijani bir zumda beradi. **Algoritmning tezligi** — bu yo'nalishning asosiy mavzusi.

## Olimpiada masalasining tuzilishi

Har bir masala odatda quyidagi qismlardan iborat:

1. **Shart** (*statement*) — nima qilish kerakligi.
2. **Kiritish formati** (*input*) — ma'lumot qanday ko'rinishda beriladi.
3. **Chiqarish formati** (*output*) — javob qanday ko'rinishda chiqarilishi kerak.
4. **Cheklovlar** (*constraints*) — masalan, `1 ≤ n ≤ 2·10⁵`. Bu **eng muhim** qism, chunki u qanday tezlikdagi algoritm kerakligini aytadi (keyingi ikki darsda ko'ramiz).
5. **Misollar** (*examples*) — kiritish va kutilgan javob.
6. **Vaqt va xotira chegarasi** — masalan, 1 soniya va 256 MB.

## Javob turlari (verdiktlar)

| Verdikt | Ma'nosi | Odatiy sabab |
|---|---|---|
| **AC** (*Accepted*) | Qabul qilindi ✅ | — |
| **WA** (*Wrong Answer*) | Noto'g'ri javob | Mantiqiy xato, chegaraviy holat |
| **TLE** (*Time Limit Exceeded*) | Vaqt chegarasidan oshdi | Algoritm juda sekin |
| **RE** (*Runtime Error*) | Ish vaqtidagi xato | Indeks xatosi, nolga bo'lish |
| **MLE** (*Memory Limit Exceeded*) | Xotira chegarasidan oshdi | Juda katta ro'yxatlar |

## Masala yechishning 6 qadami

**1. Shartni ikki marta o'qing.** Har bir so'z muhim. Nima beriladi? Nima topilishi kerak?

**2. Misolni qo'lda yeching.** Qog'oz va ruchka oling. Misoldagi javob qanday chiqqanini o'zingiz hisoblab ko'ring. Agar qo'lda yecha olmasangiz, kod ham yoza olmaysiz.

**3. Eng oddiy (sekin) yechimni o'ylab toping.** Bunday yechim ko'pincha **"to'liq tanlash"** (*brute force*) deyiladi, ya'ni barcha variantlarni sinab chiqish. Hatto u sekin bo'lsa ham, g'oya to'g'ri ekanini tekshirish uchun foydali.

**4. Cheklovlarga qarang va tezligini baholang.** Bu yechim vaqt chegarasiga sig'adimi? Sig'masa, tezroq g'oya qidiring.

**5. Kodni yozing.** Toza yozing va o'zgaruvchilarga ma'noli nomlar bering.

**6. Sinab ko'ring.** Misollarni tekshiring. Keyin **chegaraviy holatlarni** ham sinab ko'ring: `n = 1`, hamma elementlar bir xil, manfiy sonlar, eng katta qiymatlar.

## Misol: qadamlarni qo'llash

**Masala:** `n` ta son berilgan. Ulardan ikkitasini tanlab, ayirmasining eng katta qiymatini toping.

1. **Shart:** `a[i] - a[j]` ning eng katta qiymati kerak.
2. **Qo'lda:** `[3, 9, 1, 5]` → eng kattasi `9 - 1 = 8`.
3. **Oddiy yechim:** barcha juftliklarni sinash. Bunda `n · n` ta tekshiruv bo'ladi.
4. **Baholash:** `n = 2·10⁵` bo'lsa, `4·10¹⁰` ta tekshiruv kerak. Bu juda sekin. G'oya: eng katta ayirma = **eng katta son − eng kichik son**!
5. **Kod:**

**Kiritish:**

```text
4
3 9 1 5
```

```python
n = int(input())
a = list(map(int, input().split()))
print(max(a) - min(a))
```

**Natija:**

```text
8
```

6. **Sinash:** `n = 1` bo'lsa nima bo'ladi? Javob `0`, chunki bitta sonni o'zidan ayirdik. Shart bunga ruxsat beradimi? Shartni qayta o'qish kerak.

## Ko'p uchraydigan xatolar

- ❌ Shartni yarim o'qib, darhol kod yozishga o'tish.
- ❌ Misollar o'tdi, demak hammasi to'g'ri deb o'ylash. Misollar odatda oson bo'ladi, haqiqiy testlar esa ancha qiyin.
- ❌ Cheklovlarga qaramaslik: to'g'ri, lekin sekin yechim TLE oladi.

## Xulosa

- Algoritm — to'g'ri, tugaydigan va samarali qadamlar ketma-ketligi.
- Bitta masalani har xil tezlikda yechish mumkin.
- Masalani yechish tartibi: shart → qo'lda yechish → oddiy yechim → tezlikni baholash → kod → sinash.

## Mashqlar

### 1. Oson — Juft sonlar yig'indisi (formula bilan)
`n` berilgan (`n ≤ 10¹⁸`). 1 dan `n` gacha bo'lgan juft sonlar yig'indisini sikl ishlatmasdan toping.

<details><summary>Maslahat</summary>

Juft sonlar: `2, 4, ..., 2k`, bunda `k = n // 2`. Ularning yig'indisi `2 · (1 + 2 + ... + k)` ga teng.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
k = n // 2
print(k * (k + 1))
```

</details>

### 2. O'rta — Eng katta ko'paytma
`n` ta butun son berilgan (manfiylari ham bo'lishi mumkin). Ikkita sonning eng katta ko'paytmasini toping.

<details><summary>Maslahat</summary>

Ikki manfiy sonning ko'paytmasi musbat bo'ladi! Saralang va ikki variantni solishtiring: eng katta ikkitasi va eng kichik ikkitasi.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
a = sorted(map(int, input().split()))
print(max(a[0] * a[1], a[-1] * a[-2]))
```

</details>

### 3. Qiyin — Yetishmayotgan son
1 dan `n` gacha bo'lgan sonlardan bittasi yo'qolgan va qolgan `n - 1` tasi aralash holda berilgan. Yo'qolgan sonni toping. Yechim tez bo'lishi va qo'shimcha ro'yxat yaratmasligi kerak.

<details><summary>Maslahat</summary>

Barcha sonlar yig'indisini formula bilan hisoblang va undan berilgan sonlar yig'indisini ayiring.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
a = list(map(int, input().split()))
print(n * (n + 1) // 2 - sum(a))
```

</details>
