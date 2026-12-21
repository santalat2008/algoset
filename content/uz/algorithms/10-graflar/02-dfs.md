---
slug: algo-dfs
title: "Chuqurlik bo'yicha qidiruv (DFS)"
track: algorithms
module: 10
order: 2
---

# Chuqurlik bo'yicha qidiruv (DFS)

> **Bu darsda nimani o'rganasiz:** grafni chuqurlik bo'yicha aylanib chiqishni, bog'langan komponentlarni sanashni va DFS'ni rekursiyasiz yozishni.

## Nima bu?

**DFS** (*Depth-First Search* — chuqurlik bo'yicha qidiruv) — grafni aylanib chiqish usuli. U har bir yo'lni **oxirigacha** boradi va boshi berk joyga yetgandagina orqaga qaytadi.

Labirintda "har doim chap qo'lingizni devorda tuting" qoidasini eslang: imkon boricha oldinga yurasiz, boshi berk joyga yetsangiz, oxirgi chorrahaga qaytib, boshqa yo'lni sinaysiz. Bu xuddi backtracking!

## Kod (rekursiv)

```python
def dfs(u):
    korildi[u] = True
    tartib.append(u)
    for v in graf[u]:
        if not korildi[v]:
            dfs(v)

n = 6
graf = [[] for _ in range(n + 1)]
for u, v in [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]:
    graf[u].append(v)
    graf[v].append(u)

korildi = [False] * (n + 1)
tartib = []
dfs(1)
print(tartib)
print(korildi[6])
```

**Natija:**

```text
[1, 2, 4, 3, 5]
False
```

**`korildi`** ro'yxati juda muhim. Usiz DFS bitta sikl atrofida cheksiz aylanib qoladi. 6-uchga hech qanday qirra yo'q, shuning uchun unga yetib borilmadi.

Murakkablik: har bir uch bir marta ko'riladi va har bir qirra ikki marta tekshiriladi → **`O(n + m)`**.

## Bog'langan komponentlar

**Bog'langan komponent** — grafning bir-biri bilan yo'l orqali bog'langan uchlari guruhi. Masalan, "bir-biri bilan bog'langan orollar".

Hali ko'rilmagan har bir uchdan yangi DFS boshlaymiz. Har bir yangi DFS — yangi komponent:

```python
import sys
sys.setrecursionlimit(10000)

n = 7
qirralar = [(1, 2), (2, 3), (4, 5), (6, 6)]
graf = [[] for _ in range(n + 1)]
for u, v in qirralar:
    graf[u].append(v)
    graf[v].append(u)

komp = [0] * (n + 1)          # har bir uch qaysi komponentga tegishli
def dfs(u, c):
    komp[u] = c
    for v in graf[u]:
        if komp[v] == 0:
            dfs(v, c)

soni = 0
for u in range(1, n + 1):
    if komp[u] == 0:
        soni += 1
        dfs(u, soni)
print(soni)
print(komp[1:])
```

**Natija:**

```text
4
[1, 1, 1, 2, 2, 3, 4]
```

Komponentlar: `{1,2,3}`, `{4,5}`, `{6}`, `{7}`.

## Rekursiyasiz DFS (stek bilan)

Python'da rekursiya chuqurligi cheklangan. Graf `10⁵` ta uchli "zanjir" bo'lsa, rekursiv DFS **qulaydi**. Bunday holatda o'z **stekimizni** ishlatamiz:

```python
def dfs_stek(graf, boshi, n):
    korildi = [False] * (n + 1)
    stek = [boshi]
    tartib = []
    while stek:
        u = stek.pop()
        if korildi[u]:
            continue
        korildi[u] = True
        tartib.append(u)
        for v in reversed(graf[u]):     # rekursivdagi tartibni saqlash uchun
            if not korildi[v]:
                stek.append(v)
    return tartib

n = 5
graf = [[] for _ in range(n + 1)]
for u, v in [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]:
    graf[u].append(v)
    graf[v].append(u)
print(dfs_stek(graf, 1, n))
```

**Natija:**

```text
[1, 2, 4, 3, 5]
```

> Olimpiadalarda katta graflar uchun **doim** shu usuldan foydalaning.

## To'rda DFS: orollar soni

`1` — quruqlik, `0` — suv. Nechta orol bor? (Orol — yonma-yon turgan quruqlik kataklari guruhi.)

```python
tor = ["11000",
       "11000",
       "00100",
       "00011"]
n, m = len(tor), len(tor[0])
korildi = [[False] * m for _ in range(n)]

def orol(i, j):
    stek = [(i, j)]
    korildi[i][j] = True
    while stek:
        x, y = stek.pop()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = x + dx, y + dy
            if 0 <= a < n and 0 <= b < m and tor[a][b] == "1" and not korildi[a][b]:
                korildi[a][b] = True
                stek.append((a, b))

soni = 0
for i in range(n):
    for j in range(m):
        if tor[i][j] == "1" and not korildi[i][j]:
            soni += 1
            orol(i, j)
print(soni)
```

**Natija:**

```text
3
```

## Siklni aniqlash (yo'naltirilmagan graf)

DFS paytida ko'rilgan qo'shniga duch kelsak va u **ota** (biz kelgan uch) bo'lmasa, demak sikl bor:

```python
def siklmi(n, qirralar):
    g = [[] for _ in range(n + 1)]
    for u, v in qirralar:
        g[u].append(v); g[v].append(u)
    korildi = [False] * (n + 1)
    for s in range(1, n + 1):
        if korildi[s]:
            continue
        stek = [(s, 0)]
        korildi[s] = True
        while stek:
            u, ota = stek.pop()
            for v in g[u]:
                if not korildi[v]:
                    korildi[v] = True
                    stek.append((v, u))
                elif v != ota:
                    return True
    return False

print(siklmi(4, [(1, 2), (2, 3), (3, 4)]))
print(siklmi(4, [(1, 2), (2, 3), (3, 1)]))
```

**Natija:**

```text
False
True
```

## Ko'p uchraydigan xatolar

- ❌ `korildi` ni belgilashni unutish → cheksiz sikl.
- ❌ Katta graflarda rekursiv DFS → `RecursionError` yoki dastur jim qulashi.
- ❌ To'rda chegaralarni tekshirmaslik → `IndexError`, yoki manfiy indeks orqali boshqa tomondagi katakka "sakrash".

## Xulosa

- DFS har bir yo'lni oxirigacha boradi, keyin orqaga qaytadi. Murakkablik `O(n + m)`.
- Qo'llanishi: bog'langanlik, komponentlar, orollar, siklni aniqlash.
- Katta graflarda stek bilan (rekursiyasiz) yozing.

## Mashqlar

### 1. Oson — Yetib borish mumkinmi?
Graf va ikki uch `s`, `t` berilgan. `s` dan `t` ga yo'l bormi?

<details><summary>Yechim</summary>

```python
n = 5
g = [[] for _ in range(n + 1)]
for u, v in [(1, 2), (2, 3), (4, 5)]:
    g[u].append(v); g[v].append(u)
s, t = 1, 3
korildi = [False] * (n + 1)
stek = [s]
korildi[s] = True
while stek:
    u = stek.pop()
    for v in g[u]:
        if not korildi[v]:
            korildi[v] = True
            stek.append(v)
print("YES" if korildi[t] else "NO")
```

</details>

### 2. O'rta — Eng katta orol
Orollar masalasida eng katta orolning maydonini (kataklar sonini) toping.

<details><summary>Yechim</summary>

```python
tor = ["11000", "11010", "00110", "00000"]
n, m = len(tor), len(tor[0])
kor = [[False] * m for _ in range(n)]
eng = 0
for i in range(n):
    for j in range(m):
        if tor[i][j] == "1" and not kor[i][j]:
            kor[i][j] = True
            stek, maydon = [(i, j)], 0
            while stek:
                x, y = stek.pop()
                maydon += 1
                for a, b in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                    if 0 <= a < n and 0 <= b < m and tor[a][b] == "1" and not kor[a][b]:
                        kor[a][b] = True
                        stek.append((a, b))
            eng = max(eng, maydon)
print(eng)
```

</details>

### 3. Qiyin — Ikki rangga bo'yash
Grafning uchlarini ikki rangga shunday bo'yash mumkinmi, toki har bir qirraning uchlari har xil rangda bo'lsin? (Bunday graf *ikki bo'lakli* deyiladi.)

<details><summary>Maslahat</summary>

DFS paytida qo'shnini qarama-qarshi rangga bo'yang. Agar qo'shni allaqachon **bir xil** rangga bo'yalgan bo'lsa, javob `NO`.

</details>

<details><summary>Yechim</summary>

```python
def ikki_rang(n, qirralar):
    g = [[] for _ in range(n + 1)]
    for u, v in qirralar:
        g[u].append(v); g[v].append(u)
    rang = [-1] * (n + 1)
    for s in range(1, n + 1):
        if rang[s] != -1:
            continue
        rang[s] = 0
        stek = [s]
        while stek:
            u = stek.pop()
            for v in g[u]:
                if rang[v] == -1:
                    rang[v] = 1 - rang[u]
                    stek.append(v)
                elif rang[v] == rang[u]:
                    return False
    return True

print(ikki_rang(4, [(1, 2), (2, 3), (3, 4), (4, 1)]))
print(ikki_rang(3, [(1, 2), (2, 3), (3, 1)]))
```

</details>
