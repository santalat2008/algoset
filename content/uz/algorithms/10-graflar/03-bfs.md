---
slug: algo-bfs
title: "Kenglik bo'yicha qidiruv (BFS) va eng qisqa yo'l"
track: algorithms
module: 10
order: 3
---

# Kenglik bo'yicha qidiruv (BFS) va eng qisqa yo'l

> **Bu darsda nimani o'rganasiz:** grafni "to'lqin" kabi qavatma-qavat aylanib chiqishni, vaznsiz grafda eng qisqa yo'lni topishni va yo'lning o'zini tiklashni.

## Nima bu?

**BFS** (*Breadth-First Search* — kenglik bo'yicha qidiruv) — grafni **qavatma-qavat** aylanib chiqish usuli. Ko'lga tosh tashlaganda hosil bo'ladigan to'lqinlarni eslang: avval boshlang'ich uchning **barcha qo'shnilari** ko'riladi (masofa 1), keyin **ularning** qo'shnilari (masofa 2) va hokazo.

Shuning uchun BFS **vaznsiz** grafda (barcha qirralar bir xil "uzunlikda" bo'lganda) **eng qisqa yo'lni** topadi.

BFS **navbat** (`deque`) yordamida ishlaydi.

## Kod

```python
from collections import deque

def bfs(graf, boshi, n):
    masofa = [-1] * (n + 1)       # -1 — hali yetib borilmagan
    masofa[boshi] = 0
    q = deque([boshi])
    while q:
        u = q.popleft()
        for v in graf[u]:
            if masofa[v] == -1:
                masofa[v] = masofa[u] + 1
                q.append(v)
    return masofa

n = 6
graf = [[] for _ in range(n + 1)]
for u, v in [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]:
    graf[u].append(v)
    graf[v].append(u)
print(bfs(graf, 1, n)[1:])
```

**Natija:**

```text
[0, 1, 1, 2, 3, -1]
```

1-uchdan: 2 va 3 gacha masofa 1, 4 gacha 2, 5 gacha 3. 6-uchga esa yo'l yo'q.

**Nega to'g'ri?** Navbatdagi uchlar doim masofasi bo'yicha **o'sish tartibida** turadi. Shuning uchun uchga birinchi marta yetib kelgan yo'l — eng qisqa yo'l.

Murakkablik: **`O(n + m)`**.

## DFS va BFS farqi

| | DFS | BFS |
|---|---|---|
| Tuzilma | stek (yoki rekursiya) | navbat |
| Tartib | chuqurlikka qarab | qavatma-qavat |
| Eng qisqa yo'l | ❌ topmaydi | ✅ topadi (vaznsiz grafda) |
| Qo'llanishi | komponentlar, sikllar, topologik saralash | eng qisqa yo'l, "eng kam qadam" |

## Yo'lning o'zini tiklash

Masofadan tashqari **yo'lning o'zi** kerak bo'lsa, har bir uch qayerdan kelganini (`ota[v] = u`) eslab qolamiz. Keyin oxiridan boshiga qarab yuramiz:

```python
from collections import deque

def eng_qisqa_yol(graf, s, t, n):
    ota = [-1] * (n + 1)
    korildi = [False] * (n + 1)
    korildi[s] = True
    q = deque([s])
    while q:
        u = q.popleft()
        for v in graf[u]:
            if not korildi[v]:
                korildi[v] = True
                ota[v] = u
                q.append(v)
    if not korildi[t]:
        return None
    yol = []
    while t != -1:
        yol.append(t)
        t = ota[t]
    return yol[::-1]

n = 5
graf = [[] for _ in range(n + 1)]
for u, v in [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]:
    graf[u].append(v)
    graf[v].append(u)
print(eng_qisqa_yol(graf, 1, 5, n))
```

**Natija:**

```text
[1, 2, 4, 5]
```

## To'rda BFS: labirintdan chiqish

`S` — boshlanish, `E` — chiqish, `#` — devor. Eng kam nechta qadamda chiqish mumkin?

```python
from collections import deque
lab = ["S.#.....",
       ".##.###.",
       "....#...",
       ".##...#E"]
n, m = len(lab), len(lab[0])
for i in range(n):
    for j in range(m):
        if lab[i][j] == "S":
            s = (i, j)
masofa = [[-1] * m for _ in range(n)]
masofa[s[0]][s[1]] = 0
q = deque([s])
javob = -1
while q:
    x, y = q.popleft()
    if lab[x][y] == "E":
        javob = masofa[x][y]
        break
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a, b = x + dx, y + dy
        if 0 <= a < n and 0 <= b < m and lab[a][b] != "#" and masofa[a][b] == -1:
            masofa[a][b] = masofa[x][y] + 1
            q.append((a, b))
print(javob)
```

**Natija:**

```text
12
```

## Ko'p manbali BFS

Bir nechta boshlang'ich nuqta bo'lsa (masalan, "har bir katakdan eng yaqin do'kongacha bo'lgan masofa"), **barcha** manbalar navbatga **birdaniga** qo'yiladi:

```python
from collections import deque
tor = [[0, 0, 0],
       [0, 1, 0],
       [1, 0, 0]]               # 1 — do'kon
n, m = 3, 3
d = [[-1] * m for _ in range(n)]
q = deque()
for i in range(n):
    for j in range(m):
        if tor[i][j] == 1:
            d[i][j] = 0
            q.append((i, j))
while q:
    x, y = q.popleft()
    for a, b in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
        if 0 <= a < n and 0 <= b < m and d[a][b] == -1:
            d[a][b] = d[x][y] + 1
            q.append((a, b))
for qator in d:
    print(*qator)
```

**Natija:**

```text
2 1 2
1 0 1
0 1 2
```

## Ko'p uchraydigan xatolar

- ❌ Navbat uchun ro'yxat va `pop(0)` → sekin. ✅ `deque` va `popleft()`.
- ❌ Uchni navbatdan **olganda** belgilash (qo'shganda emas) → bitta uch navbatga ko'p marta tushadi.
- ❌ BFS'ni **vaznli** grafda ishlatish → noto'g'ri javob. Vaznli grafda Deykstra algoritmi kerak (keyingi dars).

## Xulosa

- BFS — navbat bilan qavatma-qavat aylanish, `O(n + m)`.
- Vaznsiz grafda eng qisqa masofalarni topadi.
- Yo'lni tiklash uchun `ota` ro'yxati saqlanadi.
- Bir nechta manba bo'lsa, ularning hammasi navbatga birdaniga qo'yiladi.

## Mashqlar

### 1. Oson — Do'stlik darajasi
Ijtimoiy tarmoqda `a` va `b` orasidagi "qo'l berishlar" soni (eng qisqa yo'l uzunligi) qancha?

<details><summary>Yechim</summary>

```python
from collections import deque
n = 6
g = [[] for _ in range(n + 1)]
for u, v in [(1, 2), (2, 3), (3, 4), (1, 5), (5, 4), (4, 6)]:
    g[u].append(v); g[v].append(u)
a, b = 1, 6
d = [-1] * (n + 1)
d[a] = 0
q = deque([a])
while q:
    u = q.popleft()
    for v in g[u]:
        if d[v] == -1:
            d[v] = d[u] + 1
            q.append(v)
print(d[b])
```

</details>

### 2. O'rta — Ot yurishi
`8 × 8` shaxmat taxtasida ot `(x1, y1)` dan `(x2, y2)` ga eng kam nechta yurishda yetib boradi?

<details><summary>Maslahat</summary>

Ot 8 ta yo'nalishda yuradi: `(±1, ±2)` va `(±2, ±1)`.

</details>

<details><summary>Yechim</summary>

```python
from collections import deque
x1, y1, x2, y2 = 1, 1, 8, 8
yurish = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]
d = {(x1, y1): 0}
q = deque([(x1, y1)])
while q:
    x, y = q.popleft()
    for dx, dy in yurish:
        a, b = x + dx, y + dy
        if 1 <= a <= 8 and 1 <= b <= 8 and (a, b) not in d:
            d[(a, b)] = d[(x, y)] + 1
            q.append((a, b))
print(d[(x2, y2)])
```

</details>

### 3. Qiyin — So'z zinapoyasi
Boshlang'ich so'z, maqsad so'z va lug'at berilgan. Har qadamda bitta harfni o'zgartirish mumkin, lekin har bir oraliq so'z lug'atda bo'lishi kerak. Eng kam necha qadamda maqsadga yetish mumkin? (`hit → cog`, lug'at `[hot, dot, dog, lot, log, cog]` → `4`.)

<details><summary>Maslahat</summary>

Har bir so'z — uch. Bitta harfi farq qiladigan so'zlar qo'shni. So'zning har bir harfini `a..z` ga almashtirib, lug'atda bormi deb tekshiring.

</details>

<details><summary>Yechim</summary>

```python
from collections import deque
boshi, oxiri = "hit", "cog"
lugat = {"hot", "dot", "dog", "lot", "log", "cog"}
d = {boshi: 0}
q = deque([boshi])
while q:
    w = q.popleft()
    if w == oxiri:
        break
    for i in range(len(w)):
        for c in "abcdefghijklmnopqrstuvwxyz":
            y = w[:i] + c + w[i + 1:]
            if y in lugat and y not in d:
                d[y] = d[w] + 1
                q.append(y)
print(d.get(oxiri, -1))
```

</details>
