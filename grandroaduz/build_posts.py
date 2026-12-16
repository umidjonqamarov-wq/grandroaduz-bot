import json

P = []

def add(at, kind, title, ready=True, **kw):
    pid = at.replace(" ", "_").replace(":", "")
    if kw.get("suffix"):
        pid += "_" + kw.pop("suffix")
    P.append(dict(id=pid, at=at, kind=kind, title=title, ready=ready, **kw))

def txt(body, tags):
    return body + "\n\n" + tags


# ---------------- 26–28-noyabr (qayta ishga tushish) ----------------
add("2026-11-26 13:00", "text", "Kanal qayta ishga tushdi", html=True, text=txt(
"<b>🛣 AVTOMOBIL YO'LLARI UZ — YANGI BOSQICH</b>\n\n"
"Assalomu alaykum, hurmatli hamkasblar! 👷\n\n"
"Kanal yangilandi. Endi yo'l muhandisiga kerakli hamma narsa — <b>bir joyda:</b>\n\n"
"📘 <b>Normativlar</b> — GOST, ShNQ va qisqa izohlari\n"
"🧱 <b>Bilim</b> — qatlamlar, materiallar, texnologiyalar\n"
"⛏ <b>Amaliyot</b> — karyer yo'llari, geodeziya, AutoCAD\n"
"🌉 <b>Ilhom</b> — dunyoning eng ajoyib yo'l va ko'priklari\n"
"📰 <b>Yangiliklar</b> — O'zbekiston yo'l sohasidan\n"
"🧠 <b>Haftalik test</b> — har yakshanba, 19:00\n\n"
"<blockquote><i>Yaxshi yo'l tasodifan paydo bo'lmaydi — u to'g'ri loyiha va sifatli qurilish natijasi.</i></blockquote>\n\n"
"💬 Savol va takliflaringizni izohlarda yozing — kanal <b>siz uchun!</b>",
"#kanal #avtomobil_yollari"))

add("2026-11-26 19:00", "text", "ShNQ 2.05.02-23 — asosiy raqamlar", html=True, text=txt(
"📘 <b><a href=\"https://avtomobil-yollari.github.io/#/kutubxona/shnq-2-05-02-23\">ShNQ 2.05.02-23</a></b> — Avtomobil yo'llari. Loyihalash talablari\n\n"
"📊 <b>Toifalar</b> (avt/sutka):\n"
"Ia, Ib — 14 000+ · II — 6 000–14 000\nIII — 2 000–6 000 · IV — 200–2 000 · V — 200 gacha\n\n"
"🚗 <b>Tezlik:</b> 150 / 120 / 100 / 80 / 60 km/soat\n"
"📐 <b>Tasma:</b> 3,75 / 3,5 / 3,0 m\n"
"⚖️ <b>O'q yuki:</b> I–II — 130 kN, III–V — 100 kN\n\n"
"👉 <b><a href=\"https://avtomobil-yollari.github.io/#/kutubxona/shnq-2-05-02-23\">To'liq hujjat — saytimizda</a></b>",
"#normativ #ShNQ"))

add("2026-11-26 22:00", "text", "Asfalt: issiqlik bilan poyga (video)", text=txt(
"🔥 Asfalt: issiqlik bilan poyga\n\nAsfalt yotqizilgan paytdan ortga sanoq boshlanadi:\n\n🌡 140–160°C — yotqizish harorati\n🧊 ≈80°C — bitum qotadi, katok endi zichlay olmaydi\n⏱ Yupqa qatlamda bu oyna ba'zan 10 daqiqadan ham qisqa\n📉 Havo bo'shlig'i +1% (7% dan yuqori) — yo'l umri taxminan −10%\n♻️ AQShda qirib olingan asfaltning 94% yangi yo'lga qaytadi\n\nManbalar: TxDOT, NCAT, NAPA\n\nSizning obyektingizda zichlik qanday tekshiriladi — yadro zichlik o'lchagich, keren yoki boshqa usul? Izohda yozing 👇",
"#asfalt #zichlash #yol_qurilishi"))

add("2026-11-27 10:30", "text", "Yo'l bitumlari va markalari (video)", html=True, text=txt(
"<b>🛢 Bitum — yo'lning yelimi</b>\n\n"
"Asfaltbeton massasining atigi ~5–7 foizi, lekin butun qoplamani bog'lab turadi. Noto'g'ri tanlansa — yozda iz, qishda yoriq.\n\n"
"<b>1. Yopishqoq yo'l bitumlari (BND)</b> — GOST 22245-90\n"
"<blockquote>BND 40/60 — juda issiq hudud, og'ir yuk\n"
"<b>BND 60/90 — O'zbekiston uchun universal</b>\n"
"BND 90/130 — mo'tadil va salqin\n"
"BND 130/200, 200/300 — sovuq iqlim</blockquote>\n"
"Penetratsiya — +25 °C da standart igna (100 g, 5 s) necha 0,1 mm botadi. Raqam kichik — bitum qattiq.\n"
"GOST 33133-2014 da: BND 35/50, 50/70, 70/100, 100/130, 130/200.\n\n"
"<b>2. Suyuq bitumlar</b> — GOST 11955-82: SG, MG, MGO (sovuq asfalt, grunt mustahkamlash)\n\n"
"<b>3. Polimer-bitum (PBB)</b> — bitum + SBS polimer: issiq-sovuqqa va yoriqqa chidamli.\n\n"
"💬 Obyektingizda qaysi marka ishlatiladi? Izohda yozing 👇",
"#bitum #asfalt #material #bilim"))

add("2026-11-27 13:00", "text", "Avtomobil yo'li qanday loyihalanadi: 6 bosqich (video)", html=True, text=txt(
"<b>📐 Yo'l qurilishidan oldin — 6 bosqichli loyiha</b>\n\n"
"<blockquote><b>1 · Izlanishlar</b> — geodezik syomka, geologiya, gidrologiya\n"
"<b>2 · Trassa tanlash</b> — variantlar ichidan eng arzon va xavfsizi\n"
"<b>3 · Plan</b> — to'g'ri qismlar, egri chiziqlar, radiuslar\n"
"<b>4 · Bo'ylama profil</b> — qiyalik, o'yma va ko'tarmalar\n"
"<b>5 · Ko'ndalang kesim</b> — harakat qismi va qatlamlar\n"
"<b>6 · Smeta va ekspertiza</b> — hajm, narx, davlat xulosasi</blockquote>\n\n"
"💬 Qaysi bosqichni birinchi bo'lib batafsil ochaylik? Izohda raqamini yozing 👇",
"#loyihalash #bilim"))

add("2026-11-27 19:00", "poll", "So'rovnoma: siz sohada kimsiz?",
    question="👷 Kanal a'zolari bilan tanishamiz! Siz yo'l sohasida kimsiz?",
    options=["Loyihachi", "Quruvchi / prorab", "Texnik nazorat / laboratoriya", "Kon / karyer sohasi", "Talaba", "Boshqa"])

add("2026-11-27 22:00", "text", "Yangilik: Samarqand — Buxoro 1,5 soatda (video)", html=True, text=txt(
"<b>📰 Samarqand — Buxoro: 5 soat o'rniga 1,5 soat</b>\n\n"
"Prezidentimiz 4-noyabr kuni Buxoroga tashrifi chog'ida ikki shahar o'rtasida <b>sement-beton qoplamali pullik avtomagistral</b> qurishni topshirdi.\n\n"
"<blockquote>🕔 Hozir: ~5 soat\n"
"🚀 Yangi yo'lda: ~1,5 soat\n"
"📋 Avval bosh reja, keyin sheriklar bilan muzokaralar\n"
"🚄 Tezyurar poyezdlar uchun yangi temir yo'l ham rejalashtirilgan</blockquote>\n\n"
"Narxi va qurilish muddati hali e'lon qilinmagan. Qonunga ko'ra, pullik yo'l yonida bepul muqobil yo'l qolishi shart.\n\n"
"💬 Bu yo'ldan foydalanarmidingiz? Izohda yozing 👇\n\n"
"Manba: kun.uz (04.11.2026)",
"#yangilik #pullik_yol #samarqand #buxoro"))

add("2026-11-28 13:00", "text", "Nivelir bilan ishlashda 5 ta xato (video)", html=True, text=txt(
"<b>📏 Nivelir bilan ishlashda 5 ta keng tarqalgan xato</b>\n\n"
"1️⃣ <b>Asbobni tekshirmaslik</b> — i-burchak xatosi har bir hisobda to'planadi.\n✓ Ishdan oldin «ikki qoziq» usulida tekshiring.\n\n"
"2️⃣ <b>Reyka tik turmaydi</b> — og'sa, hisob doim kattaroq chiqadi.\n✓ Doiraviy daraja bilan tik tuting yoki tebratib, eng kichik hisobni yozing.\n\n"
"3️⃣ <b>Orqa va old masofa teng emas</b> — teng bo'lsa, i-burchak va Yer egriligi xatolari yo'qoladi.\n✓ Masofani dalnomer iplari bilan o'lchang.\n\n"
"4️⃣ <b>Yo'lni yopmaslik</b> — yo'l ma'lum reperda tugashi kerak.\n✓ Nevyazka ≤ ruxsat etilgan (texnik nivelirlashda ±50 mm·√L, L — km).\n\n"
"5️⃣ <b>Daftarga shoshib yozish</b> — bitta raqam o'yma-ko'tarma hajmini o'zgartiradi.\n✓ Har stansiyada qora–qizil farqini tekshiring: ±5 mm dan oshmasin.\n\n"
"💬 Siz qaysi xatoga ko'p duch kelgansiz? Izohda yozing 👇",
"#tajriba #geodeziya #nivelir"))

add("2026-11-28 19:00", "text", "ShNQ, QMQ, GOST, SP — farqi nima? (video)", text=txt(
"📘 ShNQ, QMQ, GOST, SP — farqi nima?\n\n▪️ ShNQ — Shaharsozlik normalari va qoidalari. O'zbekistonda loyihalash va qurilishning asosiy talablari (masalan, ShNQ 2.05.02-23 — Avtomobil yo'llari).\n▪️ QMQ — Qurilish me'yorlari va qoidalari. Oldingi O'zbekiston normalari, ko'pi ShNQ bilan almashtirilgan — amaldagi tahririni tekshiring.\n▪️ GOST — davlatlararo standart: materiallar, mahsulotlar va sinov usullari.\n▪️ O'z DSt — O'zbekiston davlat standarti.\n▪️ SP — Rossiyaning qoidalar to'plami (yangilangan SNiP). Taqqoslash uchun foydali.\n\n💡 Qoida: loyihalashda — ShNQ, material va sinovlarda — GOST.\n\n💬 Sizga qaysi hujjat ko'proq kerak? Izohda yozing 👇",
"#normativ #bilim"))

add("2026-11-28 22:00", "text", "Eng uzun avtomobil tunnellari TOP-3 (video)", text=txt(
"🚇 Dunyodagi eng uzun avtomobil tunnellari — TOP-3\n\n🥇 Lerdal, Norvegiya — 24,5 km (2000-yildan beri rekordchi)\n🥈 Tyanshan Shengli, Xitoy — 22,1 km (2025-yil dekabrda ochildi, dunyodagi eng uzun avtomagistral tunneli)\n🥉 Yamate, Yaponiya (Tokio) — 18,2 km\n\n💡 Lerdal tunnelida haydovchi charchamasligi uchun har ~6 km da ko'k nur bilan yoritilgan katta «g'or» qilingan.\n\n💬 Siz qaysi tunneldan o'tishni xohlardingiz? Izohda yozing 👇",
"#dunyo_yollari #tunnel"))

# ---------------- 1-hafta ----------------
add("2026-11-29 13:00", "text", "Bugun 19:00 da 10 ta test — e'lon", text=txt(
"🧠 Bugun soat 19:00 da — 10 ta test!\n\nMavzular: yo'l qatlamlari, bitum, yo'l texnikasi (greyder, finisher, freza, katok), piket va bo'ylama profil.\n\nO'zingizni sinab ko'ring va hamkasblaringizni ham chaqiring 👇",
"#test #yakshanba"))

add("2026-11-29 21:00", "poll", "So'rovnoma: qaysi mavzu kerakli?", multiple=True,
    question="📊 Kanalda qaysi mavzu sizga eng kerakli? (bir nechtasini tanlash mumkin)",
    options=["Normativ hujjatlar (GOST, ShNQ)", "Loyihalash va AutoCAD / Civil 3D", "Qurilish texnologiyasi",
             "Karyer va kon yo'llari", "Soha yangiliklari va vakansiyalar"])

add("2026-11-30 13:00", "text", "Yo'l to'shamasi qatlamlari", text=txt(
"🛣 Yo'l to'shamasi qanday qatlamlardan iborat?\n\nAvtomobil yo'li — bu shunchaki asfalt emas. Ustidan pastga qarab:\n1️⃣ Qoplama — asfaltbeton yoki sement-beton. G'ildirak bilan bevosita ishlaydi, suvni o'tkazmaydi.\n2️⃣ Asos — chaqiq tosh yoki shag'al-qum aralashmasi. Yukni kengroq maydonga tarqatadi.\n3️⃣ Qo'shimcha qatlam — qum. Suvni chiqaradi, muzlashdan himoya qiladi.\n4️⃣ Yo'l poyi — zichlangan grunt. Butun konstruksiya shuning ustida turadi.\n\nQaysi qatlam yomon bajarilsa, yo'l tez buziladi. Ko'pincha muammo asfaltda emas, pastki qatlamlarda bo'ladi.",
"#bilim #yol_toshamasi #avtomobil_yollari"))

add("2026-11-30 19:00", "poll", "So'rovnoma: qaysi dasturda ishlaysiz?", multiple=True,
    question="🖥 Yo'l loyihalashda qaysi dasturlardan foydalanasiz? (bir nechtasini tanlash mumkin)",
    options=["AutoCAD", "Civil 3D", "Credo", "Robur", "Topomatic", "Excel / qo'lda", "Boshqa"])

add("2026-11-30 22:00", "text", "Yangilik: Urganch–Xiva pulli yo'li", text=txt(
"📰 Urganch–Xiva pulli yo'lidan kuniga 1700 ga yaqin avtomobil o'tmoqda\n\nO'zbekistondagi birinchi pulli yo'l — 35 km, 4 tasmali Urganch–Xiva trassasi. Yengil avtomobillar uchun yo'l haqi 17 600 so'mgacha pasaytirildi, Yangiariq–Xiva yo'nalishida — 14 520 so'm. To'lov mashinani to'xtatmasdan, elektron undiriladi.\n\n💬 Mutaxassis fikri: 1700 ta mashina — yangi yo'l uchun yaxshi boshlanish. Pulli yo'llarning foydasi — qatnov vaqti va eski yo'lga tushadigan yukning kamayishi.\n\nManba: spot.uz, Avtomobil yo'llari qo'mitasi",
"#yangilik #pulli_yol #Xorazm"))

add("2026-12-01 13:00", "text", "Karyer yo'li oddiy yo'ldan nimasi bilan farq qiladi (video)", text=txt(
"⛏ Karyer yo'li oddiy avtomobil yo'lidan nimasi bilan farq qiladi?\n\nKon yo'llarida 90–200 tonnalik samosvallar yuradi, shuning uchun qoidalar boshqacha:\n▪️ Kenglik — ikki tomonlama harakat uchun eng katta samosval kengligining taxminan 3,5 barobari.\n▪️ Qiyalik — uzoq ko'tarilishda odatda 8–10% dan oshirilmaydi, aks holda dvigatel va tormoz tez ishdan chiqadi.\n▪️ Xavfsizlik uyumi (berma) — yo'l chetida, balandligi kamida g'ildirak diametrining yarmicha.\n▪️ Qoplama — asfalt kam, asosan zichlangan chaqiq tosh; doimiy greyder va suv sepish kerak.\n\nKonda ishlagan tajribamdan: yo'l holati yoqilg'i sarfi va shina xarajatiga to'g'ridan-to'g'ri ta'sir qiladi. Bu haqda alohida post qilaman.",
"#tajriba #karyer_yollari #kon"))

add("2026-12-01 19:00", "text", "ShNQ 2.05.02-23 (video)", text=txt(
"📘 ShNQ 2.05.02-23 «Avtomobil yo'llari. Loyihalash talablari»\n\nO'zbekistonda avtomobil yo'llarini loyihalashning asosiy normativ hujjati.\n\nIchida: yo'l toifalari, hisobiy tezliklar, harakat qismi va yo'l yoqasi kengliklari, bo'ylama qiyaliklar, egri radiuslari, kesishmalar.\n\nKimga kerak: loyihachilar, texnik nazorat, talabalar.\n\n👉 To'liq hujjat — saytimizda: https://avtomobil-yollari.github.io/#/kutubxona/shnq-2-05-02-23",
"#normativ #ShNQ #loyihalash"))

add("2026-12-01 22:00", "text", "Millo viadugi (video)", text=txt(
"🌉 Millo viadugi, Fransiya\n\nDunyodagi eng baland ko'priklardan biri: piloni uchi bilan 343 metr — Eyfel minorasidan (330 m) baland, Toshkent teleminorasidan (375 m) biroz past.\n\n📏 Uzunligi 2 460 m · 7 ta tayanch · eng balandi 245 m · yo'l sathi Tarn daryosidan ~270 m balandlikda. 2004-yilda ochilgan.\n\n💡 Qiziq fakt: yo'l qismi plato ustida yig'ilib, gidravlik qurilmalar bilan tayanchlar ustiga ikki tomondan surib o'tkazilgan va 2004-yil may oyida o'rtada tutashgan.\n\n👷 Muhandis — Mishel Virlojo, arxitektor — Norman Foster.\n\n💬 Bu ko'prikdan o'tishni xohlarmidingiz? Izohda yozing 👇",
"#dunyo_yollari #koprik"))

add("2026-12-02 13:00", "text", "Asfaltbeton turlari", text=txt(
"🧱 Asfaltbeton turlari: A, B, V, G, D nimani bildiradi?\n\nGOST 9128 bo'yicha issiq aralashmalar chaqiq tosh miqdoriga qarab bo'linadi:\n▪️ A — chaqiq tosh 50–60%. Eng mustahkam, og'ir harakatli yo'llar uchun.\n▪️ B — 40–50%. Eng ko'p ishlatiladigan tur.\n▪️ V — 30–40%.\n▪️ G va D — qumli aralashmalar, chaqiq toshsiz. Yengil harakatli joylar uchun.\n\nQoida oddiy: harakat qancha og'ir bo'lsa, chaqiq tosh shuncha ko'p bo'lishi kerak.",
"#bilim #asfaltbeton #GOST"))

add("2026-12-02 19:00", "quiz", "Test: qaysi qatlam yukni tarqatadi?",
    question="🧠 Yo'l to'shamasining qaysi qatlami avtomobil yukini kengroq maydonga tarqatib, gruntga uzatadi?",
    options=["Qoplama", "Asos", "Yo'l chizig'i", "Yo'l yoqasi"], correct=1,
    explanation="Asos (chaqiq tosh, shag'al-qum) yukni kengroq maydonga tarqatadi; qoplama esa g'ildirak bilan bevosita ishlaydi.")

add("2026-12-02 22:00", "text", "Yangilik: Toshkent–Samarqand pulli yo'li", text=txt(
"📰 Toshkent–Samarqand pulli yo'li: loyiha haqida asosiy raqamlar\n\n▪️ Qurilish 2026-yil 22-iyulda boshlangan\n▪️ Qiymati — taxminan 2,2 mlrd dollar, asosiy qismi xorijiy sarmoya\n▪️ Pudratchi — Xitoyning COVEC kompaniyasi\n▪️ Foydalanishga topshirish — 2030-yil\n▪️ Mavjud yo'lda kuniga 55–60 ming mashina qatnaydi — yangi yo'l uni yengillashtiradi\n\n💬 Mutaxassis fikri: bunday hajmdagi loyiha — sohadagi minglab mutaxassislar uchun ish o'rni va tajriba maktabi.\n\nManba: president.uz, spot.uz",
"#yangilik #pulli_yol #Toshkent_Samarqand"))

add("2026-12-03 13:00", "text", "AutoCAD'da bo'ylama profil — 5 qadam", text=txt(
"🖥 AutoCAD'da yo'lning bo'ylama profilini 5 qadamda chizish\n\n1. Trassa bo'ylab piketlarni belgilang (har 100 m — PK).\n2. Har piketda yer belgisini (otmetka) yozib oling.\n3. Masshtabni tanlang: gorizontal 1:5000, vertikal 1:500.\n4. Avval yer chizig'ini, keyin loyiha chizig'ini (qizil chiziq) torting.\n5. Pastki jadvalga qiyaliklar va o'yma/ko'tarma balandliklarini yozing.\n\n💡 Profil to'g'ri chizilsa, o'yma-ko'tarma hajmi ham to'g'ri chiqadi.",
"#AutoCAD #loyihalash #tajriba"))

add("2026-12-03 19:00", "text", "GOST 9128-2013", text=txt(
"📘 GOST 9128-2013 «Asfaltbeton aralashmalari, yo'l va aerodrom asfaltbetoni»\n\nIchida: aralashmalar turlari va markalari, tarkibi, fizik-mexanik ko'rsatkichlari, qabul qilish qoidalari.\n\nKimga kerak: laboratoriya, AB zavodi, texnik nazorat.\n\n📎 Rasmiy PDF — pastda 👇",
"#normativ #GOST #asfaltbeton"))

add("2026-12-03 22:00", "text", "Huajiang Grand Canyon ko'prigi, Xitoy", text=txt(
"🌉 Huajiang Grand Canyon ko'prigi, Xitoy\n\nDaryo ustidan 625 metr balandlikda — dunyodagi eng baland ko'prik. 2025-yil sentabrda ochilgan, uzunligi 2890 m, markaziy oralig'i 1420 m.\n\n💡 Kanyonni aylanib o'tish ilgari qariyb 2 soat olardi — endi 2 daqiqa. Oldingi rekordchi — 565 m lik Beypanszyan ko'prigi — endi ikkinchi o'rinda, u ham Guychjou provinsiyasida.",
"#dunyo_yollari #koprik"))

add("2026-12-04 13:00", "text", "Geosetka (video)", text=txt(
"🕸 Geosetka nima va nima uchun kerak?\n\nGeosetka — polimer yoki shisha toladan to'qilgan mustahkam to'r. Yo'l qatlamlari orasiga yotqiziladi.\n\n✅ Aks etgan yoriqlarni sekinlashtiradi — eski qoplama ustidan yangi asfalt yotqizilganda pastdagi yoriqlar yuqoriga chiqmaydi.\n✅ Chaqiq tosh asosni mustahkamlaydi — toshlar to'r katakchalarida qisiladi, yuk kengroq maydonga tarqaladi.\n✅ Bo'sh gruntlarda asos qalinligini kamaytirish imkonini beradi.\n\n⚠️ To'g'ri turi tanlanishi va qatlamlar orasida yaxshi yopishtirilishi kerak — aks holda qatlamlar ajralib ketadi.\n\n💬 Sizning obyektingizda geosetka ishlatilganmi? Izohda yozing 👇",
"#bilim #geosetka"))

add("2026-12-04 19:00", "text", "Juma testi: 5 savol (video)", text=txt(
"🧠 Juma testi — 5 savol!\n\nHar bir savolga 6 soniya. Videoni ko'ring, javobni ekranda ko'rsatilguncha toping.\n\nSavollar shu haftadagi postlardan: bitum markalari, ShNQ, nivelir, karyer yo'li va tunnellar.\n\n💬 Nechta to'g'ri topdingiz? Natijangizni izohda yozing. Savollaringiz bo'lsa — ularni ham yozing, keyingi hafta javob beraman 👇",
"#test #savol_javob"))

add("2026-12-04 22:00", "text", "Yangilik: A380 Qoraqalpog'istonda yangilanmoqda (video)", text=txt(
"📰 Qoraqalpog'istonda A380 magistrali yangilanmoqda\n\n▪️ Osiyo taraqqiyot banki loyihasi doirasida A380 ning Qo'ng'irot tumanidan Qozog'iston chegarasigacha bo'lgan 240 km qismi rekonstruksiya qilinmoqda.\n▪️ Beruniy — Qorao'zak oralig'idagi 25 km ham yangilanmoqda.\n▪️ Ishlar 2027-yilda yakunlanishi kutilmoqda.\n\nEslatma: sentabrda Prezidentimiz ishtirokida A380 ning To'rtko'l, Ellikqal'a va Beruniy tumanlaridan o'tuvchi 92 km qismida qurilish boshlangan edi.\n\nA380 «G'uzor — Buxoro — Nukus — Beyneu» — CAREC xalqaro transport yo'lagining qismi.\n\nManba: Gazeta.uz (20.11.2026), UzA\n\n💬 A380 dan tez-tez foydalanasizmi? Izohda yozing 👇",
"#yangilik #A380 #Qoraqalpogiston"))

add("2026-12-05 13:00", "text", "Kon yo'llarida chang bilan kurash", text=txt(
"💨 Kon yo'llarida chang bilan qanday kurashiladi?\n\nChang — faqat noqulaylik emas: ko'rinish yomonlashadi, avariya xavfi oshadi, texnika filtrlari tez ishdan chiqadi.\n\n▪️ Suv sepish — eng oddiy usul, lekin issiq kunda ta'siri bir-ikki soatgina.\n▪️ Maxsus qo'shimchalar (tuz eritmalari, polimerlar) — qimmatroq, lekin ta'siri bir necha hafta.\n▪️ To'g'ri qoplama — mayda fraksiyasi kam chaqiq tosh kamroq chang beradi.\n\nSizning ob'ektingizda qaysi usul ishlatiladi? Izohda yozing 👇",
"#tajriba #karyer_yollari"))

add("2026-12-05 19:00", "text", "GOST 8267-93", text=txt(
"📘 GOST 8267-93 «Qurilish ishlari uchun zich tog' jinslaridan olingan chaqiq tosh va shag'al»\n\nIchida: fraksiyalar, mustahkamlik markasi, yassi donalar miqdori, sinov va qabul qilish talablari.\n\nKimga kerak: karyer, laboratoriya, ta'minotchilar, texnik nazorat.\n\n📎 Rasmiy PDF — pastda 👇",
"#normativ #GOST #chaqiq_tosh"))

add("2026-12-05 22:00", "text", "Lerdal tunneli", text=txt(
"🚇 Lerdal tunneli, Norvegiya\n\n24,5 km — dunyodagi eng uzun avtomobil tunneli. 2000-yilda ochilgan.\n\n💡 Haydovchi charchamasligi uchun tunnel ichida ko'k va sariq nur bilan yoritilgan 3 ta katta «g'or» qilingan — har 6 km da bittadan.",
"#dunyo_yollari #tunnel"))

add("2026-12-06 13:00", "text", "Bugun 19:00 da 10 ta test — e'lon", text=txt(
"🧠 Bugun soat 19:00 da — yana 10 ta test!\n\nMavzular: asfaltbeton turlari, geosetka, drenaj, chaqiq tosh fraksiyasi, karyer yo'llari va dunyo rekordlari.\n\nO'tgan haftadagi testda necha ball oldingiz? Izohda yozing 👇",
"#test #yakshanba"))

add("2026-12-06 21:00", "poll", "Haftaning eng foydali posti",
    question="📊 Bu haftaning eng foydali posti qaysi bo'ldi?",
    options=["Yo'l qatlamlari", "Karyer yo'llari", "Asfaltbeton turlari", "Geosetka", "Normativ hujjatlar"])

# ---------------- Yakshanba 19:00 — 10 ta test ----------------
Q1 = [
 ("Yo'l to'shamasining eng ustki qatlami qanday ataladi?", ["Asos", "Qoplama", "Yo'l poyi", "Qo'shimcha qatlam"], 1,
  "Qoplama g'ildirak yukini bevosita qabul qiladi va suvni pastga o'tkazmaydi."),
 ("Asfaltbetonda toshlarni bir-biriga bog'lovchi material nima?", ["Sement", "Bitum", "Ohak", "Gips"], 1,
  "Asfaltbetonda bog'lovchi — neft bitumi. Sement esa sement-beton qoplamada ishlatiladi."),
 ("Yo'lning ko'ndalang qiyaligi nima uchun kerak?", ["Suvni yo'ldan oqizish uchun", "Tezlikni kamaytirish uchun", "Chiroyli ko'rinishi uchun", "Shovqinni kamaytirish uchun"], 0,
  "Ko'ndalang qiyalik yomg'ir suvini qoplamadan chetga oqizadi — suv yo'lning asosiy dushmani."),
 ("Yo'l poyi va asosni zichlash uchun asosan qaysi texnika ishlatiladi?", ["Ekskavator", "Katok", "Avtokran", "Betonaralashtirgich"], 1,
  "Katoklar (vibratsion, g'ildirakli, pnevmatik) gruntni va asosni qatlamma-qatlam zichlaydi."),
 ("Avtogreyderning asosiy vazifasi nima?", ["Gruntni tekislash va profillash", "Asfalt yotqizish", "Grunt tashish", "Bitum isitish"], 0,
  "Greyder pichog'i bilan grunt va chaqiq toshni tekislaydi, qiyaliklarni shakllantiradi."),
 ("Asfaltbeton aralashmasini yo'lga yotqizuvchi mashina nima deb ataladi?", ["Asfaltyotqizgich (finisher)", "Yo'l frezasi", "Skreper", "Gudronator"], 0,
  "Finisher aralashmani bir tekis yoyadi va dastlabki zichlaydi. Gudronator esa bitum sepadi."),
 ("Eski asfaltni qirqib olish uchun qaysi mashina ishlatiladi?", ["Finisher", "Yo'l frezasi", "Katok", "Avtogreyder"], 1,
  "Freza eski qoplamani kerakli chuqurlikda qirqadi; olingan material qayta ishlatilishi mumkin."),
 ("Trassada bitta piket (PK) odatda necha metrga teng?", ["10 m", "50 m", "100 m", "1000 m"], 2,
  "Piketlar har 100 metrda qo'yiladi: PK 5 — trassa boshidan 500 m."),
 ("Bo'ylama profilda «qizil chiziq» nimani ko'rsatadi?", ["Yer yuzasini", "Loyiha chizig'ini", "Grunt suvi sathini", "Elektr kabelini"], 1,
  "Qizil chiziq — loyihaviy belgi (yo'l qanday balandlikda bo'lishi); qora chiziq — mavjud yer yuzasi."),
 ("Qaysi mashina bitumni yo'l yuzasiga sepadi?", ["Gudronator (avtogudronator)", "Skreper", "Finisher", "Ekskavator"], 0,
  "Gudronator qatlamlar yaxshi yopishishi uchun bitum yoki emulsiya sepadi."),
]
Q2 = [
 ("GOST 9128 bo'yicha qaysi asfaltbeton turida chaqiq tosh eng ko'p?", ["A", "B", "V", "G"], 0,
  "A turida chaqiq tosh 50–60%, B da 40–50%, V da 30–40%; G va D — qumli aralashmalar."),
 ("Geosetkaning asosiy vazifasi nima?", ["Qatlamlarni armaturalash va yoriqni sekinlashtirish", "Yo'lga rang berish", "Suvni isitish", "Shovqinni yutish"], 0,
  "Geosetka qatlamlarni mustahkamlaydi va eski yoriqlarning yangi qoplamaga o'tishini sekinlashtiradi."),
 ("Dunyodagi eng uzun avtomobil tunneli — Lerdal (Norvegiya) uzunligi qancha?", ["~11 km", "~16 km", "~24,5 km", "~57 km"], 2,
  "Lerdal tunneli 24,5 km. 57 km — Gotard bazaviy tunneli, lekin u temir yo'l tunneli."),
 ("Daryo ustidan balandligi bo'yicha dunyodagi eng baland ko'prik qaysi?", ["Millo viadugi", "Huajiang Grand Canyon ko'prigi", "Golden Geyt", "Akashi-Kaykyo"], 1,
  "Xitoydagi Huajiang ko'prigi daryodan 625 m balandda, 2025-yilda ochilgan. Oldingi rekordchi — Beypanszyan (565 m)."),
 ("Suv yo'l asosiga kirib qolsa nima bo'ladi?", ["Asos yumshaydi va chuqurlar paydo bo'ladi", "Yo'l mustahkamlanadi", "Hech narsa bo'lmaydi", "Asfalt qattiqlashadi"], 0,
  "Ho'l asos yukni ko'tara olmaydi: qoplama egiladi, yoriladi, keyin chuqur hosil bo'ladi."),
 ("Qum qo'shimcha qatlamining asosiy xususiyati nima?", ["Suvni yaxshi o'tkazishi (filtratsiya)", "Rangi", "Issiqni saqlashi", "Yopishqoqligi"], 0,
  "Qumli qatlam suvni yig'ib chiqaradi va muzlash-erishdan himoya qiladi."),
 ("Chaqiq tosh fraksiyasi nimani bildiradi?", ["Donalar o'lchami oralig'ini", "Tosh rangini", "Tosh narxini", "Qazib olingan yilni"], 0,
  "Masalan, 5–20 mm fraksiya — donalari 5 mm dan 20 mm gacha bo'lgan chaqiq tosh."),
 ("Karyer yo'lidagi xavfsizlik uyumi (berma) balandligi odatda qanday belgilanadi?", ["Eng katta g'ildirak diametrining kamida yarmicha", "10 sm", "Haydovchi bo'yi bilan teng", "Belgilanmaydi"], 0,
  "Berma samosvalni to'xtatishi uchun g'ildirak diametrining kamida yarmicha balandlikda qilinadi."),
 ("Qattiq sovuqda asfaltbetonga nima bo'ladi?", ["Mo'rt bo'lib, yoriladi", "Yumshab eriydi", "Rangi o'zgaradi", "Hech narsa bo'lmaydi"], 0,
  "Sovuqda bitum qattiq va mo'rt bo'ladi, qoplama qisqarib ko'ndalang yoriqlar paydo bo'ladi."),
 ("Issiq kunlarda asfaltda iz (koleya) paydo bo'lishining asosiy sababi?", ["Bitum yumshab, aralashma og'ir yuk ostida siljiydi", "Qor erishi", "Shamol", "Tuz sepilgani"], 0,
  "Yozda bitum yumshaydi va og'ir mashinalar g'ildiragi ostida aralashma siljib, iz hosil qiladi."),
]
for date, qs in (("2026-11-29", Q1), ("2026-12-06", Q2)):
    for n, (q, o, a, e) in enumerate(qs, 1):
        add(f"{date} 19:00", "quiz", f"Yakshanba testi {n}/10", suffix=f"q{n:02d}",
            question=f"🧠 Test {n}/10\n\n{q}", options=o, correct=a, explanation=e)

# ---------------- 2–4-haftalar ----------------
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import weeks_2_4
weeks_2_4.register(add, txt)
for date, qs in weeks_2_4.QUIZZES.items():
    for n, (q, o, a, e) in enumerate(qs, 1):
        add(f"{date} 19:00", "quiz", f"Yakshanba testi {n}/10", suffix=f"q{n:02d}",
            question=f"🧠 Test {n}/10\n\n{q}", options=o, correct=a, explanation=e)

# ---------------- kunlik 10 ta test ----------------
import daily_tests
for date, qs in daily_tests.all_days().items():
    import datetime as _dt
    wd = _dt.date.fromisoformat(date).weekday()
    hm = "19:00" if wd in (0, 6) else "20:00"     # dushanba va yakshanba 19:00, qolgan kunlar 20:00
    if date == "2026-12-21":
        hm = "20:00"   # shu kuni 19:00 da "Test: yo'l toifasi" bor
    for n, (q, o, a, e) in enumerate(qs, 1):
        add(f"{date} {hm}", "quiz", f"Kunlik test {n}/10", suffix=f"t{n:02d}",
            question=f"🧠 Test {n}/10\n\n{q}", options=o, correct=a, explanation=e)
        assert len(e) <= 200 and all(len(x) <= 100 for x in o), (date, n)

ids = [p["id"] for p in P]
assert len(ids) == len(set(ids))
for p in P:
    if p["kind"] == "text":
        assert len(p["text"]) <= 4096, p["id"]
for p in P:
    if p["kind"] in ("poll", "quiz"):
        assert len(p["question"]) <= 300, p["id"]
        assert 2 <= len(p["options"]) <= 10 and all(len(o) <= 100 for o in p["options"]), p["id"]
        if p["kind"] == "quiz":
            assert len(p.get("explanation", "")) <= 200, (p["id"], len(p["explanation"]))
json.dump(P, open(__import__("os").path.join(__import__("os").path.dirname(__file__), "posts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(P), "post;", sum(p["ready"] for p in P), "tayyor")
