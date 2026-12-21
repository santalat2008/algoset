---
slug: algo-greedy
title: "Greedy: har qadamda eng yaxshisini tanlash"
track: algorithms
module: 7
order: 1
---

# Greedy: har qadamda eng yaxshisini tanlash

> **Bu darsda nimani o'rganasiz:** ochko'z (greedy) algoritm g'oyasini, u qachon ishlashini va qachon xato berishini hamda klassik greedy masalalarni.

## Nima bu?

**Ochko'z algoritm** (*greedy*) — har bir qadamda **ayni paytdagi eng yaxshi** tanlovni qiladi va keyinchalik unga qaytmaydi. U kelajakni o'ylamaydi, faqat "hozir" nimasi foydali ekaniga qaraydi.

Hayotiy misol: qaytim berish. 87 so'm qaytim berish kerak, tangalar esa 50, 20, 10, 5, 1. Har safar sig'adigan **eng katta** tangani beramiz: 50 → 20 → 10 → 5 → 1 → 1. Jami 6 ta tanga.

```python
def qaytim(summa, tangalar):
    natija = []
    for t in sorted(tangalar, reverse=True):
        while summa >= t:
            summa -= t
            natija.append(t)
    return natija

print(qaytim(87, [1, 5, 10, 20, 50]))
```

**Natija:**

```text
[50, 20, 10, 5, 1, 1]
```

## Diqqat: greedy har doim ham to'g'ri emas!

Tangalar `[1, 3, 4]` va summa `6` bo'lsin:
- Greedy: `4 + 1 + 1` = 3 ta tanga.
- Eng yaxshisi: `3 + 3` = 2 ta tanga!

```python
def qaytim(summa, tangalar):
    natija = []
    for t in sorted(tangalar, reverse=True):
        while summa >= t:
            summa -= t
            natija.append(t)
    return natija

print(qaytim(6, [1, 3, 4]))
```

**Natija:**

```text
[4, 1, 1]
```

Greedy algoritmni ishlatishdan oldin u to'g'ri ekanini **isbotlash** (yoki hech bo'lmasa kichik misollarda to'liq tanlash bilan solishtirib tekshirish) kerak. Greedy ishlamasa, odatda **dinamik dasturlash** kerak bo'ladi (9-bo'lim).

## 1-klassik masala: eng ko'p uchrashuv

Bitta zalda `n` ta tadbir o'tkazilmoqchi. Har birining boshlanish va tugash vaqti bor. Ustma-ust tushmaydigan eng ko'p tadbirni tanlang.

**Greedy qoida:** tadbirlarni **eng erta tugashi** bo'yicha saralang. Har safar oldingisi tugagandan keyin boshlanadigan, eng erta tugaydigan tadbirni oling.

**Nega to'g'ri?** Eng erta tugaydigan tadbirni tanlash keyingi tadbirlar uchun **eng ko'p vaqt** qoldiradi.

```python
def eng_kop_tadbir(tadbirlar):
    tadbirlar.sort(key=lambda t: t[1])     # tugash vaqti bo'yicha
    soni = 0
    oxirgi = float("-inf")
    for bosh, oxir in tadbirlar:
        if bosh >= oxirgi:
            soni += 1
            oxirgi = oxir
    return soni

print(eng_kop_tadbir([(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)]))
```

**Natija:**

```text
4
```

> ❌ Eng **erta boshlanadigan** yoki eng **qisqa** tadbirni tanlash noto'g'ri natija beradi. Buni kichik misollarda sinab ko'ring!

## 2-klassik masala: kasr ryukzak

Ryukzakka `W` kg yuk sig'adi. Har bir mahsulotning og'irligi va narxi bor. Mahsulotni **bo'laklab** olish mumkin (masalan, guruchdan bir qismini). Eng qimmat yukni qanday to'plash mumkin?

**Greedy qoida:** mahsulotlarni **1 kg narxi** bo'yicha kamayish tartibida saralab, ketma-ket olamiz.

```python
def kasr_ryukzak(W, mahsulotlar):      # (og'irlik, narx)
    mahsulotlar.sort(key=lambda m: m[1] / m[0], reverse=True)
    jami = 0
    for w, v in mahsulotlar:
        olamiz = min(w, W)
        jami += v * olamiz / w
        W -= olamiz
        if W == 0:
            break
    return jami

print(kasr_ryukzak(50, [(10, 60), (20, 100), (30, 120)]))
```

**Natija:**

```text
240.0
```

> Mahsulotlarni bo'laklab **bo'lmasa** (0/1 ryukzak), greedy ishlamaydi, DP kerak bo'ladi (9-bo'lim, 4-dars).

## 3-klassik masala: minimal kutish vaqti

`n` ta mijoz va har birining xizmat vaqti berilgan. Bitta kassir bor. Barcha mijozlarning **umumiy kutish vaqtini** minimallashtirish uchun ularga qanday tartibda xizmat ko'rsatish kerak?

**Greedy:** eng **qisqa** xizmat vaqtiga ega mijozdan boshlash kerak.

```python
vaqtlar = sorted([3, 1, 2])
kutish = 0
joriy = 0
for t in vaqtlar:
    kutish += joriy      # bu mijoz oldingilarning hammasini kutdi
    joriy += t
print(kutish)
```

**Natija:**

```text
4
```

Tartib: 1, 2, 3 → kutishlar 0 + 1 + 3 = 4.

## Greedy algoritmni qanday tekshirish mumkin?

1. **Qarama-qarshi misol qidiring**: kichik holatlarni qog'ozda tekshiring.
2. **Almashtirish usulida isbotlang**: "Eng yaxshi yechim greedy tanlovni qilmagan bo'lsin. U holda uni greedy tanlovga almashtirsak, natija yomonlashmaydi."
3. **To'liq tanlash bilan solishtiring**: `n ≤ 8` uchun barcha variantlarni sinab ko'radigan yechim yozing va tasodifiy testlarda natijalarni solishtiring.

## Ko'p uchraydigan xatolar

- ❌ "Intuitiv to'g'ri" deb isbotsiz greedy yozish.
- ❌ Noto'g'ri mezon bo'yicha saralash (tadbirlarni tugash emas, boshlanish vaqti bo'yicha saralash).
- ❌ Greedy ishlamaydigan joyda uni qo'llash (0/1 ryukzak, ixtiyoriy tangalar to'plami).

## Xulosa

- Greedy — har qadamda ayni paytdagi eng yaxshisini tanlaydi.
- Ko'pincha "saralash + bitta o'tish" ko'rinishida bo'ladi: `O(n log n)`.
- Har doim ham to'g'ri emas, shuning uchun isbotlang yoki to'liq tanlash bilan tekshiring.

## Mashqlar

### 1. Oson — Eng ko'p o'yinchoq
`n` ta o'yinchoqning narxlari va `K` so'm pul bor. Eng ko'p nechta o'yinchoq sotib olish mumkin?

<details><summary>Yechim</summary>

```python
narxlar = sorted([1, 12, 5, 111, 200, 1000, 10])
K = 50
soni = 0
for p in narxlar:
    if p > K:
        break
    K -= p
    soni += 1
print(soni)
```

</details>

### 2. O'rta — Nuqtalarni qoplash
To'g'ri chiziqda `n` ta nuqta berilgan. Ularni uzunligi `L` bo'lgan eng kam nechta kesma bilan qoplash mumkin?

<details><summary>Maslahat</summary>

Saralang. Eng chapdagi qoplanmagan nuqtadan boshlab kesma qo'ying va u qoplagan barcha nuqtalarni o'tkazib yuboring.

</details>

<details><summary>Yechim</summary>

```python
x = sorted([1, 2, 3, 7, 8, 15])
L = 3
i = 0
soni = 0
while i < len(x):
    oxir = x[i] + L
    soni += 1
    while i < len(x) and x[i] <= oxir:
        i += 1
print(soni)
```

</details>

### 3. Qiyin — Sakrash o'yini
`a[i]` — `i`-katakdan o'ngga ko'pi bilan nechta katak sakrash mumkinligi. 0-katakdan oxirgi katakka **eng kam** necha sakrashda yetib borish mumkin? (Yetib borish kafolatlangan.)

<details><summary>Maslahat</summary>

BFS kabi "qavatlar" bilan o'ylang: joriy sakrash bilan yetib borish mumkin bo'lgan eng uzoq nuqta qayer? Undan keyingi sakrash bilan-chi?

</details>

<details><summary>Yechim</summary>

```python
a = [2, 3, 1, 1, 4]
sakrash = 0
joriy_chegara = 0
eng_uzoq = 0
for i in range(len(a) - 1):
    eng_uzoq = max(eng_uzoq, i + a[i])
    if i == joriy_chegara:
        sakrash += 1
        joriy_chegara = eng_uzoq
print(sakrash)
```

</details>
