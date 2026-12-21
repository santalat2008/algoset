---
slug: py-collections
title: "collections: Counter, defaultdict, deque"
track: python
module: 11
order: 2
---

# collections: Counter, defaultdict, deque

> **Bu darsda nimani o'rganasiz:** `collections` modulidagi uchta juda foydali tuzilmani. Ular sanash, guruhlash va navbat bilan ishlashni ancha osonlashtiradi.

## Counter — tayyor sanagich

7-bo'limda so'zlarni lug'at bilan shunday sanagan edik: `d[x] = d.get(x, 0) + 1`. **`Counter`** buni **bitta qatorda** qiladi:

```python
from collections import Counter
c = Counter("assalomu alaykum")
print(c["a"], c["l"], c["z"])
print(c.most_common(2))
```

**Natija:**

```text
4 2 0
[('a', 4), ('s', 2)]
```

- `Counter(ketma-ketlik)` — har bir element necha marta uchraganini sanaydi.
- Mavjud bo'lmagan kalit uchun xato emas, **`0`** qaytaradi.
- `most_common(k)` — eng ko'p uchragan `k` ta element. Sanog'i teng bo'lganlar (bu yerda `s`, `l`, `m`, `u` — har biri 2 marta) matnda birinchi uchragan tartibda beriladi.

So'zlarni sanash:

```python
from collections import Counter
matn = "olma nok olma uzum olma nok"
c = Counter(matn.split())
for soz, n in c.most_common():
    print(soz, n)
```

**Natija:**

```text
olma 3
nok 2
uzum 1
```

Anagramma tekshiruvi:

```python
from collections import Counter
print(Counter("listen") == Counter("silent"))
```

**Natija:**

```text
True
```

## defaultdict — standart qiymatli lug'at

**`defaultdict`** — mavjud bo'lmagan kalitga murojaat qilinganda, xato bermasdan uni **avtomatik yaratadigan** lug'at.

```python
from collections import defaultdict
guruh = defaultdict(list)
sozlar = ["olma", "anor", "nok", "anjir", "olcha"]
for s in sozlar:
    guruh[s[0]].append(s)
for harf in sorted(guruh):
    print(harf, guruh[harf])
```

**Natija:**

```text
a ['anor', 'anjir']
n ['nok']
o ['olma', 'olcha']
```

`defaultdict(list)` — yangi kalit uchun avtomatik ravishda **bo'sh ro'yxat** yaratiladi. Oddiy lug'atda bu yerda `KeyError` bo'lardi.

- `defaultdict(int)` — yangi kalit uchun `0` (sanash uchun).
- `defaultdict(list)` — yangi kalit uchun `[]` (guruhlash uchun).
- `defaultdict(set)` — yangi kalit uchun `set()`.

```python
from collections import defaultdict
d = defaultdict(int)
for x in [3, 1, 3, 3, 2]:
    d[x] += 1
print(dict(d))
```

**Natija:**

```text
{3: 3, 1: 1, 2: 1}
```

## deque — ikki tomonlama navbat

**`deque`** (o'qilishi: "dek", *double-ended queue* — ikki uchli navbat) — boshidan ham, oxiridan ham element **tez** qo'shib-olish mumkin bo'lgan ro'yxat.

Nega oddiy ro'yxat yetmaydi? `royxat.pop(0)` (boshidan olish) barcha qolgan elementlarni bir qadam chapga siljitadi. Million elementli ro'yxatda bu juda sekin. `deque` da esa bu amal bir zumda bajariladi.

```python
from collections import deque
q = deque([1, 2, 3])
q.append(4)        # o'ngga qo'shish
q.appendleft(0)    # chapga qo'shish
print(q)
print(q.popleft()) # chapdan olish
print(q.pop())     # o'ngdan olish
print(list(q))
```

**Natija:**

```text
deque([0, 1, 2, 3, 4])
0
4
[1, 2, 3]
```

Hayotiy misol — do'kondagi navbat: kim birinchi kelsa, birinchi xizmat oladi.

```python
from collections import deque
navbat = deque()
for ism in ["Ali", "Vali", "Laylo"]:
    navbat.append(ism)
while navbat:
    print("Xizmat:", navbat.popleft())
```

**Natija:**

```text
Xizmat: Ali
Xizmat: Vali
Xizmat: Laylo
```

`while navbat:` — "navbat bo'sh bo'lmaguncha". Bo'sh `deque` ham, bo'sh ro'yxat kabi, `False` hisoblanadi.

`deque(maxlen=k)` — faqat oxirgi `k` ta elementni saqlaydi:

```python
from collections import deque
oxirgilar = deque(maxlen=3)
for x in range(1, 8):
    oxirgilar.append(x)
print(list(oxirgilar))
```

**Natija:**

```text
[5, 6, 7]
```

`deque` algoritmlar bo'limida (BFS, sirpanuvchi oyna) juda ko'p ishlatiladi.

## Ko'p uchraydigan xatolar

- ❌ `import collections` qilib, `Counter(...)` deb yozish → `NameError`. ✅ `from collections import Counter` yoki `collections.Counter(...)`.
- ❌ `defaultdict([])` → `TypeError`. Qavs ichiga **funksiya** yoziladi: ✅ `defaultdict(list)`.
- ❌ Navbat uchun oddiy ro'yxatda `pop(0)` ishlatish. Bu katta ma'lumotlarda juda sekin. ✅ `deque` va `popleft()`.

## Xulosa

- `Counter` — sanash, `most_common` esa eng ko'p uchraganlarni beradi.
- `defaultdict(list/int/set)` — kalit yo'q bo'lsa, avtomatik yaratadi.
- `deque` — ikkala uchidan tez qo'shish va olish mumkin bo'lgan navbat.

## Mashqlar

### 1. Oson — Eng ko'p uchragan son
`n` va `n` ta son berilgan. Eng ko'p uchragan sonni `Counter` bilan toping.

<details><summary>Yechim</summary>

```python
from collections import Counter
n = int(input())
a = list(map(int, input().split()))
print(Counter(a).most_common(1)[0][0])
```

</details>

### 2. O'rta — Uzunlik bo'yicha guruhlash
So'zlar qatori berilgan. So'zlarni uzunligi bo'yicha guruhlab, `uzunlik: so'zlar` ko'rinishida uzunlik o'sish tartibida chiqaring.

<details><summary>Yechim</summary>

```python
from collections import defaultdict
g = defaultdict(list)
for s in input().split():
    g[len(s)].append(s)
for k in sorted(g):
    print(f"{k}: {' '.join(g[k])}")
```

</details>

### 3. Qiyin — Iosif masalasi
`n` kishi doira shaklida turibdi (1 dan `n` gacha raqamlangan). Har bir `k`-kishi doiradan chiqariladi. Chiqish tartibini toping. `n=5, k=2` → `2 4 1 5 3`.

<details><summary>Maslahat</summary>

`deque` da `k-1` ta kishini chapdan olib o'ngga qo'ying (`rotate(-(k-1))` ham bor), keyin `popleft()` qiling.

</details>

<details><summary>Yechim</summary>

```python
from collections import deque
n, k = map(int, input().split())
q = deque(range(1, n + 1))
natija = []
while q:
    q.rotate(-(k - 1))
    natija.append(q.popleft())
print(*natija)
```

</details>
