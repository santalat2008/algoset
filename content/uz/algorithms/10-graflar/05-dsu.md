---
slug: algo-dsu
title: "DSU (birlashtirish va topish) va minimal ostov daraxti"
track: algorithms
module: 10
order: 5
---

# DSU (birlashtirish va topish) va minimal ostov daraxti

> **Bu darsda nimani o'rganasiz:** guruhlarni juda tez birlashtirish va "ikki element bir guruhdami?" degan savolga javob berish tuzilmasini hamda uning yordamida Kruskal algoritmini.

## Muammo

Odamlar asta-sekin do'stlashib bormoqda: "Ali va Vali do'st bo'ldi", "Vali va Laylo do'st bo'ldi"... Vaqti-vaqti bilan "Ali va Laylo bir davradami?" deb so'raladi. Har safar DFS qilish sekin.

## DSU nima?

**DSU** (*Disjoint Set Union* — kesishmaydigan to'plamlarni birlashtirish) ikki amalni deyarli `O(1)` vaqtda bajaradi:
- **find(x)** — `x` qaysi guruhda? (guruh "boshlig'i"ni qaytaradi)
- **union(a, b)** — `a` va `b` ning guruhlarini birlashtiradi.

**G'oya:** har bir guruh — daraxt. Har bir element o'z **otasini** (`ota[x]`) ko'rsatadi. Daraxtning ildizi — guruh boshlig'i (uning otasi o'zi).

```text
ota:   1→1, 2→1, 3→2, 4→4
Guruh {1, 2, 3}: boshliq 1      Guruh {4}: boshliq 4
```

## Kod

```python
class DSU:
    def __init__(self, n):
        self.ota = list(range(n + 1))
        self.hajm = [1] * (n + 1)

    def find(self, x):
        while self.ota[x] != x:
            self.ota[x] = self.ota[self.ota[x]]   # yo'lni qisqartirish
            x = self.ota[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False                 # allaqachon bitta guruhda
        if self.hajm[a] < self.hajm[b]:
            a, b = b, a
        self.ota[b] = a                  # kichigi kattasiga qo'shiladi
        self.hajm[a] += self.hajm[b]
        return True

d = DSU(5)
d.union(1, 2)
d.union(2, 3)
print(d.find(1) == d.find(3))
print(d.find(1) == d.find(4))
d.union(4, 5)
d.union(3, 5)
print(d.find(1) == d.find(4), d.hajm[d.find(1)])
```

**Natija:**

```text
True
False
True 5
```

## Ikki optimallashtirish

1. **Yo'lni qisqartirish** (*path compression*): `find` paytida uchragan elementlarni ildizga yaqinlashtiramiz. Natijada daraxt "yassi" bo'lib qoladi.
2. **Hajm bo'yicha birlashtirish** (*union by size*): kichik daraxt katta daraxtga ulanadi. Shunda daraxt balandligi kichik bo'lib qoladi.

Ikkalasi birga ishlatilsa, har bir amal **deyarli `O(1)`** vaqtda bajariladi (amalda 4–5 qadamdan oshmaydi).

## Qo'llanish: bog'langan komponentlar soni

```python
class DSU:
    def __init__(self, n):
        self.ota = list(range(n + 1))
    def find(self, x):
        while self.ota[x] != x:
            self.ota[x] = self.ota[self.ota[x]]
            x = self.ota[x]
        return x
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        self.ota[b] = a
        return True

n = 7
d = DSU(n)
komponent = n
for u, v in [(1, 2), (2, 3), (4, 5), (1, 3)]:
    if d.union(u, v):
        komponent -= 1
print(komponent)
```

**Natija:**

```text
4
```

`(1, 3)` qirrasi hech narsani o'zgartirmadi: u **sikl** hosil qildi. Shunday qilib DSU siklni aniqlashda ham yordam beradi.

## Minimal ostov daraxti (Kruskal algoritmi)

**Masala:** `n` ta qishloqni yo'llar bilan bog'lash kerak. Har bir mumkin bo'lgan yo'lning narxi ma'lum. Barcha qishloqlarni bog'laydigan eng arzon yo'llar to'plamini toping.

Bunday to'plam **minimal ostov daraxti** (*MST — minimum spanning tree*) deyiladi. **Ostov daraxti** — grafning barcha uchlarini bog'laydigan va sikli yo'q `n - 1` ta qirrasi.

**Kruskal algoritmi** (greedy!):
1. Qirralarni narxi bo'yicha saralang.
2. Har bir qirrani arzonidan boshlab ko'rib chiqing: agar u **sikl hosil qilmasa** (DSU'da uchlari turli guruhlarda bo'lsa), uni oling.

```python
def kruskal(n, qirralar):
    ota = list(range(n + 1))
    def find(x):
        while ota[x] != x:
            ota[x] = ota[ota[x]]
            x = ota[x]
        return x
    jami = 0
    olingan = []
    for w, u, v in sorted(qirralar):
        a, b = find(u), find(v)
        if a != b:
            ota[a] = b
            jami += w
            olingan.append((u, v, w))
    return jami, olingan

qirralar = [(1, 1, 2), (3, 1, 3), (4, 2, 3), (2, 3, 4), (5, 2, 4)]   # (narx, u, v)
print(kruskal(4, qirralar))
```

**Natija:**

```text
(6, [(1, 2, 1), (3, 4, 2), (1, 3, 3)])
```

Murakkablik: saralash tufayli `O(m log m)`.

## Ko'p uchraydigan xatolar

- ❌ `ota[a] = b` ni ildizlar emas, elementlarning o'zlari uchun yozish → noto'g'ri. ✅ Avval `find` qiling.
- ❌ `find` ni rekursiv yozish → katta `n` da `RecursionError`. ✅ Sikl bilan yozing.
- ❌ DSU'da elementlarni guruhdan **chiqarishga** urinish. DSU faqat birlashtira oladi, ajrata olmaydi.

## Xulosa

- DSU: `find` va `union` deyarli `O(1)` vaqtda ishlaydi (yo'lni qisqartirish + hajm bo'yicha birlashtirish bilan).
- Qo'llanishi: dinamik bog'lanish, komponentlar soni, siklni aniqlash.
- Kruskal = qirralarni saralash + DSU → minimal ostov daraxti.

## Mashqlar

### 1. Oson — Ortiqcha qirra
Daraxtga bitta ortiqcha qirra qo'shilgan va sikl hosil bo'lgan. Sikl hosil qilgan **birinchi** qirrani toping.

<details><summary>Yechim</summary>

```python
qirralar = [(1, 2), (1, 3), (2, 3)]
ota = list(range(len(qirralar) + 1))
def find(x):
    while ota[x] != x:
        ota[x] = ota[ota[x]]
        x = ota[x]
    return x
for u, v in qirralar:
    a, b = find(u), find(v)
    if a == b:
        print(u, v)
        break
    ota[a] = b
```

</details>

### 2. O'rta — Eng katta guruh
`n` ta odam va `m` ta do'stlik berilgan. Eng katta do'stlar davrasi necha kishidan iborat?

<details><summary>Yechim</summary>

```python
n = 6
ota = list(range(n + 1))
hajm = [1] * (n + 1)
def find(x):
    while ota[x] != x:
        ota[x] = ota[ota[x]]
        x = ota[x]
    return x
for u, v in [(1, 2), (2, 3), (4, 5)]:
    a, b = find(u), find(v)
    if a != b:
        ota[b] = a
        hajm[a] += hajm[b]
print(max(hajm[find(x)] for x in range(1, n + 1)))
```

</details>

### 3. Qiyin — Hamma bog'langan payt
Do'stliklar vaqt tartibida beriladi: `(vaqt, a, b)`. Qaysi paytdan boshlab **hamma** bitta davraga kirdi? Hech qachon kirmasa, `-1`.

<details><summary>Yechim</summary>

```python
n = 4
loglar = [(20, 1, 2), (30, 3, 4), (40, 1, 3), (50, 2, 4)]
ota = list(range(n + 1))
def find(x):
    while ota[x] != x:
        ota[x] = ota[ota[x]]
        x = ota[x]
    return x
guruhlar = n
javob = -1
for t, a, b in sorted(loglar):
    a, b = find(a), find(b)
    if a != b:
        ota[a] = b
        guruhlar -= 1
        if guruhlar == 1:
            javob = t
            break
print(javob)
```

</details>
