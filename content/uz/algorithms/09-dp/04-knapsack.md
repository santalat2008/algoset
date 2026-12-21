---
slug: algo-knapsack
title: "Ryukzak masalasi (knapsack)"
track: algorithms
module: 9
order: 4
---

# Ryukzak masalasi (knapsack)

> **Bu darsda nimani o'rganasiz:** DP'ning eng mashhur masalasini — 0/1 ryukzakni, uni xotirani tejab yozishni va undan kelib chiqadigan "qism-to'plam yig'indisi" turidagi masalalarni.

## Masala

Ryukzakka ko'pi bilan `W` kg yuk sig'adi. `n` ta buyum bor, har birining og'irligi `w[i]` va qiymati `v[i]`. Har bir buyumni **butunlay olish** yoki **umuman olmaslik** mumkin (bo'laklab bo'lmaydi, shuning uchun nomi "0/1"). Qiymatlar yig'indisi eng katta bo'lishi kerak.

Greedy darsida ko'rganimizdek, "1 kg narxi eng yuqori buyumdan boshlash" usuli bu yerda **ishlamaydi**:

```text
W = 10, buyumlar: (og'irlik, qiymat) = (6, 30), (5, 20), (5, 20)
Greedy (30/6=5 eng yaxshi): 6 kg → 30, qolgan 4 kg ga hech narsa sig'maydi → jami 30
To'g'ri javob: 5 + 5 → 40
```

## DP yechim

1. **Holat**: `dp[i][c]` — dastlabki `i` ta buyumdan, umumiy og'irligi `c` dan oshmaydigan qilib olish mumkin bo'lgan eng katta qiymat.
2. **O'tish**: `i`-buyum uchun ikki tanlov bor:
   - olmaymiz → `dp[i-1][c]`
   - olamiz (agar sig'sa) → `dp[i-1][c - w[i]] + v[i]`
3. **Boshlang'ich**: `dp[0][c] = 0`.
4. **Javob**: `dp[n][W]`.

```python
def ryukzak(W, buyumlar):
    n = len(buyumlar)
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = buyumlar[i - 1]
        for c in range(W + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)
    return dp[n][W]

print(ryukzak(10, [(6, 30), (5, 20), (5, 20)]))
print(ryukzak(7, [(1, 1), (3, 4), (4, 5), (5, 7)]))
```

**Natija:**

```text
40
9
```

Murakkablik: `O(n · W)` vaqt va xotira.

## Xotirani tejash: bitta qator

`dp[i]` faqat `dp[i-1]` ga bog'liq. Shuning uchun bitta ro'yxat yetarli, lekin og'irlik bo'yicha **teskari** tartibda yurish kerak. Aks holda bitta buyum bir necha marta olinib qoladi.

```python
def ryukzak(W, buyumlar):
    dp = [0] * (W + 1)
    for w, v in buyumlar:
        for c in range(W, w - 1, -1):      # TESKARI!
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[W]

print(ryukzak(7, [(1, 1), (3, 4), (4, 5), (5, 7)]))
```

**Natija:**

```text
9
```

**Nega teskari?** `c` kamayib borganda, `dp[c - w]` hali **eski** (joriy buyum hisobga olinmagan) qiymat bo'lib turadi.

> Agar har bir buyumdan **cheksiz** marta olish mumkin bo'lsa (*cheksiz ryukzak*), sikl **to'g'ri** tartibda yuritiladi. Bu tangalar masalasi bilan bir xil!

## Qism-to'plam yig'indisi

**Masala:** sonlardan bir qismini tanlab, yig'indini aynan `S` ga tenglashtirish mumkinmi? Bu "qiymatsiz" ryukzak masalasi.

```python
def mumkinmi(a, S):
    dp = [False] * (S + 1)
    dp[0] = True
    for x in a:
        for s in range(S, x - 1, -1):
            if dp[s - x]:
                dp[s] = True
    return dp[S]

print(mumkinmi([3, 34, 4, 12, 5, 2], 9))
print(mumkinmi([3, 34, 4, 12, 5, 2], 30))
```

**Natija:**

```text
True
False
```

## Teng yig'indili ikki guruh

**Masala:** sonlarni yig'indilari teng bo'lgan ikki guruhga bo'lish mumkinmi? Bu masala "yig'indisi `jami / 2` bo'lgan qism-to'plam bormi?" degan savolga keltiriladi.

```python
def ikkiga_bol(a):
    jami = sum(a)
    if jami % 2:
        return False
    S = jami // 2
    dp = [False] * (S + 1)
    dp[0] = True
    for x in a:
        for s in range(S, x - 1, -1):
            dp[s] = dp[s] or dp[s - x]
    return dp[S]

print(ikkiga_bol([1, 5, 11, 5]), ikkiga_bol([1, 2, 3, 5]))
```

**Natija:**

```text
True False
```

## Ko'p uchraydigan xatolar

- ❌ Bitta qatorli 0/1 ryukzakda sikl **to'g'ri** tartibda yurilsa, buyumlar qayta-qayta olinadi va javob noto'g'ri chiqadi.
- ❌ `W` juda katta bo'lganda (`10⁹`) `O(n · W)` yechim ishlatish → xotira va vaqt yetmaydi. Bunday hollarda boshqa g'oya kerak (masalan, qiymat bo'yicha DP).
- ❌ Ryukzak masalasini greedy bilan yechish.

## Xulosa

- 0/1 ryukzak: `dp[c] = max(dp[c], dp[c - w] + v)`, `c` teskari tartibda.
- Cheksiz ryukzak: xuddi shu formula, lekin `c` to'g'ri tartibda.
- Qism-to'plam yig'indisi va teng guruhlarga bo'lish — ryukzakning variantlari.
- Murakkablik `O(n · W)`.

## Mashqlar

### 1. Oson — Imtihonga tayyorlanish
`T` soat vaqtingiz bor. Har bir mavzuni o'rganish `t[i]` soat oladi va `b[i]` ball beradi. Eng ko'p necha ball to'plash mumkin? (`T = 10`, mavzular `(3, 5), (4, 6), (5, 8), (2, 3)`.)

<details><summary>Yechim</summary>

```python
T = 10
mavzular = [(3, 5), (4, 6), (5, 8), (2, 3)]
dp = [0] * (T + 1)
for t, b in mavzular:
    for c in range(T, t - 1, -1):
        dp[c] = max(dp[c], dp[c - t] + b)
print(dp[T])
```

</details>

### 2. O'rta — Eng kichik farq
Sonlarni ikki guruhga shunday bo'lingki, yig'indilar farqi eng kichik bo'lsin. Shu farqni toping. `[1, 6, 11, 5]` → `1`.

<details><summary>Maslahat</summary>

Qism-to'plam yig'indilaridan `jami / 2` ga eng yaqin, lekin undan oshmaydigan `s` ni toping. Javob: `jami - 2s`.

</details>

<details><summary>Yechim</summary>

```python
a = [1, 6, 11, 5]
jami = sum(a)
dp = [False] * (jami // 2 + 1)
dp[0] = True
for x in a:
    for s in range(jami // 2, x - 1, -1):
        dp[s] = dp[s] or dp[s - x]
s = max(i for i in range(len(dp)) if dp[i])
print(jami - 2 * s)
```

</details>

### 3. Qiyin — Belgilar bilan maqsad
Sonlar oldiga `+` yoki `-` qo'yib, yig'indini `T` ga tenglashtirish usullari sonini toping. `[1, 1, 1, 1, 1]`, `T = 3` → `5`.

<details><summary>Maslahat</summary>

`P` — plyusli sonlar yig'indisi, `N` — minusli sonlar yig'indisi. `P - N = T` va `P + N = jami`, demak `P = (T + jami) / 2`. Endi masala "yig'indisi `P` bo'lgan qism-to'plamlar soni"ga aylanadi.

</details>

<details><summary>Yechim</summary>

```python
a = [1, 1, 1, 1, 1]
T = 3
jami = sum(a)
if (T + jami) % 2 or abs(T) > jami:
    print(0)
else:
    P = (T + jami) // 2
    dp = [1] + [0] * P
    for x in a:
        for s in range(P, x - 1, -1):
            dp[s] += dp[s - x]
    print(dp[P])
```

</details>
