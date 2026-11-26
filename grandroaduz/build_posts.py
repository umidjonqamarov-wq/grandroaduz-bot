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

add("2026-11-26 19:00", "text", "Amaldagi ShNQ: yo'l va ko'priklar (PDF)", html=True, text=txt(
"<b>📘 Yo'l va ko'priklar: AMALDAGI ShNQ lar</b>\n\n"
"Loyihada eski tahrirga tayanish — ekspertizadan qaytishning eng oson yo'li. "
"Qurilish vazirligi ro'yxatidagi joriy tahrirlar:\n\n"
"1️⃣ <b>ShNQ 2.05.02-23</b> — Avtomobil yo'llari. Loyihalash talablari\n"
"<i>   Ro'yxatda eski ShNQ 2.05.02-07 o'rnida turadi</i>\n\n"
"2️⃣ <b>ShNQ 2.05.03-22</b> — Ko'priklar va quvurlar\n"
"<i>   + 23.01.2024 dagi qo'shimchalar</i>\n\n"
"3️⃣ <b>ShNQ 3.06.07-23</b> — Ko'priklar va quvurlar. Tekshirish, sinash va diagnostika\n\n"
"📎 <b>Yuklab olish (rasmiy PDF):</b>\n"
"▪️ <a href=\"https://mc.uz/uploads/mcuz_7943453353296.pdf\">ShNQ 2.05.02-23</a>\n"
"▪️ <a href=\"https://mc.uz/uploads/mcuz_4531441987359.pdf\">ShNQ 2.05.03-22</a> · <a href=\"https://mc.uz/uploads/mcuz_3178750932321.pdf\">2024 qo'shimcha</a>\n"
"▪️ <a href=\"https://mc.uz/uploads/mcuz_91857022384671.pdf\">ShNQ 3.06.07-23</a>\n"
"To'liq ro'yxat: <a href=\"https://gov.uz/oz/mc/pages/shaharsozlik-normalari-va-qoidalari\">Qurilish vazirligi sahifasi</a>\n\n"
"🔖 Saqlab qo'ying — kerak bo'lganda qidirib yurmaysiz.",
"#normativ #ShNQ #yol_loyihalash"),
docs=[
 dict(url="https://mc.uz/uploads/mcuz_7943453353296.pdf", name="ShNQ_2.05.02-23_Avtomobil_yollari.pdf", caption="ShNQ 2.05.02-23 — Avtomobil yo'llari. Loyihalash talablari"),
 dict(url="https://mc.uz/uploads/mcuz_4531441987359.pdf", name="ShNQ_2.05.03-22_Kopriklar_va_quvurlar.pdf", caption="ShNQ 2.05.03-22 — Ko'priklar va quvurlar"),
 dict(url="https://mc.uz/uploads/mcuz_3178750932321.pdf", name="ShNQ_2.05.03-22_qoshimcha_2024.pdf", caption="ShNQ 2.05.03-22 ga qo'shimcha (23.01.2024)"),
 dict(url="https://mc.uz/uploads/mcuz_91857022384671.pdf", name="ShNQ_3.06.07-23_Kopriklar_tekshirish.pdf", caption="ShNQ 3.06.07-23 — Ko'priklar: tekshirish, sinash va diagnostika"),
])

add("2026-11-26 22:00", "text", "Asfalt: issiqlik bilan poyga (video)", text=txt(
"🔥 Asfalt: issiqlik bilan poyga\n\nAsfalt yotqizilgan paytdan ortga sanoq boshlanadi:\n\n🌡 140–160°C — yotqizish harorati\n🧊 ≈80°C — bitum qotadi, katok endi zichlay olmaydi\n⏱ Yupqa qatlamda bu oyna ba'zan 10 daqiqadan ham qisqa\n📉 Havo bo'shlig'i +1% (7% dan yuqori) — yo'l umri taxminan −10%\n♻️ AQShda qirib olingan asfaltning 94% yangi yo'lga qaytadi\n\nManbalar: TxDOT, NCAT, NAPA\n\nSizning obyektingizda zichlik qanday tekshiriladi — yadro zichlik o'lchagich, keren yoki boshqa usul? Izohda yozing 👇",
"#asfalt #zichlash #yol_qurilishi"))

add("2026-11-27 13:00", "text", "Avtomobil yo'li qanday loyihalanadi: 6 bosqich", text=txt(
"📐 Avtomobil yo'li qanday loyihalanadi? 6 bosqich\n\n1️⃣ Izlanishlar — geodezik s'yomka, geologiya, gidrologiya.\n2️⃣ Trassa tanlash — bir nechta variant, eng arzon va xavfsizi tanlanadi.\n3️⃣ Plan — to'g'ri qismlar, egri chiziqlar va radiuslar.\n4️⃣ Bo'ylama profil — yo'lning balandligi, qiyaliklar, kesma va to'kmalar.\n5️⃣ Ko'ndalang kesimlar — harakat qismi, yo'l yoqasi, ariqlar, qatlamlar.\n6️⃣ Smeta va ekspertiza — hajmlar, narx va davlat ekspertizasidan o'tkazish.\n\nKeyingi postlarda har bir bosqichni alohida ochamiz.",
"#bilim #loyihalash"))

add("2026-11-27 19:00", "poll", "So'rovnoma: siz sohada kimsiz?",
    question="👷 Kanal a'zolari bilan tanishamiz! Siz yo'l sohasida kimsiz?",
    options=["Loyihachi", "Quruvchi / prorab", "Texnik nazorat / laboratoriya", "Kon / karyer sohasi", "Talaba", "Boshqa"])

add("2026-11-27 22:00", "text", "Yangilik: 2026-yilda yo'llarga 442 mln dollar", text=txt(
"📰 2026-yilda yo'l infratuzilmasiga 442 mln dollar yo'naltirilmoqda\n\nAvtomobil yo'llari qo'mitasi ma'lumotiga ko'ra, 2026-yilda 200 km avtomobil yo'lini qurish va rekonstruksiya qilish rejalashtirilgan. Yanvar–sentabrda 9 ta loyiha doirasida 110 km yo'l rekonstruksiya qilingan, bajarilgan ishlar qiymati 214,3 mln dollar.\n\n💬 Mutaxassis fikri: yiliga 200 km — katta hajm. Endi asosiy savol sifat: qatlamlar zichligi va drenajga qanchalik e'tibor berilsa, yo'l shuncha uzoq xizmat qiladi.\n\nManba: uz.kursiv.media",
"#yangilik #yol_qurilishi"))

add("2026-11-28 13:00", "text", "Nivelir bilan ishlashda 5 ta xato", text=txt(
"📏 Geodeziyachi daftaridan: nivelir bilan ishlashda 5 ta keng tarqalgan xato\n\n1️⃣ Asbobni tekshirmaslik — i-burchak xatosi butun yo'nalishni buzadi.\n2️⃣ Reyka tik turmaydi — og'ishi hisobni oshirib yuboradi.\n3️⃣ Orqa va old nuqtalargacha masofa teng emas.\n4️⃣ Yo'lni yopmaslik — nevyazkani tekshirmay ishni tugatish.\n5️⃣ Daftarga shoshib yozish — bitta raqam xatosi kesma-to'kma hajmini o'zgartiradi.\n\nSiz qaysi xatoga ko'p duch kelgansiz? 👇",
"#tajriba #geodeziya"))

add("2026-11-28 19:00", "text", "ShNQ, QMQ, GOST, SP — farqi nima?", text=txt(
"📘 ShNQ, QMQ, GOST, SP — farqi nima?\n\n▪️ ShNQ — Shaharsozlik normalari va qoidalari. O'zbekistonda loyihalash va qurilishning asosiy talablari.\n▪️ QMQ — Qurilish me'yorlari va qoidalari. Oldingi O'zbekiston normalari, ko'pi ShNQ bilan almashtirilgan.\n▪️ GOST — davlatlararo standart: materiallar, mahsulotlar va sinov usullari.\n▪️ O'z DSt — O'zbekiston davlat standarti.\n▪️ SP — Rossiyaning qoidalar to'plami (yangilangan SNiP). Taqqoslash uchun foydali.\n\n💡 Qoida: loyihalashda — ShNQ, material sifatida — GOST.",
"#normativ #bilim"))

add("2026-11-28 22:00", "text", "Eng uzun avtomobil tunnellari TOP-3", text=txt(
"🚇 Dunyodagi eng uzun avtomobil tunnellari — TOP-3\n\n🥇 Lerdal, Norvegiya — 24,5 km\n🥈 Yamate, Yaponiya (Tokio) — 18,2 km\n🥉 Chjongnanshan, Xitoy — 18 km\n\n💡 Lerdal tunnelida haydovchi charchamasligi uchun har 6 km da ko'k nur bilan yoritilgan katta «g'or» qilingan.",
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

add("2026-12-01 13:00", "text", "Karyer yo'li oddiy yo'ldan nimasi bilan farq qiladi", text=txt(
"⛏ Karyer yo'li oddiy avtomobil yo'lidan nimasi bilan farq qiladi?\n\nKon yo'llarida 90–200 tonnalik samosvallar yuradi, shuning uchun qoidalar boshqacha:\n▪️ Kenglik — ikki tomonlama harakat uchun eng katta samosval kengligining taxminan 3,5 barobari.\n▪️ Qiyalik — uzoq ko'tarilishda odatda 8–10% dan oshirilmaydi, aks holda dvigatel va tormoz tez ishdan chiqadi.\n▪️ Xavfsizlik uyumi (berma) — yo'l chetida, balandligi kamida g'ildirak diametrining yarmicha.\n▪️ Qoplama — asfalt kam, asosan zichlangan chaqiq tosh; doimiy greyder va suv sepish kerak.\n\nKonda ishlagan tajribamdan: yo'l holati yoqilg'i sarfi va shina xarajatiga to'g'ridan-to'g'ri ta'sir qiladi. Bu haqda alohida post qilaman.",
"#tajriba #karyer_yollari #kon"))

add("2026-12-01 19:00", "text", "ShNQ 2.05.02-23", text=txt(
"📘 ShNQ 2.05.02-23 «Avtomobil yo'llari»\n\nO'zbekistonda avtomobil yo'llarini loyihalashning asosiy normativ hujjati.\n\nIchida: yo'l toifalari, hisobiy tezliklar, harakat qismi va yo'l yoqasi kengliklari, bo'ylama qiyaliklar, egri radiuslari, kesishmalar.\n\nKimga kerak: loyihachilar, texnik nazorat, talabalar.\n\n📎 Rasmiy PDF — pastda 👇",
"#normativ #ShNQ #loyihalash"), docs=[dict(url="https://mc.uz/uploads/mcuz_7943453353296.pdf", name="ShNQ_2.05.02-23_Avtomobil_yollari.pdf", caption="ShNQ 2.05.02-23 — Avtomobil yo'llari. Loyihalash talablari")])

add("2026-12-01 22:00", "text", "Millo viadugi", text=txt(
"🌉 Millo viadugi, Fransiya\n\nDunyodagi eng baland ko'priklardan biri: piloni uchi bilan 343 metr — Eyfel minorasidan ham baland. Uzunligi qariyb 2,5 km, 2004-yilda ochilgan.\n\n💡 Qiziq fakt: oraliq qurilmalar qirg'oqda yig'ilib, tayanchlar ustiga gidravlik qurilmalar bilan surib o'tkazilgan.",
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
"🖥 AutoCAD'da yo'lning bo'ylama profilini 5 qadamda chizish\n\n1. Trassa bo'ylab piketlarni belgilang (har 100 m — PK).\n2. Har piketda yer belgisini (otmetka) yozib oling.\n3. Masshtabni tanlang: gorizontal 1:5000, vertikal 1:500.\n4. Avval yer chizig'ini, keyin loyiha chizig'ini (qizil chiziq) torting.\n5. Pastki jadvalga qiyaliklar va kesma/to'kma balandliklarini yozing.\n\n💡 Profil to'g'ri chizilsa, kesma-to'kma hajmi ham to'g'ri chiqadi.",
"#AutoCAD #loyihalash #tajriba"))

add("2026-12-03 19:00", "text", "GOST 9128-2013", text=txt(
"📘 GOST 9128-2013 «Asfaltbeton aralashmalari, yo'l va aerodrom asfaltbetoni»\n\nIchida: aralashmalar turlari va markalari, tarkibi, fizik-mexanik ko'rsatkichlari, qabul qilish qoidalari.\n\nKimga kerak: laboratoriya, AB zavodi, texnik nazorat.\n\n📎 Rasmiy PDF — pastda 👇",
"#normativ #GOST #asfaltbeton"))

add("2026-12-03 22:00", "text", "Huajiang Grand Canyon ko'prigi, Xitoy", text=txt(
"🌉 Huajiang Grand Canyon ko'prigi, Xitoy\n\nDaryo ustidan 625 metr balandlikda — dunyodagi eng baland ko'prik. 2025-yil sentabrda ochilgan, uzunligi 2890 m, markaziy oralig'i 1420 m.\n\n💡 Kanyonni aylanib o'tish ilgari qariyb 2 soat olardi — endi 2 daqiqa. Oldingi rekordchi — 565 m lik Beypanszyan ko'prigi — endi ikkinchi o'rinda, u ham Guychjou provinsiyasida.",
"#dunyo_yollari #koprik"))

add("2026-12-04 13:00", "text", "Geosetka", text=txt(
"🕸 Geosetka nima va nima uchun kerak?\n\nGeosetka — polimer yoki shisha toladan qilingan to'r. Yo'l qatlamlari orasiga yotqiziladi.\n\n✅ Asfaltda yoriqlar paydo bo'lishini sekinlashtiradi (ayniqsa eski qoplama ustidan yangisi yotqizilganda).\n✅ Chaqiq tosh asosini «ushlab turadi», yon tomonga siljishini kamaytiradi.\n✅ Bo'sh gruntlarda asos qalinligini kamaytirish imkonini beradi.\n\n📎 Geosetka bo'yicha batafsil ko'rsatma kanalda bor — 29-may postini qarang.",
"#bilim #geosetka"))

add("2026-12-04 19:00", "text", "Savol-javob kuni", text=txt(
"💬 Savol-javob kuni!\n\nYo'l loyihalash, qurilish yoki normativ hujjatlar bo'yicha savolingiz bormi? Izohlarda yozing — eng qiziq savollarga keyingi hafta alohida post bilan javob beraman.",
"#savol_javob"))

add("2026-12-04 22:00", "text", "Yangilik: Qoraqalpog'istonda yo'llar yangilanmoqda", text=txt(
"📰 Qoraqalpog'istonda yo'l va ko'priklar rekonstruksiya qilinmoqda\n\nAvtomobil yo'llari qo'mitasi ma'lumotiga ko'ra, ishlar boshlangan obyektlar:\n▪️ A380 «G'uzor–Buxoro–Nukus–Beyneu» yo'lining 698–723-km oralig'i\n▪️ 4R176 «Nukus–Chimboy–Taxtako'pir» yo'lining 5 km qismi\n▪️ A380 yo'lining 787-km dagi yo'l o'tkazgich\n▪️ D231 «Qo'ng'irot–Mo'ynoq» yo'lidagi ko'prik\n\nLoyihalar Osiyo banklari ishtirokida amalga oshirilmoqda.\n\nManba: uza.uz",
"#yangilik #Qoraqalpogiston #koprik"))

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
