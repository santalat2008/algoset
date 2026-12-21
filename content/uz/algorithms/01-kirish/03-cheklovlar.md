---
slug: algo-cheklovlar
title: "Cheklovlarni o'qish va xotira murakkabligi"
track: algorithms
module: 1
order: 3
---

# Cheklovlarni o'qish va xotira murakkabligi

> **Bu darsda nimani o'rganasiz:** masala cheklovlariga qarab qanday algoritm kerakligini oldindan bilishni va xotira sarfini baholashni.

## Asosiy qoida

Kompyuter 1 soniyada taxminan **10⁸** ta oddiy amal bajaradi (C++ tilida). **Python** esa taxminan **10–50 baravar sekinroq**. Python uchun xavfsiz chegara — soniyasiga taxminan **10⁷** ta amal.

Demak, masala cheklovlariga qarab, qanday murakkablik kerakligini **kod yozishdan oldin** bilish mumkin:

| `n` ning eng katta qiymati | Kerakli murakkablik (Python) | Odatiy g'oya |
|---|---|---|
| `n ≤ 10` | `O(n!)`, `O(2ⁿ · n)` | barcha variantlarni sinash |
| `n ≤ 20` | `O(2ⁿ)` | qism-to'plamlar, backtracking |
| `n ≤ 500` | `O(n³)` | uchta ichma-ich sikl, ba'zi DP'lar |
| `n ≤ 5 000` | `O(n²)` | ikkita ichma-ich sikl |
| `n ≤ 2·10⁵` | `O(n log n)` | saralash, ikkilik qidiruv, heap |
| `n ≤ 10⁶` | `O(n)` | bitta sikl, prefiks yig'indilar |
| `n ≤ 10¹⁸` | `O(log n)` yoki `O(1)` | formula, ikkilik qidiruv, tez daraja |

> Cheklovlar — masala muallifining **maslahati**. `n ≤ 2·10⁵` deb yozilgan bo'lsa, muallif sizdan `O(n²)` emas, `O(n log n)` yoki `O(n)` yechim kutyapti.

## Misol: bitta masala, uch xil cheklov

**Masala:** `n` ta son berilgan. Yig'indisi `k` ga teng bo'lgan ikki son bormi?

- `n ≤ 1000` → barcha juftliklarni sinash `O(n²)` = 10⁶. Bu yetarli ✅
- `n ≤ 2·10⁵` → `O(n²)` = 4·10¹⁰ ❌. Saralash + ikki ko'rsatkich `O(n log n)` yoki to'plam `O(n)` kerak.
- `n ≤ 10⁷` → hatto `O(n log n)` ham Python'da qiyin. To'plam bilan `O(n)` yechim kerak.

To'plam bilan `O(n)` yechim:

**Kiritish:**

```text
5 9
2 7 11 15 1
```

```python
n, k = map(int, input().split())
a = list(map(int, input().split()))
korilgan = set()
topildi = False
for x in a:
    if k - x in korilgan:
        topildi = True
        break
    korilgan.add(x)
print("YES" if topildi else "NO")
```

**Natija:**

```text
YES
```

## Xotira murakkabligi

**Xotira murakkabligi** — algoritm qo'shimcha qancha xotira ishlatishi. U ham Big-O bilan yoziladi.

- Bir nechta o'zgaruvchi → `O(1)` xotira.
- `n` elementli ro'yxat → `O(n)`.
- `n × n` jadval → `O(n²)`.

Odatda xotira chegarasi 256 MB bo'ladi. Python'da bitta butun son ro'yxatda taxminan **8–28 bayt** joy egallaydi. Demak:
- 10⁶ ta sonli ro'yxat → ~30 MB ✅
- 10⁷ ta sonli ro'yxat → ~300 MB ⚠️
- `5000 × 5000` jadval (25·10⁶ element) → juda ko'p ❌

## Sonlarning kattaligi

Python'da `int` cheksiz katta bo'la oladi, shuning uchun to'lib ketish (*overflow*) muammosi yo'q. Boshqa tillarda (C++, Java) esa bu muammo jiddiy. Lekin juda katta sonlar ustidagi amallar **sekinlashadi**. Shuning uchun ko'p masalalarda "javobni `10⁹ + 7` ga bo'lgandagi qoldiqni chiqaring" deyiladi (8-bo'limda ko'ramiz).

## Ko'p uchraydigan xatolar

- ❌ Cheklovlarni o'qimasdan kod yozish.
- ❌ `n ≤ 10⁵` bo'lganda `O(n²)` yechim "balki o'tib ketar" deb umid qilish. 10¹⁰ ta amal hech qachon o'tmaydi.
- ❌ Teskari xato: `n ≤ 100` bo'lsa ham murakkab algoritm yozishga urinish. Oddiy yechim yetarli bo'lsa, uni yozing!

## Xulosa

- Python'da soniyasiga ~10⁷ ta amal bajariladi.
- Cheklovga qarab kerakli murakkablikni aniqlang: `2·10⁵` → `O(n log n)`, `10⁶` → `O(n)`, `5000` → `O(n²)`.
- Xotirani ham baholang: `n²` hajmli jadval tez orada chegaradan oshib ketadi.

## Mashqlar

### 1. Oson — Murakkablikni tanlang
Quyidagi cheklovlar uchun qaysi murakkablik yetarli: `n ≤ 15`, `n ≤ 3000`, `n ≤ 10⁶`?

<details><summary>Yechim</summary>

`n ≤ 15` → `O(2ⁿ)` (~32 000) yoki hatto `O(2ⁿ · n)`. `n ≤ 3000` → `O(n²)` (~9·10⁶). `n ≤ 10⁶` → `O(n)` yoki ehtiyotkorlik bilan `O(n log n)`.

</details>

### 2. O'rta — Takrorlanuvchilar
`n ≤ 2·10⁵` ta son berilgan. Ular orasida takrorlanuvchi bormi? `O(n²)` va `O(n)` yechimlarni yozing va qaysi biri o'tishini ayting.

<details><summary>Yechim</summary>

`O(n²)` (barcha juftliklarni solishtirish) 4·10¹⁰ amal talab qiladi, shuning uchun o'tmaydi. `O(n)` yechim:

```python
n = int(input())
a = list(map(int, input().split()))
print("YES" if len(set(a)) < n else "NO")
```

</details>

### 3. Qiyin — Xotirani baholang
`n ≤ 10⁵` bo'lgan graf masalasi uchun `n × n` qo'shnilik jadvalini yaratish mumkinmi? Taxminan qancha xotira kerak bo'ladi?

<details><summary>Yechim</summary>

`10⁵ × 10⁵ = 10¹⁰` ta element. Har biri kamida 8 bayt bo'lsa, ~80 GB xotira kerak bo'ladi. Bu mumkin emas ❌. Bunday hollarda **qo'shnilik ro'yxati** ishlatiladi (10-bo'limda ko'ramiz). U faqat mavjud qirralarni saqlaydi.

</details>
