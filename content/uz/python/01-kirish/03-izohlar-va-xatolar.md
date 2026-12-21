---
slug: py-izohlar-va-xatolar
title: "Izohlar va xato xabarlarini o'qish"
track: python
module: 1
order: 3
---

# Izohlar va xato xabarlarini o'qish

> **Bu darsda nimani o'rganasiz:** kodga izoh yozishni va Python ko'rsatadigan xato xabarlarini tushunishni.

## Izoh nima?

**Izoh** (inglizcha *comment*) — kod ichidagi, faqat odamlar uchun yozilgan eslatma. Python izohlarni **butunlay e'tiborsiz qoldiradi**.

Izoh `#` belgisi bilan boshlanadi. `#` dan keyin qator oxirigacha yozilgan hamma narsa izoh hisoblanadi.

```python
# Bu dastur salomlashadi
print("Salom")  # bu yerda ekranga chiqaramiz
# print("Bu qator bajarilmaydi")
```

**Natija:**

```text
Salom
```

## Nima uchun kerak?

- Bir oydan keyin kodingizga qaytganingizda nima qilganingizni eslash uchun.
- Boshqalar kodingizni tushunishi uchun.
- Biror qatorni o'chirmasdan, vaqtincha **o'chirib qo'yish** uchun. Uning oldiga `#` qo'yilsa bo'ldi.

Yaxshi izoh kod **nima** qilayotganini emas, **nega** shunday qilinganini tushuntiradi. Kod juda oddiy bo'lsa, izoh shart emas.

## Xatolar — dushman emas, yordamchi

Dasturchilar har kuni xato qiladi. Bu mutlaqo normal holat. Muhimi, xato xabarini **o'qiy bilish**.

Python xato topsa, dasturni to'xtatadi va **xato xabari** (*traceback*) chiqaradi:

```python
print("Boshlandi")
pirnt("Salom")
```

Ekranda taxminan shunday yozuv chiqadi:

```text
Boshlandi
Traceback (most recent call last):
  File "salom.py", line 2, in <module>
    pirnt("Salom")
NameError: name 'pirnt' is not defined. Did you mean: 'print'?
```

Uni qanday o'qish kerak:

1. **`line 2`** — xato **2-qatorda**.
2. **`pirnt("Salom")`** — aynan xato bo'lgan kod.
3. **`NameError`** — xatoning **turi**.
4. **`name 'pirnt' is not defined`** — tushuntirish: "`pirnt` degan nom mavjud emas". Python hatto to'g'ri variantni ham taklif qilyapti: `Did you mean: 'print'?` ("`print` demoqchimidingiz?").

> Maslahat: xato xabarini **pastdan yuqoriga** qarab o'qing. Eng muhim ma'lumot oxirgi qatorda turadi.

Yana bir narsaga e'tibor bering: 1-qator xatosiz edi, shuning uchun "Boshlandi" yozuvi chiqdi. Dastur xatoga yetgandagina to'xtadi.

## Eng ko'p uchraydigan xato turlari

| Xato turi | Ma'nosi | Misol |
|---|---|---|
| `SyntaxError` | Kod yozilish qoidasi buzilgan | `print("Salom"` — qavs yopilmagan |
| `NameError` | Bunday nom mavjud emas | `pirnt(...)` yoki e'lon qilinmagan o'zgaruvchi |
| `TypeError` | Mos kelmaydigan turlar ustida amal | `"5" + 3` — matnga son qo'shib bo'lmaydi |
| `ValueError` | Tur to'g'ri, lekin qiymat noto'g'ri | `int("salom")` — "salom"ni songa aylantirib bo'lmaydi |
| `ZeroDivisionError` | Nolga bo'lish | `5 / 0` |
| `IndentationError` | Qator boshidagi bo'sh joylar noto'g'ri | Keyingi darslarda ko'ramiz |

Bu turlarning ko'pini keyingi darslarda batafsil uchratamiz.

## Xatoni topish tartibi

1. Xato xabarining **oxirgi qatorini** o'qing: xato turi va tushuntirish.
2. **Qator raqamini** toping va kodning o'sha joyiga qarang.
3. Xato ba'zan aynan **bitta oldingi qatorda** bo'ladi (masalan, oldingi qatorda qavs yopilmay qolgan bo'lsa).
4. Kichik o'zgartirish kiriting va qaytadan ishga tushiring.

## Ko'p uchraydigan xatolar

- ❌ Xato chiqqanda hech narsani o'qimay, kodni boshqatdan yozish. ✅ Avval xabarni o'qing, u ko'pincha javobni aytib turadi.
- ❌ `// izoh` (boshqa tillardagi uslub) → ✅ `# izoh`.

## Xulosa

- `#` dan keyingi matn izoh bo'ladi va Python uni bajarmaydi.
- Xato xabarida qator raqami, xato turi va tushuntirish bor.
- Xato xabarini pastdan yuqoriga qarab o'qing.

## Mashqlar

### 1. Oson — Izoh qo'shing
Quyidagi dasturga har bir qator nima qilishini tushuntiruvchi izoh qo'shing:

```python
print("Salom")
print(3 + 4)
```

<details><summary>Yechim</summary>

```python
print("Salom")  # salomlashish matnini chiqaradi
print(3 + 4)    # 3 va 4 ning yig'indisini chiqaradi
```

</details>

### 2. O'rta — Xatoni toping
Bu kodda nechta xato bor? Ularni tuzating.

```text
Print("Birinchi")
print("Ikkinchi)
```

<details><summary>Maslahat</summary>

Harflarning kattaligiga va tirnoqlarga qarang.

</details>

<details><summary>Yechim</summary>

Ikkita xato bor: `Print` katta harf bilan yozilgan, ikkinchi qatorda esa tirnoq yopilmagan.

```python
print("Birinchi")
print("Ikkinchi")
```

</details>

### 3. Qiyin — Xatoni bashorat qiling
Quyidagi kod ishga tushirilsa, ekranda nima chiqadi va qaysi xato yuz beradi?

```text
print("A")
print(10 / 0)
print("B")
```

<details><summary>Yechim</summary>

Ekranga avval `A` chiqadi. Keyin 2-qatorda `ZeroDivisionError: division by zero` xatosi yuz beradi va dastur to'xtaydi. Shuning uchun `B` chiqmaydi.

</details>
