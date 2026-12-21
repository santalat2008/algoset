---
slug: algo-graf-nima
title: "Graf nima va uni qanday saqlash kerak"
track: algorithms
module: 10
order: 1
---

# Graf nima va uni qanday saqlash kerak

> **Bu darsda nimani o'rganasiz:** graf tushunchasini, uning turlarini va grafni dasturda saqlashning uch usulini.

## Nima bu?

**Graf** — **uchlar** (nuqtalar) va ularni bog'lovchi **qirralar** (chiziqlar) to'plami.

Hayotdan misollar:
- **Shaharlar va yo'llar**: shaharlar — uchlar, yo'llar — qirralar.
- **Ijtimoiy tarmoq**: odamlar — uchlar, do'stlik — qirralar.
- **Internet sahifalari**: sahifalar — uchlar, havolalar — qirralar.

```text
    1 --- 2
    |     |
    3 --- 4 --- 5
```

Bu grafda 5 ta uch va 5 ta qirra bor: (1,2), (1,3), (2,4), (3,4), (4,5).

## Asosiy atamalar

- **Qo'shni** uchlar — bitta qirra bilan bog'langan uchlar (1 va 2 qo'shni).
- **Daraja** — uchga tutashgan qirralar soni (4-uchning darajasi 3).
- **Yo'l** — qirralar orqali uchdan uchga ketma-ket o'tish: 1 → 3 → 4 → 5.
- **Sikl** — boshlangan uchga qaytib keladigan yo'l: 1 → 2 → 4 → 3 → 1.
- **Bog'langan graf** — istalgan ikki uch orasida yo'l bor.

## Graf turlari

- **Yo'naltirilmagan** — qirra ikkala tomonga ishlaydi (do'stlik).
- **Yo'naltirilgan** — qirra faqat bir tomonga ishlaydi (Instagram'dagi obuna, bir tomonlama ko'cha). U strelka bilan chiziladi: `1 → 2`.
- **Vaznli** — har bir qirraning "narxi" (uzunligi, vaqti) bor.
- **Daraxt** — sikli yo'q bog'langan graf (11-bo'limda ko'ramiz).

## Masalalarda graf qanday beriladi

Odatda birinchi qatorda `n m` (uchlar va qirralar soni), keyin `m` ta qatorda `u v` (`u` va `v` orasidagi qirra) beriladi. Uchlar 1 dan `n` gacha raqamlanadi.

## 1-usul: qo'shnilik ro'yxati (eng ko'p ishlatiladi)

**Qo'shnilik ro'yxati** — har bir uch uchun uning qo'shnilari ro'yxati:

**Kiritish:**

```text
5 5
1 2
1 3
2 4
3 4
4 5
```

```python
n, m = map(int, input().split())
graf = [[] for _ in range(n + 1)]       # 0-indeks ishlatilmaydi
for _ in range(m):
    u, v = map(int, input().split())
    graf[u].append(v)
    graf[v].append(u)                   # yo'naltirilmagan: ikkala tomonga
for u in range(1, n + 1):
    print(u, ":", graf[u])
```

**Natija:**

```text
1 : [2, 3]
2 : [1, 4]
3 : [1, 4]
4 : [2, 3, 5]
5 : [4]
```

Xotira: `O(n + m)`. Bu usul katta graflar uchun eng yaxshisi.

## 2-usul: qo'shnilik matritsasi

`mat[u][v] = 1` — `u` va `v` orasida qirra bor:

```python
n = 4
qirralar = [(1, 2), (2, 3), (3, 4)]
mat = [[0] * (n + 1) for _ in range(n + 1)]
for u, v in qirralar:
    mat[u][v] = mat[v][u] = 1
for qator in mat[1:]:
    print(*qator[1:])
```

**Natija:**

```text
0 1 0 0
1 0 1 0
0 1 0 1
0 0 1 0
```

"`u` va `v` qo'shnimi?" degan savolga `O(1)` vaqtda javob beradi, lekin `O(n²)` xotira oladi. Shuning uchun u faqat `n ≤ 1000–2000` bo'lganda yaraydi.

## 3-usul: qirralar ro'yxati

Shunchaki `(u, v, vazn)` uchliklari ro'yxati. U ba'zi algoritmlarda (masalan, DSU bilan Kruskal algoritmida) ishlatiladi.

```python
qirralar = [(1, 2, 7), (2, 3, 4), (1, 3, 10)]
qirralar.sort(key=lambda q: q[2])      # vazni bo'yicha saralash
print(qirralar)
```

**Natija:**

```text
[(2, 3, 4), (1, 2, 7), (1, 3, 10)]
```

## Vaznli graf

Qo'shnilik ro'yxatida `(qo'shni, vazn)` juftliklari saqlanadi:

```python
n = 3
graf = [[] for _ in range(n + 1)]
for u, v, w in [(1, 2, 7), (2, 3, 4), (1, 3, 10)]:
    graf[u].append((v, w))
    graf[v].append((u, w))
print(graf[1])
```

**Natija:**

```text
[(2, 7), (3, 10)]
```

## To'r (grid) ham graf

Labirint kabi `n × m` jadval ham graf hisoblanadi: har bir katak — uch, yonma-yon turgan kataklar esa qo'shni. Bunda qo'shnilar odatda alohida saqlanmaydi, ular "yo'nalishlar" orqali hisoblanadi:

```python
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
tor = ["..#",
       "...",
       "#.."]
i, j = 1, 1
for k in range(4):
    ni, nj = i + dx[k], j + dy[k]
    if 0 <= ni < 3 and 0 <= nj < 3 and tor[ni][nj] == ".":
        print("qo'shni:", ni, nj)
```

**Natija:**

```text
qo'shni: 0 1
qo'shni: 2 1
qo'shni: 1 0
qo'shni: 1 2
```

## Ko'p uchraydigan xatolar

- ❌ Yo'naltirilmagan grafda qirrani faqat bir tomonga qo'shish.
- ❌ `[[]] * (n + 1)` → barcha uchlar **bitta** ro'yxatni bo'lishib qoladi! ✅ `[[] for _ in range(n + 1)]`.
- ❌ 1 dan raqamlangan uchlar uchun `n` o'lchamli ro'yxat → `IndexError`. ✅ `n + 1`.
- ❌ Katta grafda (`n = 10⁵`) matritsa ishlatish → xotira yetmaydi.

## Xulosa

- Graf = uchlar + qirralar. Ular yo'naltirilgan yoki yo'naltirilmagan, vaznli yoki vaznsiz bo'ladi.
- Qo'shnilik ro'yxati — asosiy usul, `O(n + m)` xotira.
- Matritsa faqat kichik `n` uchun, qirralar ro'yxati esa maxsus algoritmlar uchun.
- To'r ham graf: qo'shnilar `dx/dy` orqali topiladi.

## Mashqlar

### 1. Oson — Darajalar
Graf berilgan (`n m` va `m` ta qirra). Har bir uchning darajasini chiqaring.

<details><summary>Yechim</summary>

```python
n = 5
qirralar = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]
daraja = [0] * (n + 1)
for u, v in qirralar:
    daraja[u] += 1
    daraja[v] += 1
print(*daraja[1:])
```

</details>

### 2. O'rta — Eng mashhur odam
Yo'naltirilgan "obuna" grafi berilgan: `u v` — `u` foydalanuvchi `v` ga obuna bo'lgan. Eng ko'p obunachisi bor foydalanuvchini toping.

<details><summary>Yechim</summary>

```python
n = 4
obunalar = [(1, 2), (3, 2), (4, 2), (2, 1), (4, 1)]
obunachi = [0] * (n + 1)
for u, v in obunalar:
    obunachi[v] += 1
print(max(range(1, n + 1), key=lambda x: obunachi[x]))
```

</details>

### 3. Qiyin — Umumiy do'stlar
Yo'naltirilmagan graf va ikki uch `a`, `b` berilgan. Ularning umumiy qo'shnilarini o'sish tartibida chiqaring. Qo'shnilarni `set` sifatida saqlang.

<details><summary>Yechim</summary>

```python
n = 5
qirralar = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5), (1, 4)]
g = [set() for _ in range(n + 1)]
for u, v in qirralar:
    g[u].add(v)
    g[v].add(u)
a, b = 2, 3
print(sorted(g[a] & g[b]))
```

</details>
