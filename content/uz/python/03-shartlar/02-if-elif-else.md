---
slug: py-if-elif-else
title: "if, elif, else"
track: python
module: 3
order: 2
---

# if, elif, else

> **Bu darsda nimani o'rganasiz:** dasturga qaror qabul qilishni o'rgatishni, ya'ni shartga qarab har xil kodni bajarishni, hamda chekinish (indentation) qoidasini.

## Nima bu?

Hayotda biz doim qaror qabul qilamiz: *"Agar yomg'ir yog'sa, soyabon olaman, aks holda olmayman."*

Python'da xuddi shu gap shunday yoziladi:

```python
yomgir = True
if yomgir:
    print("Soyabon olaman")
else:
    print("Soyabonsiz chiqaman")
```

**Natija:**

```text
Soyabon olaman
```

- **`if`** — "agar". Undan keyin **shart** yoziladi va oxiriga **ikki nuqta** `:` qo'yiladi.
- **`else`** — "aks holda". Shart `False` bo'lganda bajariladi.

## Chekinish (indentation) — juda muhim!

`if` ichidagi qatorlar oldida **4 ta bo'sh joy** bor. Bu bo'sh joy **chekinish** (*indentation*) deyiladi. Python shu orqali qaysi qatorlar `if` ga tegishli ekanini aniqlaydi.

```python
ball = 40
if ball >= 50:
    print("O'tdingiz")
    print("Tabriklaymiz!")
print("Dastur tugadi")
```

**Natija:**

```text
Dastur tugadi
```

Shart `False` bo'lgani uchun chekinish bilan yozilgan ikkala qator ham bajarilmadi. Oxirgi qatorda chekinish yo'q, demak u `if` ga tegishli emas va **har doim** bajariladi.

> Ko'pchilik muharrirlarda **Tab** tugmasi avtomatik ravishda 4 ta bo'sh joy qo'yadi.

## elif — bir nechta variant

Ikkitadan ko'p variant bo'lsa, **`elif`** (*else if*, "aks holda, agar") ishlatiladi:

```python
ball = 75
if ball >= 90:
    print("A'lo")
elif ball >= 70:
    print("Yaxshi")
elif ball >= 50:
    print("Qoniqarli")
else:
    print("Qoniqarsiz")
```

**Natija:**

```text
Yaxshi
```

Shartlar **yuqoridan pastga** qarab tekshiriladi. **Birinchi** `True` bo'lgan shartning bloki bajariladi va qolganlari **umuman tekshirilmaydi**. `ball = 75` uchun `ball >= 50` ham rost, lekin undan oldin `ball >= 70` rost chiqqani uchun faqat "Yaxshi" chiqdi.

## else majburiy emas

```python
n = -5
if n < 0:
    n = -n
print(n)
```

**Natija:**

```text
5
```

Bu kod sonning modulini hisoblaydi: son manfiy bo'lsa, uning ishorasi o'zgartiriladi, aks holda hech narsa qilinmaydi.

## Ichma-ich if

`if` ning ichida yana `if` yozish mumkin. Bunda chekinish ikki barobar, ya'ni 8 ta bo'sh joy bo'ladi:

```python
yosh = 20
guvohnoma = False
if yosh >= 18:
    if guvohnoma:
        print("Mashina hayday olasiz")
    else:
        print("Avval guvohnoma oling")
else:
    print("Hali yoshsiz")
```

**Natija:**

```text
Avval guvohnoma oling
```

## Masala misolida: ikki sondan kattasi

**Kiritish:**

```text
14 9
```

```python
a, b = map(int, input().split())
if a > b:
    print(a)
else:
    print(b)
```

**Natija:**

```text
14
```

## Ko'p uchraydigan xatolar

- ❌ Ikki nuqtani unutish: `if x > 5` → `SyntaxError`. ✅ `if x > 5:`.
- ❌ Chekinishni unutish:

```text
if x > 5:
print("katta")
```

Natija: `IndentationError: expected an indented block`.
- ❌ Bir blok ichida har xil chekinish (3 ta va 4 ta bo'sh joy) → `IndentationError`. Doim 4 ta bo'sh joy ishlating.
- ❌ `elif` larni noto'g'ri tartibda yozish:

```python
ball = 95
if ball >= 50:
    print("Qoniqarli")
elif ball >= 90:
    print("A'lo")
```

**Natija:**

```text
Qoniqarli
```

95 ball uchun "A'lo" chiqishi kerak edi! Eng qattiq shartni **birinchi** yozing.

## Chegaraviy holatlar

Masalalarda chegaradagi qiymatlarni albatta tekshiring: `>=` kerakmi yoki `>`? Masalan, "18 yoshdan boshlab" degani `yosh >= 18`, "18 dan katta" degani esa `yosh > 18`.

## Xulosa

- `if shart:` → shart rost bo'lsa, blok bajariladi.
- `elif` → keyingi variantlar, `else` → qolgan barcha holatlar.
- Faqat birinchi rost shartning bloki bajariladi.
- Blok **4 ta bo'sh joy** chekinish bilan yoziladi. Ikki nuqtani unutmang.

## Mashqlar

### 1. Oson — Musbat, manfiy yoki nol
Butun son berilgan. U musbat bo'lsa `musbat`, manfiy bo'lsa `manfiy`, nol bo'lsa `nol` chiqaring.

<details><summary>Yechim</summary>

```python
n = int(input())
if n > 0:
    print("musbat")
elif n < 0:
    print("manfiy")
else:
    print("nol")
```

</details>

### 2. O'rta — Kabisa yili
Yil berilgan. Agar yil 400 ga bo'linsa, **yoki** 4 ga bo'linib 100 ga bo'linmasa, u kabisa yili hisoblanadi. Kabisa bo'lsa `HA`, aks holda `YOQ` chiqaring.

**Kiritish:** `1900` → **Natija:** `YOQ`; **Kiritish:** `2000` → **Natija:** `HA`

<details><summary>Maslahat</summary>

Shartlarni tartib bilan tekshiring: avval 400, keyin 100, keyin 4.

</details>

<details><summary>Yechim</summary>

```python
y = int(input())
if y % 400 == 0:
    print("HA")
elif y % 100 == 0:
    print("YOQ")
elif y % 4 == 0:
    print("HA")
else:
    print("YOQ")
```

</details>

### 3. Qiyin — Uchburchak turi
Uchburchakning uchta tomoni berilgan. Avval bunday uchburchak mavjudligini tekshiring: har qanday ikki tomon yig'indisi uchinchisidan katta bo'lishi kerak. Mavjud bo'lmasa `mavjud emas` chiqaring. Mavjud bo'lsa: uchala tomon teng bo'lsa `teng tomonli`, ikkitasi teng bo'lsa `teng yonli`, aks holda `turli tomonli` chiqaring.

<details><summary>Yechim</summary>

```python
a, b, c = map(int, input().split())
if a + b <= c or a + c <= b or b + c <= a:
    print("mavjud emas")
elif a == b == c:
    print("teng tomonli")
elif a == b or b == c or a == c:
    print("teng yonli")
else:
    print("turli tomonli")
```

> `or` haqida keyingi darsda batafsil gaplashamiz.

</details>
