---
slug: py-dict
title: "Dict (lug'at)"
track: python
module: 7
order: 3
---

# Dict (lug'at)

> **Bu darsda nimani o'rganasiz:** ma'lumotni "kalit → qiymat" juftliklari ko'rinishida saqlashni, sanash masalalarini yechishni va lug'atni aylanib chiqishni.

## Nima bu?

Oddiy lug'at kitobini eslang: har bir **so'z** (kalit) uchun uning **tarjimasi** (qiymat) bor. So'zni bilsangiz, tarjimasini darhol topasiz.

**Dict** (*dictionary*, lug'at) — **kalit → qiymat** juftliklarini saqlaydigan tuzilma:

```python
tarjima = {"olma": "apple", "nok": "pear", "uzum": "grape"}
print(tarjima["nok"])
print(len(tarjima))
```

**Natija:**

```text
pear
3
```

- Jingalak qavs `{ }`, har bir juftlik `kalit: qiymat` ko'rinishida yoziladi.
- Qiymatga **kalit** orqali murojaat qilinadi: `d[kalit]`.
- Kalitlar **takrorlanmaydi**, qiymatlar esa takrorlanishi mumkin.

## Nima uchun kerak?

- Telefon kitobi: ism → raqam.
- Ombor: mahsulot → soni.
- **Sanash**: har bir so'z matnda necha marta uchragan?

Ro'yxatda biror narsani topish uchun hammasini ko'rib chiqish kerak bo'ladi. Lug'atda esa kalit bo'yicha qidirish **bir zumda** bajariladi.

## Qo'shish, o'zgartirish, o'chirish

```python
ombor = {"olma": 10}
ombor["nok"] = 5        # yangi kalit qo'shish
ombor["olma"] += 3      # mavjud qiymatni o'zgartirish
print(ombor)
del ombor["nok"]        # o'chirish
print(ombor)
print("olma" in ombor, "nok" in ombor)
```

**Natija:**

```text
{'olma': 13, 'nok': 5}
{'olma': 13}
True False
```

`in` — **kalit** bor-yo'qligini tekshiradi (qiymatni emas).

## Mavjud bo'lmagan kalit

```text
d = {"a": 1}
print(d["b"])   # KeyError: 'b'
```

Xatodan saqlanish uchun **`get`** metodidan foydalaning:

```python
d = {"a": 1}
print(d.get("b"))
print(d.get("b", 0))
```

**Natija:**

```text
None
0
```

`d.get(kalit, standart)` — kalit bo'lmasa, `standart` qiymatni qaytaradi. `None` esa "hech narsa yo'q" degan maxsus qiymat.

## Klassik masala: sanash

Har bir so'z necha marta uchraganini sanaymiz:

**Kiritish:**

```text
olma nok olma uzum olma nok
```

```python
sozlar = input().split()
sanoq = {}
for s in sozlar:
    sanoq[s] = sanoq.get(s, 0) + 1
print(sanoq)
```

**Natija:**

```text
{'olma': 3, 'nok': 2, 'uzum': 1}
```

`sanoq.get(s, 0) + 1` — "hozirgi sanoqni ol (bo'lmasa 0), unga 1 qo'sh". Bu usulni yodlab oling!

## Lug'atni aylanib chiqish

```python
ballar = {"Ali": 85, "Vali": 92, "Laylo": 78}
for ism in ballar:
    print(ism, end=" ")
print()
for ism, ball in ballar.items():
    print(f"{ism} -> {ball}")
print(list(ballar.keys()))
print(list(ballar.values()))
```

**Natija:**

```text
Ali Vali Laylo 
Ali -> 85
Vali -> 92
Laylo -> 78
['Ali', 'Vali', 'Laylo']
[85, 92, 78]
```

- `for k in d:` — faqat kalitlar bo'ylab yuradi.
- `d.items()` — `(kalit, qiymat)` juftliklari.
- `d.keys()` va `d.values()` — kalitlar va qiymatlar.

Lug'at elementlari **qo'shilgan tartibda** saqlanadi.

## Lug'atni saralab chiqarish

```python
ballar = {"Ali": 85, "Vali": 92, "Laylo": 78}
for ism in sorted(ballar):
    print(ism, ballar[ism])
```

**Natija:**

```text
Ali 85
Laylo 78
Vali 92
```

Qiymat bo'yicha saralashni funksiyalar bo'limida (`sorted(..., key=...)`) o'rganamiz.

## Ko'p uchraydigan xatolar

- ❌ Mavjud bo'lmagan kalitga `d[k] += 1` qilish → `KeyError`. ✅ `d[k] = d.get(k, 0) + 1`.
- ❌ Ro'yxatni kalit qilish: `{[1, 2]: "a"}` → `TypeError`. ✅ Tuple ishlating: `{(1, 2): "a"}`.
- ❌ `in` qiymatlarni tekshiradi deb o'ylash. Aslida `in` faqat kalitlarni tekshiradi. Qiymat uchun `x in d.values()` deb yozing.
- ❌ Sikl davomida lug'atga yangi kalit qo'shish yoki undan kalit o'chirish → `RuntimeError`.

## Xulosa

- Dict — `kalit: qiymat` juftliklari, kalit bo'yicha qidirish juda tez.
- `d.get(k, 0)` — xatosiz o'qish.
- Sanash shabloni: `d[x] = d.get(x, 0) + 1`.
- `for k, v in d.items():` — barcha juftliklarni aylanib chiqish.

## Mashqlar

### 1. Oson — Telefon kitobi
`kitob = {"Ali": "901112233", "Vali": "935556677"}`. Ism kiritiladi. Raqamni chiqaring, agar ism topilmasa `topilmadi` chiqaring.

<details><summary>Yechim</summary>

```python
kitob = {"Ali": "901112233", "Vali": "935556677"}
ism = input()
print(kitob.get(ism, "topilmadi"))
```

</details>

### 2. O'rta — Eng ko'p uchragan harf
So'z berilgan. Unda eng ko'p uchragan harfni chiqaring. Bir nechta bo'lsa, alifbo bo'yicha birinchisini chiqaring.

<details><summary>Yechim</summary>

```python
s = input()
sanoq = {}
for h in s:
    sanoq[h] = sanoq.get(h, 0) + 1
eng = None
for h in sorted(sanoq):
    if eng is None or sanoq[h] > sanoq[eng]:
        eng = h
print(eng)
```

</details>

### 3. Qiyin — Anagramma
Ikki so'z berilgan. Ular bir xil harflardan bir xil miqdorda tuzilgan bo'lsa (masalan, `"listen"` va `"silent"`), `YES` chiqaring, aks holda `NO`.

<details><summary>Maslahat</summary>

Ikkala so'z uchun harflar sanog'ini lug'atda hisoblang va lug'atlarni `==` bilan solishtiring. Yoki `sorted(a) == sorted(b)`.

</details>

<details><summary>Yechim</summary>

```python
a = input()
b = input()
da = {}
db = {}
for h in a:
    da[h] = da.get(h, 0) + 1
for h in b:
    db[h] = db.get(h, 0) + 1
print("YES" if da == db else "NO")
```

</details>
