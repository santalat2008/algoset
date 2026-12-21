---
slug: algo-big-o
title: "Vaqt murakkabligi: Big-O"
track: algorithms
module: 1
order: 2
---

# Vaqt murakkabligi: Big-O

> **Bu darsda nimani o'rganasiz:** algoritm tezligini soniyalarda emas, **amallar soni** orqali baholashni va eng muhim murakkablik sinflarini.

## Nima bu?

Algoritm tezligini soniyalar bilan o'lchash noqulay: bir xil kod kuchli kompyuterda tez, eski kompyuterda esa sekin ishlaydi.

Shuning uchun boshqa savol beramiz: **kiritish hajmi `n` oshganda, amallar soni qanday o'sadi?**

**Vaqt murakkabligi** — algoritm bajaradigan amallar sonining `n` ga bog'liqligi. U **Big-O** (o'qilishi: "katta O") belgisi bilan yoziladi: `O(n)`, `O(n²)`, `O(log n)`.

## Asosiy qoidalar

Big-O faqat **eng tez o'sadigan qismni** hisobga oladi va **o'zgarmas ko'paytuvchilarni tashlab yuboradi**:

- `3n + 5` → `O(n)`
- `n² + 100n` → `O(n²)` (katta `n` larda `n²` hammasidan ustun keladi)
- `500` → `O(1)` (`n` ga bog'liq emas)

Nega bunday? Chunki `n = 1 000 000` bo'lganda `n²` = 10¹², `100n` esa atigi 10⁸. Bunda ikkinchi qism ahamiyatsiz bo'lib qoladi.

## Eng muhim murakkablik sinflari

Tezdan sekinga qarab:

| Big-O | Nomi | Misol | `n = 10⁶` da amallar |
|---|---|---|---|
| `O(1)` | o'zgarmas | `a[i]`, formula | 1 |
| `O(log n)` | logarifmik | ikkilik qidiruv | ~20 |
| `O(n)` | chiziqli | bitta sikl, `sum(a)` | 10⁶ |
| `O(n log n)` | | saralash | ~2·10⁷ |
| `O(n²)` | kvadratik | ikkita ichma-ich sikl | 10¹² ❌ |
| `O(2ⁿ)` | eksponensial | barcha qism-to'plamlar | aql bovar qilmas ❌ |
| `O(n!)` | faktorial | barcha o'rin almashtirishlar | ❌ |

## Kodga qarab Big-O ni aniqlash

**O(1)** — `n` ga bog'liq emas:

```python
def birinchi(a):
    return a[0]
```

**O(n)** — bitta sikl, `n` marta aylanadi:

```python
def yigindi(a):
    s = 0
    for x in a:
        s += x
    return s
```

**O(n²)** — ichma-ich ikkita sikl:

```python
def juftliklar_soni(a):
    n = len(a)
    k = 0
    for i in range(n):
        for j in range(i + 1, n):
            if a[i] == a[j]:
                k += 1
    return k

print(juftliklar_soni([1, 2, 1, 1]))
```

**Natija:**

```text
3
```

Ichki sikl taxminan `n²/2` marta ishlaydi. Big-O ko'paytuvchi `1/2` ni tashlab yuboradi, natija — `O(n²)`.

**O(log n)** — har qadamda masala **ikki baravar** kichrayadi:

```python
def necha_marta_ikkiga(n):
    qadam = 0
    while n > 1:
        n //= 2
        qadam += 1
    return qadam

print(necha_marta_ikkiga(1_000_000))
```

**Natija:**

```text
19
```

Million sonni bor-yo'g'i 19 marta ikkiga bo'lib, 1 gacha kamaytirish mumkin. **Logarifm** (`log₂ n`) — `n` ni 1 ga yetkazish uchun uni necha marta ikkiga bo'lish kerakligini bildiradi.

## Ketma-ket va ichma-ich

- **Ketma-ket** kelgan qismlarning murakkabliklari **qo'shiladi**: `O(n) + O(n²)` = `O(n²)`, ya'ni kattasi qoladi.
- **Ichma-ich** joylashgan qismlarning murakkabliklari **ko'paytiriladi**: `n` marta aylanadigan sikl ichida `O(log n)` → `O(n log n)`.

## Python'ning yashirin narxlari

Ba'zi qisqa yozuvlar aslida **sikl** hisoblanadi!

| Amal | Murakkablik |
|---|---|
| `a[i]`, `a.append(x)`, `a.pop()` | `O(1)` |
| `x in royxat`, `royxat.index(x)`, `royxat.count(x)` | `O(n)` ⚠️ |
| `royxat.pop(0)`, `royxat.insert(0, x)` | `O(n)` ⚠️ |
| `x in toplam`, `d[k]`, `x in lugat` | `O(1)` (o'rtacha) |
| `sum(a)`, `max(a)`, `min(a)`, `a[:]` | `O(n)` |
| `sorted(a)`, `a.sort()` | `O(n log n)` |

Bu sekin kod, garchi unda bitta sikl ko'rinsa ham:

```text
for x in a:            # n marta
    if x in b:         # b — ro'yxat: har safar O(n)
        ...
# Jami: O(n²)!
```

`b` ni `set(b)` ga aylantirsak, kod `O(n)` bo'ladi.

## Ko'p uchraydigan xatolar

- ❌ "Ko'rinishda bitta sikl bor, demak `O(n)`". Sikl ichida `in royxat`, `.index()`, `.count()` yoki kesish bo'lsa, ular ham hisobga olinishi kerak.
- ❌ Ko'paytuvchilarni hisoblashga urinish: `O(2n)` deb yozilmaydi, `O(n)` deb yoziladi.
- ❌ Kichik misolda tez ishladi, demak tez deb o'ylash. Murakkablik **katta `n`** larda namoyon bo'ladi.

## Xulosa

- Big-O — `n` oshganda amallar soni qanday o'sishini ko'rsatadi.
- Ko'paytuvchilar va kichik qismlar tashlab yuboriladi.
- Tartib: `1 < log n < n < n log n < n² < 2ⁿ < n!`.
- `x in royxat` `O(n)` bo'ladi, `x in toplam` esa `O(1)`.

## Mashqlar

### 1. Oson — Murakkablikni aniqlang
Har bir kod uchun Big-O ni ayting:

```text
# A
for i in range(n):
    print(i)
# B
for i in range(n):
    for j in range(n):
        print(i, j)
# C
i = 1
while i < n:
    i *= 2
```

<details><summary>Yechim</summary>

A — `O(n)`, B — `O(n²)`, C — `O(log n)`.

</details>

### 2. O'rta — Yashirin kvadrat
Bu kodning murakkabligi qanday? Uni qanday tezlashtirish mumkin?

```text
unikal = []
for x in a:
    if x not in unikal:
        unikal.append(x)
```

<details><summary>Yechim</summary>

`x not in unikal` amali `O(n)`, sikl esa `n` marta aylanadi. Jami: `O(n²)`. Tezlashtirish uchun ko'rilgan elementlarni `set` da saqlaymiz:

```python
a = [3, 1, 3, 2, 1]
korilgan = set()
unikal = []
for x in a:
    if x not in korilgan:
        korilgan.add(x)
        unikal.append(x)
print(unikal)
```

</details>

### 3. Qiyin — Ichki sikl
Bu kodning murakkabligi qanday? (Diqqat: ichki sikl qayerdan boshlanayotganiga qarang.)

```text
for i in range(1, n + 1):
    j = i
    while j <= n:
        j += i
```

<details><summary>Maslahat</summary>

`i` qadam uchun ichki sikl taxminan `n / i` marta aylanadi. `n/1 + n/2 + n/3 + ... + n/n` yig'indisi nimaga teng?

</details>

<details><summary>Yechim</summary>

`n · (1 + 1/2 + 1/3 + ... + 1/n)` ≈ `n · ln n`. Demak murakkablik `O(n log n)`. Bu natija tub sonlarni topish (Eratosfen g'alviri) va bo'luvchilarni sanash masalalarida juda ko'p uchraydi.

</details>
