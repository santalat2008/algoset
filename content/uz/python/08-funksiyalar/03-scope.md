---
slug: py-scope
title: "Ko'rinish sohasi (scope)"
track: python
module: 8
order: 3
---

# Ko'rinish sohasi (scope)

> **Bu darsda nimani o'rganasiz:** funksiya ichidagi va tashqarisidagi o'zgaruvchilarning farqini, `global` kalit so'zini va funksiyaga ro'yxat berilganda nima bo'lishini.

## Nima bu?

**Ko'rinish sohasi** (*scope*) — o'zgaruvchi **qayerda ko'rinishi** (qayerda ishlatilishi mumkinligi).

- **Lokal o'zgaruvchi** (*local*, mahalliy) — funksiya **ichida** yaratilgan o'zgaruvchi. U faqat shu funksiya ichida mavjud bo'ladi.
- **Global o'zgaruvchi** — funksiyalardan **tashqarida**, faylning asosiy qismida yaratilgan o'zgaruvchi.

Buni uy va ko'chaga o'xshatish mumkin: uyingiz ichidagi narsalarni ko'chadagilar ko'rmaydi. Siz esa uydan turib ko'chaga qaray olasiz.

```python
def f():
    x = 10       # lokal
    print("ichkarida:", x)

f()
# print(x)  ← NameError: name 'x' is not defined
```

**Natija:**

```text
ichkarida: 10
```

Funksiya tugashi bilan uning lokal o'zgaruvchilari **yo'qoladi**.

## Global o'zgaruvchini o'qish mumkin

```python
narx = 5000

def hisobla(soni):
    return narx * soni

print(hisobla(3))
```

**Natija:**

```text
15000
```

Funksiya tashqaridagi `narx` ni **ko'ra oladi**.

## Lekin o'zgartirish boshqacha

```python
x = 1

def f():
    x = 99        # bu yangi, LOKAL x!
    print("f ichida:", x)

f()
print("tashqarida:", x)
```

**Natija:**

```text
f ichida: 99
tashqarida: 1
```

Funksiya ichida `x = ...` deb yozilsa, Python **yangi lokal o'zgaruvchi** yaratadi. Bu tashqaridagi `x` ga hech qanday ta'sir qilmaydi.

## global kalit so'zi

Agar funksiya ichidan tashqaridagi o'zgaruvchini haqiqatan o'zgartirish kerak bo'lsa, **`global`** kalit so'zi ishlatiladi:

```python
hisob = 0

def bosish():
    global hisob
    hisob += 1

bosish()
bosish()
bosish()
print(hisob)
```

**Natija:**

```text
3
```

> Maslahat: `global` dan **kam** foydalaning. Funksiya kerakli ma'lumotni parametr orqali olib, natijani `return` qilsa, kod ancha tushunarli bo'ladi:

```python
def bosish(hisob):
    return hisob + 1

hisob = 0
hisob = bosish(hisob)
hisob = bosish(hisob)
print(hisob)
```

**Natija:**

```text
2
```

## Funksiyaga ro'yxat berilganda

Ro'yxat **o'zgaruvchan** bo'lgani uchun funksiya uni ichidan o'zgartira oladi, hatto `global` siz ham:

```python
def nol_qil(a):
    for i in range(len(a)):
        a[i] = 0

sonlar = [5, 6, 7]
nol_qil(sonlar)
print(sonlar)
```

**Natija:**

```text
[0, 0, 0]
```

Funksiyaga ro'yxatning **nusxasi** emas, **o'zi** beriladi. Asl ro'yxatni o'zgartirmaslik kerak bo'lsa, ichkarida nusxa bilan ishlang: `a = a.copy()`.

Lekin son yoki satr berilsa, ular **o'zgarmas** bo'lgani uchun funksiya ichidagi o'zgarish tashqariga ta'sir qilmaydi:

```python
def oshir(n):
    n += 1

x = 5
oshir(x)
print(x)
```

**Natija:**

```text
5
```

## Ko'p uchraydigan xatolar

- ❌ Funksiya ichida yaratilgan o'zgaruvchini tashqarida ishlatish → `NameError`. ✅ Uni `return` qiling.
- ❌ Ichkarida global o'zgaruvchini avval o'qib, keyin o'zgartirish:

```text
s = 0
def f():
    s += 1      # UnboundLocalError
```

Python `s` ni lokal deb hisoblaydi, lekin unga hali qiymat berilmagan bo'ladi. ✅ `global s` yozing yoki `s` ni parametr qilib bering.
- ❌ Funksiya ro'yxatni o'zgartirmaydi deb o'ylash. Aslida o'zgartiradi!

## Xulosa

- Funksiya ichida yaratilgan o'zgaruvchilar lokal bo'ladi va tashqarida ko'rinmaydi.
- Funksiya global o'zgaruvchini o'qiy oladi, lekin uni o'zgartirish uchun `global` kerak.
- Ma'lumotni parametr orqali berib, natijani `return` bilan olish eng yaxshi usul.
- Funksiyaga berilgan ro'yxatni funksiya o'zgartirishi mumkin.

## Mashqlar

### 1. Oson — Natijani toping
Kodni ishga tushirmasdan ayting: nima chiqadi?

```python
a = 10
def f():
    a = 20
    return a
print(f(), a)
```

<details><summary>Yechim</summary>

`20 10`. Funksiya ichidagi `a` lokal, shuning uchun tashqaridagi `a` o'zgarmadi.

</details>

### 2. O'rta — Nusxa bilan ishlash
`saralangan(a)` funksiyasini yozing: u ro'yxatning saralangan **nusxasini** qaytarsin, asl ro'yxat esa o'zgarmasin. `sorted` dan foydalanmang, `.copy()` va `.sort()` dan foydalaning.

<details><summary>Yechim</summary>

```python
def saralangan(a):
    b = a.copy()
    b.sort()
    return b

x = [3, 1, 2]
print(saralangan(x), x)
```

</details>

### 3. Qiyin — Chaqiruvlar soni
`chaqir()` funksiyasini yozing: u har chaqirilganda global hisoblagichni oshirsin va `"N-chaqiruv"` matnini qaytarsin.

<details><summary>Yechim</summary>

```python
soni = 0

def chaqir():
    global soni
    soni += 1
    return f"{soni}-chaqiruv"

print(chaqir())
print(chaqir())
```

</details>
