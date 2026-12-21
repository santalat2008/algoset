# Algo Set — O'quv dasturi (Master Syllabus)

Bu papkada Algo Set platformasining to'liq o'quv dasturi joylashgan. Hammasi **o'zbek tilida**, **noldan boshlovchilar** uchun yozilgan. Tashqi video yoki kitob kerak emas: har bir dars o'zi yetarli.

## Qanday o'qish kerak?

1. Darslarni **tartib bilan** o'qing. Har bir dars oldingisiga tayanadi.
2. Har bir kod misolini **o'zingiz yozib**, ishga tushirib ko'ring. Faqat o'qish yetarli emas.
3. Dars oxiridagi mashqlarni yeching: avval **Oson**, keyin **O'rta**, keyin **Qiyin**.
4. Yechimni ko'rishdan oldin kamida 10–15 daqiqa o'zingiz urinib ko'ring. Avval **Maslahat**ni oching, yechimni esa eng oxirida.

## Papkalar tuzilishi

```
content/uz/
├── README.md               ← shu fayl (o'quv dasturi)
├── _TEMPLATE.md            ← har bir dars uchun shablon
├── python/                 ← 1-yo'nalish: Python noldan ilg'or darajagacha
│   ├── 01-kirish/
│   │   ├── 01-dastur-nima.md
│   │   └── ...
│   └── ...
└── algorithms/             ← 2-yo'nalish: Algoritmlar
    └── ...
```

Har bir fayl boshida `---` orasida **frontmatter** bor: `slug` (darsning noyob nomi), `track` (yo'nalish), `module` (bo'lim), `order` (tartib raqami). Keyinchalik bu fayllar platformaga avtomatik yuklanadi.

---

## 1-YO'NALISH: PYTHON (noldan ilg'or darajagacha)

### 1-bo'lim. Dasturlashga kirish
1. [Dastur nima va nega Python?](python/01-kirish/01-dastur-nima.md)
2. [Python o'rnatish va birinchi dastur](python/01-kirish/02-birinchi-dastur.md)
3. [Izohlar va xato xabarlarini o'qish](python/01-kirish/03-izohlar-va-xatolar.md)

### 2-bo'lim. O'zgaruvchilar va ma'lumot turlari
1. [O'zgaruvchilar](python/02-ozgaruvchilar/01-ozgaruvchilar.md)
2. [Sonlar va arifmetik amallar](python/02-ozgaruvchilar/02-sonlar.md)
3. [Satrlar (matnlar) bilan tanishuv](python/02-ozgaruvchilar/03-satrlar-asoslari.md)
4. [input() va turlarni o'zgartirish](python/02-ozgaruvchilar/04-input-va-turlar.md)

### 3-bo'lim. Shartlar
1. [Taqqoslash va bool turi](python/03-shartlar/01-taqqoslash-bool.md)
2. [if, elif, else](python/03-shartlar/02-if-elif-else.md)
3. [and, or, not — murakkab shartlar](python/03-shartlar/03-mantiqiy-amallar.md)

### 4-bo'lim. Sikllar (takrorlash)
1. [while sikli](python/04-sikllar/01-while.md)
2. [for sikli va range()](python/04-sikllar/02-for-range.md)
3. [break, continue va ichma-ich sikllar](python/04-sikllar/03-break-continue.md)

### 5-bo'lim. Satrlar chuqurroq
1. [Indekslar va kesish (slicing)](python/05-satrlar/01-indeks-kesish.md)
2. [Satr metodlari](python/05-satrlar/02-satr-metodlari.md)
3. [f-string va chiroyli chiqarish](python/05-satrlar/03-f-string.md)

### 6-bo'lim. Ro'yxatlar (list)
1. [Ro'yxat yaratish va indekslar](python/06-royxatlar/01-royxat-asoslari.md)
2. [Ro'yxat metodlari](python/06-royxatlar/02-royxat-metodlari.md)
3. [Ro'yxat ustida sikl va sonlarni bir qatordan o'qish](python/06-royxatlar/03-royxat-va-sikl.md)
4. [Ikki o'lchovli ro'yxatlar (jadval)](python/06-royxatlar/04-ikki-olchovli.md)

### 7-bo'lim. Tuple, set va dict
1. [Tuple (o'zgarmas ro'yxat)](python/07-tuple-set-dict/01-tuple.md)
2. [Set (to'plam)](python/07-tuple-set-dict/02-set.md)
3. [Dict (lug'at)](python/07-tuple-set-dict/03-dict.md)

### 8-bo'lim. Funksiyalar
1. [Funksiya yaratish: def va return](python/08-funksiyalar/01-def-return.md)
2. [Parametrlar turlari](python/08-funksiyalar/02-parametrlar.md)
3. [Ko'rinish sohasi (scope)](python/08-funksiyalar/03-scope.md)
4. [lambda, sorted(key=...), map va filter](python/08-funksiyalar/04-lambda.md)

### 9-bo'lim. Python uslubida yozish
1. [Comprehension — bir qatorda ro'yxat yaratish](python/09-pythonic/01-comprehension.md)
2. [Foydali ichki funksiyalar: enumerate, zip, sum, min, max, any, all](python/09-pythonic/02-ichki-funksiyalar.md)

### 10-bo'lim. Xatolar va fayllar
1. [try / except — xatolarni ushlash](python/10-xatolar-fayllar/01-try-except.md)
2. [Fayllar bilan ishlash](python/10-xatolar-fayllar/02-fayllar.md)

### 11-bo'lim. Modullar
1. [import va standart kutubxona (math, random)](python/11-modullar/01-import.md)
2. [collections: Counter, defaultdict, deque](python/11-modullar/02-collections.md)

### 12-bo'lim. Obyektga yo'naltirilgan dasturlash (OOP)
1. [Klass va obyekt](python/12-oop/01-klass-obyekt.md)
2. [Metodlar, __init__ va self](python/12-oop/02-metodlar.md)
3. [Vorislik (inheritance)](python/12-oop/03-vorislik.md)
4. [Maxsus metodlar: __str__, __eq__, __lt__](python/12-oop/04-maxsus-metodlar.md)

### 13-bo'lim. Ilg'or Python
1. [Iterator va generator (yield)](python/13-ilgor/01-generator.md)
2. [Dekoratorlar](python/13-ilgor/02-dekorator.md)
3. [Musobaqalar uchun Python: tez kiritish va foydali usullar](python/13-ilgor/03-musobaqa-python.md)

---

## 2-YO'NALISH: ALGORITMLAR

> Bu yo'nalishni boshlashdan oldin Python yo'nalishini to'liq tugatgan bo'lishingiz kerak.

### 1-bo'lim. Algoritmik fikrlash
1. [Algoritm nima va masalani qanday yechish kerak](algorithms/01-kirish/01-algoritm-nima.md)
2. [Vaqt murakkabligi: Big-O](algorithms/01-kirish/02-big-o.md)
3. [Cheklovlarni o'qish va xotira murakkabligi](algorithms/01-kirish/03-cheklovlar.md)

### 2-bo'lim. Rekursiya
1. [Rekursiya asoslari](algorithms/02-rekursiya/01-rekursiya.md)
2. [Backtracking: barcha variantlarni sinash](algorithms/02-rekursiya/02-backtracking.md)

### 3-bo'lim. Saralash
1. [Oddiy saralashlar: bubble, selection, insertion](algorithms/03-saralash/01-oddiy-saralash.md)
2. [Merge sort (birlashtirib saralash)](algorithms/03-saralash/02-merge-sort.md)
3. [Quick sort va Python'ning sort() funksiyasi](algorithms/03-saralash/03-quick-sort.md)
4. [Counting sort (sanab saralash)](algorithms/03-saralash/04-counting-sort.md)

### 4-bo'lim. Qidiruv
1. [Chiziqli va ikkilik qidiruv (binary search)](algorithms/04-qidiruv/01-binary-search.md)
2. [Javob bo'yicha ikkilik qidiruv](algorithms/04-qidiruv/02-javob-boyicha-qidiruv.md)

### 5-bo'lim. Massiv texnikalari
1. [Prefiks yig'indilar](algorithms/05-massiv/01-prefiks.md)
2. [Ikki ko'rsatkich (two pointers)](algorithms/05-massiv/02-ikki-korsatkich.md)
3. [Sirpanuvchi oyna (sliding window)](algorithms/05-massiv/03-sirpanuvchi-oyna.md)

### 6-bo'lim. Ma'lumotlar tuzilmalari
1. [Stek (stack)](algorithms/06-tuzilmalar/01-stek.md)
2. [Navbat (queue) va deque](algorithms/06-tuzilmalar/02-navbat.md)
3. [Xesh-jadval bilan masalalar](algorithms/06-tuzilmalar/03-xesh.md)
4. [Uyum (heap) va heapq](algorithms/06-tuzilmalar/04-heap.md)

### 7-bo'lim. Ochko'z (greedy) algoritmlar
1. [Greedy: har qadamda eng yaxshisini tanlash](algorithms/07-greedy/01-greedy.md)

### 8-bo'lim. Sonlar nazariyasi
1. [EKUB, EKUK va tub sonlar](algorithms/08-sonlar/01-ekub-tub.md)
2. [Modulli arifmetika va tez darajaga ko'tarish](algorithms/08-sonlar/02-modul.md)

### 9-bo'lim. Dinamik dasturlash (DP)
1. [DP nima? Eslab qolish (memoization)](algorithms/09-dp/01-dp-nima.md)
2. [Bir o'lchovli DP](algorithms/09-dp/02-dp-1d.md)
3. [Ikki o'lchovli DP](algorithms/09-dp/03-dp-2d.md)
4. [Ryukzak masalasi (knapsack)](algorithms/09-dp/04-knapsack.md)

### 10-bo'lim. Graflar
1. [Graf nima va uni qanday saqlash kerak](algorithms/10-graflar/01-graf-nima.md)
2. [Chuqurlik bo'yicha qidiruv (DFS)](algorithms/10-graflar/02-dfs.md)
3. [Kenglik bo'yicha qidiruv (BFS) va eng qisqa yo'l](algorithms/10-graflar/03-bfs.md)
4. [Deykstra (Dijkstra) algoritmi](algorithms/10-graflar/04-dijkstra.md)
5. [DSU — birlashmalar tuzilmasi](algorithms/10-graflar/05-dsu.md)
6. [Topologik saralash](algorithms/10-graflar/06-topologik.md)

### 11-bo'lim. Daraxtlar
1. [Daraxtlar va ular ustida DFS](algorithms/11-daraxtlar/01-daraxtlar.md)

### 12-bo'lim. Ilg'or tuzilmalar
1. [Fenvik daraxti (Fenwick tree)](algorithms/12-ilgor/01-fenwick.md)
2. [Segmentlar daraxti (segment tree)](algorithms/12-ilgor/02-segment-tree.md)

---

## Darslar uchun umumiy qoidalar

- Har bir dars [_TEMPLATE.md](_TEMPLATE.md) shabloniga amal qiladi.
- Har bir yangi atama birinchi marta uchraganda **darhol o'zbekcha tushuntiriladi**.
- Kod misollari kichik bo'ladi va har biridan keyin **Natija** bloki keladi. Bu dastur aynan nima chiqarishini ko'rsatadi.
- Mashqlar uch darajada beriladi: **Oson → O'rta → Qiyin**. Har birida maslahat va yechim bor, ular yashirin `<details>` blokida turadi.
