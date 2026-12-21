---
slug: py-break-continue
title: "break, continue va ichma-ich sikllar"
track: python
module: 4
order: 3
---

# break, continue va ichma-ich sikllar

> **Bu darsda nimani o'rganasiz:** siklni muddatidan oldin to'xtatishni, bitta aylanishni o'tkazib yuborishni va sikl ichida sikl yozishni.

## break — siklni to'xtatish

**`break`** — sikldan **darhol chiqib ketish**. Bunda sikl shartiga qaralmaydi.

Misol uchun, 50 dan boshlab 7 ga bo'linadigan birinchi sonni qidiramiz. Uni topishimiz bilan to'xtaymiz:

```python
for i in range(50, 100):
    if i % 7 == 0:
        print("Topildi:", i)
        break
```

**Natija:**

```text
Topildi: 56
```

`break` bo'lmaganida, dastur 7 ga bo'linadigan **barcha** sonlarni chiqarib yuborardi.

## while True + break

Takrorlanishlar soni noma'lum bo'lsa, ko'pincha shunday yoziladi:

**Kiritish:**

```text
5
8
-1
3
```

```python
s = 0
while True:
    x = int(input())
    if x == -1:
        break
    s += x
print(s)
```

**Natija:**

```text
13
```

`while True` cheksiz sikl bo'ladi, `break` esa undan chiqish yo'li. `-1` kiritilganda sikl to'xtadi, shuning uchun `3` umuman o'qilmadi.

## continue — bitta aylanishni o'tkazib yuborish

**`continue`** — joriy aylanishning **qolgan qismini o'tkazib yuborib**, darhol keyingisiga o'tish.

```python
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i, end=" ")
print()
```

**Natija:**

```text
1 2 4 5 7 8 10 
```

3 ga bo'linadigan sonlarda `print` gacha yetib borilmadi.

## Ichma-ich sikllar

Sikl ichida boshqa sikl yozish mumkin. **Tashqi** siklning har bir aylanishida **ichki** sikl to'liq ishlaydi.

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end=" ")
    print()
```

**Natija:**

```text
1 2 3 
2 4 6 
3 6 9 
```

Ichki `print` qiymatlarni bitta qatorga chiqaradi (`end=" "`). Tashqi `print()` esa har bir qatordan keyin yangi qatorga o'tadi.

Yana bir misol — yulduzchalardan zinapoya:

```python
n = 4
for i in range(1, n + 1):
    print("*" * i)
```

**Natija:**

```text
*
**
***
****
```

## break faqat bitta siklni to'xtatadi

Ichma-ich sikllarda `break` faqat **o'zi turgan** (ichki) siklni to'xtatadi:

```python
for i in range(3):
    for j in range(3):
        if j == 1:
            break
        print(i, j)
```

**Natija:**

```text
0 0
1 0
2 0
```

## Sikl uchun else (bonus)

`for` va `while` sikllarida ham `else` bo'lishi mumkin. U sikl **`break` siz** tugagan holatdagina bajariladi. Bu "hech narsa topilmadi" degan holat uchun juda qulay:

**Kiritish:**

```text
29
```

```python
n = int(input())
for d in range(2, n):
    if n % d == 0:
        print("Murakkab son")
        break
else:
    print("Tub son")
```

**Natija:**

```text
Tub son
```

(**Tub son** — faqat 1 ga va o'ziga bo'linadigan, 1 dan katta son.)

## Ko'p uchraydigan xatolar

- ❌ `while True` ichida `break` ni unutish natijasida cheksiz sikl.
- ❌ `break` tashqi siklni ham to'xtatadi deb o'ylash. Aslida faqat ichki sikl to'xtaydi.
- ❌ `while` da `continue` dan oldin hisoblagichni oshirmaslik:

```text
i = 0
while i < 5:
    if i == 2:
        continue   # i hech qachon 3 bo'lmaydi → cheksiz sikl!
    i += 1
```

## Chegaraviy holatlar

- Tub sonni tekshirish dasturida `n = 1` bo'lsa, `range(2, 1)` bo'sh bo'ladi va dastur "Tub son" deb chiqaradi. Bu noto'g'ri, chunki 1 tub son emas. Bunday holatni alohida tekshirish kerak.

## Xulosa

- `break` siklni darhol to'xtatadi.
- `continue` keyingi aylanishga o'tadi.
- Ichki sikl tashqi siklning har bir aylanishida to'liq bajariladi.
- `for ... else` — sikl `break` siz tugagandagina `else` bloki bajariladi.

## Mashqlar

### 1. Oson — Birinchi manfiy
Bitta qatorda bir nechta butun son berilgan. Birinchi manfiy sonni chiqaring. Manfiy son bo'lmasa `yo'q` chiqaring.

<details><summary>Maslahat</summary>

`for x in map(int, input().split()):` va `for ... else` dan foydalaning.

</details>

<details><summary>Yechim</summary>

```python
for x in map(int, input().split()):
    if x < 0:
        print(x)
        break
else:
    print("yo'q")
```

</details>

### 2. O'rta — To'rtburchak
`n` va `m` berilgan. `n` qator va `m` ustundan iborat `#` belgilari to'rtburchagini chiqaring, lekin uning ichi bo'sh bo'lsin (faqat chetlari). `n = 3`, `m = 5` uchun:

```text
#####
#   #
#####
```

<details><summary>Maslahat</summary>

Katak chetda turibdi, agar u birinchi yoki oxirgi qatorda, yoki birinchi yoki oxirgi ustunda bo'lsa.

</details>

<details><summary>Yechim</summary>

```python
n, m = map(int, input().split())
for i in range(n):
    for j in range(m):
        if i == 0 or i == n - 1 or j == 0 or j == m - 1:
            print("#", end="")
        else:
            print(" ", end="")
    print()
```

</details>

### 3. Qiyin — Tub sonlar ro'yxati
`n` berilgan. 2 dan `n` gacha bo'lgan barcha tub sonlarni bitta qatorga chiqaring.

<details><summary>Maslahat</summary>

Har bir son uchun ichki sikl bilan bo'luvchi qidiring. Bo'luvchini faqat `d * d <= x` bo'lguncha qidirish yetarli. Nega shunday ekanini o'ylab ko'ring.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
for x in range(2, n + 1):
    d = 2
    tub = True
    while d * d <= x:
        if x % d == 0:
            tub = False
            break
        d += 1
    if tub:
        print(x, end=" ")
print()
```

</details>
