---
slug: py-taqqoslash-bool
title: "Taqqoslash va bool turi"
track: python
module: 3
order: 1
---

# Taqqoslash va bool turi

> **Bu darsda nimani o'rganasiz:** `True` va `False` qiymatlarini, taqqoslash amallarini va `=` bilan `==` orasidagi farqni.

## Nima bu?

Hayotda ko'p savollarga faqat **"ha"** yoki **"yo'q"** deb javob beriladi: "Yomg'ir yog'yaptimi?", "Yoshing 18 dan kattami?".

Python'da bunday javoblar uchun maxsus tur bor: **`bool`** (*boolean*, mantiqiy tur). U faqat ikkita qiymat qabul qiladi:

- **`True`** — rost, "ha"
- **`False`** — yolg'on, "yo'q"

Ikkalasi ham **bosh harf** bilan yoziladi.

```python
yomgir = True
print(yomgir)
print(type(yomgir))
```

**Natija:**

```text
True
<class 'bool'>
```

## Taqqoslash amallari

Ikki qiymatni solishtirganda natija `True` yoki `False` bo'ladi:

| Belgi | Ma'nosi | Misol | Natija |
|---|---|---|---|
| `==` | teng | `5 == 5` | `True` |
| `!=` | teng emas | `5 != 3` | `True` |
| `>` | katta | `5 > 3` | `True` |
| `<` | kichik | `5 < 3` | `False` |
| `>=` | katta yoki teng | `5 >= 5` | `True` |
| `<=` | kichik yoki teng | `4 <= 3` | `False` |

```python
yosh = 16
print(yosh >= 18)
print(yosh == 16)
print(yosh != 16)
```

**Natija:**

```text
False
True
False
```

## `=` va `==` — eng muhim farq

- `=` — **qiymat berish**: `x = 5` → "x ga 5 ni sol".
- `==` — **taqqoslash**: `x == 5` → "x 5 ga tengmi?" deb so'rash.

```python
x = 5
print(x == 5)
print(x == 7)
```

**Natija:**

```text
True
False
```

## Satrlarni taqqoslash

Satrlar ham taqqoslanadi. Bunda katta-kichik harf **farqlanadi**:

```python
print("olma" == "olma")
print("Olma" == "olma")
print("a" < "b")
print("olma" < "nok")
```

**Natija:**

```text
True
False
True
False
```

Satrlar **lug'at tartibida** (alifbo bo'yicha) solishtiriladi: `"olma"` `"nok"` dan keyin keladi, chunki `o` harfi `n` dan keyin turadi.

## Zanjirli taqqoslash

Python matematikadagidek yozishga imkon beradi:

```python
x = 7
print(1 <= x <= 10)
print(0 < x < 5)
```

**Natija:**

```text
True
False
```

`1 <= x <= 10` yozuvi "x 1 dan 10 gacha oraliqdami?" degan ma'noni bildiradi.

## bool va sonlar

`True` aslida `1` ga, `False` esa `0` ga teng. Bu ba'zan juda qulay:

```python
print(True + True + False)
```

**Natija:**

```text
2
```

`bool()` funksiyasi istalgan qiymatni `True` yoki `False` ga aylantiradi. Qoidasi oddiy: **"bo'sh" yoki nol** qiymatlar `False` bo'ladi, qolgan hamma narsa `True`.

```python
print(bool(0), bool(5), bool(-3))
print(bool(""), bool("salom"))
```

**Natija:**

```text
False True True
False True
```

## Ko'p uchraydigan xatolar

- ❌ `true`, `TRUE` → ✅ `True`. Faqat birinchi harf katta bo'ladi.
- ❌ Taqqoslashda `=` ishlatish: `if x = 5:` → `SyntaxError`. ✅ `if x == 5:`.
- ❌ `"5" == 5` ni `True` deb o'ylash. Bu `False`, chunki satr va son hech qachon teng emas.
- ❌ `=>` yoki `=<` → ✅ `>=` va `<=`. Belgilar tartibi muhim.

## Chegaraviy holatlar

- Kasr sonlarni `==` bilan solishtirish xavfli: `0.1 + 0.2 == 0.3` → `False`. Buning sababi oldingi darsda tushuntirilgan.
- `bool(" ")` → `True`, chunki bo'sh joy ham belgi, demak satr bo'sh emas.

## Xulosa

- `bool` turi faqat `True` yoki `False` qiymatini oladi.
- Taqqoslash amallari: `==`, `!=`, `>`, `<`, `>=`, `<=`.
- `=` qiymat beradi, `==` esa solishtiradi.
- `0`, `""` va boshqa "bo'sh" qiymatlar `False` hisoblanadi.

## Mashqlar

### 1. Oson — Juftmi?
Butun son `n` berilgan. `n` juft bo'lsa `True`, aks holda `False` chiqaring.

**Kiritish:** `8` → **Natija:** `True`

<details><summary>Maslahat</summary>

Juft son 2 ga qoldiqsiz bo'linadi.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
print(n % 2 == 0)
```

</details>

### 2. O'rta — Oraliqda
Butun son `x` berilgan. U `[10, 99]` oralig'ida bo'lsa (ya'ni ikki xonali musbat son bo'lsa) `True` chiqaring.

<details><summary>Yechim</summary>

```python
x = int(input())
print(10 <= x <= 99)
```

</details>

### 3. Qiyin — Nechta musbat?
Bitta qatorda uchta butun son berilgan. Ulardan nechtasi musbat ekanini **`if` ishlatmasdan** chiqaring.

**Kiritish:** `5 -2 7` → **Natija:** `2`

<details><summary>Maslahat</summary>

`True` 1 ga teng. Taqqoslashlarni qo'shib chiqing.

</details>

<details><summary>Yechim</summary>

```python
a, b, c = map(int, input().split())
print((a > 0) + (b > 0) + (c > 0))
```

</details>
