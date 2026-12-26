PYTHON OOP — 2-DARS: ATRIBUTLAR VA METOD TURLARI

1. TALABA CLASS
Talaba nomli class yarating.
- ism va yosh instance atributlari bo'lsin.
- malumot() metodi ism va yoshni chiqarsin.
- 3 ta talaba obyekti yarating.

2. MAKTAB CLASS
Maktab nomli class yarating.
- nomi class atributi bo'lsin.
- ism instance atributi bo'lsin.
- 2 ta obyekt yarating.
- Har bir o'quvchining ismi va maktabini chiqaring.

3. MASHINA CLASS
Mashina class yarating.
- model, rang, yil atributlari bo'lsin.
- malumot() metodi barcha ma'lumotlarni chiqarsin.
- 3 ta mashina yarating.

4. KITOB CLASS
Kitob class yarating.
- nomi, muallif, narx atributlari bo'lsin.
- malumot() metodi kitob haqida ma'lumot qaytarsin.
- 2 ta kitob yarating.

5. BANK CLASS
Bank class yarating.
- bank_nomi = "Kapitalbank" class atributi bo'lsin.
- mijoz_ismi va balans instance atributlari bo'lsin.
- malumot() metodi mijoz ma'lumotlarini chiqarsin.

6. TALABALAR SONI
Talaba class yarating.
- soni = 0 class atributi bo'lsin.
- Har bir obyekt yaratilganda son bittaga oshsin.
- 5 ta obyekt yarating.
- Jami talabalar sonini chiqaring.

7. UNIVERSITET CLASS
Universitet class yarating.
- nomi va talaba_soni instance atributlari bo'lsin.
- universitetlar_soni class atributi bo'lsin.
- Har bir yangi universitet yaratilganda son oshsin.

8. MAHSULOT CLASS
Mahsulot class yarating.
- nomi, narxi, soni atributlari bo'lsin.
- umumiy_narx() metodi narx va sonni ko'paytirib qaytarsin.
- 3 ta mahsulot yarating.

9. KITOB MATNDAN OBYEKT YARATISH
Kitob class yarating.
- nomi, muallif, narxi atributlari bo'lsin.
- @classmethod yordamida "Python;Ali;50000" matnidan obyekt yarating.
- split(";") metodidan foydalaning.

10. HARORAT TEKSHIRISH
Harorat class yarating.
- @staticmethod yordamida haroratni tekshiradigan metod yarating.
- Harorat 0 dan past bo'lsa True qaytarsin.
- Aks holda False qaytarsin.

11. AVTOMOBIL HISOBLAGICHI
Avtomobil class yarating.
- model va rang instance atributlari bo'lsin.
- soni class atributi bo'lsin.
- Har bir avtomobil yaratilganda son oshsin.
- @classmethod orqali jami avtomobillar sonini qaytaruvchi metod yarating.

12. FOYDALANUVCHI TIZIMI
User class yarating.
- ism, email, yosh atributlari bo'lsin.
- @classmethod orqali "Ali;ali@gmail.com;20" matnidan obyekt yarating.
- @staticmethod orqali email ichida @ borligini tekshiring.

13. DINAMIK ATRIBUTLAR
Talaba class yarating.
- ism va yosh atributlari bo'lsin.
- setattr() orqali guruh atributini qo'shing.
- getattr() orqali guruhni chiqaring.
- hasattr() orqali guruh mavjudligini tekshiring.
- delattr() orqali guruhni o'chiring.

14. XODIMLAR TIZIMI
Xodim class yarating.
- kompaniya = "Google" class atributi bo'lsin.
- ism, lavozim, maosh instance atributlari bo'lsin.
- soni class atributi orqali xodimlarni sanang.
- @classmethod orqali "Ali;Dasturchi;1000" matnidan obyekt yarating.

15. KUTUBXONA TIZIMI
Kitob class yarating.
- kutubxona_nomi class atributi bo'lsin.
- nomi, muallif, narxi instance atributlari bo'lsin.
- Kitoblar sonini hisoblang.
- @classmethod orqali matndan obyekt yarating.
- @staticmethod orqali kitob narxi 100000 dan qimmatligini tekshiring.
- __dict__ orqali obyekt atributlarini chiqaring.

16. DO'KON BOSHQARUV TIZIMI
Mahsulot class yarating.
- dokon_nomi class atributi bo'lsin.
- nomi, narxi, miqdori instance atributlari bo'lsin.
- Jami mahsulotlar sonini hisoblang.
- @classmethod orqali matndan obyekt yarating.
- @staticmethod orqali chegirma hisoblang.
- getattr() va setattr() yordamida mahsulot narxini boshqaring.

17. BANK HISOB RAQAMI
Hisob class yarating.
- bank_nomi class atributi bo'lsin.
- egasi, balans, hisob_raqami instance atributlari bo'lsin.
- Har bir hisob yaratilganda hisoblar soni oshsin.
- @classmethod orqali matndan hisob yarating.
- @staticmethod orqali balans musbatligini tekshiring.
- __dict__ yordamida hisob ma'lumotlarini chiqaring.

18. ONLINE KURS TIZIMI
Kurs class yarating.
- platforma = "Najot Ta'lim" class atributi bo'lsin.
- nomi, narxi, davomiyligi instance atributlari bo'lsin.
- Kurslar sonini hisoblang.
- @classmethod orqali "Python;500000;6" matnidan obyekt yarating.
- @staticmethod orqali kurs narxi 300000 dan yuqori bo'lsa True qaytaring.
- getattr(), setattr(), hasattr() va delattr() ishlating.

19. UNIVERSITET TALABALAR BAZASI
Talaba class yarating.
- universitet class atributi bo'lsin.
- ism, yosh, fakultet, kontrakt instance atributlari bo'lsin.
- Talabalar sonini hisoblang.
- @classmethod orqali matndan obyekt yarating.
- @staticmethod orqali talabaning voyaga yetganligini tekshiring.
- __dict__ orqali barcha instance atributlarini chiqaring.
- getattr() orqali mavjud bo'lmagan atributga standart qiymat qaytaring.

20. AVTOSALON BOSHQARUV TIZIMI
Avtosalon class yarating.
- salon_nomi class atributi bo'lsin.
- model, rang, narx, yil instance atributlari bo'lsin.
- Har bir yangi mashina yaratilganda mashinalar soni oshsin.
- malumot() oddiy metodi barcha ma'lumotlarni chiqarsin.
- @classmethod orqali "BMW;Qora;50000;2025" matnidan obyekt yarating.
- @staticmethod orqali mashina narxi 30000 dan yuqoriligini tekshiring.
- getattr() orqali mashina modelini oling.
- setattr() orqali mashina rangini o'zgartiring.
- hasattr() orqali yil atributi mavjudligini tekshiring.
- delattr() orqali keraksiz atributni o'chiring.
- __dict__ orqali obyektning barcha atributlarini chiqaring.