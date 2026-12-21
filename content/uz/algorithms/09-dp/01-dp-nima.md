---
slug: algo-dp-nima
title: "DP nima? Eslab qolish (memoization)"
track: algorithms
module: 9
order: 1
---

# DP nima? Eslab qolish (memoization)

> **Bu darsda nimani o'rganasiz:** dinamik dasturlash g'oyasini, takroriy hisoblarni yo'qotishni va DP yozishning ikki usulini (yuqoridan pastga va pastdan yuqoriga).

## Muammo: bir xil ishni qayta-qayta qilish

Rekursiya darsida Fibonachchi sonlarini hisoblagan edik:

```python
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

`fib(5)` ni hisoblash daraxti:

```text
                fib(5)
             /         \
         fib(4)        fib(3)
        /     \        /    \
    fib(3)  fib(2)  fib(2) fib(1)
    /   \
 fib(2) fib(1)
```

`fib(3)` 2 marta, `fib(2)` 3 marta hisoblandi. `n = 40` bo'lganda chaqiruvlar soni yuz millionlarga yetadi!

## G'oya: hisoblaganingni eslab qol

**Dinamik dasturlash** (DP, *dynamic programming*) — masalani **kichik qism-masalalarga** bo'lish va har bir qism-masalani **faqat bir marta** yechib, uning javobini **eslab qolish**.

DP ishlashi uchun ikki shart kerak:
1. **Optimal tuzilma**: katta masalaning javobi kichikroq masalalarning javoblaridan yasaladi.
2. **Ustma-ust tushuvchi qism-masalalar**: bir xil qism-masala ko'p marta uchraydi.

## 1-usul: yuqoridan pastga (memoization)

Oddiy rekursiya yoziladi, lekin javoblar **lug'atda** saqlanadi:

```python
memo = {}
def fib(n):
    if n < 2:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]

print(fib(90))
```

**Natija:**

```text
2880067194370816120
```

Yoki `@lru_cache` bilan (13-bo'limdagi dekoratorlar darsini eslang):

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(90))
```

**Natija:**

```text
2880067194370816120
```

Har bir `fib(k)` faqat bir marta hisoblanadi → `O(n)`.

## 2-usul: pastdan yuqoriga (tabulation)

Rekursiyasiz, **jadvalni** kichik qiymatlardan boshlab to'ldiramiz:

```python
def fib(n):
    dp = [0] * (n + 1)
    if n >= 1:
        dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]

print(fib(90))
```

**Natija:**

```text
2880067194370816120
```

Afzalliklari: rekursiya chuqurligi muammosi yo'q va odatda tezroq ishlaydi. Faqat oxirgi ikki qiymat kerak bo'lgani uchun xotirani `O(1)` gacha kamaytirish ham mumkin:

```python
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

print(fib(90))
```

**Natija:**

```text
2880067194370816120
```

## DP masalasini yechishning 4 qadami

1. **Holat**: `dp[i]` nimani bildiradi? Buni **aniq so'zlar** bilan yozing. Masalan: "`dp[i]` — `i`-zinaga chiqish usullari soni".
2. **O'tish**: `dp[i]` qanday qilib kichikroq holatlardan hisoblanadi? (*rekurrent formula*)
3. **Boshlang'ich qiymatlar**: eng kichik holatlarning javoblari.
4. **Javob**: jadvalning qaysi katagida turadi?

## Misol: zinapoya

`n` ta pog'onali zinapoya. Har qadamda 1 yoki 2 pog'ona ko'tarilish mumkin. Tepaga necha xil usulda chiqish mumkin?

1. **Holat**: `dp[i]` — `i`-pog'onaga chiqish usullari soni.
2. **O'tish**: `i`-pog'onaga yoki `i-1` dan, yoki `i-2` dan kelinadi → `dp[i] = dp[i-1] + dp[i-2]`.
3. **Boshlang'ich**: `dp[0] = 1` (hech qayerga bormaslik ham bitta usul), `dp[1] = 1`.
4. **Javob**: `dp[n]`.

```python
def zinapoya(n):
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        dp[i] = dp[i - 1] + (dp[i - 2] if i >= 2 else 0)
    return dp[n]

print([zinapoya(i) for i in range(1, 8)])
```

**Natija:**

```text
[1, 2, 3, 5, 8, 13, 21]
```

## Ko'p uchraydigan xatolar

- ❌ Holatni aniq aniqlamasdan formula yozishga urinish. Avval `dp[i]` nimani bildirishini so'z bilan yozing!
- ❌ Boshlang'ich qiymatlarni noto'g'ri berish (`dp[0] = 0` yoki `1`?). Kichik misolda qo'lda tekshiring.
- ❌ Memoizationda lug'atni funksiya ichida yaratish → u har chaqiruvda yangidan bo'sh bo'lib qoladi.
- ❌ Chuqur rekursiv memoization → `RecursionError`. Pastdan yuqoriga usulidan foydalaning.

## Xulosa

- DP = qism-masalalar + javoblarni eslab qolish.
- Yuqoridan pastga: rekursiya + memo (`@lru_cache`). Pastdan yuqoriga: jadval va sikl.
- 4 qadam: holat → o'tish → boshlang'ich qiymatlar → javob.

## Mashqlar

### 1. Oson — Tribonachchi
`T(0) = 0, T(1) = 1, T(2) = 1, T(n) = T(n-1) + T(n-2) + T(n-3)`. `T(30)` ni toping.

<details><summary>Yechim</summary>

```python
t = [0, 1, 1]
for i in range(3, 31):
    t.append(t[-1] + t[-2] + t[-3])
print(t[30])
```

</details>

### 2. O'rta — 1, 3, 4 bilan yig'indi
`n` sonini 1, 3 va 4 sonlarining yig'indisi sifatida (tartib muhim) necha xil usulda yozish mumkin? `n = 5` → `6`.

<details><summary>Maslahat</summary>

`dp[i] = dp[i-1] + dp[i-3] + dp[i-4]`, `dp[0] = 1`.

</details>

<details><summary>Yechim</summary>

```python
n = 5
dp = [0] * (n + 1)
dp[0] = 1
for i in range(1, n + 1):
    for s in (1, 3, 4):
        if i >= s:
            dp[i] += dp[i - s]
print(dp[n])
```

</details>

### 3. Qiyin — Eng arzon zinapoya
`narx[i]` — `i`-pog'onaga qadam qo'yish narxi. 0- yoki 1-pog'onadan boshlab, 1 yoki 2 pog'ona sakrab, zinapoyaning tepasiga (`n`-o'ringa) chiqishning eng arzon narxini toping.

<details><summary>Yechim</summary>

```python
narx = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1]
n = len(narx)
dp = [0] * (n + 1)          # dp[i] — i-o'ringa yetib kelishning eng kam narxi
for i in range(2, n + 1):
    dp[i] = min(dp[i - 1] + narx[i - 1], dp[i - 2] + narx[i - 2])
print(dp[n])
```

</details>
