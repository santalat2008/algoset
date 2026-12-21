---
slug: py-sonlar
title: "Sonlar va arifmetik amallar"
track: python
module: 2
order: 2
---

# Sonlar va arifmetik amallar

> **Bu darsda nimani o'rganasiz:** butun va kasr sonlarni, barcha arifmetik amallarni, ayniqsa `//` va `%` ni, hamda amallar tartibini.

## Nima bu?

Python'da sonlarning ikki asosiy **turi** (*type*) bor:

- **`int`** (*integer* — butun son): `5`, `-12`, `0`, `1000000`.
- **`float`** (kasr son, o'nli son): `3.14`, `-0.5`, `2.0`. Kasr qismi **nuqta** bilan yoziladi, vergul bilan emas.

Qiymatning turini `type()` funksiyasi bilan bilish mumkin:

```python
print(type(7))
print(type(7.5))
```

**Natija:**

```text
<class 'int'>
<class 'float'>
```

## Arifmetik amallar

| Belgi | Amal | Misol | Natija |
|---|---|---|---|
| `+` | qo'shish | `7 + 2` | `9` |
| `-` | ayirish | `7 - 2` | `5` |
| `*` | ko'paytirish | `7 * 2` | `14` |
| `/` | bo'lish | `7 / 2` | `3.5` |
| `//` | butun bo'lish | `7 // 2` | `3` |
| `%` | qoldiq | `7 % 2` | `1` |
| `**` | darajaga ko'tarish | `7 ** 2` | `49` |

```python
print(7 + 2, 7 - 2, 7 * 2)
print(7 / 2)
print(7 // 2, 7 % 2)
print(2 ** 10)
```

**Natija:**

```text
9 5 14
3.5
3 1
1024
```

## `/`, `//` va `%` — batafsil

- `/` — oddiy bo'lish. Natija **har doim `float`** bo'ladi, hatto bo'linish qoldiqsiz bo'lsa ham: `6 / 3` → `2.0`.
- `//` — **butun bo'lish**: natijaning kasr qismi tashlab yuboriladi. "17 ta konfetni 5 bolaga teng bo'lsak, har biriga nechtadan tegadi?" → `17 // 5 = 3`.
- `%` — **qoldiq**: "nechta konfet ortib qoladi?" → `17 % 5 = 2`.

```python
konfet = 17
bolalar = 5
print("Har biriga:", konfet // bolalar)
print("Ortib qoladi:", konfet % bolalar)
```

**Natija:**

```text
Har biriga: 3
Ortib qoladi: 2
```

`%` ning eng ko'p ishlatiladigan joylari:
- **Juft yoki toq**: `n % 2 == 0` bo'lsa, son juft.
- **Oxirgi raqam**: `n % 10`. Masalan, `1234 % 10` → `4`.
- **Oxirgi raqamni olib tashlash**: `n // 10`. Masalan, `1234 // 10` → `123`.

```python
n = 1234
print(n % 10)
print(n // 10)
print(n % 100)
```

**Natija:**

```text
4
123
34
```

## Amallar tartibi

Matematikadagidek:
1. Qavslar `( )`
2. Darajaga ko'tarish `**`
3. `*`, `/`, `//`, `%`
4. `+`, `-`

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
print(-2 ** 2)
```

**Natija:**

```text
14
20
-4
```

Oxirgi misolga e'tibor bering: `**` minus belgisidan oldin bajariladi, ya'ni bu `-(2**2)`. Agar `(-2) ** 2` kerak bo'lsa, qavs qo'ying.

## Katta sonlar va kasr sonlarning aniqligi

Python'da `int` **istalgancha katta** bo'lishi mumkin:

```python
print(2 ** 100)
```

**Natija:**

```text
1267650600228229401496703205376
```

`float` esa doim ham aniq emas, chunki kompyuter kasrlarni ikkilik sanoq tizimida taxminan saqlaydi:

```python
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))
```

**Natija:**

```text
0.30000000000000004
0.3
```

`round(son, n)` — sonni verguldan keyin `n` ta raqamgacha yaxlitlaydi.

## Foydali funksiyalar

```python
print(abs(-8))        # modul (ishorasiz qiymat)
print(max(3, 9, 4))   # eng kattasi
print(min(3, 9, 4))   # eng kichigi
print(round(3.7))     # eng yaqin butun songa yaxlitlash
```

**Natija:**

```text
8
9
3
4
```

## Ko'p uchraydigan xatolar

- ❌ `3,5` → ✅ `3.5`. Kasr qismi nuqta bilan yoziladi. `print(3,5)` yozilsa, `3 5` chiqadi, chunki vergul ikkita alohida narsani ajratadi.
- ❌ `x = 5 / 0` → `ZeroDivisionError`. Nolga bo'lib bo'lmaydi (`//` va `%` ham bundan mustasno emas).
- ❌ Butun natija kutib `/` ishlatish: `10 / 2` → `5.0`. Butun natija kerak bo'lsa, `//` dan foydalaning.
- ❌ `2^3` ni daraja deb o'ylash. Python'da daraja `**` bilan yoziladi: `2 ** 3` → `8`.

## Chegaraviy holatlar

Manfiy sonlarda `//` natijani **pastga** (kichik tomonga) yaxlitlaydi:

```python
print(-7 // 2)
print(-7 % 2)
```

**Natija:**

```text
-4
1
```

## Xulosa

- `int` butun sonlar uchun, `float` kasr sonlar uchun.
- `/` doim `float` qaytaradi. `//` butun bo'lish, `%` qoldiq.
- `n % 10` oxirgi raqamni beradi, `n // 10` esa uni olib tashlaydi.
- Amallar tartibi matematikadagidek. Shubha bo'lsa, qavs qo'ying.

## Mashqlar

### 1. Oson — To'rtburchak
To'g'ri to'rtburchakning bo'yi `a = 7`, eni `b = 4`. Uning yuzini (`a * b`) va perimetrini (`2 * (a + b)`) chiqaring.

<details><summary>Yechim</summary>

```python
a = 7
b = 4
print(a * b)
print(2 * (a + b))
```

</details>

### 2. O'rta — Soat va daqiqa
`daqiqa = 135` berilgan. Uni "soat daqiqa" ko'rinishida chiqaring: `2 15`.

<details><summary>Maslahat</summary>

Bir soatda 60 daqiqa bor. `//` va `%` dan foydalaning.

</details>

<details><summary>Yechim</summary>

```python
daqiqa = 135
print(daqiqa // 60, daqiqa % 60)
```

</details>

### 3. Qiyin — Raqamlar yig'indisi
`n = 472` uch xonali son. Uning raqamlari yig'indisini (`4 + 7 + 2 = 13`) **satrga aylantirmasdan**, faqat `//` va `%` bilan toping.

<details><summary>Maslahat</summary>

Yuzlar xonasi: `n // 100`. O'nlar xonasi: `n // 10 % 10`. Birlar xonasi: `n % 10`.

</details>

<details><summary>Yechim</summary>

```python
n = 472
yuz = n // 100
on = n // 10 % 10
bir = n % 10
print(yuz + on + bir)
```

</details>
