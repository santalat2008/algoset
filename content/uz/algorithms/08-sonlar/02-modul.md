---
slug: algo-modul
title: "Modulli arifmetika va tez darajaga ko'tarish"
track: algorithms
module: 8
order: 2
---

# Modulli arifmetika va tez darajaga ko'tarish

> **Bu darsda nimani o'rganasiz:** nega javobni `10⁹ + 7` ga bo'lgandagi qoldiq so'raladi, qoldiqlar bilan qanday hisoblash kerak va `aⁿ` ni `O(log n)` vaqtda qanday topish mumkin.

## Nima uchun "modul bo'yicha"?

Ba'zi masalalarda javob **juda katta** bo'ladi: masalan, `1000!` yoki yo'llar soni. Shuning uchun "javobni `10⁹ + 7` ga bo'lgandagi qoldiqni chiqaring" deyiladi.

`10⁹ + 7` = `1 000 000 007` — tub son. U qulay, chunki ikki qoldiqning ko'paytmasi `10¹⁸` atrofida bo'ladi va bu ko'p tillarda 64-bitli songa sig'adi.

Python'da sonlar to'lib ketmaydi. Lekin juda katta sonlar ustidagi amallar **sekinlashadi**, shuning uchun har qadamda qoldiq olish baribir muhim.

## Qoidalar

Qo'shish, ayirish va ko'paytirishda **har qadamda** qoldiq olish mumkin:

- `(a + b) % m = ((a % m) + (b % m)) % m`
- `(a - b) % m = ((a % m) - (b % m)) % m` (Python'da natija doim manfiy emas)
- `(a · b) % m = ((a % m) · (b % m)) % m`

```python
MOD = 10 ** 9 + 7
f = 1
for i in range(1, 1001):
    f = f * i % MOD
print(f)
```

**Natija:**

```text
641419708
```

`1000!` 2568 ta raqamdan iborat. Biz esa uni hisoblamasdan qoldiqni oldik.

> ⚠️ **Bo'lish** uchun bu qoida **ishlamaydi**: `(a / b) % m ≠ (a % m) / (b % m)`. Buning uchun "teskari element" kerak (pastda ko'ramiz).

## Tez darajaga ko'tarish

`aⁿ mod m` ni topish kerak, bunda `n` `10¹⁸` gacha bo'lishi mumkin. `n` marta ko'paytirish mumkin emas.

**G'oya:**
- `n` juft bo'lsa: `aⁿ = (a^(n/2))²`
- `n` toq bo'lsa: `aⁿ = a · aⁿ⁻¹`

Har qadamda `n` ikki baravar kamayadi → `O(log n)`.

```python
def tez_daraja(a, n, m):
    natija = 1
    a %= m
    while n > 0:
        if n % 2 == 1:
            natija = natija * a % m
        a = a * a % m
        n //= 2
    return natija

print(tez_daraja(2, 10, 1000))
print(tez_daraja(3, 10 ** 18, 10 ** 9 + 7))
print(pow(3, 10 ** 18, 10 ** 9 + 7))
```

**Natija:**

```text
24
246336683
246336683
```

Python'da tayyor funksiya bor: **`pow(a, n, m)`**. Amalda shundan foydalaning.

Misol uchun `3¹³`: `13 = 1101₂`, ya'ni `3¹³ = 3⁸ · 3⁴ · 3¹`. Sikl `n` ning ikkilik raqamlari bo'ylab yuradi.

## Modulli teskari element

**Modulli teskari element** — `a · x ≡ 1 (mod m)` shartini qanoatlantiradigan `x` son. Uni `a⁻¹` deb yozamiz. Bunda `≡` belgisi "qoldiqlari teng" degani. Shunda `b / a` o'rniga `b · a⁻¹ (mod m)` hisoblanadi.

Agar `m` tub son bo'lsa, **Fermaning kichik teoremasi** bo'yicha:

```text
a⁻¹ ≡ a^(m-2)  (mod m)
```

```python
MOD = 10 ** 9 + 7
teskari3 = pow(3, MOD - 2, MOD)
print(teskari3)
print(3 * teskari3 % MOD)
print(12 * teskari3 % MOD)      # 12 / 3 = 4
```

**Natija:**

```text
333333336
1
4
```

Python 3.8 dan boshlab buni `pow(a, -1, m)` bilan ham hisoblash mumkin.

## Binomial koeffitsiyentlar C(n, k)

**C(n, k)** — `n` ta narsadan `k` tasini tanlash usullari soni: `n! / (k! · (n-k)!)`. Bu ko'p masalalarda kerak bo'ladi. Faktoriallar va ularning teskarilarini **oldindan** hisoblab qo'yamiz, shunda har bir `C(n, k)` `O(1)` vaqtda topiladi:

```python
MOD = 10 ** 9 + 7
N = 10 ** 5
fakt = [1] * (N + 1)
for i in range(1, N + 1):
    fakt[i] = fakt[i - 1] * i % MOD
teskari_fakt = [1] * (N + 1)
teskari_fakt[N] = pow(fakt[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    teskari_fakt[i - 1] = teskari_fakt[i] * i % MOD

def C(n, k):
    if k < 0 or k > n:
        return 0
    return fakt[n] * teskari_fakt[k] % MOD * teskari_fakt[n - k] % MOD

print(C(5, 2), C(10, 3), C(100000, 50000))
```

**Natija:**

```text
10 120 149033233
```

## Ko'p uchraydigan xatolar

- ❌ Qoldiqni faqat oxirida olish. Python'da natija to'g'ri chiqadi, lekin juda sekin ishlaydi.
- ❌ Modul bo'yicha oddiy bo'lish (`/` yoki `//`). ✅ Teskari element bilan ko'paytiring.
- ❌ `MOD = 10e9 + 7` → bu `float` va **noto'g'ri** son (`10¹⁰ + 7`). ✅ `10 ** 9 + 7`.
- ❌ `m` tub bo'lmaganda Ferma teoremasini qo'llash.

## Xulosa

- `+`, `-`, `*` da har qadamda `% MOD` olish mumkin.
- `pow(a, n, m)` — tez darajaga ko'tarish, `O(log n)`.
- Bo'lish uchun teskari element ishlatiladi: `pow(a, MOD - 2, MOD)` (MOD tub bo'lishi kerak).
- `C(n, k)` — faktoriallarni oldindan hisoblab qo'yish orqali topiladi.

## Mashqlar

### 1. Oson — Katta daraja
`2^(10¹⁸)` ning `10⁹ + 7` ga bo'lgandagi qoldig'ini toping.

<details><summary>Yechim</summary>

```python
print(pow(2, 10 ** 18, 10 ** 9 + 7))
```

</details>

### 2. O'rta — Qism-to'plamlar soni
`n` ta elementli to'plamning bo'sh bo'lmagan qism-to'plamlari sonini `10⁹ + 7` modul bo'yicha toping (`n ≤ 10¹⁸`).

<details><summary>Yechim</summary>

```python
MOD = 10 ** 9 + 7
n = 10 ** 18
print((pow(2, n, MOD) - 1) % MOD)
```

</details>

### 3. Qiyin — To'r bo'ylab yo'llar
`n × m` to'rning chap yuqori burchagidan o'ng pastki burchagiga faqat o'ngga va pastga yurib, necha xil yo'l bilan borish mumkin? Javobni `10⁹ + 7` modul bo'yicha chiqaring (`n, m ≤ 10⁵`).

<details><summary>Maslahat</summary>

Jami `(n-1) + (m-1)` qadam bor, ulardan `n-1` tasi pastga. Javob: `C(n+m-2, n-1)`.

</details>

<details><summary>Yechim</summary>

```python
MOD = 10 ** 9 + 7
def C(n, k):
    num = den = 1
    for i in range(k):
        num = num * (n - i) % MOD
        den = den * (i + 1) % MOD
    return num * pow(den, MOD - 2, MOD) % MOD

n, m = 3, 7
print(C(n + m - 2, n - 1))
```

</details>
