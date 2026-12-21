---
slug: algo-topologik
title: "Topologik saralash"
track: algorithms
module: 10
order: 6
---

# Topologik saralash

> **Bu darsda nimani o'rganasiz:** bir-biriga bog'liq vazifalarni to'g'ri tartibda bajarish tartibini topishni va yo'naltirilgan grafda siklni aniqlashni.

## Muammo

Universitetda ba'zi fanlarni o'qish uchun avval boshqa fanlardan o'tish kerak:
- "Algoritmlar" fanidan oldin "Python" kerak.
- "Ma'lumotlar bazasi" fanidan oldin "Python" kerak.
- "Sun'iy intellekt" fanidan oldin "Algoritmlar" va "Matematika" kerak.

Barcha fanlarni qaysi tartibda o'qish mumkin?

Buni **yo'naltirilgan graf** sifatida tasvirlaymiz: `a → b` — "`a` fani `b` dan oldin o'qilishi kerak". **Topologik tartib** — barcha uchlarni shunday tartibda yozishki, har bir `a → b` qirrasi uchun `a` doim `b` dan **oldin** kelsin.

Topologik tartib faqat grafda **sikl bo'lmaganda** mavjud. Bunday graf **DAG** (*Directed Acyclic Graph* — yo'naltirilgan siklsiz graf) deyiladi. Sikl bo'lsa (`a` uchun `b` kerak, `b` uchun esa `a`), tartib tuzib bo'lmaydi.

## Kan algoritmi (BFS bilan)

**Kiruvchi daraja** — uchga kiruvchi qirralar soni, ya'ni bu fandan oldin o'qilishi kerak bo'lgan fanlar soni.

1. Kiruvchi darajasi `0` bo'lgan barcha uchlarni navbatga qo'yamiz. Bu fanlarni hoziroq o'qish mumkin.
2. Navbatdan uchni olib, natijaga yozamiz. Uning barcha qo'shnilarining kiruvchi darajasini 1 ga kamaytiramiz. Darajasi `0` ga tushganlarni navbatga qo'shamiz.
3. Agar natijada `n` tadan kam uch bo'lsa, demak grafda **sikl** bor.

```python
from collections import deque

def topologik(n, qirralar):
    g = [[] for _ in range(n)]
    kirish = [0] * n
    for a, b in qirralar:
        g[a].append(b)
        kirish[b] += 1
    q = deque(i for i in range(n) if kirish[i] == 0)
    tartib = []
    while q:
        u = q.popleft()
        tartib.append(u)
        for v in g[u]:
            kirish[v] -= 1
            if kirish[v] == 0:
                q.append(v)
    return tartib if len(tartib) == n else None

fanlar = ["Python", "Matematika", "Algoritmlar", "Ma'lumotlar bazasi", "Sun'iy intellekt"]
qirralar = [(0, 2), (0, 3), (2, 4), (1, 4)]
t = topologik(5, qirralar)
print([fanlar[i] for i in t])
print(topologik(3, [(0, 1), (1, 2), (2, 0)]))
```

**Natija:**

```text
['Python', 'Matematika', 'Algoritmlar', "Ma'lumotlar bazasi", "Sun'iy intellekt"]
None
```

Murakkablik: `O(n + m)`.

> Topologik tartib bir nechta bo'lishi mumkin. Masalan, "Python" va "Matematika" ning o'rnini almashtirsa ham tartib to'g'ri bo'lib qoladi. Agar **alifbo bo'yicha eng kichik** tartib kerak bo'lsa, navbat o'rniga **uyum** ishlating.

## DFS bilan topologik saralash

DFS'da uchdan **chiqish** paytida (uning barcha "avlodlari" ko'rib bo'lingach) uni ro'yxatga yozamiz. Oxirida ro'yxat teskari aylantiriladi:

```python
def topo_dfs(n, qirralar):
    g = [[] for _ in range(n)]
    for a, b in qirralar:
        g[a].append(b)
    holat = [0] * n          # 0 — ko'rilmagan, 1 — jarayonda, 2 — tugagan
    natija = []
    sikl = False

    def dfs(u):
        nonlocal sikl
        holat[u] = 1
        for v in g[u]:
            if holat[v] == 1:
                sikl = True          # "jarayondagi" uchga qaytdik → sikl
            elif holat[v] == 0:
                dfs(v)
        holat[u] = 2
        natija.append(u)

    for u in range(n):
        if holat[u] == 0:
            dfs(u)
    return None if sikl else natija[::-1]

print(topo_dfs(4, [(0, 1), (0, 2), (1, 3), (2, 3)]))
print(topo_dfs(2, [(0, 1), (1, 0)]))
```

**Natija:**

```text
[0, 2, 1, 3]
None
```

Bu usulda **uch rangli** belgilash (ko'rilmagan / jarayonda / tugagan) **yo'naltirilgan** grafda siklni aniqlaydi.

## DAG'da DP

Topologik tartibda yurib, DP hisoblash mumkin: uchga kirishdan oldin uning barcha "oldingilari" hisoblangan bo'ladi. Misol: DAG'dagi **eng uzun yo'l** (masalan, loyihaning eng kam davomiyligi).

```python
from collections import deque
n = 5
qirralar = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]
g = [[] for _ in range(n)]
kirish = [0] * n
for a, b in qirralar:
    g[a].append(b)
    kirish[b] += 1
uzun = [0] * n                      # uzun[v] — v da tugaydigan eng uzun yo'l (qirralar soni)
q = deque(i for i in range(n) if kirish[i] == 0)
while q:
    u = q.popleft()
    for v in g[u]:
        uzun[v] = max(uzun[v], uzun[u] + 1)
        kirish[v] -= 1
        if kirish[v] == 0:
            q.append(v)
print(max(uzun))
```

**Natija:**

```text
3
```

## Ko'p uchraydigan xatolar

- ❌ Sikl bor-yo'qligini tekshirmaslik (`len(tartib) == n`).
- ❌ Qirra yo'nalishini teskari olish. "`a` uchun `b` kerak" degani `b → a` qirrasi!
- ❌ Yo'naltirilgan grafda siklni yo'naltirilmagan grafdagi usul ("ota emas") bilan qidirish. ✅ Uch rangli usuldan foydalaning.

## Xulosa

- Topologik tartib faqat DAG'da (siklsiz yo'naltirilgan grafda) mavjud.
- Kan algoritmi: kiruvchi darajalar + navbat, `O(n + m)`. Natijada `n` tadan kam uch qolsa, sikl bor.
- DFS usuli: chiqish tartibini teskari aylantirish. Sikl uch rang bilan aniqlanadi.
- Topologik tartib DAG'da DP hisoblash uchun asos bo'ladi.

## Mashqlar

### 1. Oson — Kurslarni tugatish mumkinmi?
`n` ta kurs va `(a, b)` juftliklari berilgan: "`a` kursini o'qish uchun `b` kerak". Barcha kurslarni tugatish mumkinmi?

<details><summary>Yechim</summary>

```python
from collections import deque
n = 2
talablar = [(1, 0)]
g = [[] for _ in range(n)]
kirish = [0] * n
for a, b in talablar:
    g[b].append(a)
    kirish[a] += 1
q = deque(i for i in range(n) if kirish[i] == 0)
soni = 0
while q:
    u = q.popleft()
    soni += 1
    for v in g[u]:
        kirish[v] -= 1
        if kirish[v] == 0:
            q.append(v)
print(soni == n)
```

</details>

### 2. O'rta — Alifbo bo'yicha eng kichik tartib
Kan algoritmini uyum bilan yozing, shunda bir nechta tanlov bo'lsa, eng kichik raqamli uch birinchi olinadi.

<details><summary>Yechim</summary>

```python
import heapq
n = 4
qirralar = [(3, 1), (2, 1), (1, 0)]
g = [[] for _ in range(n)]
kirish = [0] * n
for a, b in qirralar:
    g[a].append(b)
    kirish[b] += 1
h = [i for i in range(n) if kirish[i] == 0]
heapq.heapify(h)
tartib = []
while h:
    u = heapq.heappop(h)
    tartib.append(u)
    for v in g[u]:
        kirish[v] -= 1
        if kirish[v] == 0:
            heapq.heappush(h, v)
print(tartib)
```

</details>

### 3. Qiyin — Loyiha muddati
Har bir vazifaning davomiyligi `t[i]` va bog'liqliklar (`a → b`: `b` faqat `a` tugagandan keyin boshlanadi) berilgan. Vazifalarni parallel bajarish mumkin. Butun loyiha eng kamida qancha vaqtda tugaydi?

<details><summary>Maslahat</summary>

`tugash[v] = t[v] + max(tugash[u])`, bunda `u` — `v` dan oldingi barcha vazifalar. Topologik tartibda hisoblang.

</details>

<details><summary>Yechim</summary>

```python
from collections import deque
t = [3, 2, 4, 1]
qirralar = [(0, 1), (0, 2), (1, 3), (2, 3)]
n = len(t)
g = [[] for _ in range(n)]
kirish = [0] * n
for a, b in qirralar:
    g[a].append(b)
    kirish[b] += 1
boshlanish = [0] * n
q = deque(i for i in range(n) if kirish[i] == 0)
while q:
    u = q.popleft()
    for v in g[u]:
        boshlanish[v] = max(boshlanish[v], boshlanish[u] + t[u])
        kirish[v] -= 1
        if kirish[v] == 0:
            q.append(v)
print(max(boshlanish[i] + t[i] for i in range(n)))
```

</details>
