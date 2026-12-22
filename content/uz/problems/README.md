# Masalalar (TOML)

Darslarga biriktirilgan masalalar shu papkada saqlanadi va `python manage.py import_content`
buyrug'i bilan bazaga yuklanadi. Fayl nomi — modul papkasi nomi (`python/04-sikllar.toml`).

## Ichki (avtomatik tekshiriladigan) masala

```toml
[[problem]]
lesson = "py-while"            # dars slug'i (frontmatter dagi slug)
slug = "py-collatz"            # takrorlanmas; foydalanuvchi masalalari hech qachon ustidan yozilmaydi
title = "Kollats qadamlari"
difficulty = "Hard"            # Easy (10 ball) / Medium (25) / Hard (50)
required = true                # true — keyingi darsni ochish uchun majburiy; false — bonus
checker = "normalized"         # exact | normalized | float_tolerance
time_limit_ms = 1000
statement = """Markdown matn"""
input_format = "..."
output_format = "..."
solution = """mualliflik yechimi (testlar bilan tekshiriladi)"""

[[problem.tests]]
sample = true                  # namunaviy testlar foydalanuvchiga ko'rinadi
input = "6\n"
output = "8\n"
```

Qoidalar:

* Har bir Python darsida kamida 3 ta majburiy masala, qiyinlik bo'yicha osondan qiyinga.
* Kirishi bor masalada kamida bitta `sample = true` test bo'lishi shart.
* `output` qo'lda yozilmaydi — u `solution` ni ishga tushirib olinadi. `learning.tests.ReferenceSolutionTests`
  barcha yechimlarni haqiqiy tekshiruvchi orqali o'tkazadi.
* Judge0 da Python 3.8 ishlaydi: yechimlarda `match`, `str.removeprefix`, `dict | dict` kabi yangi imkoniyatlardan foydalanmang.
* Test ma'lumotlari o'zgarsa, import yangi `ProblemVersion` yaratadi (eski yuborishlar o'z versiyasiga bog'langan qoladi).

## Tashqi masala (faqat Algoritmlar yo'nalishi)

```toml
[[external]]
lesson = "algo-binary-search"
platform = "codeforces"        # codeforces | leetcode | robocontest
id = "706B"
title = "Interesting drink"
rating = 1100
required = false               # tashqi masalalar odatda bonus
hint = "Narxlarni saralab, bisect_right dan foydalaning."
```

Yechim o'sha platformada topshiriladi; bog'langan akkaunt orqali API bilan tasdiqlanadi.

## Bonus masalalar generatori

`python/bonus/*.toml` fayllari qo'lda yozilmaydi: ular `content/tools/specs/*.py` dagi tavsiflardan
`content/tools/problem_builder.py` orqali yaratiladi. Har bir masala uchun builder:

* barcha kodni Python 3.8 sintaksisi bo'yicha tekshiradi (Judge0 Python 3.8.1 da ishlaydi);
* testlarni qo'lda yozilgan chegaraviy holatlar, tasodifiy va katta (tezlik) testlardan yig'adi,
  javoblarni esa namunaviy yechimni ishga tushirib oladi;
* namunaviy yechimni mustaqil oddiy (brute force) yechim bilan har bir testda solishtiradi;
* ataylab xato yozilgan yechimlarning har biri kamida bitta testda yiqilishini talab qiladi;
* namunaviy yechim vaqt chegarasining yarmidan tez ishlashini tekshiradi.

Biror tekshiruv o'tmasa, hech narsa yozilmaydi. Masalani o'zgartirish uchun spec faylini tahrirlang va qayta yarating:

```
python content/tools/problem_builder.py content/tools/specs/b*.py
```
