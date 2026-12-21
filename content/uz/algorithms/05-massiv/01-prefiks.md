---
slug: algo-prefiks
title: "Prefiks yig'indilar"
track: algorithms
module: 5
order: 1
---

# Prefiks yig'indilar

> **Bu darsda nimani o'rganasiz:** istalgan oraliq yig'indisini `O(1)` vaqtda topishni, ikki o'lchovli prefiks yig'indilarni va ayirmalar massivini.

## Muammo

`n` ta son va `q` ta so'rov berilgan. Har bir so'rov: "`l` dan `r` gacha bo'lgan elementlar yig'indisi qancha?"

Har bir so'rov uchun `sum(a[l:r+1])` hisoblansa, bitta so'rov `O(n)` vaqt oladi, jami esa `O(n · q)` bo'ladi. `n = q = 2·10⁵` bo'lganda bu 4·10¹⁰ ta amal ❌.

## G'oya

**Prefiks** — ro'yxatning **boshlang'ich** qismi. **Prefiks yig'indi** `p[i]` — dastlabki `i` ta element yig'indisi:

```text
a:   [3,  1,  4,  1,  5]
p: [0, 3,  4,  8,  9, 14]
```

`p[0] = 0`, `p[i] = p[i-1] + a[i-1]`.

Endi `l` dan `r` gacha bo'lgan yig'indi (0 dan sanalgan indekslarda):

```text
yig'indi(l, r) = p[r + 1] - p[l]
```

Ya'ni "`r` gacha bo'lgan yig'indi" minus "`l` dan oldingi qism yig'indisi". Har bir so'rov **`O(1)`** vaqt oladi!

```python
a = [3, 1, 4, 1, 5]
p = [0] * (len(a) + 1)
for i in range(len(a)):
    p[i + 1] = p[i] + a[i]
print(p)
print(p[4] - p[1])     # a[1] + a[2] + a[3] = 1 + 4 + 1
```

**Natija:**

```text
[0, 3, 4, 8, 9, 14]
6
```

`itertools.accumulate` bilan qisqaroq yozish mumkin:

```python
from itertools import accumulate
a = [3, 1, 4, 1, 5]
p = [0] + list(accumulate(a))
print(p)
```

**Natija:**

```text
[0, 3, 4, 8, 9, 14]
```

## To'liq masala

Kiritish: `n q`, keyin `n` ta son, keyin `q` ta qatorda `l r` (1 dan sanalgan).

**Kiritish:**

```text
5 3
3 1 4 1 5
1 5
2 4
3 3
```

```python
import sys
data = sys.stdin.read().split()
n, q = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
p = [0] * (n + 1)
for i in range(n):
    p[i + 1] = p[i] + a[i]
javob = []
pos = 2 + n
for _ in range(q):
    l, r = int(data[pos]), int(data[pos + 1]); pos += 2
    javob.append(str(p[r] - p[l - 1]))     # 1 dan sanalgan indekslar
print("\n".join(javob))
```

**Natija:**

```text
14
6
4
```

Jami: `O(n + q)`.

## Ikki o'lchovli prefiks yig'indi

Jadvaldagi istalgan to'rtburchak yig'indisi ham `O(1)` vaqtda topiladi. `P[i][j]` — chap yuqori burchakdan `(i, j)` gacha bo'lgan to'rtburchak yig'indisi:

```text
P[i][j] = a[i-1][j-1] + P[i-1][j] + P[i][j-1] - P[i-1][j-1]
```

(`P[i-1][j-1]` ikki marta qo'shilgani uchun bir marta ayiriladi.)

```python
a = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]
n, m = 3, 3
P = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    for j in range(1, m + 1):
        P[i][j] = a[i-1][j-1] + P[i-1][j] + P[i][j-1] - P[i-1][j-1]

def toq(r1, c1, r2, c2):   # 1 dan sanalgan, ikkala chegara ham kiradi
    return P[r2][c2] - P[r1-1][c2] - P[r2][c1-1] + P[r1-1][c1-1]

print(toq(2, 2, 3, 3))     # 5 + 6 + 8 + 9
```

**Natija:**

```text
28
```

## Ayirmalar massivi — teskari g'oya

**Vazifa:** "`l` dan `r` gacha bo'lgan barcha elementlarga `x` qo'sh" degan ko'p so'rovlar beriladi, oxirida esa natijaviy ro'yxat kerak.

**G'oya:** `d[l] += x`, `d[r + 1] -= x`. Oxirida `d` ning prefiks yig'indisi natijaviy ro'yxatni beradi.

```python
n = 5
d = [0] * (n + 1)
for l, r, x in [(0, 2, 10), (1, 4, 5), (3, 3, 100)]:
    d[l] += x
    d[r + 1] -= x
a = []
s = 0
for i in range(n):
    s += d[i]
    a.append(s)
print(a)
```

**Natija:**

```text
[10, 15, 15, 105, 5]
```

Har bir so'rov `O(1)` vaqt oladi, oxirida bir marta `O(n)` vaqt ketadi.

## Ko'p uchraydigan xatolar

- ❌ Indekslarni chalkashtirish: 0 dan yoki 1 dan sanash. Doim `p` ning uzunligini `n + 1` qiling va formulani kichik misolda tekshiring.
- ❌ 2D formulada `+ P[i-1][j-1]` ni (yoki `-`) unutish.
- ❌ Ayirmalar massivini `n` uzunlikda yaratish → `d[r + 1]` da `IndexError`.

## Xulosa

- `p[i+1] = p[i] + a[i]`, oraliq yig'indisi = `p[r+1] - p[l]`.
- 2D: "kiritish-chiqarish" formulasi.
- Ayirmalar massivi: oraliqqa qo'shishni `O(1)` vaqtda bajaradi, oxirida prefiks yig'indi olinadi.

## Mashqlar

### 1. Oson — Eng katta k-uzunlikdagi yig'indi
`n` ta son va `k` berilgan. Ketma-ket kelgan `k` ta elementning eng katta yig'indisini prefiks yig'indi bilan toping.

<details><summary>Yechim</summary>

```python
a = [2, 1, 5, 1, 3, 2]
k = 3
p = [0]
for x in a:
    p.append(p[-1] + x)
print(max(p[i + k] - p[i] for i in range(len(a) - k + 1)))
```

</details>

### 2. O'rta — Muvozanat nuqtasi
Shunday `i` indeksni topingki, undan chapdagi elementlar yig'indisi o'ngdagilar yig'indisiga teng bo'lsin (`a[i]` ning o'zi hech qaysi tomonga kirmaydi). Bunday indeks bo'lmasa `-1`.

<details><summary>Yechim</summary>

```python
a = [1, 7, 3, 6, 5, 6]
jami = sum(a)
chap = 0
javob = -1
for i, x in enumerate(a):
    if chap == jami - chap - x:
        javob = i
        break
    chap += x
print(javob)
```

</details>

### 3. Qiyin — Yig'indisi k bo'lgan qism-massivlar
`n` ta butun son (manfiylari ham bor) va `k` berilgan. Yig'indisi aynan `k` ga teng bo'lgan ketma-ket qism-massivlar sonini `O(n)` vaqtda toping.

<details><summary>Maslahat</summary>

`p[r] - p[l] = k` → `p[l] = p[r] - k`. Har bir `p[r]` uchun avval nechta `p[r] - k` uchraganini lug'atda saqlang.

</details>

<details><summary>Yechim</summary>

```python
from collections import defaultdict
a = [1, 2, 3, -2, 2, 1]
k = 3
sanoq = defaultdict(int)
sanoq[0] = 1
p = 0
javob = 0
for x in a:
    p += x
    javob += sanoq[p - k]
    sanoq[p] += 1
print(javob)
```

</details>
