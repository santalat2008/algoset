---
slug: algo-xesh
title: "Xesh-jadval bilan masalalar"
track: algorithms
module: 6
order: 3
---

# Xesh-jadval bilan masalalar

> **Bu darsda nimani o'rganasiz:** `dict` va `set` ichkarida qanday ishlashini, nega ular tez ekanini va xesh-jadval bilan yechiladigan klassik masala turlarini.

## Xesh-jadval nima?

`dict` va `set` ichkarida **xesh-jadval** (*hash table*) asosida ishlaydi.

**Xesh-funksiya** — har qanday qiymatni (son, satr, tuple) **butun songa** aylantiradigan funksiya. Bu son **xesh** deb ataladi. Xesh qiymat qaysi "quti"da saqlanishini aniqlaydi.

Tasavvur qiling: kutubxonada kitoblar familiyaning birinchi harfi bo'yicha javonlarga terilgan. "Karimov"ning kitobini topish uchun butun kutubxonani aylanib chiqish shart emas, to'g'ridan-to'g'ri "K" javoniga borasiz. Xesh-jadval ham xuddi shunday ishlaydi, faqat javonlar soni juda ko'p.

```python
print(hash("salom") == hash("salom"))
print(hash(42))
print(hash((1, 2)) == hash((1, 2)))
```

**Natija:**

```text
True
42
True
```

Natijada qidirish, qo'shish va o'chirish **o'rtacha `O(1)`** vaqtda bajariladi.

> Faqat **o'zgarmas** qiymatlarning xeshini olish mumkin: son, satr, tuple. Ro'yxatning xeshi yo'q. Shuning uchun ro'yxat lug'at kaliti bo'la olmaydi.

## 1-tur: "ko'rganmisan?" — to'plam

**Masala:** ikkita yig'indisi `k` bo'lgan son bormi? (`O(n)`)

```python
def ikki_yigindi(a, k):
    korilgan = {}            # qiymat → indeks
    for i, x in enumerate(a):
        if k - x in korilgan:
            return korilgan[k - x], i
        korilgan[x] = i
    return None

print(ikki_yigindi([2, 7, 11, 15], 9))
print(ikki_yigindi([3, 2, 4], 6))
```

**Natija:**

```text
(0, 1)
(1, 2)
```

Bu mashhur "Two Sum" masalasi. `O(n²)` o'rniga `O(n)` vaqtda yechiladi.

## 2-tur: sanash — Counter/dict

**Masala:** ikki satr anagrammami?

```python
from collections import Counter
print(Counter("anagram") == Counter("nagaram"))
print(Counter("rat") == Counter("car"))
```

**Natija:**

```text
True
False
```

## 3-tur: guruhlash — kalit tanlash

To'g'ri **kalit** tanlash — muhim mahorat. Anagrammalarni guruhlashda kalit sifatida **saralangan harflar** olinadi:

```python
from collections import defaultdict
sozlar = ["eat", "tea", "tan", "ate", "nat", "bat"]
g = defaultdict(list)
for s in sozlar:
    g["".join(sorted(s))].append(s)
print(list(g.values()))
```

**Natija:**

```text
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```

## 4-tur: prefiks yig'indi + xesh

Prefiks yig'indilar darsida ko'rgan "yig'indisi `k` bo'lgan qism-massivlar soni" masalasi ham shu turga kiradi. Unda prefiks yig'indilar lug'atda sanaladi.

**Masala:** 0 va 1 lar soni teng bo'lgan eng uzun qism-massiv. G'oya: `0` ni `-1` ga almashtiramiz. Endi masala "yig'indisi 0 bo'lgan eng uzun qism-massiv"ga aylanadi. Har bir prefiks yig'indining **birinchi** uchragan o'rnini eslab qolamiz:

```python
def eng_uzun_teng(a):
    birinchi = {0: -1}
    s = 0
    eng = 0
    for i, x in enumerate(a):
        s += 1 if x == 1 else -1
        if s in birinchi:
            eng = max(eng, i - birinchi[s])
        else:
            birinchi[s] = i
    return eng

print(eng_uzun_teng([0, 1, 0, 0, 1, 1, 0]))
```

**Natija:**

```text
6
```

## 5-tur: eng uzun ketma-ket sonlar

**Masala:** `[100, 4, 200, 1, 3, 2]` → eng uzun ketma-ket qator `1, 2, 3, 4` (uzunligi 4). Saralamasdan `O(n)` vaqtda topish kerak.

G'oya: faqat qatorning **boshlanishidan** (ya'ni `x - 1` to'plamda yo'q bo'lgan `x` dan) sanashni boshlaymiz:

```python
def eng_uzun_qator(a):
    s = set(a)
    eng = 0
    for x in s:
        if x - 1 not in s:          # qator boshlanishi
            uzun = 1
            while x + uzun in s:
                uzun += 1
            eng = max(eng, uzun)
    return eng

print(eng_uzun_qator([100, 4, 200, 1, 3, 2]))
```

**Natija:**

```text
4
```

Har bir element ichki siklda ko'pi bilan bir marta ko'riladi, shuning uchun jami `O(n)`.

## Ko'p uchraydigan xatolar

- ❌ Ro'yxatni kalit qilish → `TypeError: unhashable type: 'list'`. ✅ `tuple(royxat)` dan foydalaning.
- ❌ "Two Sum" da elementni lug'atga **oldin** qo'shib, keyin tekshirish. Bunda element o'zi bilan juftlanib qolishi mumkin (`k = 2x` holatida).
- ❌ Eng yomon holatni unutish: xesh-jadval **o'rtacha** `O(1)` vaqtda ishlaydi. Ataylab tuzilgan testlarda u sekinlashishi mumkin. Odatiy masalalarda bu muammo emas.

## Xulosa

- `dict` va `set` xesh-jadval asosida ishlaydi: qidirish, qo'shish va o'chirish o'rtacha `O(1)`.
- Masala turlari: "ko'rganmisan?", sanash, guruhlash, prefiks yig'indi + xesh.
- To'g'ri kalit tanlash — asosiy mahorat.

## Mashqlar

### 1. Oson — Birinchi takrorlanmas harf
Satrda faqat bir marta uchraydigan birinchi harfning indeksini toping (bo'lmasa `-1`).

<details><summary>Yechim</summary>

```python
from collections import Counter
s = "leetcode"
c = Counter(s)
print(next((i for i, h in enumerate(s) if c[h] == 1), -1))
```

</details>

### 2. O'rta — Izomorf satrlar
Ikki satr berilgan. Birinchisining harflarini boshqa harflarga **bir xil qoida** bilan almashtirib, ikkinchisini hosil qilish mumkinmi? (`"egg"`, `"add"` → `True`; `"foo"`, `"bar"` → `False`.) Ikki xil harf bitta harfga o'tishi mumkin emas.

<details><summary>Yechim</summary>

```python
def izomorf(s, t):
    if len(s) != len(t):
        return False
    a, b = {}, {}
    for x, y in zip(s, t):
        if a.setdefault(x, y) != y or b.setdefault(y, x) != x:
            return False
    return True

print(izomorf("egg", "add"), izomorf("foo", "bar"), izomorf("ab", "aa"))
```

`setdefault(k, v)` — kalit bo'lmasa, `v` ni yozadi. Har ikki holatda ham kalitning joriy qiymatini qaytaradi.

</details>

### 3. Qiyin — To'rtta son yig'indisi
To'rtta ro'yxat `A, B, C, D` (har birida `n ≤ 500` ta son) berilgan. `A[i] + B[j] + C[k] + D[l] = 0` bo'ladigan to'rtliklar sonini toping.

<details><summary>Maslahat</summary>

`A + B` yig'indilarini `Counter` da saqlang (`n²` ta). Keyin har bir `C + D` uchun `-(c + d)` necha marta uchraganini qo'shing. Jami `O(n²)`.

</details>

<details><summary>Yechim</summary>

```python
from collections import Counter
A, B, C, D = [1, 2], [-2, -1], [-1, 2], [0, 2]
ab = Counter(a + b for a in A for b in B)
print(sum(ab[-(c + d)] for c in C for d in D))
```

</details>
