---
slug: algo-daraxtlar
title: "Daraxtlar: aylanish, balandlik, binar qidiruv daraxti"
track: algorithms
module: 11
order: 1
---

# Daraxtlar: aylanish, balandlik, binar qidiruv daraxti

> **Bu darsda nimani o'rganasiz:** daraxt tushunchasini, uni aylanib chiqish usullarini, daraxtda DP'ni va binar qidiruv daraxtini.

## Daraxt nima?

**Daraxt** — sikli yo'q bog'langan graf. `n` ta uchli daraxtda doim **`n - 1`** ta qirra bo'ladi va istalgan ikki uch orasida **yagona** yo'l bor.

Hayotdan misollar: oila shajarasi, kompyuterdagi papkalar tuzilmasi, kompaniya tuzilmasi (direktor → bo'lim boshliqlari → xodimlar).

```text
            1          ← ildiz
          / | \
         2  3  4
        / \     \
       5   6     7     ← barglar: 5, 6, 3, 7
```

Atamalar:
- **Ildiz** — eng yuqoridagi uch (bu yerda 1).
- **Ota** va **bola**: 2 — 5 ning otasi, 5 — 2 ning bolasi.
- **Barg** — bolasi yo'q uch.
- **Chuqurlik** — uchdan ildizgacha bo'lgan qirralar soni (5 ning chuqurligi 2).
- **Balandlik** — eng chuqur bargning chuqurligi (bu yerda 2).
- **Qism-daraxt** — uch va uning barcha avlodlari.

## Daraxtni o'qish va DFS bilan aylanish

Daraxt oddiy graf kabi o'qiladi (`n - 1` ta qirra). Aylanib chiqishda `korildi` ro'yxati o'rniga **otani** eslab qolish yetarli, chunki daraxtda orqaga yo'l faqat ota orqali bo'ladi:

```python
n = 7
qirralar = [(1, 2), (1, 3), (1, 4), (2, 5), (2, 6), (4, 7)]
g = [[] for _ in range(n + 1)]
for u, v in qirralar:
    g[u].append(v)
    g[v].append(u)

chuqurlik = [0] * (n + 1)
ota = [0] * (n + 1)
tartib = []
stek = [1]
ota[1] = -1
while stek:
    u = stek.pop()
    tartib.append(u)
    for v in g[u]:
        if v != ota[u]:
            ota[v] = u
            chuqurlik[v] = chuqurlik[u] + 1
            stek.append(v)
print(chuqurlik[1:])
print("balandlik:", max(chuqurlik))
```

**Natija:**

```text
[0, 1, 1, 1, 2, 2, 2]
balandlik: 2
```

## Daraxtda DP: qism-daraxt hajmi

Har bir uch uchun uning qism-daraxtidagi uchlar sonini topish kerak. Buning uchun bolalar otadan **oldin** hisoblanishi kerak. DFS tartibini **teskari** yurish shuni ta'minlaydi:

```python
n = 7
qirralar = [(1, 2), (1, 3), (1, 4), (2, 5), (2, 6), (4, 7)]
g = [[] for _ in range(n + 1)]
for u, v in qirralar:
    g[u].append(v)
    g[v].append(u)
ota = [0] * (n + 1)
ota[1] = -1
tartib = []
stek = [1]
while stek:
    u = stek.pop()
    tartib.append(u)
    for v in g[u]:
        if v != ota[u]:
            ota[v] = u
            stek.append(v)

hajm = [1] * (n + 1)
for u in reversed(tartib):          # bolalar otadan oldin
    if ota[u] > 0:
        hajm[ota[u]] += hajm[u]
print(hajm[1:])
```

**Natija:**

```text
[7, 3, 1, 2, 1, 1, 1]
```

Bu usul daraxtdagi ko'p DP masalalarining asosi: "pastdan yuqoriga hisoblash".

## Binar daraxt

**Binar daraxtda** har bir uchning ko'pi bilan **ikkita** bolasi bo'ladi: **chap** va **o'ng**. Uni klass bilan tasvirlash qulay:

```python
class Tugun:
    def __init__(self, qiymat, chap=None, ong=None):
        self.qiymat = qiymat
        self.chap = chap
        self.ong = ong

#        4
#       / \
#      2   6
#     / \   \
#    1   3   7
ildiz = Tugun(4, Tugun(2, Tugun(1), Tugun(3)), Tugun(6, None, Tugun(7)))

def oldindan(t):     # ota → chap → o'ng
    return [] if t is None else [t.qiymat] + oldindan(t.chap) + oldindan(t.ong)

def orta(t):         # chap → ota → o'ng
    return [] if t is None else orta(t.chap) + [t.qiymat] + orta(t.ong)

def keyin(t):        # chap → o'ng → ota
    return [] if t is None else keyin(t.chap) + keyin(t.ong) + [t.qiymat]

def balandlik(t):
    return -1 if t is None else 1 + max(balandlik(t.chap), balandlik(t.ong))

print(oldindan(ildiz))
print(orta(ildiz))
print(keyin(ildiz))
print(balandlik(ildiz))
```

**Natija:**

```text
[4, 2, 1, 3, 6, 7]
[1, 2, 3, 4, 6, 7]
[1, 3, 2, 7, 6, 4]
2
```

## Binar qidiruv daraxti (BST)

**BST** (*Binary Search Tree*) — har bir uch uchun: **chap** qism-daraxtdagi barcha qiymatlar undan **kichik**, **o'ng** qism-daraxtdagilar esa **katta** bo'lgan binar daraxt. Yuqoridagi daraxt aynan BST. E'tibor bering: "o'rta" tartibda aylanish **saralangan** ro'yxat beradi!

Qidirish ikkilik qidiruvga o'xshaydi: kichik bo'lsa chapga, katta bo'lsa o'ngga boriladi.

```python
class Tugun:
    def __init__(self, q):
        self.q = q
        self.chap = self.ong = None

def qosh(t, x):
    if t is None:
        return Tugun(x)
    if x < t.q:
        t.chap = qosh(t.chap, x)
    elif x > t.q:
        t.ong = qosh(t.ong, x)
    return t

def bormi(t, x):
    while t:
        if x == t.q:
            return True
        t = t.chap if x < t.q else t.ong
    return False

ildiz = None
for x in [50, 30, 70, 20, 40, 60, 80]:
    ildiz = qosh(ildiz, x)
print(bormi(ildiz, 60), bormi(ildiz, 65))
```

**Natija:**

```text
True False
```

Murakkablik: `O(balandlik)`. Daraxt muvozanatli bo'lsa, bu `O(log n)`. Lekin sonlar **saralangan** tartibda qo'shilsa, daraxt "zanjir"ga aylanadi va `O(n)` bo'lib qoladi. Shuning uchun amalda o'zini muvozanatlaydigan daraxtlar ishlatiladi. Olimpiadalarda esa ko'pincha ularning o'rniga saralangan ro'yxat va `bisect`, yoki keyingi bo'limdagi Fenwik va segmentlar daraxti ishlatiladi.

## Ko'p uchraydigan xatolar

- ❌ Daraxtni aylanishda otaga qaytib ketish → cheksiz sikl. ✅ `if v != ota[u]`.
- ❌ Katta daraxtda rekursiya → `RecursionError` (`n = 10⁵` zanjir). ✅ Stek va teskari tartib.
- ❌ Bo'sh daraxt (`None`) holatini tekshirmaslik.
- ❌ Balandlikni qirralar yoki uchlar soni bilan o'lchashni chalkashtirish. Masalaning shartini o'qing.

## Xulosa

- Daraxt: `n` ta uch, `n - 1` ta qirra, sikl yo'q.
- DFS da `korildi` o'rniga ota ishlatiladi. Pastdan yuqoriga DP DFS tartibini teskari yurish orqali qilinadi.
- Binar daraxtni aylanish usullari: oldindan, o'rta, keyin.
- BST'da o'rta tartib saralangan ro'yxat beradi. Qidirish `O(balandlik)`.

## Mashqlar

### 1. Oson — Barglar soni
Daraxt qirralari berilgan (ildiz 1). Barglar sonini toping. Ildizdan boshqa uchlarning darajasi 1 bo'lsa, ular barg.

<details><summary>Yechim</summary>

```python
n = 7
qirralar = [(1, 2), (1, 3), (1, 4), (2, 5), (2, 6), (4, 7)]
daraja = [0] * (n + 1)
for u, v in qirralar:
    daraja[u] += 1
    daraja[v] += 1
print(sum(1 for v in range(2, n + 1) if daraja[v] == 1))
```

</details>

### 2. O'rta — Daraxt diametri
Daraxtdagi eng uzun yo'l uzunligini (qirralar sonida) toping.

<details><summary>Maslahat</summary>

Ikki marta BFS qiling: istalgan uchdan eng uzoq uch `a` ni toping, keyin `a` dan eng uzoq masofani toping.

</details>

<details><summary>Yechim</summary>

```python
from collections import deque
n = 7
qirralar = [(1, 2), (1, 3), (1, 4), (2, 5), (2, 6), (4, 7)]
g = [[] for _ in range(n + 1)]
for u, v in qirralar:
    g[u].append(v); g[v].append(u)

def bfs(s):
    d = [-1] * (n + 1)
    d[s] = 0
    q = deque([s])
    while q:
        u = q.popleft()
        for v in g[u]:
            if d[v] == -1:
                d[v] = d[u] + 1
                q.append(v)
    eng = max(range(1, n + 1), key=lambda x: d[x])
    return eng, d[eng]

a, _ = bfs(1)
_, diametr = bfs(a)
print(diametr)
```

</details>

### 3. Qiyin — BST tekshirish
Binar daraxt berilgan. U to'g'ri BST ekanini tekshiring.

<details><summary>Maslahat</summary>

Faqat bolani ota bilan solishtirish yetarli emas! Har bir uch uchun ruxsat etilgan `(quyi, yuqori)` oraliqni pastga uzating. Yoki o'rta tartib qat'iy o'sib borishini tekshiring.

</details>

<details><summary>Yechim</summary>

```python
class Tugun:
    def __init__(self, q, chap=None, ong=None):
        self.q, self.chap, self.ong = q, chap, ong

def bstmi(t, quyi=float("-inf"), yuqori=float("inf")):
    if t is None:
        return True
    if not (quyi < t.q < yuqori):
        return False
    return bstmi(t.chap, quyi, t.q) and bstmi(t.ong, t.q, yuqori)

yaxshi = Tugun(5, Tugun(3, Tugun(2), Tugun(4)), Tugun(8))
yomon = Tugun(5, Tugun(3, Tugun(2), Tugun(6)), Tugun(8))   # 6 > 5, lekin chapda
print(bstmi(yaxshi), bstmi(yomon))
```

</details>
