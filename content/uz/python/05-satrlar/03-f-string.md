---
slug: py-f-string
title: "f-string va chiroyli chiqarish"
track: python
module: 5
order: 3
---

# f-string va chiroyli chiqarish

> **Bu darsda nimani o'rganasiz:** o'zgaruvchilarni matn ichiga qulay tarzda qo'yishni, sonlarni kerakli aniqlikda chiqarishni va matnni tekislashni.

## Nima bu?

Oldingi darslarda matn va sonlarni `+` va `str()` bilan birlashtirdik. Bu usul noqulay:

```python
ism = "Laylo"
yosh = 16
print("Mening ismim " + ism + ", yoshim " + str(yosh))
```

**Natija:**

```text
Mening ismim Laylo, yoshim 16
```

**f-string** (*formatted string*, formatlangan satr) — tirnoqdan oldin **`f`** harfi yoziladigan satr. Uning ichida jingalak qavs `{ }` ga o'zgaruvchi yoki ifoda yozilsa, uning **qiymati** qo'yiladi:

```python
ism = "Laylo"
yosh = 16
print(f"Mening ismim {ism}, yoshim {yosh}")
```

**Natija:**

```text
Mening ismim Laylo, yoshim 16
```

Bu ancha qisqa va o'qishga oson. `str()` ham kerak bo'lmaydi.

## Qavs ichida hisoblash

`{ }` ichiga istalgan ifoda yozish mumkin:

```python
a, b = 7, 3
print(f"{a} + {b} = {a + b}")
print(f"{a} ning kvadrati {a ** 2}")
print(f"Katta harfda: {'salom'.upper()}")
```

**Natija:**

```text
7 + 3 = 10
7 ning kvadrati 49
Katta harfda: SALOM
```

## Kasr sonlarni yaxlitlash: `:.2f`

`{son:.2f}` — sonni verguldan keyin **2 ta raqam** bilan chiqaradi. `f` bu yerda *float* degani:

```python
pi = 3.14159265
print(f"{pi:.2f}")
print(f"{pi:.4f}")
print(f"{10:.3f}")
print(f"{2/3:.1f}")
```

**Natija:**

```text
3.14
3.1416
10.000
0.7
```

Algo Set masalalarida "javobni 2 xona aniqlikda chiqaring" desa, aynan shu usuldan foydalaniladi.

## Tekislash va kenglik

`{qiymat:10}` — qiymat uchun **kamida 10 ta joy** ajratadi. Belgilar:
- `<` — chapga tekislash
- `>` — o'ngga tekislash
- `^` — markazga tekislash

```python
print(f"[{'olma':<8}]")
print(f"[{'olma':>8}]")
print(f"[{'olma':^8}]")
print(f"[{42:5}]")
print(f"[{7:03}]")
```

**Natija:**

```text
[olma    ]
[    olma]
[  olma  ]
[   42]
[007]
```

`{7:03}` — son oldini **nollar** bilan to'ldirib, 3 ta joyni egallaydi. Vaqt va sanalarda juda qulay: `f"{soat:02}:{daqiqa:02}"` → `09:05`.

## Katta sonlarni ajratish

```python
print(f"{1234567:,}")
```

**Natija:**

```text
1,234,567
```

## Chiroyli jadval

```python
mahsulotlar = [("Non", 3000), ("Sut", 12000), ("Tuxum", 1500)]
for nomi, narx in mahsulotlar:
    print(f"{nomi:<8}{narx:>7}")
```

**Natija:**

```text
Non        3000
Sut       12000
Tuxum      1500
```

(Ro'yxatlar va `for nomi, narx in ...` yozuvini keyingi bo'limlarda batafsil o'rganamiz.)

## Ko'p uchraydigan xatolar

- ❌ `f` ni unutish: `"Yosh: {yosh}"` → ekranga aynan `Yosh: {yosh}` chiqadi. ✅ `f"Yosh: {yosh}"`.
- ❌ f-string ichida tashqi tirnoq bilan bir xil tirnoqdan foydalanish: `f"{"salom"}"` eski Python versiyalarida xato beradi. ✅ Ichkarida boshqa tirnoq ishlating: `f"{'salom'}"`.
- ❌ `round(x, 2)` va `:.2f` ni bir xil deb o'ylash: `round(2.5, 2)` → `2.5`, `f"{2.5:.2f}"` → `2.50`. Nechta raqam chiqishi kerak bo'lsa, `:.2f` dan foydalaning.

## Xulosa

- `f"...{ifoda}..."` — qiymatlarni matn ichiga qo'yishning eng qulay usuli.
- `:.2f` — kasr qismida 2 ta raqam.
- `:<10`, `:>10`, `:^10` — tekislash, `:03` — nollar bilan to'ldirish.

## Mashqlar

### 1. Oson — Salomlashish
Ism va yosh alohida qatorlarda berilgan. `Salom, Ali! Kelasi yil 16 yoshga to'lasiz.` ko'rinishida chiqaring.

<details><summary>Yechim</summary>

```python
ism = input()
yosh = int(input())
print(f"Salom, {ism}! Kelasi yil {yosh + 1} yoshga to'lasiz.")
```

</details>

### 2. O'rta — Doira yuzi
Radius `r` berilgan. Doira yuzini (`3.14159 * r * r`) 3 xona aniqlikda chiqaring.

<details><summary>Yechim</summary>

```python
r = float(input())
print(f"{3.14159 * r * r:.3f}")
```

</details>

### 3. Qiyin — Elektron soat
Kun boshidan beri o'tgan soniyalar soni `t` berilgan (`0 ≤ t < 86400`). Vaqtni `HH:MM:SS` ko'rinishida chiqaring. `3725` → `01:02:05`.

<details><summary>Yechim</summary>

```python
t = int(input())
h = t // 3600
m = t % 3600 // 60
s = t % 60
print(f"{h:02}:{m:02}:{s:02}")
```

</details>
