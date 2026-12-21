---
slug: algo-dijkstra
title: "Deykstra algoritmi: vaznli grafda eng qisqa yo'l"
track: algorithms
module: 10
order: 4
---

# Deykstra algoritmi: vaznli grafda eng qisqa yo'l

> **Bu darsda nimani o'rganasiz:** qirralari har xil uzunlikdagi grafda eng qisqa yo'lni uyum yordamida topishni.

## Muammo

BFS faqat barcha qirralar bir xil uzunlikda bo'lganda ishlaydi. Shaharlar orasidagi yo'llar esa har xil uzunlikda bo'ladi: Toshkent–Samarqand 300 km, Samarqand–Buxoro 270 km va hokazo.

```text
      4
  1 ----- 2
  |       |
1 |       | 1
  |       |
  3 ----- 4
      2
```

1 dan 2 ga to'g'ridan-to'g'ri yo'l 4 ga teng, `1 → 3 → 4 → 2` yo'li esa `1 + 2 + 1 = 4`. 1 dan 4 ga esa: `1 → 3 → 4` = 3, `1 → 2 → 4` = 5. Qirralar soni bo'yicha emas, **uzunliklar yig'indisi** bo'yicha eng qisqasi kerak.

## G'oya

**Deykstra algoritmi** (Edsger Deykstra, 1956):

1. Boshlang'ich uchgacha masofa `0`, qolganlarigacha `∞` (cheksiz).
2. Hali "yakunlanmagan" uchlardan masofasi **eng kichik** bo'lganini tanlaymiz. Uning masofasi endi **yakuniy**: undan qisqaroq yo'l bo'lishi mumkin emas, chunki barcha qirralar manfiy emas.
3. Uning qo'shnilari orqali masofalarni yangilaymiz (bu **bo'shatish** — *relaxation* — deyiladi): `masofa[v] = min(masofa[v], masofa[u] + w)`.
4. Barcha uchlar yakunlanguncha 2-qadamga qaytamiz.

"Eng kichigini tanlash" uchun **uyum** (`heapq`) ishlatiladi.

## Kod

```python
import heapq

def deykstra(graf, s, n):
    INF = float("inf")
    masofa = [INF] * (n + 1)
    masofa[s] = 0
    h = [(0, s)]                       # (masofa, uch)
    while h:
        d, u = heapq.heappop(h)
        if d > masofa[u]:              # eskirgan yozuv — o'tkazib yuboramiz
            continue
        for v, w in graf[u]:
            if d + w < masofa[v]:
                masofa[v] = d + w
                heapq.heappush(h, (masofa[v], v))
    return masofa

n = 4
graf = [[] for _ in range(n + 1)]
for u, v, w in [(1, 2, 4), (1, 3, 1), (3, 4, 2), (4, 2, 1)]:
    graf[u].append((v, w))
    graf[v].append((u, w))
print(deykstra(graf, 1, n)[1:])
```

**Natija:**

```text
[0, 4, 1, 3]
```

**`if d > masofa[u]: continue`** qatori muhim. Bitta uch uyumga bir necha marta tushishi mumkin (har safar masofasi yaxshilanganda). Bu qator eski, keraksiz yozuvlarni o'tkazib yuboradi.

Murakkablik: **`O((n + m) log n)`**.

## Yo'lni tiklash

Xuddi BFS'dagidek, har bir uch qayerdan kelganini `ota` ro'yxatida saqlaymiz:

```python
import heapq

def yol(graf, s, t, n):
    INF = float("inf")
    masofa = [INF] * (n + 1)
    ota = [-1] * (n + 1)
    masofa[s] = 0
    h = [(0, s)]
    while h:
        d, u = heapq.heappop(h)
        if d > masofa[u]:
            continue
        for v, w in graf[u]:
            if d + w < masofa[v]:
                masofa[v] = d + w
                ota[v] = u
                heapq.heappush(h, (masofa[v], v))
    r = []
    while t != -1:
        r.append(t)
        t = ota[t]
    return masofa[r[0]], r[::-1]

n = 5
graf = [[] for _ in range(n + 1)]
for u, v, w in [(1, 2, 2), (1, 3, 6), (2, 3, 3), (2, 4, 8), (3, 4, 1), (4, 5, 2)]:
    graf[u].append((v, w))
    graf[v].append((u, w))
print(yol(graf, 1, 5, n))
```

**Natija:**

```text
(8, [1, 2, 3, 4, 5])
```

## Manfiy qirralar

Deykstra **manfiy** qirralar bo'lganda **noto'g'ri** ishlaydi, chunki "yakunlangan" uchga keyinroq manfiy qirra orqali arzonroq yo'l topilishi mumkin. Bunday hollarda **Bellman–Ford** algoritmi ishlatiladi: barcha qirralarni `n - 1` marta bo'shatish, murakkabligi `O(n · m)`.

```python
def bellman_ford(n, qirralar, s):
    INF = float("inf")
    d = [INF] * (n + 1)
    d[s] = 0
    for _ in range(n - 1):
        for u, v, w in qirralar:
            if d[u] != INF and d[u] + w < d[v]:
                d[v] = d[u] + w
    return d

print(bellman_ford(3, [(1, 2, 4), (1, 3, 5), (3, 2, -3)], 1)[1:])
```

**Natija:**

```text
[0, 2, 5]
```

## 0-1 BFS (bonus)

Qirralar faqat `0` yoki `1` uzunlikda bo'lsa, uyum o'rniga `deque` ishlatish mumkin: `0` qirra orqali kelgan uch navbatning **boshiga**, `1` qirra orqali kelgani esa **oxiriga** qo'yiladi. Bu `O(n + m)` vaqtda ishlaydi.

## Ko'p uchraydigan xatolar

- ❌ Uyumga `(uch, masofa)` tartibida qo'yish → uyum uch raqami bo'yicha saralanadi. ✅ `(masofa, uch)`.
- ❌ `if d > masofa[u]: continue` ni unutish → ko'p eskirgan yozuvlar qayta ishlanib, dastur sekinlashadi.
- ❌ Manfiy qirralarda Deykstra ishlatish.
- ❌ BFS'ni vaznli grafda ishlatish.

## Xulosa

- Deykstra = "eng yaqin yakunlanmagan uch" + bo'shatish + uyum. Murakkabligi `O((n + m) log n)`.
- Faqat manfiy bo'lmagan qirralar uchun ishlaydi.
- Manfiy qirralar uchun Bellman–Ford, `0/1` qirralar uchun 0-1 BFS ishlatiladi.

## Mashqlar

### 1. Oson — Barcha shaharlargacha
Yo'naltirilgan vaznli graf berilgan. 1-shahardan barcha shaharlargacha masofani chiqaring (yetib bo'lmasa `-1`).

<details><summary>Yechim</summary>

```python
import heapq
n = 4
g = [[] for _ in range(n + 1)]
for u, v, w in [(1, 2, 5), (2, 3, 2), (1, 3, 9)]:
    g[u].append((v, w))
INF = float("inf")
d = [INF] * (n + 1)
d[1] = 0
h = [(0, 1)]
while h:
    du, u = heapq.heappop(h)
    if du > d[u]:
        continue
    for v, w in g[u]:
        if du + w < d[v]:
            d[v] = du + w
            heapq.heappush(h, (d[v], v))
print(*[x if x != INF else -1 for x in d[1:]])
```

</details>

### 2. O'rta — Tarmoq kechikishi
Signal `k`-serverdan yuboriladi (qirralar yo'naltirilgan, vaqt bilan). Barcha serverlarga signal yetib borishi uchun qancha vaqt kerak? Agar biror serverga yetib bo'lmasa, `-1`.

<details><summary>Maslahat</summary>

Deykstra'dan keyin javob `max(masofa)` bo'ladi.

</details>

<details><summary>Yechim</summary>

```python
import heapq
n, k = 4, 2
g = [[] for _ in range(n + 1)]
for u, v, w in [(2, 1, 1), (2, 3, 1), (3, 4, 1)]:
    g[u].append((v, w))
INF = float("inf")
d = [INF] * (n + 1)
d[k] = 0
h = [(0, k)]
while h:
    du, u = heapq.heappop(h)
    if du > d[u]:
        continue
    for v, w in g[u]:
        if du + w < d[v]:
            d[v] = du + w
            heapq.heappush(h, (d[v], v))
javob = max(d[1:])
print(javob if javob != INF else -1)
```

</details>

### 3. Qiyin — To'rdagi eng arzon yo'l
`n × m` to'rning har bir katagiga kirish narxi bor. Chap yuqori burchakdan o'ng pastki burchakka **to'rt** yo'nalishda yurib borishning eng arzon narxini toping. Boshlang'ich katak narxi ham hisoblanadi.

<details><summary>Maslahat</summary>

Faqat o'ngga va pastga yurish mumkin bo'lmagani uchun DP ishlamaydi. Har bir katak — uch, qo'shni katakka o'tish narxi — o'sha katakning narxi. Deykstra ishlating.

</details>

<details><summary>Yechim</summary>

```python
import heapq
g = [[1, 9, 1, 1, 1],
     [1, 9, 1, 9, 1],
     [1, 1, 1, 9, 1]]
n, m = len(g), len(g[0])
INF = float("inf")
d = [[INF] * m for _ in range(n)]
d[0][0] = g[0][0]
h = [(g[0][0], 0, 0)]
while h:
    c, x, y = heapq.heappop(h)
    if c > d[x][y]:
        continue
    for a, b in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
        if 0 <= a < n and 0 <= b < m and c + g[a][b] < d[a][b]:
            d[a][b] = c + g[a][b]
            heapq.heappush(h, (d[a][b], a, b))
print(d[n - 1][m - 1])
```

</details>
