---
slug: py-set
title: "Set (to'plam)"
track: python
module: 7
order: 2
---

# Set (to'plam)

> **Bu darsda nimani o'rganasiz:** takrorlanmas elementlar to'plamini, tezkor tekshirishni va to'plamlar ustidagi amallarni (birlashma, kesishma, ayirma).

## Nima bu?

**Set** (*to'plam*) — **takrorlanmas** elementlar yig'indisi. Uning ikki muhim xususiyati bor:

1. Bir xil element **faqat bir marta** saqlanadi.
2. Elementlarning **tartibi yo'q**, shuning uchun indeks bilan murojaat qilib bo'lmaydi.

To'plam jingalak qavs `{ }` bilan yoziladi:

```python
s = {3, 1, 3, 2, 1}
print(len(s))
print(sorted(s))
```

**Natija:**

```text
3
[1, 2, 3]
```

> To'plamni `print(s)` bilan chiqarganda tartib har xil bo'lishi mumkin. Shuning uchun aniq tartib kerak bo'lsa, `sorted(s)` dan foydalaning.

**Bo'sh to'plam** faqat `set()` bilan yaratiladi. `{}` yozuvi esa bo'sh **lug'at** yaratadi (keyingi darsda ko'ramiz).

## Nima uchun kerak?

- **Takrorlarni olib tashlash**: `set(royxat)`.
- **Juda tez tekshirish**: `x in s` to'plamda deyarli bir zumda bajariladi. Ro'yxatda esa bu amal barcha elementlarni birma-bir ko'rib chiqadi. Million elementli ro'yxatda bu farq juda katta bo'ladi.

```python
a = [5, 3, 5, 1, 3, 5]
print(len(set(a)))
```

**Natija:**

```text
3
```

Bu "**nechta har xil son bor?**" degan savolning bir qatorli yechimi.

## Element qo'shish va o'chirish

```python
s = set()
s.add(5)
s.add(7)
s.add(5)
print(sorted(s))
s.remove(7)
s.discard(100)   # yo'q element: xato bermaydi
print(sorted(s))
print(5 in s, 7 in s)
```

**Natija:**

```text
[5, 7]
[5]
True False
```

- `remove(x)` — `x` to'plamda yo'q bo'lsa, `KeyError` xatosi beradi.
- `discard(x)` — `x` yo'q bo'lsa ham xato bermaydi.

## To'plamlar ustidagi amallar

```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(sorted(a | b))   # birlashma: ikkalasidagi barcha elementlar
print(sorted(a & b))   # kesishma: ikkalasida ham bor elementlar
print(sorted(a - b))   # ayirma: a da bor, b da yo'q elementlar
print(sorted(a ^ b))   # faqat bittasida bor elementlar
```

**Natija:**

```text
[1, 2, 3, 4, 5]
[3, 4]
[1, 2]
[1, 2, 5]
```

## Amaliy misol: umumiy do'stlar

```python
ali = {"Vali", "Gulnora", "Sardor"}
vali = {"Ali", "Gulnora", "Sardor", "Dilshod"}
print(sorted(ali & vali))
```

**Natija:**

```text
['Gulnora', 'Sardor']
```

## Satrdagi har xil harflar

```python
soz = "assalomu alaykum"
harflar = set(soz.replace(" ", ""))
print(len(harflar))
print("".join(sorted(harflar)))
```

**Natija:**

```text
8
aklmosuy
```

## Ko'p uchraydigan xatolar

- ❌ `s = {}` bilan bo'sh to'plam yaratish. Bu aslida lug'at. ✅ `s = set()`.
- ❌ `s[0]` → `TypeError`. To'plamda indeks yo'q.
- ❌ To'plamga ro'yxat qo'shish: `s.add([1, 2])` → `TypeError: unhashable type: 'list'`. Ro'yxat o'zgaruvchan bo'lgani uchun to'plam elementi bo'la olmaydi. ✅ Tuple qo'shing: `s.add((1, 2))`.
- ❌ `set(a)` dan keyin elementlar asl tartibda qoladi deb o'ylash. Tartib kafolatlanmaydi.

## Xulosa

- Set — takrorlanmas, tartibsiz elementlar to'plami.
- `x in s` juda tez ishlaydi.
- `len(set(a))` — har xil elementlar soni.
- `|`, `&`, `-`, `^` — birlashma, kesishma, ayirma va simmetrik ayirma.

## Mashqlar

### 1. Oson — Har xil sonlar
`n` va `n` ta son berilgan. Ular orasida nechta har xil son borligini chiqaring.

<details><summary>Yechim</summary>

```python
n = int(input())
a = list(map(int, input().split()))
print(len(set(a)))
```

</details>

### 2. O'rta — Takrorlangan bormi?
`n` va `n` ta son berilgan. Biror son kamida ikki marta uchrasa `YES`, aks holda `NO` chiqaring.

<details><summary>Maslahat</summary>

Ro'yxat uzunligini to'plam uzunligi bilan solishtiring.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
a = list(map(int, input().split()))
print("YES" if len(set(a)) < n else "NO")
```

</details>

### 3. Qiyin — Birinchi takrorlangan
`n` va `n` ta son berilgan. Ikkinchi marta uchragan **birinchi** sonni chiqaring (`2 5 1 5 2` → `5`). Bunday son bo'lmasa `-1` chiqaring.

<details><summary>Maslahat</summary>

Ko'rilgan sonlarni to'plamda saqlab boring.

</details>

<details><summary>Yechim</summary>

```python
n = int(input())
a = list(map(int, input().split()))
korilgan = set()
javob = -1
for x in a:
    if x in korilgan:
        javob = x
        break
    korilgan.add(x)
print(javob)
```

</details>
