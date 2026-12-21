---
slug: algo-heap
title: "Uyum (heap) va heapq"
track: algorithms
module: 6
order: 4
---

# Uyum (heap) va heapq

> **Bu darsda nimani o'rganasiz:** eng kichik elementni doim tez olish imkonini beruvchi uyum tuzilmasini, Python'ning `heapq` modulini va "eng katta k ta" turidagi masalalarni.

## Muammo

Ro'yxatga doim yangi sonlar qo'shilib turibdi va har safar **eng kichigini** olish kerak. Masalan, kasalxonadagi navbatda eng og'ir bemor birinchi qabul qilinadi.

- Har safar `min()` → `O(n)`. Bu sekin.
- Har safar saralash → `O(n log n)`. Bu yanada sekin.

**Uyum** (*heap*) ikkala amalni ham **`O(log n)`** vaqtda bajaradi.

## Uyum nima?

**Uyum** — maxsus tartibdagi **binar daraxt**. **Daraxt** — har bir elementning (tugunning) "bolalari" bo'lgan tuzilma. **Binar** daraxtda har bir tugunning ko'pi bilan ikkita bolasi bo'ladi. **Min-uyumda** har bir ota tugun o'z bolalaridan **kichik yoki teng** bo'ladi. Shuning uchun eng kichik element doim **tepada** (ildizda) turadi.

```text
          1
        /   \
       3     2
      / \   /
     7   4 5
```

Daraxt oddiy ro'yxatda saqlanadi: `[1, 3, 2, 7, 4, 5]`. `i`-tugunning bolalari `2i+1` va `2i+2` o'rinlarda turadi.

- Element qo'shilganda u oxiriga qo'yiladi va o'z joyini topguncha **yuqoriga suziladi**: `O(log n)`.
- Tepadagi element olinganda, oxirgi element tepaga qo'yiladi va **pastga cho'kadi**: `O(log n)`.

## heapq moduli

Python'da tayyor `heapq` moduli oddiy ro'yxatni **min-uyum** sifatida ishlatadi:

```python
import heapq
h = []
for x in [5, 1, 8, 3, 2]:
    heapq.heappush(h, x)
print(h[0])                  # eng kichigi (olmasdan)
print(heapq.heappop(h))      # eng kichigini olish
print(heapq.heappop(h))
print(len(h))
```

**Natija:**

```text
1
1
2
3
```

Tayyor ro'yxatni uyumga aylantirish (`O(n)`):

```python
import heapq
a = [9, 4, 7, 1, 8]
heapq.heapify(a)
print([heapq.heappop(a) for _ in range(5)])
```

**Natija:**

```text
[1, 4, 7, 8, 9]
```

## Max-uyum

Python'da faqat min-uyum bor. Eng **kattasi** kerak bo'lsa, sonlarni **minus** bilan saqlang:

```python
import heapq
h = []
for x in [5, 1, 8, 3]:
    heapq.heappush(h, -x)
print(-heapq.heappop(h), -heapq.heappop(h))
```

**Natija:**

```text
8 5
```

## Tuple bilan ustuvorlik navbati

**Ustuvorlik navbati** (*priority queue*) — har bir elementning "muhimlik darajasi" bo'lgan navbat. Uyumga tuple qo'yilsa, tuple'lar birinchi elementi bo'yicha solishtiriladi:

```python
import heapq
bemorlar = []
heapq.heappush(bemorlar, (3, "Ali"))      # (ustuvorlik, ism): kichik = muhimroq
heapq.heappush(bemorlar, (1, "Vali"))
heapq.heappush(bemorlar, (2, "Laylo"))
while bemorlar:
    daraja, ism = heapq.heappop(bemorlar)
    print(daraja, ism)
```

**Natija:**

```text
1 Vali
2 Laylo
3 Ali
```

Bu g'oya **Deykstra** algoritmining asosi (10-bo'limda ko'ramiz).

## Klassik masala: eng katta k ta element

**`k` o'lchamli min-uyum** saqlaymiz. Uyum hajmi `k` dan oshsa, eng kichigini chiqarib tashlaymiz. Oxirida uyumda eng katta `k` ta element qoladi. Murakkablik: `O(n log k)`.

```python
import heapq
def eng_katta_k(a, k):
    h = []
    for x in a:
        heapq.heappush(h, x)
        if len(h) > k:
            heapq.heappop(h)
    return sorted(h, reverse=True)

print(eng_katta_k([3, 2, 1, 5, 6, 4], 2))
print(heapq.nlargest(3, [3, 2, 1, 5, 6, 4]))
```

**Natija:**

```text
[6, 5]
[6, 5, 4]
```

`heapq.nlargest` va `heapq.nsmallest` — tayyor funksiyalar.

## Klassik masala: k ta saralangan ro'yxatni birlashtirish

```python
import heapq
royxatlar = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
h = [(r[0], i, 0) for i, r in enumerate(royxatlar)]
heapq.heapify(h)
natija = []
while h:
    x, i, j = heapq.heappop(h)
    natija.append(x)
    if j + 1 < len(royxatlar[i]):
        heapq.heappush(h, (royxatlar[i][j + 1], i, j + 1))
print(natija)
```

**Natija:**

```text
[1, 2, 3, 4, 5, 6, 7, 8, 9]
```

## Ko'p uchraydigan xatolar

- ❌ `h[0]` ni olib, uni o'chirildi deb o'ylash. `h[0]` faqat ko'rish uchun. O'chirish uchun `heappop` kerak.
- ❌ Uyum ro'yxatini `h.sort()` yoki `h.append()` bilan o'zgartirish. Bu uyum tartibini buzadi. Doim `heappush` / `heappop` ishlating.
- ❌ `h` ni to'liq saralangan deb o'ylash. Faqat `h[0]` eng kichik ekani kafolatlangan.
- ❌ Max-uyumda minusni qaytarishni unutish.

## Xulosa

- Uyum: eng kichik elementni `O(1)` vaqtda ko'rish, qo'shish va olish esa `O(log n)`.
- `heapq` — min-uyum. Max-uyum uchun `-x` saqlanadi.
- Tuple'lar orqali ustuvorlik navbati hosil qilinadi.
- "Eng katta k ta" masalasi → `k` o'lchamli uyum, `O(n log k)`.

## Mashqlar

### 1. Oson — k-eng kichik
`heapq` bilan ro'yxatdagi 3-eng kichik elementni toping.

<details><summary>Yechim</summary>

```python
import heapq
a = [7, 10, 4, 3, 20, 15]
print(heapq.nsmallest(3, a)[-1])
```

</details>

### 2. O'rta — Toshlar
Har qadamda eng og'ir ikki tosh to'qnashtiriladi. Agar ular teng bo'lsa, ikkalasi ham yo'qoladi. Aks holda farqi qoladi. Oxirida qolgan tosh og'irligini toping (tosh qolmasa `0`).

<details><summary>Yechim</summary>

```python
import heapq
h = [-x for x in [2, 7, 4, 1, 8, 1]]
heapq.heapify(h)
while len(h) > 1:
    a = -heapq.heappop(h)
    b = -heapq.heappop(h)
    if a != b:
        heapq.heappush(h, -(a - b))
print(-h[0] if h else 0)
```

</details>

### 3. Qiyin — Arqonlarni ulash
`n` ta arqon berilgan. Ikki arqonni ulash narxi ularning uzunliklari yig'indisiga teng. Barcha arqonlarni bittaga ulashning eng kam umumiy narxini toping.

<details><summary>Maslahat</summary>

Har doim eng qisqa ikkita arqonni ulang. Bu ochko'z yondashuv (keyingi bo'limda ko'ramiz).

</details>

<details><summary>Yechim</summary>

```python
import heapq
h = [4, 3, 2, 6]
heapq.heapify(h)
narx = 0
while len(h) > 1:
    a = heapq.heappop(h)
    b = heapq.heappop(h)
    narx += a + b
    heapq.heappush(h, a + b)
print(narx)
```

</details>
