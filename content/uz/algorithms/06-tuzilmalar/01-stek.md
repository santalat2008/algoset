---
slug: algo-stek
title: "Stek (stack)"
track: algorithms
module: 6
order: 1
---

# Stek (stack)

> **Bu darsda nimani o'rganasiz:** "oxirgi kirgan — birinchi chiqadi" tamoyilini, Python'da stekni va uning yordamida yechiladigan klassik masalalarni.

## Nima bu?

**Stek** — likopchalar taxlami kabi tuzilma: likopchani faqat **tepaga** qo'yasiz va faqat **tepadan** olasiz. Eng oxirgi qo'yilgan likopcha birinchi bo'lib olinadi.

Bu tamoyil **LIFO** deyiladi (*Last In, First Out* — "oxirgi kirgan, birinchi chiqadi").

Amallar:
- **push** — tepaga qo'shish,
- **pop** — tepadagini olish,
- **peek/top** — tepadagini olmasdan ko'rish.

Hammasi `O(1)` vaqtda bajariladi.

## Python'da stek

Oddiy ro'yxat stek sifatida ajoyib ishlaydi: `append` → push, `pop()` → pop, `a[-1]` → peek.

```python
stek = []
stek.append(1)
stek.append(2)
stek.append(3)
print(stek[-1])
print(stek.pop())
print(stek.pop())
print(stek)
```

**Natija:**

```text
3
3
2
[1]
```

Hayotda stek: brauzerdagi "Orqaga" tugmasi, matn muharriridagi "Bekor qilish" (Ctrl+Z) va funksiya chaqiruvlari (rekursiya darsidagi chaqiruvlar steki).

## 1-masala: qavslar to'g'riligi

`"([]{})"` to'g'ri, `"([)]"` esa noto'g'ri. Har bir ochiq qavs stekka qo'yiladi. Yopiq qavs kelganda, u stek tepasidagi qavsga mos bo'lishi kerak.

```python
def togrimi(s):
    jufti = {")": "(", "]": "[", "}": "{"}
    stek = []
    for h in s:
        if h in "([{":
            stek.append(h)
        else:
            if not stek or stek[-1] != jufti[h]:
                return False
            stek.pop()
    return len(stek) == 0

for s in ["([]{})", "([)]", "((", "())"]:
    print(s, togrimi(s))
```

**Natija:**

```text
([]{}) True
([)] False
(( False
()) False
```

## 2-masala: keyingi kattaroq element

Har bir element uchun **o'ng tomonidagi birinchi kattaroq** elementni toping (bo'lmasa `-1`).

`O(n²)` yechim oddiy. `O(n)` yechim esa **monoton stek** bilan topiladi. Stekda hali "javobini topmagan" elementlarning indekslari saqlanadi. Ularning qiymatlari kamayish tartibida bo'ladi.

```python
def keyingi_katta(a):
    n = len(a)
    javob = [-1] * n
    stek = []          # indekslar
    for i in range(n):
        while stek and a[stek[-1]] < a[i]:
            javob[stek.pop()] = a[i]
        stek.append(i)
    return javob

print(keyingi_katta([4, 5, 2, 25, 7, 3]))
```

**Natija:**

```text
[5, 25, 25, -1, -1, -1]
```

Har bir indeks stekka bir marta kiradi va bir marta chiqadi, shuning uchun jami `O(n)`.

## 3-masala: postfiks ifodani hisoblash

**Postfiks yozuv** — amal belgisi sonlardan **keyin** yoziladi: `3 4 + 2 *` = `(3 + 4) * 2`. Bunday yozuvda qavslar kerak bo'lmaydi va u stek bilan juda oson hisoblanadi:

```python
def postfiks(ifoda):
    stek = []
    for t in ifoda.split():
        if t in "+-*/":
            b = stek.pop()
            a = stek.pop()
            if t == "+": stek.append(a + b)
            elif t == "-": stek.append(a - b)
            elif t == "*": stek.append(a * b)
            else: stek.append(a // b)
        else:
            stek.append(int(t))
    return stek[0]

print(postfiks("3 4 + 2 *"))
print(postfiks("5 1 2 + 4 * + 3 -"))
```

**Natija:**

```text
14
14
```

## Ko'p uchraydigan xatolar

- ❌ Bo'sh stekdan `pop()` qilish → `IndexError`. Avval `if stek:` deb tekshiring.
- ❌ Qavslar masalasida oxirida stek bo'shligini tekshirishni unutish (`"(("` holati).
- ❌ Monoton stekda indeks o'rniga qiymatni saqlash va natijada javobni qaysi o'ringa yozishni bilmay qolish.

## Xulosa

- Stek — LIFO: `append` / `pop` / `[-1]`, hammasi `O(1)`.
- Qavslar, ifodalar va "orqaga qaytish" masalalarida ishlatiladi.
- Monoton stek "keyingi kattaroq/kichikroq element" masalalarini `O(n)` vaqtda yechadi.

## Mashqlar

### 1. Oson — Satrni teskari aylantirish
Faqat stekdan foydalanib (`[::-1]` siz) satrni teskari aylantiring.

<details><summary>Yechim</summary>

```python
s = "algoritm"
stek = list(s)
r = ""
while stek:
    r += stek.pop()
print(r)
```

</details>

### 2. O'rta — Kunlik harorat
Har bir kun uchun undan **iliqroq** kun kelguncha necha kun kutish kerakligini toping (bo'lmasa `0`). `[73, 74, 75, 71, 69, 72, 76, 73]` → `[1, 1, 4, 2, 1, 1, 0, 0]`.

<details><summary>Yechim</summary>

```python
t = [73, 74, 75, 71, 69, 72, 76, 73]
javob = [0] * len(t)
stek = []
for i, x in enumerate(t):
    while stek and t[stek[-1]] < x:
        j = stek.pop()
        javob[j] = i - j
    stek.append(i)
print(javob)
```

</details>

### 3. Qiyin — Gistogrammadagi eng katta to'rtburchak
Ustunlar balandliklari berilgan (har birining eni 1). Gistogramma ichiga sig'adigan eng katta to'rtburchak yuzini toping. `[2, 1, 5, 6, 2, 3]` → `10`.

<details><summary>Maslahat</summary>

Har bir ustun uchun chap va o'ng tomonidagi birinchi **pastroq** ustunni monoton stek bilan toping. Yuza = `h[i] · (o'ng - chap - 1)`.

</details>

<details><summary>Yechim</summary>

```python
h = [2, 1, 5, 6, 2, 3]
h2 = h + [0]          # oxiridagi 0 stekni to'liq bo'shatadi
stek = []
eng = 0
for i, x in enumerate(h2):
    while stek and h2[stek[-1]] >= x:
        balandlik = h2[stek.pop()]
        chap = stek[-1] if stek else -1
        eng = max(eng, balandlik * (i - chap - 1))
    stek.append(i)
print(eng)
```

</details>
