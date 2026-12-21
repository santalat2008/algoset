---
slug: py-generator
title: "Iterator va generator (yield)"
track: python
module: 13
order: 1
---

# Iterator va generator (yield)

> **Bu darsda nimani o'rganasiz:** `for` sikli ichkarida qanday ishlashini, qiymatlarni bittalab "ishlab chiqaradigan" generator funksiyalarni va ular xotirani qanday tejashini.

## Iterator nima?

**Iteratsiya qilinadigan obyekt** (*iterable*) — `for` bilan aylanib chiqish mumkin bo'lgan har qanday narsa: ro'yxat, satr, `range`, lug'at, fayl.

**Iterator** — elementlarni **birma-bir** beradigan obyekt. U hozir qaysi joyda turganini eslab qoladi. `next()` funksiyasi undan keyingi elementni oladi:

```python
it = iter([10, 20, 30])
print(next(it))
print(next(it))
print(next(it))
```

**Natija:**

```text
10
20
30
```

Elementlar tugagach, `next(it)` **`StopIteration`** xatosini beradi.

`for` sikli ichkarida aynan shunday ishlaydi: `iter()` chaqiriladi, so'ng `StopIteration` chiqquncha `next()` takrorlanadi.

## Generator — yield bilan funksiya

**Generator** — qiymatlarni **birdaniga emas, kerak bo'lganda bittalab** beradigan funksiya. Unda `return` o'rniga **`yield`** ("berish") yoziladi.

```python
def sanash(n):
    i = 1
    while i <= n:
        yield i
        i += 1

for x in sanash(4):
    print(x, end=" ")
print()
```

**Natija:**

```text
1 2 3 4 
```

`yield` va `return` farqi:
- `return` — qiymatni qaytaradi va funksiyani **butunlay tugatadi**.
- `yield` — qiymatni beradi va funksiyani **pauza qiladi**. Keyingi so'rovda funksiya **to'xtagan joyidan** davom etadi.

```python
def misol():
    print("boshlandi")
    yield 1
    print("davom etdi")
    yield 2
    print("tugadi")

g = misol()
print(next(g))
print(next(g))
```

**Natija:**

```text
boshlandi
1
davom etdi
2
```

`"tugadi"` chiqmadi, chunki uchinchi marta `next` chaqirilmadi.

## Nima uchun kerak? Xotirani tejash

Ro'yxat **barcha** elementlarni xotirada saqlaydi. Generator esa har safar **faqat bittasini** hosil qiladi.

```python
import sys
royxat = [x * x for x in range(1_000_000)]
gen = (x * x for x in range(1_000_000))
print(sys.getsizeof(royxat) > 1_000_000)
print(sys.getsizeof(gen) < 1_000)
print(sum(gen) == sum(royxat))
```

**Natija:**

```text
True
True
True
```

- Kvadrat qavs `[...]` — ro'yxat (barcha elementlar xotirada turadi).
- Oddiy qavs `(...)` — **generator ifodasi** (elementlar kerak bo'lganda hosil qilinadi).
- `1_000_000` — pastki chiziq sonni o'qishni osonlashtiradi, uning qiymatiga ta'sir qilmaydi.

## Cheksiz generator

Generator hech qachon tugamasligi ham mumkin, chunki u qiymatlarni faqat so'ralganda hosil qiladi:

```python
def fibonachchi():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

for i, f in enumerate(fibonachchi()):
    if i == 10:
        break
    print(f, end=" ")
print()
```

**Natija:**

```text
0 1 1 2 3 5 8 13 21 34 
```

## Generator bir martalik

```python
g = (x for x in range(3))
print(list(g))
print(list(g))
```

**Natija:**

```text
[0, 1, 2]
[]
```

Generator bir marta to'liq aylanib chiqilgach, u **bo'shab qoladi**. Qayta kerak bo'lsa, yangisini yarating.

## Ko'p uchraydigan xatolar

- ❌ Generatorni ikki marta ishlatish va ikkinchi marta bo'sh natija olish.
- ❌ `len(gen)` → `TypeError`. Generatorning uzunligi oldindan noma'lum.
- ❌ `gen[0]` → `TypeError`. Generatorda indeks yo'q.
- ❌ Generator funksiyani chaqirib, uni darhol bajariladi deb o'ylash. `misol()` chaqirilganda kod **ishlamaydi**, faqat generator obyekti yaratiladi.

## Xulosa

- Iterator elementlarni `next()` orqali birma-bir beradi.
- `yield` — qiymat beradi va funksiyani pauza qiladi.
- `(ifoda for ...)` — generator ifodasi, u xotirani tejaydi.
- Generator bir martalik va unda indeks yo'q.

## Mashqlar

### 1. Oson — Juft sonlar generatori
`juftlar(n)` generatorini yozing: u 0 dan `n` gacha bo'lgan juft sonlarni bersin.

<details><summary>Yechim</summary>

```python
def juftlar(n):
    for i in range(0, n + 1, 2):
        yield i

print(list(juftlar(10)))
```

</details>

### 2. O'rta — Kvadratlar yig'indisi
1 dan 1 000 000 gacha bo'lgan sonlar kvadratlarining yig'indisini **ro'yxat yaratmasdan** hisoblang.

<details><summary>Yechim</summary>

```python
print(sum(x * x for x in range(1, 1_000_001)))
```

</details>

### 3. Qiyin — Tub sonlar oqimi
`tublar()` cheksiz generatorini yozing: u tub sonlarni ketma-ket bersin. Undan birinchi 15 ta tub sonni oling.

<details><summary>Yechim</summary>

```python
def tublar():
    n = 2
    while True:
        d = 2
        while d * d <= n and n % d != 0:
            d += 1
        if d * d > n:
            yield n
        n += 1

g = tublar()
print([next(g) for _ in range(15)])
```

</details>
