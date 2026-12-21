---
slug: algo-navbat
title: "Navbat (queue) va deque"
track: algorithms
module: 6
order: 2
---

# Navbat (queue) va deque

> **Bu darsda nimani o'rganasiz:** "birinchi kirgan — birinchi chiqadi" tamoyilini, Python'da navbatni to'g'ri yaratishni va navbat bilan simulyatsiya masalalarini.

## Nima bu?

**Navbat** (*queue*) — do'kondagi navbat kabi: kim **birinchi** kelsa, o'sha **birinchi** xizmat oladi. Yangi kelganlar navbatning **oxiriga** turadi.

Bu tamoyil **FIFO** deyiladi (*First In, First Out* — "birinchi kirgan, birinchi chiqadi").

Amallar:
- **enqueue** — oxiriga qo'shish,
- **dequeue** — boshidan olish.

## Python'da navbat: faqat deque!

Ro'yxatda `pop(0)` amali `O(n)` vaqt oladi, chunki qolgan barcha elementlar chapga siljiydi. **`collections.deque`** da esa `popleft()` amali `O(1)` vaqtda bajariladi.

```python
from collections import deque
q = deque()
q.append("Ali")
q.append("Vali")
q.append("Laylo")
print(q.popleft())
q.append("Sardor")
print(list(q))
print(len(q), q[0])
```

**Natija:**

```text
Ali
['Vali', 'Laylo', 'Sardor']
3 Vali
```

Tezlik farqi:

```python
import time
from collections import deque
n = 100_000

a = list(range(n))
t = time.perf_counter()
while a:
    a.pop(0)
royxat_vaqt = time.perf_counter() - t

d = deque(range(n))
t = time.perf_counter()
while d:
    d.popleft()
deque_vaqt = time.perf_counter() - t

print(deque_vaqt < royxat_vaqt)
```

**Natija:**

```text
True
```

## Deque — ikki uchli navbat

`deque` ikkala uchidan ham `O(1)` vaqtda qo'shish va olishga imkon beradi: `append`, `appendleft`, `pop`, `popleft`. Shuning uchun u ham stek, ham navbat sifatida ishlay oladi.

## Simulyatsiya: printer navbati

Har bir hujjat chop etish uchun ma'lum vaqt talab qiladi. Hujjatlar navbat bilan chop etiladi. Har biri qachon tayyor bo'ladi?

```python
from collections import deque
hujjatlar = deque([("hisobot", 3), ("rasm", 5), ("xat", 1)])
vaqt = 0
while hujjatlar:
    nom, davom = hujjatlar.popleft()
    vaqt += davom
    print(f"{nom} tayyor: {vaqt}-daqiqada")
```

**Natija:**

```text
hisobot tayyor: 3-daqiqada
rasm tayyor: 8-daqiqada
xat tayyor: 9-daqiqada
```

## Simulyatsiya: navbatma-navbat (round-robin)

Har bir vazifa navbatda ko'pi bilan `k` birlik vaqt ishlaydi. Agar vazifa tugamasa, u navbat **oxiriga** qaytadi. Kompyuter operatsion tizimlari dasturlarni xuddi shunday almashtirib ishlatadi.

```python
from collections import deque
k = 2
q = deque([("A", 5), ("B", 2), ("C", 3)])
vaqt = 0
while q:
    nom, qoldi = q.popleft()
    ish = min(k, qoldi)
    vaqt += ish
    qoldi -= ish
    if qoldi > 0:
        q.append((nom, qoldi))
    else:
        print(nom, "tugadi:", vaqt)
```

**Natija:**

```text
B tugadi: 4
C tugadi: 9
A tugadi: 10
```

## Navbat va graflar

Navbatning eng muhim qo'llanishi — **BFS** (kenglik bo'yicha qidiruv) algoritmi. U grafda eng qisqa yo'llarni topadi. Uni 10-bo'limda batafsil o'rganamiz. Hozircha shuni eslab qoling: **BFS = navbat**.

## Ko'p uchraydigan xatolar

- ❌ Navbat uchun ro'yxat va `pop(0)` ishlatish. Bu katta ma'lumotlarda TLE beradi.
- ❌ Bo'sh `deque` dan `popleft()` qilish → `IndexError`.
- ❌ `deque` da o'rtadagi elementga `q[i]` orqali tez-tez murojaat qilish. Bu `O(n)`. `deque` faqat uchlarida tez ishlaydi.

## Xulosa

- Navbat — FIFO: oxiriga qo'shiladi, boshidan olinadi.
- Python'da navbat uchun `deque` va `append` / `popleft` ishlatiladi, ikkalasi ham `O(1)`.
- Simulyatsiya masalalari va BFS navbatga asoslanadi.

## Mashqlar

### 1. Oson — So'nggi k ta xabar
Xabarlar oqimida har doim faqat **oxirgi 3 ta** xabarni saqlang (`deque(maxlen=3)`). 5 ta xabar qo'shib, natijani chiqaring.

<details><summary>Yechim</summary>

```python
from collections import deque
q = deque(maxlen=3)
for x in ["a", "b", "c", "d", "e"]:
    q.append(x)
print(list(q))
```

</details>

### 2. O'rta — Kartalar o'yini
`1..n` raqamli kartalar taxlami (1 tepada) bor. Har qadamda tepadagi karta tashlanadi, keyingisi esa taxlam ostiga qo'yiladi. Bitta karta qolguncha davom etiladi. Oxirgi karta qaysi? (`n = 7` → `6`.)

<details><summary>Yechim</summary>

```python
from collections import deque
n = 7
q = deque(range(1, n + 1))
while len(q) > 1:
    q.popleft()
    q.append(q.popleft())
print(q[0])
```

</details>

### 3. Qiyin — So'nggi soniyadagi so'rovlar
So'rovlar vaqtlari (o'sish tartibida, millisekundlarda) beriladi. Har bir yangi so'rov kelganda, oxirgi 3000 ms ichida (ya'ni `[t - 3000, t]` oralig'ida) nechta so'rov bo'lganini chiqaring.

<details><summary>Yechim</summary>

```python
from collections import deque
q = deque()
for t in [1, 100, 3001, 3002]:
    q.append(t)
    while q[0] < t - 3000:
        q.popleft()
    print(len(q))
```

</details>
