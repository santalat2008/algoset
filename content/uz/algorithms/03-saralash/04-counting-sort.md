---
slug: algo-counting-sort
title: "Counting sort (sanab saralash)"
track: algorithms
module: 3
order: 4
---

# Counting sort (sanab saralash)

> **Bu darsda nimani o'rganasiz:** qiymatlar kichik oraliqda bo'lganda `O(n + k)` vaqtda saralashni va sanash massivi g'oyasini.

## Nima bu?

Oldingi barcha saralashlar elementlarni bir-biri bilan **solishtirgan**. Solishtirishga asoslangan saralash `O(n log n)` dan tezroq bo'la olmasligi isbotlangan.

**Counting sort** (sanab saralash) esa solishtirmaydi. U har bir qiymat **necha marta uchraganini sanaydi**.

**Shart:** qiymatlar kichik oraliqda bo'lishi kerak, masalan `0 ≤ a[i] ≤ 10⁶`.

## Qanday ishlaydi

Masalan, 0 dan 5 gacha bo'lgan baholar:

```python
def counting_sort(a, eng_katta):
    sanoq = [0] * (eng_katta + 1)
    for x in a:
        sanoq[x] += 1
    natija = []
    for qiymat in range(eng_katta + 1):
        natija.extend([qiymat] * sanoq[qiymat])
    return natija

baholar = [4, 2, 5, 2, 3, 5, 5, 0]
print(counting_sort(baholar, 5))
```

**Natija:**

```text
[0, 2, 2, 3, 4, 5, 5, 5]
```

Qadamlar:
1. `sanoq` ro'yxati: `sanoq[v]` = `v` qiymati necha marta uchragani → `[1, 0, 2, 1, 1, 3]`.
2. Qiymatlarni tartib bilan, har birini sanog'icha marta yozib chiqamiz.

## Murakkabligi

- Vaqt: `O(n + k)`, bunda `k` — qiymatlar oralig'ining kattaligi.
- Xotira: `O(k)`.

Agar `k` kichik bo'lsa (masalan, `k ≤ 10⁶`), bu usul `O(n log n)` dan tezroq. Agar `k` juda katta bo'lsa (masalan, qiymatlar `10⁹` gacha), bu usul yaramaydi, chunki `10⁹` elementli ro'yxat xotiraga sig'maydi.

## Manfiy sonlar bilan

Qiymatlarni **siljitish** kerak: `x - eng_kichik`.

```python
def counting_sort2(a):
    mn, mx = min(a), max(a)
    sanoq = [0] * (mx - mn + 1)
    for x in a:
        sanoq[x - mn] += 1
    natija = []
    for i, c in enumerate(sanoq):
        natija.extend([i + mn] * c)
    return natija

print(counting_sort2([3, -2, 0, -2, 7, 1]))
```

**Natija:**

```text
[-2, -2, 0, 1, 3, 7]
```

## Sanash massivi — saralashdan ham kengroq g'oya

Sanash massivi juda ko'p masalada foydali, hatto saralash kerak bo'lmasa ham.

**Misol:** harflar chastotasi. Lotin alifbosida 26 ta kichik harf bor:

```python
s = "abrakadabra"
sanoq = [0] * 26
for h in s:
    sanoq[ord(h) - ord("a")] += 1
for i in range(26):
    if sanoq[i] > 0:
        print(chr(i + ord("a")), sanoq[i])
```

**Natija:**

```text
a 5
b 2
d 1
k 1
r 2
```

Satrdagi harflarni saralash ham `O(n)` vaqtda bajariladi:

```python
s = "dasturlash"
sanoq = [0] * 26
for h in s:
    sanoq[ord(h) - 97] += 1
print("".join(chr(i + 97) * sanoq[i] for i in range(26)))
```

**Natija:**

```text
aadhlrsstu
```

## Ko'p uchraydigan xatolar

- ❌ Ro'yxat o'lchamini `eng_katta` deb olish → `eng_katta` qiymatning o'zi uchun joy qolmaydi va `IndexError` chiqadi. ✅ `eng_katta + 1`.
- ❌ Qiymatlar `10⁹` gacha bo'lganda counting sort ishlatish → xotira yetmaydi.
- ❌ Manfiy sonlarni siljitmaslik. Bunda manfiy indeks ro'yxat oxiriga murojaat qiladi va natija jimgina buziladi.

## Xulosa

- Counting sort qiymatlarni sanaydi va solishtirmaydi: `O(n + k)`.
- U faqat qiymatlar kichik oraliqda bo'lganda yaroqli.
- Sanash massivi chastota masalalarida juda foydali.

## Mashqlar

### 1. Oson — Imtihon natijalari
`n` ta talabaning 0 dan 100 gacha bo'lgan ballari berilgan. Ularni counting sort bilan saralab chiqaring.

<details><summary>Yechim</summary>

```python
a = [88, 100, 0, 75, 88, 92]
sanoq = [0] * 101
for x in a:
    sanoq[x] += 1
natija = []
for v in range(101):
    natija.extend([v] * sanoq[v])
print(*natija)
```

</details>

### 2. O'rta — Eng ko'p uchragan
`n ≤ 10⁶` ta son berilgan, har biri `1 ≤ a[i] ≤ 10⁶`. Eng ko'p uchragan sonni toping. Bir nechta bo'lsa, eng kichigini chiqaring.

<details><summary>Yechim</summary>

```python
a = [5, 3, 5, 3, 1]
sanoq = [0] * (max(a) + 1)
for x in a:
    sanoq[x] += 1
eng = 0
for v in range(len(sanoq)):
    if sanoq[v] > sanoq[eng]:
        eng = v
print(eng)
```

</details>

### 3. Qiyin — Anagramma guruhlari
So'zlar ro'yxati berilgan. Anagrammalarni (bir xil harflardan tuzilgan so'zlarni) guruhlang. Kalit sifatida 26 ta sonli sanoq massivining **tuple** ko'rinishidan foydalaning.

<details><summary>Yechim</summary>

```python
from collections import defaultdict
sozlar = ["eat", "tea", "tan", "ate", "nat", "bat"]
g = defaultdict(list)
for s in sozlar:
    c = [0] * 26
    for h in s:
        c[ord(h) - 97] += 1
    g[tuple(c)].append(s)
for guruh in g.values():
    print(guruh)
```

</details>
