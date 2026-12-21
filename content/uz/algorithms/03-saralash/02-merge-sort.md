---
slug: algo-merge-sort
title: "Merge sort (birlashtirib saralash)"
track: algorithms
module: 3
order: 2
---

# Merge sort (birlashtirib saralash)

> **Bu darsda nimani o'rganasiz:** "bo'l va hukmron bo'l" g'oyasini, ikkita saralangan ro'yxatni birlashtirishni va `O(n log n)` vaqtda ishlaydigan merge sort algoritmini.

## "Bo'l va hukmron bo'l" (divide and conquer)

Bu katta masalani yechishning kuchli usuli:
1. **Bo'l** — masalani kichikroq qismlarga ajrat.
2. **Hukmron bo'l** — har bir qismni (odatda rekursiv) yech.
3. **Birlashtir** — qismlarning javoblaridan umumiy javobni yasa.

## 1-qadam: ikki saralangan ro'yxatni birlashtirish

Ikki **saralangan** ro'yxat berilgan bo'lsa, ularni bitta saralangan ro'yxatga `O(n)` vaqtda birlashtirish mumkin. Ikkala ro'yxatning boshiga bittadan **ko'rsatkich** (indeks) qo'yamiz. Har qadamda ikkalasidan kichigini olib, ko'rsatkichni oldinga suramiz:

```python
def birlashtir(a, b):
    natija = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            natija.append(a[i])
            i += 1
        else:
            natija.append(b[j])
            j += 1
    natija.extend(a[i:])    # qolganlari
    natija.extend(b[j:])
    return natija

print(birlashtir([1, 4, 7], [2, 3, 8, 9]))
```

**Natija:**

```text
[1, 2, 3, 4, 7, 8, 9]
```

## 2-qadam: merge sort

**G'oya:** ro'yxatni ikkiga bo'lamiz, har bir yarmini **rekursiv** saralaymiz, keyin ularni birlashtiramiz. Bitta elementdan iborat ro'yxat allaqachon saralangan, bu — asosiy holat.

```python
def merge_sort(a):
    if len(a) <= 1:
        return a
    orta = len(a) // 2
    chap = merge_sort(a[:orta])
    ong = merge_sort(a[orta:])
    return birlashtir(chap, ong)

def birlashtir(a, b):
    natija = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            natija.append(a[i]); i += 1
        else:
            natija.append(b[j]); j += 1
    return natija + a[i:] + b[j:]

print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
```

**Natija:**

```text
[3, 9, 10, 27, 38, 43, 82]
```

Jarayon:

```text
[38, 27, 43, 3, 9, 82, 10]
      /                \
[38, 27, 43]       [3, 9, 82, 10]
  /     \            /       \
[38]  [27, 43]    [3, 9]   [82, 10]
       /  \        / \       /  \
     [27] [43]   [3] [9]  [82] [10]
--- endi birlashtiramiz ---
[38] [27, 43] → [27, 38, 43]
[3, 9] [10, 82] → [3, 9, 10, 82]
→ [3, 9, 10, 27, 38, 43, 82]
```

## Nega O(n log n)?

- Ro'yxat har safar ikkiga bo'linadi, shuning uchun **`log n` ta qavat** hosil bo'ladi.
- Har bir qavatda birlashtirish jami `O(n)` vaqt oladi.
- Jami: `O(n) × log n` = **`O(n log n)`**.

`n = 10⁶` uchun bu taxminan 2·10⁷ ta amal. `O(n²)` bo'lganda esa 10¹² ta amal kerak bo'lardi.

Merge sort **barqaror** (`<=` tufayli teng elementlar tartibi saqlanadi) va **har doim** `O(n log n)` vaqtda ishlaydi. Kamchiligi: `O(n)` qo'shimcha xotira talab qiladi.

## Bonus: inversiyalarni sanash

**Inversiya** — `i < j` va `a[i] > a[j]` bo'lgan juftlik. Merge sort bilan inversiyalarni `O(n log n)` vaqtda sanash mumkin: birlashtirishda `b[j]` element `a[i]` dan oldin olinsa, demak u `a` da qolgan **barcha** elementlardan kichik.

```python
def sanash(a):
    if len(a) <= 1:
        return a, 0
    m = len(a) // 2
    chap, x = sanash(a[:m])
    ong, y = sanash(a[m:])
    natija, inv = [], x + y
    i = j = 0
    while i < len(chap) and j < len(ong):
        if chap[i] <= ong[j]:
            natija.append(chap[i]); i += 1
        else:
            natija.append(ong[j]); j += 1
            inv += len(chap) - i
    return natija + chap[i:] + ong[j:], inv

print(sanash([2, 4, 1, 3, 5])[1])
```

**Natija:**

```text
3
```

(Inversiyalar: `(2,1)`, `(4,1)`, `(4,3)`.)

## Ko'p uchraydigan xatolar

- ❌ Asosiy holatni unutish (`len(a) <= 1`) → cheksiz rekursiya.
- ❌ Birlashtirishda qolgan elementlarni qo'shishni unutish (`a[i:]`, `b[j:]`).
- ❌ `<` ishlatish (`<=` o'rniga) → saralash barqaror bo'lmay qoladi.

## Xulosa

- Merge sort: ikkiga bo'l → har bir yarmini saralash → birlashtir.
- Ikki saralangan ro'yxatni ikki ko'rsatkich bilan `O(n)` vaqtda birlashtirish mumkin.
- Murakkablik doim `O(n log n)`, qo'shimcha xotira `O(n)`, saralash barqaror.

## Mashqlar

### 1. Oson — Uchta ro'yxat
Uchta saralangan ro'yxatni bitta saralangan ro'yxatga birlashtiring (`birlashtir` ni ikki marta ishlating).

<details><summary>Yechim</summary>

```python
def birlashtir(a, b):
    r, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            r.append(a[i]); i += 1
        else:
            r.append(b[j]); j += 1
    return r + a[i:] + b[j:]

print(birlashtir(birlashtir([1, 5], [2, 6]), [3, 4]))
```

</details>

### 2. O'rta — Umumiy elementlar
Ikki saralangan ro'yxat berilgan. Ikkalasida ham bor elementlarni `O(n + m)` vaqtda toping (ikki ko'rsatkich bilan, `set` ishlatmasdan).

<details><summary>Yechim</summary>

```python
a = [1, 2, 4, 5, 6]
b = [2, 3, 5, 7]
i = j = 0
umumiy = []
while i < len(a) and j < len(b):
    if a[i] == b[j]:
        umumiy.append(a[i]); i += 1; j += 1
    elif a[i] < b[j]:
        i += 1
    else:
        j += 1
print(umumiy)
```

</details>

### 3. Qiyin — Inversiyalar (katta n)
`n ≤ 2·10⁵` ta son berilgan. Inversiyalar sonini toping. `O(n²)` yechim o'tmaydi.

<details><summary>Yechim</summary>

Darsdagi `sanash` funksiyasidan foydalaning. Rekursiya chuqurligi faqat `log n` ≈ 18 bo'lgani uchun limitni oshirish shart emas.

```python
import sys
def sanash(a):
    if len(a) <= 1:
        return a, 0
    m = len(a) // 2
    l, x = sanash(a[:m])
    r, y = sanash(a[m:])
    res, inv, i, j = [], x + y, 0, 0
    while i < len(l) and j < len(r):
        if l[i] <= r[j]:
            res.append(l[i]); i += 1
        else:
            res.append(r[j]); j += 1
            inv += len(l) - i
    return res + l[i:] + r[j:], inv

data = sys.stdin.read().split()
n = int(data[0])
print(sanash(list(map(int, data[1:1 + n])))[1])
```

</details>
