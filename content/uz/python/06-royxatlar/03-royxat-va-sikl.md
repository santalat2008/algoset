---
slug: py-royxat-va-sikl
title: "Ro'yxat ustida sikl va sonlarni bir qatordan o'qish"
track: python
module: 6
order: 3
---

# Ro'yxat ustida sikl va sonlarni bir qatordan o'qish

> **Bu darsda nimani o'rganasiz:** ro'yxatni sikl bilan aylanib chiqishni, masalalarda sonlarni ro'yxatga o'qishni va ro'yxatni chiroyli chiqarishni.

## Ro'yxat bo'ylab yurish

```python
narxlar = [3000, 12000, 1500]
for narx in narxlar:
    print(narx)
```

**Natija:**

```text
3000
12000
1500
```

Element bilan birga uning **indeksi** ham kerak bo'lsa:

```python
narxlar = [3000, 12000, 1500]
for i in range(len(narxlar)):
    print(i, narxlar[i])
```

**Natija:**

```text
0 3000
1 12000
2 1500
```

## Elementlarni o'zgartirish

Har bir elementni 2 barobar oshirish kerak bo'lsin. Buning uchun **indeks** orqali yurish kerak:

```python
a = [1, 2, 3]
for i in range(len(a)):
    a[i] *= 2
print(a)
```

**Natija:**

```text
[2, 4, 6]
```

> `for x in a: x *= 2` ro'yxatni **o'zgartirmaydi**, chunki `x` elementning faqat nusxasi.

## Masalalarda sonlarni o'qish — eng muhim shablon

Odatda kiritish shunday bo'ladi: birinchi qatorda `n`, ikkinchi qatorda `n` ta son.

**Kiritish:**

```text
5
3 8 -2 7 1
```

```python
n = int(input())
a = list(map(int, input().split()))
print(a)
print(sum(a))
```

**Natija:**

```text
[3, 8, -2, 7, 1]
17
```

`list(map(int, input().split()))` — bu qatorni yodlab oling. U bir qatordagi barcha sonlarni ro'yxatga o'qiydi:
1. `input()` → `"3 8 -2 7 1"`
2. `.split()` → `["3", "8", "-2", "7", "1"]`
3. `map(int, ...)` → har biriga `int` qo'llanadi
4. `list(...)` → natija ro'yxatga aylantiriladi

Agar sonlar **har biri alohida qatorda** berilgan bo'lsa:

**Kiritish:**

```text
3
10
20
30
```

```python
n = int(input())
a = []
for _ in range(n):
    a.append(int(input()))
print(a)
```

**Natija:**

```text
[10, 20, 30]
```

## Ro'yxatni chiqarish

Masalalarda javobni odatda `[3, 8, 1]` ko'rinishida emas, `3 8 1` ko'rinishida chiqarish talab qilinadi:

```python
a = [3, 8, 1]
print(*a)
print(*a, sep=", ")
print(" ".join(map(str, a)))
```

**Natija:**

```text
3 8 1
3, 8, 1
3 8 1
```

`*a` — ro'yxatni "yoyib" beradi, ya'ni `print(*a)` yozuvi `print(3, 8, 1)` bilan bir xil.

## Klassik masala: shartga mos elementlarni sanash

**Kiritish:**

```text
6
4 -1 0 7 -3 2
```

```python
n = int(input())
a = list(map(int, input().split()))
musbat = 0
for x in a:
    if x > 0:
        musbat += 1
print(musbat)
```

**Natija:**

```text
3
```

## Qo'shni elementlar bilan ishlash

`a[i]` va `a[i + 1]` ni solishtirish kerak bo'lsa, sikl `len(a) - 1` gacha boradi:

```python
a = [1, 3, 2, 5, 4]
for i in range(len(a) - 1):
    if a[i] < a[i + 1]:
        print(a[i], "<", a[i + 1])
```

**Natija:**

```text
1 < 3
2 < 5
```

## Ko'p uchraydigan xatolar

- ❌ `a = input().split()` deb, keyin elementlarni son deb ishlatish. Bunda elementlar **satr** bo'lib qoladi! ✅ `list(map(int, input().split()))`.
- ❌ `range(len(a))` da `a[i + 1]` ga murojaat qilish → oxirgi qadamda `IndexError`. ✅ `range(len(a) - 1)`.
- ❌ `print(a)` bilan javob chiqarish (`[3, 8, 1]`). Masalada ✅ `print(*a)` kerak bo'ladi.

## Xulosa

- `for x in a:` — elementlar bo'ylab, `for i in range(len(a)):` — indekslar bo'ylab yurish.
- Bir qatordagi sonlarni o'qish: `list(map(int, input().split()))`.
- Ro'yxatni chiqarish: `print(*a)`.

## Mashqlar

### 1. Oson — Juft elementlar yig'indisi
`n` va `n` ta son berilgan. Juft sonlar yig'indisini chiqaring.

<details><summary>Yechim</summary>

```python
n = int(input())
a = list(map(int, input().split()))
s = 0
for x in a:
    if x % 2 == 0:
        s += x
print(s)
```

</details>

### 2. O'rta — Teskari tartibda
`n` va `n` ta son berilgan. Sonlarni teskari tartibda, bitta qatorga chiqaring.

<details><summary>Yechim</summary>

```python
n = int(input())
a = list(map(int, input().split()))
print(*a[::-1])
```

</details>

### 3. Qiyin — Eng katta elementning o'rni
`n` va `n` ta son berilgan. Eng katta elementning **birinchi** uchragan o'rnini (1 dan boshlab sanalgan) chiqaring. `max` va `index` dan foydalanmang.

<details><summary>Yechim</summary>

```python
n = int(input())
a = list(map(int, input().split()))
best = 0
for i in range(1, n):
    if a[i] > a[best]:
        best = i
print(best + 1)
```

</details>
