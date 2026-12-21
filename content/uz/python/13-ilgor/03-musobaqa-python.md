---
slug: py-musobaqa-python
title: "Musobaqalar uchun Python: tez kiritish va foydali usullar"
track: python
module: 13
order: 3
---

# Musobaqalar uchun Python: tez kiritish va foydali usullar

> **Bu darsda nimani o'rganasiz:** katta hajmdagi ma'lumotni tez o'qishni, Python'ni sekinlashtiradigan odatlardan qochishni va olimpiada masalalarida eng ko'p kerak bo'ladigan usullarni.

Python yo'nalishining oxirgi darsiga xush kelibsiz! Endi siz Python'ni yaxshi bilasiz. Bu dars sizni **algoritmlar** yo'nalishiga tayyorlaydi.

## Muammo: input() sekin

Masalada 200 000 ta qator berilgan bo'lsa, har birini `input()` bilan o'qish **juda sekin** bo'lishi mumkin. Natijada **TLE** (*Time Limit Exceeded* — vaqt chegarasidan oshish) xatosi olinadi, garchi algoritm to'g'ri bo'lsa ham.

## Yechim: sys.stdin

```python
import sys
input = sys.stdin.readline
```

Bu ikki qatorni dasturning boshiga yozsangiz, `input()` bir necha barobar tezlashadi. Faqat bitta farqi bor: `sys.stdin.readline` qator oxiridagi `\n` belgisini ham qaytaradi. Sonlar uchun bu muammo emas (`int("5\n")` → `5`), lekin satrlar uchun `.strip()` ni unutmang:

**Kiritish:**

```text
3
olma
nok
uzum
```

```python
import sys
input = sys.stdin.readline

n = int(input())
sozlar = [input().strip() for _ in range(n)]
print(sozlar)
```

**Natija:**

```text
['olma', 'nok', 'uzum']
```

## Eng tez usul: hammasini bir yo'la o'qish

```python
import sys
data = sys.stdin.read().split()
```

Butun kiritish **bitta satr** sifatida o'qiladi va bo'laklarga ajratiladi. Keyin ko'rsatkich (`pos`) yordamida ketma-ket olinadi:

**Kiritish:**

```text
4
5 1
3 9
```

```python
import sys
data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:1 + n]))
print(sum(a), max(a))
```

**Natija:**

```text
18 9
```

Bu usulda qatorlar qanday bo'linganining ahamiyati yo'q: barcha sonlar bitta ro'yxatga tushadi.

## Tez chiqarish

Ko'p qator chiqarish kerak bo'lsa, `print` ni sikl ichida minglab marta chaqirish ham sekin. Javoblarni ro'yxatga yig'ib, **bir marta** chiqaring:

```python
javoblar = []
for i in range(1, 6):
    javoblar.append(str(i * i))
print("\n".join(javoblar))
```

**Natija:**

```text
1
4
9
16
25
```

## Rekursiya chuqurligi

Python odatda rekursiyani ~1000 qavatdan chuqur ketishiga yo'l qo'ymaydi (`RecursionError`). Chuqur rekursiya kerak bo'lsa:

```python
import sys
sys.setrecursionlimit(10 ** 6)
```

> Lekin ehtiyot bo'ling: juda chuqur rekursiya baribir dasturni "qulatishi" mumkin. Algoritmlar yo'nalishida rekursiyani sikl bilan almashtirishni ham o'rganamiz.

## Tezlik bo'yicha maslahatlar

1. **Funksiya ichida yozing.** Python'da lokal o'zgaruvchilar global o'zgaruvchilardan tezroq ishlaydi:

```text
def main():
    ... butun yechim ...
main()
```

2. **Ichki funksiyalardan foydalaning**: `sum`, `max`, `sorted`, `min`. Ular C tilida yozilgan va o'z sikllaringizdan ancha tez ishlaydi.
3. **`x in royxat` o'rniga `x in toplam`** ishlating. To'plamda qidirish bir zumda bajariladi.
4. **Navbat uchun `pop(0)` emas, `deque.popleft()`**.
5. **Satrni `+=` bilan ko'p marta ulamang**. Bo'laklarni ro'yxatga yig'ib, oxirida `"".join(...)` qiling.

## Olimpiadachining "asboblar qutisi"

```python
from collections import Counter, defaultdict, deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
from math import gcd, isqrt, inf
from itertools import permutations, combinations, accumulate
```

Bularning har birini algoritmlar yo'nalishida batafsil o'rganamiz:
- `heapq` — uyum (eng kichik elementni tez olish), "Uyum" darsida.
- `bisect` — saralangan ro'yxatda ikkilik qidiruv, "Qidiruv" bo'limida.
- `accumulate` — prefiks yig'indilar, "Prefiks yig'indilar" darsida.
- `inf` — cheksizlik: `float("inf")` bilan bir xil, eng qisqa yo'l masalalarida kerak bo'ladi.

```python
from itertools import accumulate, combinations
print(list(accumulate([1, 2, 3, 4])))
print(list(combinations([1, 2, 3], 2)))
```

**Natija:**

```text
[1, 3, 6, 10]
[(1, 2), (1, 3), (2, 3)]
```

## Masala yechish shabloni

```python
import sys

def main():
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos]); pos += 1      # testlar soni
    javob = []
    for _ in range(t):
        n = int(data[pos]); pos += 1
        a = list(map(int, data[pos:pos + n])); pos += n
        javob.append(str(sum(a)))
    print("\n".join(javob))

main()
```

**Kiritish:**

```text
2
3
1 2 3
2
10 20
```

```python
import sys

def main():
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos]); pos += 1
    javob = []
    for _ in range(t):
        n = int(data[pos]); pos += 1
        a = list(map(int, data[pos:pos + n])); pos += n
        javob.append(str(sum(a)))
    print("\n".join(javob))

main()
```

**Natija:**

```text
6
30
```

(Bir qatorda `;` bilan ikki buyruq yozish mumkin, lekin buni faqat shunday qisqa holatlarda qiling.)

## Ko'p uchraydigan xatolar

- ❌ `sys.stdin.readline` bilan o'qilgan satrni `.strip()` siz solishtirish: `"olma\n" == "olma"` → `False`.
- ❌ Javobni chiqarishni unutish yoki ortiqcha matn chiqarish (`"Javob:"`).
- ❌ Lokal kompyuterda `sys.stdin.read()` ishlatib, dastur "qotib qoldi" deb o'ylash. Aslida u kiritish tugashini kutyapti: Windows'da **Ctrl+Z** keyin **Enter**, Linux'da **Ctrl+D** bosing.

## Xulosa

- `input = sys.stdin.readline` yoki `sys.stdin.read().split()` — tez kiritish usullari.
- Javoblarni yig'ib, `"\n".join(...)` bilan bir marta chiqaring.
- Yechimni `main()` funksiyasi ichida yozing va ichki funksiyalardan foydalaning.
- Siz Python yo'nalishini tugatdingiz. Endi **algoritmlar** yo'nalishiga o'tish vaqti keldi!

## Mashqlar

### 1. Oson — Katta yig'indi
Birinchi qatorda `n` (`n ≤ 200000`), keyingi qatorda `n` ta son berilgan. Ularning yig'indisini tez kiritish usuli bilan hisoblang.

<details><summary>Yechim</summary>

```python
import sys
data = sys.stdin.read().split()
n = int(data[0])
print(sum(map(int, data[1:1 + n])))
```

</details>

### 2. O'rta — Ko'p so'rov
Birinchi qatorda `n`, keyingi `n` ta qatorda bittadan so'z berilgan. Keyin `q` va `q` ta so'rov keladi: har bir so'rov — bitta so'z. Har bir so'rov uchun bu so'z ro'yxatda bo'lsa `YES`, aks holda `NO` chiqaring. Javoblarni bir yo'la chiqaring.

<details><summary>Yechim</summary>

```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    sozlar = set(data[1:1 + n])
    q = int(data[1 + n])
    javob = []
    for s in data[2 + n:2 + n + q]:
        javob.append("YES" if s in sozlar else "NO")
    print("\n".join(javob))

main()
```

</details>

### 3. Qiyin — Juftliklar soni
Birinchi qatorda `n` va `k`, ikkinchi qatorda `n` ta son berilgan (`n ≤ 200000`). Yig'indisi `k` ga teng bo'lgan `(i < j)` juftliklar sonini toping. Yechim `n²` emas, chiziqli vaqtda ishlashi kerak.

<details><summary>Maslahat</summary>

Chapdan o'ngga yuring va har bir son necha marta uchraganini lug'atda saqlang. `x` uchun avval uchragan `k - x` lar soni — javobga qo'shiladigan miqdor.

</details>

<details><summary>Yechim</summary>

```python
import sys
from collections import defaultdict

def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    a = map(int, data[2:2 + n])
    sanoq = defaultdict(int)
    javob = 0
    for x in a:
        javob += sanoq[k - x]
        sanoq[x] += 1
    print(javob)

main()
```

> Bu masalada kiritish `n k` ko'rinishida, keyin esa `n` ta son.

</details>
