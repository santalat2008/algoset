---
slug: algo-oddiy-saralash
title: "Oddiy saralashlar: bubble, selection, insertion"
track: algorithms
module: 3
order: 1
---

# Oddiy saralashlar: bubble, selection, insertion

> **Bu darsda nimani o'rganasiz:** saralash nima ekanini va `O(n²)` vaqtda ishlaydigan uchta klassik saralash algoritmini.

## Nima bu?

**Saralash** — elementlarni ma'lum tartibda (odatda o'sish tartibida) joylashtirish. Ko'p masalalar saralashdan keyin ancha osonlashadi: eng kichik va eng kattasini topish, takrorlarni aniqlash, ikkilik qidiruv.

Python'da tayyor `sorted()` bor. Lekin saralash qanday ishlashini bilish fikrlashni rivojlantiradi va ko'p algoritmlarning asosini tushunishga yordam beradi.

## 1. Bubble sort (pufakcha usuli)

**G'oya:** qo'shni elementlarni solishtiramiz. Agar ular noto'g'ri tartibda bo'lsa, o'rnini almashtiramiz. Har bir to'liq o'tishda eng katta element pufakcha kabi oxiriga "suzib chiqadi".

```python
def bubble_sort(a):
    a = a.copy()
    n = len(a)
    for i in range(n - 1):
        almashdi = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                almashdi = True
        if not almashdi:      # hech narsa almashmadi → ro'yxat allaqachon saralangan
            break
    return a

print(bubble_sort([5, 1, 4, 2, 8]))
```

**Natija:**

```text
[1, 2, 4, 5, 8]
```

Qadamlar (`[5, 1, 4, 2, 8]`):
- 1-o'tish: `[1, 4, 2, 5, 8]` — 8 joyida.
- 2-o'tish: `[1, 2, 4, 5, 8]` — 5 joyida.
- 3-o'tish: hech narsa almashmadi → to'xtaymiz.

## 2. Selection sort (tanlash usuli)

**G'oya:** saralanmagan qismdan **eng kichigini** topamiz va uni saralanmagan qismning boshiga qo'yamiz.

```python
def selection_sort(a):
    a = a.copy()
    n = len(a)
    for i in range(n):
        eng_kichik = i
        for j in range(i + 1, n):
            if a[j] < a[eng_kichik]:
                eng_kichik = j
        a[i], a[eng_kichik] = a[eng_kichik], a[i]
    return a

print(selection_sort([64, 25, 12, 22, 11]))
```

**Natija:**

```text
[11, 12, 22, 25, 64]
```

## 3. Insertion sort (qo'yish usuli)

**G'oya:** qo'ldagi kartalarni saralashga o'xshaydi. Har bir yangi kartani allaqachon saralangan kartalar orasiga **o'z joyiga qo'yamiz**.

```python
def insertion_sort(a):
    a = a.copy()
    for i in range(1, len(a)):
        x = a[i]
        j = i - 1
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]      # kattaroq elementni o'ngga suramiz
            j -= 1
        a[j + 1] = x
    return a

print(insertion_sort([12, 11, 13, 5, 6]))
```

**Natija:**

```text
[5, 6, 11, 12, 13]
```

Insertion sort deyarli saralangan ma'lumotlarda juda tez ishlaydi (`O(n)` ga yaqin).

## Taqqoslash

| Algoritm | Eng yomon holat | Eng yaxshi holat | Barqaror? |
|---|---|---|---|
| Bubble | `O(n²)` | `O(n)` | Ha |
| Selection | `O(n²)` | `O(n²)` | Yo'q |
| Insertion | `O(n²)` | `O(n)` | Ha |

**Barqaror** (*stable*) saralash — teng elementlarning **dastlabki tartibini** saqlaydigan saralash. Masalan, talabalarni ball bo'yicha saralasak, ballari teng talabalar oldingi tartibda qoladi.

Uchalasi ham `O(n²)`, demak ular faqat `n ≤ 5000` atrofida ishlaydi. Keyingi darslarda `O(n log n)` algoritmlarni o'rganamiz.

## Ko'p uchraydigan xatolar

- ❌ Bubble sort'da ichki sikl chegarasini noto'g'ri olish: `range(n)` bo'lsa, `a[j + 1]` → `IndexError`.
- ❌ Insertion sort'da `j >= 0` shartini unutish → manfiy indeks ro'yxat oxiriga murojaat qiladi va natija buziladi.
- ❌ Haqiqiy masalada `O(n²)` saralashni `n = 10⁵` uchun ishlatish. ✅ `sorted()` dan foydalaning.

## Xulosa

- Bubble — qo'shnilarni almashtiradi, Selection — eng kichigini tanlaydi, Insertion — o'z joyiga qo'yadi.
- Uchalasi ham `O(n²)`: o'rganish uchun yaxshi, katta ma'lumotlar uchun yaramaydi.
- Barqaror saralash teng elementlar tartibini saqlaydi.

## Mashqlar

### 1. Oson — Kamayish tartibida
`bubble_sort` ni kamayish tartibida saralaydigan qilib o'zgartiring.

<details><summary>Yechim</summary>

```python
def bubble_desc(a):
    a = a.copy()
    n = len(a)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if a[j] < a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

print(bubble_desc([3, 1, 4, 1, 5]))
```

</details>

### 2. O'rta — Almashtirishlar soni
Bubble sort ro'yxatni saralash uchun **necha marta** almashtirish bajarishini sanang (`[3, 1, 2]` → `2`).

<details><summary>Yechim</summary>

```python
def almashtirishlar(a):
    a = a.copy()
    k = 0
    n = len(a)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                k += 1
    return k

print(almashtirishlar([3, 1, 2]))
```

Bu son ro'yxatdagi **inversiyalar** soniga teng. Inversiya — `i < j` va `a[i] > a[j]` bo'lgan juftlik.

</details>

### 3. Qiyin — k-eng kichik
Selection sort g'oyasidan foydalanib, ro'yxatni to'liq saralamasdan `k`-eng kichik elementni toping (faqat `k` ta o'tish yetarli).

<details><summary>Yechim</summary>

```python
def k_kichik(a, k):
    a = a.copy()
    for i in range(k):
        m = i
        for j in range(i + 1, len(a)):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
    return a[k - 1]

print(k_kichik([7, 10, 4, 3, 20, 15], 3))
```

</details>
