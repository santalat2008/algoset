---
slug: algo-quick-sort
title: "Quick sort va Python'ning sort() funksiyasi"
track: algorithms
module: 3
order: 3
---

# Quick sort va Python'ning sort() funksiyasi

> **Bu darsda nimani o'rganasiz:** tayanch element atrofida bo'lish g'oyasini, quick sort algoritmini va amalda Python'ning tayyor saralashidan qanday samarali foydalanishni.

## Quick sort g'oyasi

**Quick sort** (tez saralash) ham "bo'l va hukmron bo'l" usuliga asoslangan, lekin boshqacha ishlaydi:

1. Ro'yxatdan bitta **tayanch element** (*pivot*) tanlanadi.
2. Elementlar uch guruhga ajratiladi: tayanchdan **kichiklar**, unga **tenglar** va undan **kattalar**.
3. Kichiklar va kattalar guruhlari **rekursiv** saralanadi.
4. Natija: `kichiklar + tenglar + kattalar`.

```python
import random

def quick_sort(a):
    if len(a) <= 1:
        return a
    tayanch = random.choice(a)
    kichik = [x for x in a if x < tayanch]
    teng = [x for x in a if x == tayanch]
    katta = [x for x in a if x > tayanch]
    return quick_sort(kichik) + teng + quick_sort(katta)

print(quick_sort([3, 6, 8, 10, 1, 2, 1]))
```

**Natija:**

```text
[1, 1, 2, 3, 6, 8, 10]
```

## Murakkabligi

- **O'rtacha** `O(n log n)`: tayanch ro'yxatni taxminan teng ikkiga bo'lsa.
- **Eng yomon holatda** `O(n²)`: tayanch har safar eng kichik yoki eng katta element bo'lib qolsa (masalan, saralangan ro'yxatda doim birinchi element tayanch qilib olinsa).

Shuning uchun tayanch **tasodifiy** tanlanadi (`random.choice`). Bunda eng yomon holat deyarli hech qachon yuz bermaydi.

## Amalda: Python'ning sort() funksiyasi

Haqiqiy masalalarda saralashni **o'zingiz yozmang**. Python'ning `sorted()` va `.sort()` funksiyalari **Timsort** algoritmidan foydalanadi:
- har doim `O(n log n)`,
- **barqaror**,
- C tilida yozilgan, shuning uchun o'zingiz yozgan har qanday saralashdan **10–100 baravar tez**.

```python
a = [5, 2, 9, 1]
a.sort()                       # joyida saralaydi
b = sorted([5, 2, 9, 1], reverse=True)
print(a, b)
```

**Natija:**

```text
[1, 2, 5, 9] [9, 5, 2, 1]
```

## key bilan saralash — eng muhim mahorat

```python
nuqtalar = [(3, 1), (1, 2), (2, 2), (1, 1)]
print(sorted(nuqtalar))                                  # avval x, keyin y bo'yicha
print(sorted(nuqtalar, key=lambda p: p[1]))              # faqat y bo'yicha (barqaror)
print(sorted(nuqtalar, key=lambda p: (p[1], -p[0])))     # y o'sish, x kamayish
```

**Natija:**

```text
[(1, 1), (1, 2), (2, 2), (3, 1)]
[(3, 1), (1, 1), (1, 2), (2, 2)]
[(3, 1), (1, 1), (2, 2), (1, 2)]
```

Satrlarni uzunligi, keyin alifbo bo'yicha saralash:

```python
sozlar = ["nok", "olma", "anor", "uzum", "bexi"]
print(sorted(sozlar, key=lambda s: (len(s), s)))
```

**Natija:**

```text
['nok', 'anor', 'bexi', 'olma', 'uzum']
```

## Indekslarni saralash

Ba'zan elementlarning **asl o'rinlari** kerak bo'ladi:

```python
a = [40, 10, 30, 20]
tartib = sorted(range(len(a)), key=lambda i: a[i])
print(tartib)
```

**Natija:**

```text
[1, 3, 2, 0]
```

Bu "eng kichik element dastlab qaysi o'rinda edi?" degan savolga javob beradi.

## Saralash masalani osonlashtiradi

Ko'p masalalar saralashdan keyin juda soddalashadi.

**Misol:** eng yaqin ikki sonning ayirmasi. Saralangandan keyin eng yaqin sonlar albatta **qo'shni** bo'lib qoladi:

```python
a = [30, 5, 20, 9, 1]
a.sort()
print(min(a[i + 1] - a[i] for i in range(len(a) - 1)))
```

**Natija:**

```text
4
```

`O(n²)` (barcha juftliklar) o'rniga `O(n log n)` (saralash + bitta o'tish).

## Ko'p uchraydigan xatolar

- ❌ Quick sort'da tayanchni doim birinchi element qilib olish. Saralangan ma'lumotda bu `O(n²)` beradi va rekursiya juda chuqur bo'lib ketadi.
- ❌ `a = a.sort()` → `a` ning qiymati `None` bo'lib qoladi.
- ❌ Ikki xil tartib kerak bo'lganda (biri o'sish, biri kamayish) `reverse=True` ishlatish. ✅ Kalitda minus ishlating: `key=lambda x: (x[0], -x[1])`.

## Xulosa

- Quick sort: tayanch atrofida bo'lish → rekursiya. O'rtacha `O(n log n)`.
- Amalda doim `sorted()` / `.sort()` dan foydalaning: ular tez va barqaror.
- `key` va tuple kalitlar istalgan murakkab tartibni beradi.
- Saralash ko'p masalalarni `O(n²)` dan `O(n log n)` ga tushiradi.

## Mashqlar

### 1. Oson — Juft-toq
Sonlarni shunday saralangki, avval barcha juft sonlar (o'sish tartibida), keyin barcha toq sonlar (o'sish tartibida) kelsin.

<details><summary>Yechim</summary>

```python
a = [5, 2, 8, 1, 4, 7]
print(sorted(a, key=lambda x: (x % 2, x)))
```

</details>

### 2. O'rta — Eng katta son
Musbat sonlar ro'yxati berilgan. Ularni yonma-yon yozib, eng katta son hosil qiling: `[3, 30, 34, 5, 9]` → `9534330`.

<details><summary>Maslahat</summary>

`a` va `b` ni solishtirish uchun `a+b` va `b+a` satrlarini solishtiring. `functools.cmp_to_key` dan foydalaning.

</details>

<details><summary>Yechim</summary>

```python
from functools import cmp_to_key
a = list(map(str, [3, 30, 34, 5, 9]))
def taqqos(x, y):
    if x + y > y + x:
        return -1
    if x + y < y + x:
        return 1
    return 0
print("".join(sorted(a, key=cmp_to_key(taqqos))))
```

</details>

### 3. Qiyin — Uchrashuvlar
`n` ta uchrashuvning boshlanish va tugash vaqtlari berilgan. Bir odam barcha uchrashuvlarga qatnasha oladimi (hech qaysi ikkitasi ustma-ust tushmaydimi)?

<details><summary>Maslahat</summary>

Uchrashuvlarni boshlanish vaqti bo'yicha saralang va qo'shnilarni tekshiring.

</details>

<details><summary>Yechim</summary>

```python
u = [(9, 10), (1, 3), (4, 8), (3, 4)]
u.sort()
ok = all(u[i][1] <= u[i + 1][0] for i in range(len(u) - 1))
print("YES" if ok else "NO")
```

</details>
