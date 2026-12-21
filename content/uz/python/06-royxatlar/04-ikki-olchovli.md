---
slug: py-ikki-olchovli
title: "Ikki o'lchovli ro'yxatlar (jadval)"
track: python
module: 6
order: 4
---

# Ikki o'lchovli ro'yxatlar (jadval)

> **Bu darsda nimani o'rganasiz:** jadval ko'rinishidagi ma'lumotlarni saqlashni, ularni o'qish va chiqarishni hamda ro'yxat ichida ro'yxat yaratishdagi asosiy tuzoqni.

## Nima bu?

Ba'zi ma'lumotlar **jadval** ko'rinishida bo'ladi: shaxmat taxtasi, kino zal o'rindiqlari, sinf jurnali. Bunday jadval **matritsa** deb ham ataladi.

Python'da jadval — **ro'yxatlar ro'yxati**: har bir element bitta qatorni ifodalaydi, qatorning o'zi esa ro'yxat bo'ladi.

```python
jadval = [
    [1, 2, 3],
    [4, 5, 6],
]
print(jadval[0])
print(jadval[1][2])
print(len(jadval), len(jadval[0]))
```

**Natija:**

```text
[1, 2, 3]
6
2 3
```

- `jadval[i]` — `i`-qator.
- `jadval[i][j]` — `i`-qator, `j`-ustundagi element.
- `len(jadval)` — qatorlar soni, `len(jadval[0])` — ustunlar soni.

## Jadvalni aylanib chiqish

```python
jadval = [[1, 2, 3], [4, 5, 6]]
for i in range(len(jadval)):
    for j in range(len(jadval[i])):
        print(jadval[i][j], end=" ")
    print()
```

**Natija:**

```text
1 2 3 
4 5 6 
```

Yoki qisqaroq:

```python
jadval = [[1, 2, 3], [4, 5, 6]]
for qator in jadval:
    print(*qator)
```

**Natija:**

```text
1 2 3
4 5 6
```

## Jadvalni o'qish

Odatda birinchi qatorda `n m` (qatorlar va ustunlar soni), keyin `n` ta qatorning har birida `m` tadan son beriladi:

**Kiritish:**

```text
3 2
1 5
7 2
4 4
```

```python
n, m = map(int, input().split())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))
print(a)
jami = 0
for qator in a:
    jami += sum(qator)
print(jami)
```

**Natija:**

```text
[[1, 5], [7, 2], [4, 4]]
23
```

## Bo'sh (nollardan iborat) jadval yaratish — muhim tuzoq!

❌ Noto'g'ri usul:

```python
a = [[0] * 3] * 2
a[0][0] = 9
print(a)
```

**Natija:**

```text
[[9, 0, 0], [9, 0, 0]]
```

Bitta elementni o'zgartirdik, lekin **ikkala** qator ham o'zgarib qoldi! Sababi: `* 2` bitta ichki ro'yxatni ikki marta "nusxalab" qo'ymaydi, balki **o'sha bitta ro'yxatni** ikki joyga qo'yadi.

✅ To'g'ri usul — har bir qatorni alohida yaratish:

```python
n, m = 2, 3
a = []
for _ in range(n):
    a.append([0] * m)
a[0][0] = 9
print(a)
```

**Natija:**

```text
[[9, 0, 0], [0, 0, 0]]
```

Keyingi bo'limda buni qisqaroq yozishni o'rganamiz: `[[0] * m for _ in range(n)]`.

## Ustun bo'yicha yig'indi

```python
a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for j in range(3):
    s = 0
    for i in range(3):
        s += a[i][j]
    print(s, end=" ")
print()
```

**Natija:**

```text
12 15 18 
```

## Asosiy diagonal

Kvadrat jadvalda `a[i][i]` elementlari **asosiy diagonal** deyiladi (chap yuqori burchakdan o'ng pastki burchakkacha):

```python
a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
s = 0
for i in range(3):
    s += a[i][i]
print(s)
```

**Natija:**

```text
15
```

## Ko'p uchraydigan xatolar

- ❌ `[[0] * m] * n` — barcha qatorlar bitta ro'yxat bo'lib qoladi.
- ❌ `a[i, j]` → ✅ `a[i][j]`.
- ❌ `i` (qator) va `j` (ustun) ni chalkashtirish. Kichik jadvalda qo'lda tekshiring.

## Xulosa

- Jadval — ro'yxatlar ro'yxati, element esa `a[i][j]`.
- Ikki o'lchovli ma'lumotni ichma-ich sikllar bilan aylanib chiqiladi.
- Bo'sh jadvalni har bir qatorni alohida yaratib tuzing.

## Mashqlar

### 1. Oson — Qatorlar yig'indisi
`n m` va jadval berilgan. Har bir qatorning yig'indisini alohida qatorga chiqaring.

<details><summary>Yechim</summary>

```python
n, m = map(int, input().split())
for _ in range(n):
    qator = list(map(int, input().split()))
    print(sum(qator))
```

</details>

### 2. O'rta — Transponirlash
`n m` va jadval berilgan. Jadvalning qator va ustunlari o'rnini almashtirib chiqaring (natijada `m` qator va `n` ustun bo'ladi).

<details><summary>Maslahat</summary>

Natijadagi `j`-qator — asl jadvalning `j`-ustuni.

</details>

<details><summary>Yechim</summary>

```python
n, m = map(int, input().split())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))
for j in range(m):
    qator = []
    for i in range(n):
        qator.append(a[i][j])
    print(*qator)
```

</details>

### 3. Qiyin — Ko'paytirish jadvali
`n` berilgan. `n × n` o'lchamli ko'paytirish jadvalini tuzing, bunda `a[i][j] = (i+1) * (j+1)`. Har bir sonni 4 ta joy egallaydigan qilib chiqaring.

<details><summary>Yechim</summary>

```python
n = int(input())
a = []
for i in range(n):
    a.append([0] * n)
for i in range(n):
    for j in range(n):
        a[i][j] = (i + 1) * (j + 1)
for qator in a:
    for x in qator:
        print(f"{x:4}", end="")
    print()
```

</details>
