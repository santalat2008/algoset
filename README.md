# AlgoSet — Raqobatbardosh Dasturlash va Ta'lim Platformasi

AlgoSet — LeetCode uslubidagi dasturlash masalalarini yechish, mualliflik qilish (Problem Authoring), ketma-ket ochiladigan o'quv yo'nalishlari va reytingli musobaqalarni o'tkazishga mo'ljallangan zamonaviy platforma.

---

## 1. Talab qilinadigan dasturiy ta'minot (Prerequisites)

- **Docker Desktop** (Docker Engine 24+ va Docker Compose v2)
- **Node.js** v18+ va **npm** (lokal testlar yoki rivojlantirish uchun)
- **Python** 3.11+ (Docker ishlatilmagan holatlarda)
- **Git**

---

## 2. Muhitni sozlash (Environment Setup)

Loyiha ildizida `.env.example` shablonidan `.env` faylini nusxalang:

```bash
cp .env.example .env
```

Loyiha quyidagi asosiy o'zgaruvchilarni o'z ichiga oladi:

| O'zgaruvchi | Standart qiymat | Tavsif |
|---|---|---|
| `SECRET_KEY` | `algoset-super-secret-production-key-change-me` | Django xavfsizlik kaliti (Productionda maxfiy kalit o'rnatilishi shart) |
| `DEBUG` | `True` | Rivojlantirish rejimi (`False` bo'lganda shablon parollar taqiqlanadi) |
| `ALLOWED_HOSTS` | `*` | Ruxsat etilgan hostlar |
| `ENABLE_CODE_EXECUTION` | `True` | Kod ijrosini yoqish/o'chirish favqulodda kaliti |
| `POSTGRES_DB` | `algoset_db` | PostgreSQL ma'lumotlar bazasi nomi |
| `POSTGRES_USER` | `algoset_user` | Baza foydalanuvchisi |
| `POSTGRES_PASSWORD` | `algoset_pass` | Baza paroli |
| `POSTGRES_HOST` | `db` | Baza konteyner nomi |
| `POSTGRES_PORT` | `5432` | Baza porti |
| `EMAIL_BACKEND` | `django.core.mail.backends.console.EmailBackend` | Lokal sinov uchun konsol emaili |
| `NEXT_PUBLIC_API_URL`| `http://localhost:8000/api` | Frontend API manzili |
| `JUDGE0_AUTH_TOKEN` | — | Backend ↔ Judge0 maxfiy tokeni (uzun tasodifiy qator) |
| `JUDGE0_DB_PASSWORD`, `JUDGE0_REDIS_PASSWORD` | — | Judge0 ichki PostgreSQL/Redis parollari |
| `TELEGRAM_BOT_TOKEN`, `TELEGRAM_BOT_USERNAME` | bo'sh | @BotFather'dan olinadi; bo'sh bo'lsa eslatmalar o'chiq |
| `TELEGRAM_WEBHOOK_SECRET`, `BACKEND_PUBLIC_URL` | bo'sh | Telegram webhook manzili uchun (HTTPS kerak) |

> [!IMPORTANT]
> **Production Xavfsizlik Himoyasi**: Agar `DEBUG=False` o'rnatilsa, Django startap vaqtida shablon yoki ochiq `SECRET_KEY` mavjudligini avtomatik tekshiradi va xavfsiz kalit taqdim etilmaguncha ishga tushishni to'xtatadi (`ImproperlyConfigured`).

---

## 3. Kod ijrosi (Judge0)

Foydalanuvchi kodi faqat o'z serverimizdagi **Judge0** sandboxida bajariladi (`docker-compose.judge0.yml`).
Yuborilgan yechim navbatga qo'yiladi (Celery + Redis), worker uni Judge0'ga yuboradi va natijani yozadi;
frontend natija tayyor bo'lguncha holatni so'rab turadi.

- **Tillar**: Python 3 (Judge0 1.13.1'da Python **3.8**), C++ (GCC 9), Java 13, JavaScript (Node 12).
- **Talab**: Judge0 workerlari Linux xostda **cgroup v1** bilan ishlaydi (batafsil: [docs/JUDGE0.md](docs/JUDGE0.md)).
- Judge0 vaqtincha ishlamasa, yechim 3 marta qayta uriniladi, so'ng `Internal Error` bilan yakunlanadi.

---

## 4. Loyihani ishga tushirish (Start the Application)

### Rivojlantirish muhiti (Development):
```bash
docker compose up -d --build
```

### Ishlab chiqarish muhiti (Production):
To'liq ishlab chiqarish yo'riqnomasi va xavfsizlik sozlamalari [DEPLOYMENT.md](file:///d:/Santalat/algo_set/DEPLOYMENT.md) faylida keltirilgan:
```bash
docker compose -f docker-compose.prod.yml up -d --build
```

Konteynerlar holatini tekshirish:
```bash
docker compose ps
```

- **Frontend**: [http://localhost:3000](http://localhost:3000)
- **Backend API**: [http://localhost:8000/api/](http://localhost:8000/api/)
- **Django Admin**: [http://localhost:8000/admin/](http://localhost:8000/admin/)

---

## 5. Migratsiyalar va kontent

Backend konteyneri ishga tushganda (`RUN_MIGRATIONS=1`) avtomatik ravishda migratsiyalarni qo'llaydi va
`content/uz` papkasidagi darslar va masalalarni yuklaydi. Qo'lda ishga tushirish:

```bash
docker exec -it algoset_backend python manage.py migrate
docker exec -it algoset_backend python manage.py import_content
```

`import_content` idempotent: qayta ishga tushirilsa faqat o'zgarganlarni yangilaydi va foydalanuvchi yaratgan
masalalarga tegmaydi.

---

## 6. Superadmin yaratish

```bash
docker exec -it algoset_backend python manage.py createsuperuser
```

---

## 7. O'quv yo'nalishlari va baholash

- **Yo'nalishlar**: Python (40 dars) → Algoritmlar (34 dars). Algoritmlar Python tugagach ochiladi.
- **Darslarning ochilishi**: dars o'qilgan va uning barcha majburiy masalalari yechilgan bo'lsa tugallanadi;
  keyingi dars shundan keyin ochiladi. Yopiq darsning masalalari ko'rinmaydi va yuborilmaydi (`403`).
- **Python masalalari**: har darsda 3 ta majburiy (osondan qiyinga), ba'zilarida bonus; Judge0'da tekshiriladi.
- **Algoritmlar masalalari**: Codeforces'da yechiladi (har darsda 3 ta majburiy), LeetCode masalalari — bonus.
  Yechim bog'langan akkaunt orqali platforma API'si bilan tasdiqlanadi.
- **Ballar**: Oson 10, O'rta 25, Qiyin 50; tashqi masalalar uchun Codeforces reytingi/100. Har masala bir marta.
- **Umumiy reyting**: Codeforces va LeetCode reytinglarining (Codeforces shkalasiga o'tkazilgan) o'rtachasi.
- **Tashqi masalalar**: Codeforces (rasmiy API) — majburiy; LeetCode va Robocontest — bonus.
  Barcha havolalarni platformalarning o'z API'si orqali tekshirish: `python manage.py verify_external_links`.
  Robocontest akkaunti A0001 masalasiga ataylab kompilyatsiya xatosi yuborish orqali tasdiqlanadi
  (eksperimental; Robocontest reytingi umumiy reytingga kirmaydi).
- **Musobaqa eslatmalari (Telegram)**: kalendar har soatda yangilanadi. `TELEGRAM_BOT_TOKEN` ni `.env` ga yozing, so'ng:
  - tokenni tekshirish: `python manage.py telegram_check`
  - lokal (polling): `python manage.py telegram_poll` yoki `docker compose --profile telegram up -d telegram-bot`
  - production (webhook): `python manage.py telegram_set_webhook`
  - bot buyruqlari: `/start` (profil sahifasidagi havola orqali ulash), `/upcoming`, `/help`, `/stop`.

---

## 8. Rollar va Huquqlar Matritsasi (RBAC)

| Imkoniyat | Student | Author | Admin | Superadmin |
|---|:---:|:---:|:---:|:---:|
| Ommaviy masalalarni yechish | ✅ | ✅ | ✅ | ✅ |
| Ommaviy darsliklar va qo'llanmalarni o'qish | ✅ | ✅ | ✅ | ✅ |
| Shaxsiy masalalar yaratish (Private by default) | ❌ | ✅ | ✅ | ✅ |
| Problem Authoring Studio (Testlar, Validatsiya) | ❌ | ✅ | ✅ | ✅ |
| Contest Studio (Musobaqa yaratish, tahrirlash) | ❌ | ✅ (O'z musobaqalari) | ✅ | ✅ |
| Learning Studio (Darsliklar, mavzular boshqaruvi) | ❌ | ✅ (O'z darslari) | ✅ (To'liq) | ✅ (To'liq) |
| Ommaviy qilishni so'rash (Masala, Musobaqa, Dars) | ❌ | ✅ | ✅ | ✅ |
| So'rovlarni ko'rib chiqish / tasdiqlash | ❌ | ❌ | ✅ | ✅ |
| Toifalar va Mavzularni boshqarish (CRUD) | ❌ | ❌ | ✅ | ✅ |
| Kaskadli o'chirish himoyasi (Topics/Lessons mavjud bo'lsa) | — | — | ✅ (Himoyalangan) | ✅ (Himoyalangan) |
| Yakunlangan musobaqalar o'zgarmasligi (Rating himoyasi) | — | — | ✅ (Bloklangan) | ✅ (Bloklangan) |
| Muallif rolini berish / bekor qilish | ❌ | ❌ | ✅ | ✅ |
| Admin rolini berish / bekor qilish | ❌ | ❌ | ❌ | ✅ |
| Superadmin rolini berish / boshqarish | ❌ | ❌ | ❌ | ✅ |
| Yagona faol superadmin himoyasi | ❌ | ❌ | ❌ | ✅ (O'chirish/pasaytirish bloklangan) |

---

## 9. Yangi Studiyalar (Studio Environments)

AlgoSet uchta mustaqil, to'liq ma'lumotlar bazasi bilan integratsiya qilingan studiya interfeysiga ega:

### 1. Problem Authoring Studio (`/admin/problems/studio`)
- Masalalar yaratish va versiyalash (v1, v2, ...).
- Markdown va LaTeX qo'llab-quvvatlanuvchi shartlar.
- Test keyslarni qo'lda va ZIP arxiv orqali yuklash, guruhlash va ommaviy sinovdan o'tkazish.
- Reference Solution va Wrong Solution orqali avtomatik validatsiya hamda ommaga chiqarish so'rovlari.

### 2. Contest Studio (`/admin/contests/studio`)
- **Ko'rsatkichlar (Dashboard)**: Barcha musobaqalar, kutilayotgan (upcoming), davom etayotgan (ongoing), yakunlangan (past), ommaviy va shaxsiy musobaqalar statistikasi.
- **Musobaqa Tahrirchisi**: Nomi, slugi, boshlanish vaqti, davomiyligi (daqiqalarda), qoidalari (Uzbek / English) va ko'rinishi.
- **Masalalar Tanlovchisi va Ballar Balansi**: Musobaqaga masalalarni qo'shish, ketma-ketlik tartibini o'zgartirish va har bir masalaga individual ballar (`points`) belgilash (`problem_order` tuzilmasi).
- **Ruxsat va Xavfsizlik**: Mualliflar faqat o'zlarining shaxsiy yoki barcha ommaviy masalalarni tanlay oladi; begonaning shaxsiy masalasi tanlansa backend qat'iy `400 Bad Request` qaytaradi.
- **Reyting va Natijalar Yaxlitligi**: Yakunlangan yoki reytingi hisoblangan musobaqalarning vaqti, davomiyligi va masalalar ro'yxatini o'zgartirish yoki musobaqani o'chirish taqiqlangan (`400 Bad Request`).
- **Ommaviy Qilish Zanjiri**: Mualliflar yaratgan musobaqalarni ommaga chiqarish uchun so'rov jo'natadi, Admin/Superadmin esa qoidalari va masalalarini ko'rib chiqib tasdiqlaydi yoki qaytaradi.

### 3. Learning Studio — to'xtatilgan
Darslar va masalalar git'dagi `content/uz` papkasida (Markdown + TOML) saqlanadi va `import_content` bilan
yuklanadi. Tezkor tahrirlar uchun Django Admin (`/admin/`) ishlatiladi. Masala yozish qoidalari:
[content/uz/problems/README.md](content/uz/problems/README.md).

---

## 10. Testlar

```bash
cd backend && python manage.py test core judge learning integrations notifications
cd frontend && npm test
```

Tashqi xizmatlar (Judge0, Codeforces, LeetCode, Telegram) testlarda soxta (fake) klientlar bilan almashtiriladi.

---

## 11. Muammolarni bartaraf etish (Troubleshooting)

- **Yechimlar `Navbatda` holatida qolib ketsa**: `docker compose logs worker judge0-server judge0-workers` ni tekshiring.

- **Port bandligi (8000 yoki 3000)**:
  `docker compose down` qiling va portni band qilgan boshqa dasturlarni to'xtating.
- **Baza ulanishi**:
  `wait_for_db.py` backendning PostgreSQL tayyor bo'lguncha kutishini ta'minlaydi.
- **Frontendni qayta yuklash**:
  `docker compose restart frontend` buyrug'idan foydalaning.

---

## 12. Loyihani to'xtatish va qayta ishga tushirish

```bash
# To'xtatish
docker compose down

# To'xtatish va bazani tozalash
docker compose down -v

# Qayta ishga tushirish
docker compose restart
```
