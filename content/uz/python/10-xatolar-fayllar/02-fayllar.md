---
slug: py-fayllar
title: "Fayllar bilan ishlash"
track: python
module: 10
order: 2
---

# Fayllar bilan ishlash

> **Bu darsda nimani o'rganasiz:** faylga yozishni, fayldan o'qishni va `with` yordamida fayllarni xavfsiz ochishni.

## Nima bu?

O'zgaruvchilar dastur ishlab turgan paytdagina yashaydi. Dastur tugashi bilan ulardagi barcha ma'lumot **yo'qoladi**. Ma'lumotni saqlab qolish uchun uni **faylga** yozish kerak.

**Fayl** — kompyuter diskida nom bilan saqlanadigan ma'lumot. Biz **matnli fayllar** (`.txt`) bilan ishlaymiz.

## Faylni ochish: open() va with

```python
with open("salom.txt", "w", encoding="utf-8") as f:
    f.write("Assalomu alaykum!\n")
    f.write("Bu ikkinchi qator.\n")
print("Yozildi")
```

**Natija:**

```text
Yozildi
```

Qismlarni tushuntiramiz:
- `open(nom, rejim, encoding=...)` — faylni ochadi.
- **Rejim** (*mode*) — faylni nima uchun ochayotganimiz:
  - `"r"` — **o'qish** (*read*). Bu standart rejim, fayl mavjud bo'lishi shart.
  - `"w"` — **yozish** (*write*). Fayl bo'lmasa yaratiladi, bo'lsa **eski mazmuni o'chiriladi**!
  - `"a"` — **qo'shish** (*append*). Mavjud mazmunning oxiriga yoziladi.
- `encoding="utf-8"` — o'zbekcha harflar (`o'`, `g'`) va boshqa belgilar to'g'ri saqlanishi uchun.
- **`with ... as f:`** — faylni ochadi va blok tugagach **avtomatik yopadi**. Hatto xato yuz bersa ham yopadi. Doim shu usuldan foydalaning.
- `f.write(matn)` — matnni yozadi. Yangi qatorga o'tish uchun `\n` ni **o'zingiz** qo'yishingiz kerak.

## Fayldan o'qish

```python
with open("salom.txt", "w", encoding="utf-8") as f:
    f.write("birinchi\nikkinchi\nuchinchi\n")

with open("salom.txt", "r", encoding="utf-8") as f:
    matn = f.read()
print(matn)
```

**Natija:**

```text
birinchi
ikkinchi
uchinchi
```

`f.read()` — butun faylni **bitta satr** sifatida o'qiydi.

## Qatorma-qator o'qish

```python
with open("salom.txt", "w", encoding="utf-8") as f:
    f.write("birinchi\nikkinchi\nuchinchi\n")

with open("salom.txt", encoding="utf-8") as f:
    for i, qator in enumerate(f, start=1):
        print(i, qator.strip())
```

**Natija:**

```text
1 birinchi
2 ikkinchi
3 uchinchi
```

Har bir qator oxirida `\n` bor, shuning uchun `strip()` bilan uni olib tashladik.

Barcha qatorlarni ro'yxatga o'qish: `qatorlar = f.read().splitlines()`.

## Faylga qo'shish

```python
with open("kundalik.txt", "w", encoding="utf-8") as f:
    f.write("1-kun: Python o'rnatdim\n")
with open("kundalik.txt", "a", encoding="utf-8") as f:
    f.write("2-kun: print() ni o'rgandim\n")
with open("kundalik.txt", encoding="utf-8") as f:
    print(f.read(), end="")
```

**Natija:**

```text
1-kun: Python o'rnatdim
2-kun: print() ni o'rgandim
```

## Sonlarni saqlash va o'qish

Fayl faqat **matn** saqlaydi, shuning uchun sonlarni yozishda `str()`, o'qishda esa `int()` kerak:

```python
ballar = [85, 92, 78]
with open("ballar.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(map(str, ballar)))

with open("ballar.txt", encoding="utf-8") as f:
    oqilgan = list(map(int, f.read().split()))
print(oqilgan, sum(oqilgan))
```

**Natija:**

```text
[85, 92, 78] 255
```

## Mavjud bo'lmagan fayl

```python
try:
    with open("bunday_fayl_yoq.txt", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("Fayl topilmadi")
```

**Natija:**

```text
Fayl topilmadi
```

## Ko'p uchraydigan xatolar

- ❌ Kerakli faylni `"w"` rejimida ochish → fayldagi barcha ma'lumot **o'chib ketadi**! Qo'shish uchun `"a"` dan foydalaning.
- ❌ `f.write(5)` → `TypeError`. ✅ `f.write(str(5))`.
- ❌ `encoding` ni ko'rsatmaslik. Windows'da o'zbekcha harflar buzilib ketishi mumkin.
- ❌ `with` siz `open` qilib, `close()` ni unutish. Bunda ma'lumot faylga yozilmay qolishi mumkin.

## Xulosa

- `with open(nom, rejim, encoding="utf-8") as f:` — fayl bilan ishlashning to'g'ri usuli.
- `"r"` — o'qish, `"w"` — qayta yozish, `"a"` — oxiriga qo'shish.
- `f.read()`, `for qator in f:`, `f.write(matn)`.
- Fayl faqat matn saqlaydi: sonlarni yozishda `str()`, o'qishda `int()` qiling.

## Mashqlar

### 1. Oson — Ro'yxatni yozish
`mevalar = ["olma", "nok", "uzum"]` ro'yxatini `mevalar.txt` fayliga har bir mevani alohida qatorga qilib yozing, so'ng faylni o'qib chiqaring.

<details><summary>Yechim</summary>

```python
mevalar = ["olma", "nok", "uzum"]
with open("mevalar.txt", "w", encoding="utf-8") as f:
    for m in mevalar:
        f.write(m + "\n")
with open("mevalar.txt", encoding="utf-8") as f:
    print(f.read())
```

</details>

### 2. O'rta — Qatorlar va so'zlar
Fayldagi qatorlar va so'zlar sonini sanaydigan `statistika(nom)` funksiyasini yozing. U `(qatorlar, sozlar)` tuple'ini qaytarsin.

<details><summary>Yechim</summary>

```python
def statistika(nom):
    qatorlar = 0
    sozlar = 0
    with open(nom, encoding="utf-8") as f:
        for qator in f:
            qatorlar += 1
            sozlar += len(qator.split())
    return qatorlar, sozlar

with open("test.txt", "w", encoding="utf-8") as f:
    f.write("bir ikki\nuch\n")
print(statistika("test.txt"))
```

</details>

### 3. Qiyin — Eng yaxshi ball
`natijalar.txt` faylining har bir qatorida `ism ball` yozilgan. Eng yuqori ball to'plaganning ismini chiqaring. Fayl topilmasa, `Fayl yo'q` deb chiqaring.

<details><summary>Yechim</summary>

```python
with open("natijalar.txt", "w", encoding="utf-8") as f:
    f.write("Ali 85\nVali 92\nLaylo 78\n")

try:
    with open("natijalar.txt", encoding="utf-8") as f:
        juftlar = []
        for qator in f:
            ism, ball = qator.split()
            juftlar.append((int(ball), ism))
    print(max(juftlar)[1])
except FileNotFoundError:
    print("Fayl yo'q")
```

</details>
