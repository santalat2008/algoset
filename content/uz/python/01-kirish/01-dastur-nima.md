---
slug: py-dastur-nima
title: "Dastur nima va nega Python?"
track: python
module: 1
order: 1
---

# Dastur nima va nega Python?

> **Bu darsda nimani o'rganasiz:** kompyuter dasturi nima ekanini, dasturlash tili nima uchun kerakligini va nega aynan Python bilan boshlashimizni.

## Nima bu?

**Kompyuter** — juda tez, lekin o'zi hech narsa o'ylay olmaydigan mashina. U faqat aniq **buyruqlarni** bajaradi.

**Dastur** — kompyuterga beriladigan buyruqlar ketma-ketligi. Uni oshxona retseptiga o'xshatish mumkin:

1. Suvni qaynating.
2. Makaronni soling.
3. 10 daqiqa kuting.
4. Suvni to'king.

Retseptdagi qadamlar tartibi buzilsa (masalan, avval suvni to'kib, keyin qaynatsak), natija ham buziladi. Dastur ham xuddi shunday: buyruqlar **yuqoridan pastga, birma-bir** bajariladi.

**Dasturlash tili** — biz bilan kompyuter o'rtasidagi "til". Kompyuter ichida hamma narsa 0 va 1 lardan iborat. Odamga esa bunday yozish juda qiyin. Shuning uchun odam tushunadigan, inglizchaga o'xshash so'zlardan iborat tillar yaratilgan. Shulardan biri — **Python**.

**Dasturchi** — dastur yozadigan odam. Bu darslarni tugatsangiz, siz ham dasturchi bo'lasiz.

## Nima uchun aynan Python?

- **Oddiy va o'qishga oson.** Python kodi deyarli oddiy ingliz gapiga o'xshaydi.
- **Ko'p sohada ishlatiladi:** veb-saytlar, sun'iy intellekt, ma'lumotlar tahlili, avtomatlashtirish, olimpiada masalalari.
- **Bepul** va barcha kompyuterlarda ishlaydi.

Taqqoslash uchun: ekranga "Salom" chiqaradigan dastur Python'da bitta qatordan iborat:

```python
print("Salom")
```

**Natija:**

```text
Salom
```

Ba'zi boshqa tillarda xuddi shu ish uchun 5–6 qator kod yozish kerak bo'ladi.

## Kompyuter dasturni qanday bajaradi?

1. Siz kodni **matn fayliga** yozasiz. Python fayllarining nomi `.py` bilan tugaydi, masalan `salom.py`.
2. **Python interpretatori** (kodni qatorma-qator o'qib, bajaradigan maxsus dastur) faylni boshidan oxirigacha o'qiydi.
3. Har bir qatorni navbat bilan bajaradi.
4. Natijani ekranga chiqaradi.

```python
print("Birinchi qator")
print("Ikkinchi qator")
print("Uchinchi qator")
```

**Natija:**

```text
Birinchi qator
Ikkinchi qator
Uchinchi qator
```

Qatorlar aynan yozilgan tartibda bajarilganiga e'tibor bering.

## Algoritm nima?

**Algoritm** — biror masalani yechish uchun aniq, tartiblangan qadamlar ro'yxati. Dastur esa algoritmning dasturlash tilida yozilgan ko'rinishi.

Masalan, "ikki sondan kattasini topish" algoritmi:

1. Birinchi sonni oling.
2. Ikkinchi sonni oling.
3. Agar birinchisi katta bo'lsa, birinchisini ayting, aks holda ikkinchisini ayting.

Bu kursning ikkinchi qismi aynan algoritmlarga bag'ishlangan. Avval esa Python tilini yaxshilab o'rganamiz.

## Ko'p uchraydigan xatolar (fikrlashda)

- ❌ "Kompyuter nima qilmoqchi ekanimni o'zi tushunadi."
  ✅ Kompyuter faqat yozganingizni bajaradi. Buyruqlar aniq va to'liq bo'lishi kerak.
- ❌ "Dasturlash uchun matematikadan a'lochi bo'lish kerak."
  ✅ Boshlash uchun oddiy arifmetika yetarli. Mantiqiy fikrlash esa mashq qilgan sari rivojlanadi.

## Xulosa

- Dastur — kompyuter uchun buyruqlar ketma-ketligi.
- Buyruqlar yuqoridan pastga, birma-bir bajariladi.
- Python — o'rganishga eng qulay tillardan biri.
- Algoritm — masalani yechish qadamlari, dastur esa uning kodi.

## Mashqlar

### 1. Oson — Choy damlash algoritmi
Choy damlash uchun kamida 5 qadamdan iborat algoritm yozing (oddiy o'zbek tilida, kod emas).

<details><summary>Maslahat</summary>

Har bir qadam bitta aniq harakat bo'lsin. Tartibni o'ylang: avval nima, keyin nima?

</details>

<details><summary>Yechim</summary>

1. Choynakka suv quying.
2. Suvni qaynating.
3. Choynakka bir qoshiq choy soling.
4. Qaynagan suvni choynakka quying.
5. 5 daqiqa kuting.
6. Choyni piyolaga quying.

</details>

### 2. O'rta — Tartibni toping
Quyidagi qadamlar aralashib ketgan. Ularni to'g'ri tartibga qo'ying: *"Eshikni yoping"*, *"Xonaga kiring"*, *"Eshikni oching"*.

<details><summary>Maslahat</summary>

Yopiq eshikdan kirib bo'lmaydi.

</details>

<details><summary>Yechim</summary>

1. Eshikni oching. 2. Xonaga kiring. 3. Eshikni yoping.

</details>

### 3. Qiyin — Uch sondan eng kattasi
Uchta sondan eng kattasini topish algoritmini so'z bilan yozing.

<details><summary>Maslahat</summary>

"Hozircha eng katta" degan sonni eslab turing va qolgan sonlarni u bilan birma-bir solishtiring.

</details>

<details><summary>Yechim</summary>

1. Birinchi sonni "eng katta" deb eslab qoling.
2. Ikkinchi son "eng katta"dan katta bo'lsa, endi "eng katta" — ikkinchi son.
3. Uchinchi son "eng katta"dan katta bo'lsa, endi "eng katta" — uchinchi son.
4. "Eng katta"ni ayting.

</details>
