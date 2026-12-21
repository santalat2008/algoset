---
slug: algo-backtracking
title: "Backtracking: barcha variantlarni sinash"
track: algorithms
module: 2
order: 2
---

# Backtracking: barcha variantlarni sinash

> **Bu darsda nimani o'rganasiz:** barcha qism-to'plamlar, o'rin almashtirishlar va kombinatsiyalarni rekursiya bilan hosil qilishni hamda "orqaga qaytish" g'oyasini.

## Nima bu?

**Backtracking** (*orqaga qaytish*) — yechimni **qadamma-qadam** quradigan usul. Har bir qadamda biror tanlov qilinadi, keyin keyingi qadamga o'tiladi. Yo'l boshi berk bo'lsa yoki barcha variantlar ko'rib chiqilsa, **oxirgi tanlov bekor qilinadi** va boshqasi sinab ko'riladi.

Labirintdan chiqish yo'lini qidirishni tasavvur qiling: har bir chorrahada bitta yo'lni tanlaysiz. Boshi berk ko'chaga kirib qolsangiz, oxirgi chorrahaga **qaytib**, boshqa yo'lni sinaysiz.

Bu usul cheklovlar kichik bo'lganda (`n ≤ 10–20`) **barcha variantlarni** ko'rib chiqish uchun ishlatiladi.

## Shablon

```text
def bt(holat):
    if yechim_tayyor:
        natijani saqla
        return
    for har bir tanlov:
        tanlovni qil
        bt(yangi holat)
        tanlovni bekor qil      ← "orqaga qaytish"
```

## 1-misol: barcha qism-to'plamlar

`[1, 2, 3]` ning barcha qism-to'plamlari. Har bir element uchun ikki tanlov bor: **olamiz** yoki **olmaymiz**.

```python
def qism_toplamlar(a):
    natija = []
    joriy = []

    def bt(i):
        if i == len(a):
            natija.append(joriy.copy())
            return
        bt(i + 1)            # a[i] ni olmaymiz
        joriy.append(a[i])   # a[i] ni olamiz
        bt(i + 1)
        joriy.pop()          # orqaga qaytish

    bt(0)
    return natija

print(qism_toplamlar([1, 2, 3]))
```

**Natija:**

```text
[[], [3], [2], [2, 3], [1], [1, 3], [1, 2], [1, 2, 3]]
```

`n` ta elementli to'plamning qism-to'plamlari soni `2ⁿ`. Shuning uchun bu usul `n ≤ 20` gacha ishlaydi.

> `joriy.copy()` muhim! Busiz natijaga **bitta ro'yxatning o'zi** qayta-qayta qo'shilgan bo'lardi. Oxirida esa u bo'sh bo'lib qoladi.

## 2-misol: barcha o'rin almashtirishlar

`[1, 2, 3]` ning barcha tartiblari (o'rin almashtirishlari). Har bir o'ringa hali ishlatilmagan sonlardan birini qo'yamiz:

```python
def orin_almashtirish(a):
    natija = []
    joriy = []
    ishlatilgan = [False] * len(a)

    def bt():
        if len(joriy) == len(a):
            natija.append(joriy.copy())
            return
        for i in range(len(a)):
            if not ishlatilgan[i]:
                ishlatilgan[i] = True
                joriy.append(a[i])
                bt()
                joriy.pop()
                ishlatilgan[i] = False

    bt()
    return natija

for p in orin_almashtirish([1, 2, 3]):
    print(*p)
```

**Natija:**

```text
1 2 3
1 3 2
2 1 3
2 3 1
3 1 2
3 2 1
```

Ularning soni `n!` ga teng: `n = 10` bo'lsa, 3 628 800 ta. Shuning uchun bu usul `n ≤ 8–10` gacha ishlaydi.

## 3-misol: yig'indisi k bo'lgan qism-to'plam

`[3, 34, 4, 12, 5, 2]` dan yig'indisi `9` bo'lgan barcha qism-to'plamlar. Bu yerda **kesish** (*pruning*) usulini qo'llaymiz: yig'indi `k` dan oshib ketsa, shu yo'lni davom ettirmaymiz.

```python
a = [3, 34, 4, 12, 5, 2]
k = 9
joriy = []

def bt(i, s):
    if s == k:
        print(joriy)
        return
    if i == len(a) or s > k:     # kesish
        return
    joriy.append(a[i])
    bt(i + 1, s + a[i])
    joriy.pop()
    bt(i + 1, s)

bt(0, 0)
```

**Natija:**

```text
[3, 4, 2]
[4, 5]
```

## Python'ning tayyor vositalari

Oddiy holatlar uchun `itertools` moduli bor:

```python
from itertools import permutations, combinations, product
print(list(combinations([1, 2, 3, 4], 2)))
print(len(list(permutations(range(5)))))
print(list(product("ab", repeat=2)))
```

**Natija:**

```text
[(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
120
[('a', 'a'), ('a', 'b'), ('b', 'a'), ('b', 'b')]
```

Lekin murakkab shartlar va kesishlar kerak bo'lganda, o'zingiz yozgan backtracking ancha qulay.

## Ko'p uchraydigan xatolar

- ❌ `natija.append(joriy)` (`.copy()` siz) → hamma natijalar bir xil (yoki bo'sh) bo'lib qoladi.
- ❌ Tanlovni bekor qilishni (`pop()`, `ishlatilgan[i] = False`) unutish.
- ❌ Cheklovlarga qaramaslik: `n = 25` uchun `2²⁵` ≈ 3·10⁷ variant. Bu Python'da juda sekin.

## Xulosa

- Backtracking = tanla → chuqurroq bor → bekor qil.
- Qism-to'plamlar `O(2ⁿ)`, o'rin almashtirishlar `O(n!)`.
- Kesish (pruning) behuda tarmoqlarni erta to'xtatib, ishni tezlashtiradi.

## Mashqlar

### 1. Oson — Ikkilik satrlar
`n` berilgan. Uzunligi `n` bo'lgan barcha `0`/`1` satrlarni o'sish tartibida chiqaring.

<details><summary>Yechim</summary>

```python
n = 3
def bt(s):
    if len(s) == n:
        print(s)
        return
    bt(s + "0")
    bt(s + "1")
bt("")
```

</details>

### 2. O'rta — Qavslar
`n` juft qavsdan tuzilgan barcha **to'g'ri** qavslar ketma-ketligini chiqaring. `n = 2` → `(())`, `()()`.

<details><summary>Maslahat</summary>

Ochilgan qavslar soni `n` dan kam bo'lsa, `(` qo'shish mumkin. Yopilganlar soni ochilganlardan kam bo'lsa, `)` qo'shish mumkin.

</details>

<details><summary>Yechim</summary>

```python
n = 3
def bt(s, ochiq, yopiq):
    if len(s) == 2 * n:
        print(s)
        return
    if ochiq < n:
        bt(s + "(", ochiq + 1, yopiq)
    if yopiq < ochiq:
        bt(s + ")", ochiq, yopiq + 1)
bt("", 0, 0)
```

</details>

### 3. Qiyin — N farzin
`n × n` shaxmat taxtasiga `n` ta farzinni bir-birini ura olmaydigan qilib joylashtirish usullari sonini toping (`n = 8` → `92`).

<details><summary>Maslahat</summary>

Har bir qatorga bittadan farzin qo'ying. Band bo'lgan ustunlarni va ikkala yo'nalishdagi diagonallarni (`r + c` va `r - c`) to'plamlarda saqlang.

</details>

<details><summary>Yechim</summary>

```python
def farzinlar(n):
    ustun, d1, d2 = set(), set(), set()
    soni = 0
    def bt(r):
        nonlocal soni
        if r == n:
            soni += 1
            return
        for c in range(n):
            if c in ustun or r + c in d1 or r - c in d2:
                continue
            ustun.add(c); d1.add(r + c); d2.add(r - c)
            bt(r + 1)
            ustun.remove(c); d1.remove(r + c); d2.remove(r - c)
    bt(0)
    return soni

print(farzinlar(8))
```

`nonlocal` — ichki funksiyadan tashqi (lekin global bo'lmagan) funksiyaning o'zgaruvchisini o'zgartirish uchun ishlatiladi.

</details>
