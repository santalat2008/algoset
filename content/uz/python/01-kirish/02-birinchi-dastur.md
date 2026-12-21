---
slug: py-birinchi-dastur
title: "Python o'rnatish va birinchi dastur"
track: python
module: 1
order: 2
---

# Python o'rnatish va birinchi dastur

> **Bu darsda nimani o'rganasiz:** Python'ni kompyuterga o'rnatishni, birinchi dasturni yozib ishga tushirishni va `print()` buyrug'ini.

## Python'ni o'rnatish

Algo Set saytida kodni **brauzerning o'zida** yozib tekshirishingiz mumkin. Lekin Python'ni kompyuterga o'rnatish ham foydali:

1. **python.org** saytiga kiring → **Downloads** bo'limi → eng so'nggi versiyani yuklab oling.
2. Windows'da o'rnatishda **"Add Python to PATH"** belgisini albatta qo'ying. Bu kompyuterga Python qayerda turganini aytib qo'yadi.
3. O'rnatish tugagach, **terminal** (buyruqlar oynasi: Windows'da "Command Prompt" yoki "PowerShell") ni oching va yozing:

```text
python --version
```

Ekranda `Python 3.12.1` kabi yozuv chiqsa, hammasi joyida.

**Kod muharriri** (kod yozish uchun qulay dastur) sifatida **VS Code** yoki **Thonny** dan foydalanishingiz mumkin. Thonny ayniqsa yangi boshlovchilar uchun juda qulay.

## Birinchi dastur

`salom.py` degan fayl yarating va ichiga yozing:

```python
print("Salom, dunyo!")
```

**Natija:**

```text
Salom, dunyo!
```

Ishga tushirish uchun terminalda `python salom.py` deb yozing, yoki muharrirdagi **Run** (▶) tugmasini bosing.

## print() nima?

`print` — **funksiya**. Funksiya — biror ishni bajaradigan tayyor buyruq. `print` o'ziga berilgan narsani ekranga chiqaradi.

- Funksiya nomidan keyin **qavs** `( )` qo'yiladi.
- Qavs ichiga yoziladigan narsa **argument** deb ataladi, ya'ni funksiyaga beriladigan ma'lumot.
- Matn **qo'shtirnoq** `"..."` yoki **bittalik tirnoq** `'...'` ichida yoziladi.

```python
print("Men Python o'rganyapman")
print('Bu ham ishlaydi')
```

**Natija:**

```text
Men Python o'rganyapman
Bu ham ishlaydi
```

> E'tibor bering: matnning ichida `'` (masalan, "o'rganyapman" so'zida) bo'lsa, tashqi tirnoq sifatida `"` ni ishlating.

## Sonlarni chiqarish

Sonlar tirnoqsiz yoziladi. Python ular bilan hisob-kitob ham qila oladi:

```python
print(7)
print(2 + 3)
print("2 + 3")
```

**Natija:**

```text
7
5
2 + 3
```

Uchinchi qatorda `2 + 3` tirnoq ichida yozilgani uchun Python uni **matn** deb qabul qildi va hisoblamadi.

## Bir nechta narsani birga chiqarish

`print` ichida narsalarni **vergul** bilan ajratsangiz, ular orasiga avtomatik ravishda bitta bo'sh joy qo'yiladi:

```python
print("Yoshim:", 15)
print(1, 2, 3)
```

**Natija:**

```text
Yoshim: 15
1 2 3
```

## sep va end

- `sep` — narsalar orasiga nima qo'yilishini belgilaydi (oddiy holatda bo'sh joy).
- `end` — qator oxiriga nima qo'yilishini belgilaydi (oddiy holatda yangi qatorga o'tish).

```python
print(1, 2, 3, sep="-")
print("Salom", end=" ")
print("dunyo")
```

**Natija:**

```text
1-2-3
Salom dunyo
```

Bo'sh `print()` esa shunchaki bo'sh qator chiqaradi.

## Ko'p uchraydigan xatolar

- ❌ `Print("Salom")` → ✅ `print("Salom")`. Python **katta va kichik harflarni farqlaydi**: `Print` va `print` boshqa-boshqa so'zlar.
- ❌ `print("Salom)` → ✅ `print("Salom")`. Tirnoq ochilgan bo'lsa, yopilishi ham shart.
- ❌ `print "Salom"` → ✅ `print("Salom")`. Qavslar majburiy.
- ❌ `print(“Salom”)` → ✅ `print("Salom")`. Word dasturidagi "chiroyli" tirnoqlar ishlamaydi. Kodni faqat kod muharririda yozing.

## Xulosa

- `print(...)` ekranga ma'lumot chiqaradi.
- Matn tirnoq ichida yoziladi, son esa tirnoqsiz.
- Vergul bilan bir nechta narsani birga chiqarish mumkin.
- `sep` narsalar orasidagi belgini, `end` esa qator oxiridagi belgini o'zgartiradi.

## Mashqlar

### 1. Oson — O'zingiz haqingizda
Ekranga uch qator chiqaring: ismingiz, yoshingiz va shahringiz.

<details><summary>Maslahat</summary>

Har bir qator uchun alohida `print` yozing.

</details>

<details><summary>Yechim</summary>

```python
print("Ismim: Aziz")
print("Yoshim: 14")
print("Shahrim: Toshkent")
```

</details>

### 2. O'rta — Sana
`print` ni faqat **bir marta** ishlatib, `2025/09/01` ni chiqaring. Bunda 2025, 9 va 1 alohida sonlar sifatida berilsin (`9` ning oldidagi `0` ni matn bilan qo'shing).

<details><summary>Maslahat</summary>

`sep="/"` dan foydalaning.

</details>

<details><summary>Yechim</summary>

```python
print(2025, "09", "01", sep="/")
```

</details>

### 3. Qiyin — Uchburchak
Faqat `print` dan foydalanib, quyidagi shaklni chiqaring:

```text
  *
 ***
*****
```

<details><summary>Maslahat</summary>

Har bir qatorda yulduzchalardan oldin nechta bo'sh joy borligini sanang.

</details>

<details><summary>Yechim</summary>

```python
print("  *")
print(" ***")
print("*****")
```

</details>
