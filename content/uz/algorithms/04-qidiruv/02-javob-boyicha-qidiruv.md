---
slug: algo-javob-boyicha-qidiruv
title: "Javob bo'yicha ikkilik qidiruv"
track: algorithms
module: 4
order: 2
---

# Javob bo'yicha ikkilik qidiruv

> **Bu darsda nimani o'rganasiz:** ro'yxatda emas, balki **javoblar oralig'ida** ikkilik qidiruv qilishni. Bu juda ko'p olimpiada masalalarini yechishning kuchli usuli.

## G'oya

Ba'zan javobni to'g'ridan-to'g'ri topish qiyin, lekin "**javob `x` bo'la oladimi?**" degan savolga javob berish oson.

Agar bu savolning javoblari **monoton** bo'lsa, ya'ni biror chegaragacha "yo'q", undan keyin esa doim "ha" bo'lsa:

```text
x:      1   2   3   4   5   6   7   8
mumkin: yo'q yo'q yo'q ha  ha  ha  ha  ha
                       ↑
                  izlanayotgan javob
```

unda bu chegarani **ikkilik qidiruv** bilan topish mumkin.

## Shablon

"Shart bajariladigan **eng kichik** `x`" ni topish:

```text
chap, ong = eng_kichik_mumkin, eng_katta_mumkin
while chap < ong:
    orta = (chap + ong) // 2
    if mumkin(orta):
        ong = orta          # orta javob bo'lishi mumkin, chaproqni ham tekshiramiz
    else:
        chap = orta + 1     # orta kichik, o'ngga o'tamiz
# chap == ong — javob
```

## 1-misol: daraxt kesish

`n` ta daraxtning balandliklari berilgan. Arra `H` balandlikka o'rnatilsa, har bir daraxtning `H` dan yuqori qismi kesiladi. Kamida `m` metr yog'och olish uchun `H` ning **eng katta** qiymati qancha bo'lishi kerak?

- "`H` bilan kamida `m` metr olinadimi?" — `O(n)` vaqtda tekshiriladi.
- `H` kichraygan sari yog'och ko'payadi, ya'ni javob monoton.

**Kiritish:**

```text
4 7
20 15 10 17
```

```python
n, m = map(int, input().split())
h = list(map(int, input().split()))

def yetadimi(H):
    return sum(max(0, x - H) for x in h) >= m

chap, ong = 0, max(h)
while chap < ong:
    orta = (chap + ong + 1) // 2    # eng KATTA x qidirilyapti → yuqoriga yaxlitlaymiz
    if yetadimi(orta):
        chap = orta
    else:
        ong = orta - 1
print(chap)
```

**Natija:**

```text
15
```

`H = 15` bo'lsa: `5 + 0 + 0 + 2 = 7` ✅. `H = 16` bo'lsa: `4 + 1 = 5` ❌.

> **Eng katta** `x` qidirilganda o'rta **yuqoriga** yaxlitlanadi (`+1`), aks holda `chap = orta` cheksiz siklga olib keladi.

Murakkablik: `O(n · log(max_h))`.

## 2-misol: kitoblarni bo'lish

`n` ta kitob ketma-ket turibdi, har birida `a[i]` sahifa bor. Ularni `k` ta talabaga **ketma-ket bo'laklar** qilib bo'lish kerak. Maqsad — eng ko'p sahifa olgan talabaning sahifalarini **iloji boricha kamaytirish**.

"Har bir talaba ko'pi bilan `X` sahifa olsa, `k` ta talaba yetadimi?" — bu savolga ochko'z usul bilan javob beriladi: kitoblarni talabaga sig'guncha beramiz, sig'masa keyingi talabaga o'tamiz.

```python
def mumkin(a, k, X):
    talabalar = 1
    joriy = 0
    for x in a:
        if x > X:
            return False
        if joriy + x > X:
            talabalar += 1
            joriy = 0
        joriy += x
    return talabalar <= k

a = [12, 34, 67, 90]
k = 2
chap, ong = max(a), sum(a)
while chap < ong:
    orta = (chap + ong) // 2
    if mumkin(a, k, orta):
        ong = orta
    else:
        chap = orta + 1
print(chap)
```

**Natija:**

```text
113
```

Bo'linish: `[12, 34, 67] = 113` va `[90]`.

## Kasr sonlarda ikkilik qidiruv

Javob kasr son bo'lsa, `while` sharti o'rniga **aniq sonda** (masalan, 100 marta) takrorlanadi:

```python
# x³ + x = 10 tenglamaning ildizini topish
chap, ong = 0.0, 10.0
for _ in range(100):
    orta = (chap + ong) / 2
    if orta ** 3 + orta < 10:
        chap = orta
    else:
        ong = orta
print(f"{chap:.6f}")
```

**Natija:**

```text
2.000000
```

## Qachon qo'llash kerak?

Masalada quyidagi iboralar bo'lsa, javob bo'yicha ikkilik qidiruv haqida o'ylang:
- "eng kichik maksimum" yoki "eng katta minimum",
- "kamida ... bo'lishi uchun eng kam/ko'p ...",
- javob oralig'i juda katta (`10⁹`, `10¹⁸`), lekin berilgan javobni tekshirish oson.

## Ko'p uchraydigan xatolar

- ❌ Monotonlikni tekshirmaslik. Javoblar "ha/yo'q/ha" ko'rinishida aralash bo'lsa, ikkilik qidiruv ishlamaydi.
- ❌ Eng katta `x` qidirilganda `(chap + ong) // 2` dan foydalanish → cheksiz sikl.
- ❌ Qidiruv chegaralarini noto'g'ri olish: javob oraliqdan tashqarida qolib ketishi mumkin.

## Xulosa

- Agar "`x` javob bo'la oladimi?" savoli monoton bo'lsa, `x` bo'yicha ikkilik qidiruv qiling.
- Murakkablik: `O(tekshiruv × log(oraliq))`.
- Eng kichik `x` → `ong = orta`, eng katta `x` → `chap = orta` va o'rta yuqoriga yaxlitlanadi.

## Mashqlar

### 1. Oson — Kvadrat ildiz (yana)
Oldingi darsdagi `⌊√n⌋` masalasini "eng katta `x`" shabloni bilan qayta yozing.

<details><summary>Yechim</summary>

```python
n = 50
chap, ong = 0, n
while chap < ong:
    orta = (chap + ong + 1) // 2
    if orta * orta <= n:
        chap = orta
    else:
        ong = orta - 1
print(chap)
```

</details>

### 2. O'rta — Nusxa ko'chirish mashinalari
Ikki mashina bor: biri bir varaqni `x` soniyada, ikkinchisi `y` soniyada nusxalaydi. `n` ta nusxa olish uchun eng kam vaqt qancha? (Avval bitta nusxani bitta mashinada qilish kerak, keyin ikkala mashina parallel ishlaydi.)

<details><summary>Maslahat</summary>

`T` vaqtda nechta nusxa olinadi? Birinchi nusxaga `min(x, y)` vaqt ketadi. Qolgan `T - min(x, y)` vaqtda `(T - m) // x + (T - m) // y` ta nusxa olinadi.

</details>

<details><summary>Yechim</summary>

```python
n, x, y = 5, 1, 2
m = min(x, y)
chap, ong = m, m * n
while chap < ong:
    t = (chap + ong) // 2
    if 1 + (t - m) // x + (t - m) // y >= n:
        ong = t
    else:
        chap = t + 1
print(chap)
```

</details>

### 3. Qiyin — Sigirlar
`n` ta to'xtash joyining koordinatalari va `k` ta sigir berilgan. Sigirlarni joylarga shunday qo'yingki, ular orasidagi **eng kichik masofa** imkon qadar **katta** bo'lsin.

<details><summary>Maslahat</summary>

Koordinatalarni saralang. "Har bir ikki sigir orasida kamida `D` masofa bo'lishi mumkinmi?" savolini ochko'z usulda tekshiring: birinchi sigirni birinchi joyga qo'ying, keyingisini oxirgi sigirdan kamida `D` uzoqlikdagi birinchi joyga qo'ying va hokazo.

</details>

<details><summary>Yechim</summary>

```python
x = sorted([1, 2, 8, 4, 9])
k = 3

def mumkin(D):
    soni, oxirgi = 1, x[0]
    for p in x[1:]:
        if p - oxirgi >= D:
            soni += 1
            oxirgi = p
    return soni >= k

chap, ong = 0, x[-1] - x[0]
while chap < ong:
    orta = (chap + ong + 1) // 2
    if mumkin(orta):
        chap = orta
    else:
        ong = orta - 1
print(chap)
```

</details>
