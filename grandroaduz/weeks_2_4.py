# 2–4-haftalar (07.12–27.12) postlari. build_posts.py ichidan chaqiriladi: register(add, txt)

def tease(n_week, topics):
    return ("🧠 Bugun soat 19:00 da — 10 ta test!\n\nMavzular: " + topics +
            "\n\nO'tgan haftadagi testda necha ball oldingiz? Izohda yozing 👇")

NEWS_SRC = "Manba: "

def register(add, txt):
    T = lambda at, kind, title, body, tags, **kw: add(at, kind, title, text=txt(body, tags), **kw) if kind == "text" else None

    # ================= 2-hafta =================
    T("2026-12-07 14:30", "text", "Yo'l poyi va zichlash koeffitsienti (video)",
      "🏗 Yo'l poyi va zichlash koeffitsienti\n\nYo'l poyi — butun yo'l konstruksiyasi turadigan grunt asos. U yaxshi zichlanmasa, yillar o'tib yo'l cho'kadi va yoriladi.\n\n📐 Zichlash koeffitsienti: Ky = gruntning joydagi quruq zichligi ÷ laboratoriyada standart zichlashda olingan maksimal zichlik.\nMisol: 1 750 ÷ 1 800 kg/m³ = 0,97.\n\n▪️ Yuqori qatlamlarda talab yuqoriroq (odatda 0,98–1,0), pastki qatlamlarda pastroq (taxminan 0,95). Aniq qiymat yo'l toifasi va normativ jadvalidan olinadi.\n▪️ Grunt qatlamma-qatlam (20–30 sm) yotqiziladi va katok bilan zichlanadi.\n\n💡 Quruq grunt ham, juda ho'l grunt ham yaxshi zichlanmaydi — eng yuqori zichlik optimal namlikda olinadi.\n\n💬 Obyektda zichlikni qanday tekshirasiz? Izohda yozing 👇",
      "#bilim #yol_poyi #zichlash")
    T("2026-12-07 18:58", "text", "Dushanba testi: zichlash (video)",
      "🧠 Dushanba testi — 5 savol!\n\nBugungi «Yo'l poyi va zichlash» postidan. Har savolga 6 soniya — javobni ekranda ko'rsatilguncha toping.\n\n👇 Pastda yana bitta savol — o'zingiz javob bering!\n💬 Nechta to'g'ri topdingiz? Izohda yozing.",
      "#test #zichlash")
    add("2026-12-07 19:00", "quiz", "Test: zichlash koeffitsienti",
        question="🧠 Zichlash koeffitsienti (Ky) qanday aniqlanadi?",
        options=["Gruntning joydagi quruq zichligi ÷ maksimal standart zichlik", "Grunt og'irligi ÷ hajmi", "Katok o'tishlari soni", "Namlik ÷ zichlik"], correct=0,
        explanation="Ky — joydagi quruq zichlikning laboratoriyada standart zichlashda olingan maksimal zichlikka nisbati.")
    T("2026-12-07 22:00", "text", "Yangilik: yo'l xo'jaligida yangi ilmiy-amaliyot markazi (video)",
      "📰 Yo'l xo'jaligida yangi ilmiy-amaliyot markazi\n\nPrezidentimiz 27-noyabr kuni Avtomobil yo'llari qo'mitasining ilmiy-amaliyot markaziga tashrif buyurdi.\n\n▪️ Maydoni 2,7 gektar, 80 ta doimiy ish o'rni.\n▪️ O'quv poligonida I–V texnik toifadagi yo'llar, sement-beton, issiq va sovuq asfaltbeton, shag'al va chaqiq tosh qoplamalar haqiqiy o'lchamlarda — jami 75 turdagi yo'l elementi.\n▪️ 9 nafar operator A-373 yo'lining Qamchiq dovoni orqali o'tuvchi 100 km qismini real vaqtda kuzatmoqda.\n▪️ 15 nafar olim va 5 nafar izlanuvchi ilmiy ish olib bormoqda.\n\nShu yerda investorlar bilan uchrashuv ham bo'ldi: loyihalar tayyor texnik-iqtisodiy asoslari bilan taqdim etiladi, investorlar yo'l bo'yida savdo va servis obyektlarini tashkil etish huquqiga ega bo'ladi.\n\nManba: president.uz, daryo.uz, spot.uz (27.11.2026)\n\n💬 Bunday poligonda amaliyot o'tashni xohlarmidingiz? Izohda yozing 👇",
      "#yangilik #yol_xojaligi")

    T("2026-12-08 13:00", "text", "Karyer yo'lida qiyalik va burilishlar",
      "⛏ Karyer yo'lida qiyalik va burilishlar: nima uchun muhim?\n\n▪️ Qiyalik qarshiligi: har 1% qiyalik har tonna og'irlikka taxminan 10 kg qo'shimcha qarshilik beradi. 150 tonnalik yuklangan samosval uchun 8% qiyalik — 12 tonna qo'shimcha «yuk».\n▪️ Shuning uchun yuklangan samosval iloji boricha pastga yoki tekis yo'ldan yurishi, bo'sh samosval esa ko'tarilishi kerak.\n▪️ Burilishlarda yo'l kengaytiriladi — samosval orqa g'ildiraklari ichkariga «kesib» o'tadi.\n▪️ Keskin burilish + tik qiyalik = eng xavfli joy. Ularni birlashtirmaslik kerak.\n\nSizning karyeringizda eng tik qiyalik necha foiz? 👇",
      "#tajriba #karyer_yollari")
    T("2026-12-08 19:00", "text", "ShNQ 2.05.03-22 Ko'priklar va quvurlar",
      "📘 ShNQ 2.05.03-22 «Ko'priklar va quvurlar»\n\nKo'priklar, yo'l o'tkazgichlar va suv o'tkazuvchi quvurlarni loyihalash bo'yicha asosiy normativ.\n\nIchida: vaqtinchalik yuklar (avtomobil va poyezd), gabaritlar, materiallar (beton, po'lat, yog'och), hisob talablari va konstruktiv qoidalar.\n\nKimga kerak: ko'prik loyihachilari, texnik nazorat, ekspertiza.\n\n👉 Saytimizda: https://avtomobil-yollari.github.io/#/kutubxona/shnq-2-05-03-22",
      "#normativ #ShNQ #koprik")
    T("2026-12-08 22:00", "text", "Gonkong–Chjuxay–Makao ko'prigi",
      "🌉 Gonkong–Chjuxay–Makao ko'prigi, Xitoy\n\nDengiz ustidan o'tgan 55 km lik majmua: ko'priklar, 2 ta sun'iy orol va dengiz ostidagi taxminan 6,7 km lik tunnel. 2018-yilda ochilgan.\n\n💡 Nima uchun o'rtada tunnel? Kemalar o'tadigan yo'lakni ochiq qoldirish uchun — ko'prik suvga «sho'ng'iydi» va orol orqali tunnelga o'tadi.",
      "#dunyo_yollari #koprik")

    T("2026-12-09 13:00", "text", "Drenaj: suv — yo'lning eng katta dushmani",
      "💧 Suv — yo'lning eng katta dushmani\n\nKo'pchilik chuqurlarning sababi — asfalt emas, suv.\n\n▪️ Ko'ndalang qiyalik (asfaltda odatda 1,5–2%) yomg'ir suvini qoplamadan chetga oqizadi.\n▪️ Ariq va kyuvetlar suvni yo'ldan uzoqlashtiradi.\n▪️ Suv o'tkazuvchi quvurlar suvni yo'l ostidan o'tkazadi.\n▪️ Qumli qo'shimcha qatlam asosdagi suvni chiqaradi.\n\n❗ Suv asosga kirsa — asos yumshaydi, qoplama egiladi, yoriladi, keyin chuqur paydo bo'ladi. Shuning uchun bahor va kuzda chuqurlar ko'payadi.",
      "#bilim #drenaj")
    add("2026-12-09 19:00", "poll", "So'rovnoma: hududingizdagi muammo",
        question="📊 Sizning hududingizda yo'llarning eng katta muammosi nima?",
        options=["Chuqurlar", "Suv to'planishi", "Belgi va chiziqlar yo'q", "Yoritish yo'q", "Tirbandlik"])
    T("2026-12-09 22:00", "text", "Yangilik: 2035-yilgacha strategiya",
      "📰 Bir yil oldin: yo'llarni 2035-yilgacha rivojlantirish strategiyasi topshirildi\n\n2025-yil 9-dekabrda Prezident avtomobil yo'llari sohasidagi ishlar bo'yicha taqdimot bilan tanishib, O'zbekiston avtomobil yo'llarini 2035-yilgacha rivojlantirish strategiyasini ishlab chiqishni topshirgan edi.\n\nShundan beri: birinchi pulli yo'l (Urganch–Xiva) ochildi, Toshkent–Samarqand pulli yo'li qurilishi boshlandi.\n\n💬 Mutaxassis fikri: uzoq muddatli strategiya — loyihachilar va pudratchilar uchun bir necha yillik ish rejasi degani.\n\nManba: president.uz",
      "#yangilik #strategiya")

    T("2026-12-10 13:00", "text", "Geodeziya: trassani joyga ko'chirish",
      "📍 Trassani joyga ko'chirish: geodeziyachi nima qiladi?\n\n1️⃣ Reperlar — balandligi ma'lum, mustahkam nuqtalar. Ish shulardan boshlanadi va ular himoya qilinadi.\n2️⃣ Trassa o'qi — taxeometr bilan loyiha koordinatalari bo'yicha piketlar joyga chiqariladi.\n3️⃣ Egri chiziqlar — boshlanish, o'rta va oxirgi nuqtalari alohida belgilanadi.\n4️⃣ Balandliklar — nivelir bilan har piketda loyiha belgisi qoziqqa yoziladi.\n5️⃣ Nazorat — chiqarilgan nuqtalar boshqa reperdan qayta tekshiriladi.\n\n💡 Eng ko'p xato — reper yo'qolib, «taxminan» joydan davom ettirish.",
      "#tajriba #geodeziya")
    T("2026-12-10 19:00", "text", "GOST 8736-2014 Qurilish qumi",
      "📘 GOST 8736-2014 «Qurilish ishlari uchun qum»\n\nIchida: qumning sinflari va guruhlari, yiriklik moduli (Mk), changsimon va loy zarralari miqdori, sinov va qabul qilish talablari.\n\n💡 Qo'shimcha qatlam uchun qumning suv o'tkazuvchanligi muhim — loy zarralari ko'p bo'lsa, qum suvni o'tkazmay qo'yadi.\n\nKimga kerak: karyer, laboratoriya, ta'minotchilar, texnik nazorat.\n\n👉 Normativlar kutubxonasi: https://avtomobil-yollari.github.io/#/kutubxona",
      "#normativ #GOST #qum")
    T("2026-12-10 22:00", "text", "Atlantika yo'li, Norvegiya",
      "🌊 Atlantika yo'li, Norvegiya\n\nOrollarni bog'lovchi 8,3 km lik yo'l, 8 ta ko'prik. 1989-yilda ochilgan.\n\n💡 Eng mashhuri — Storseysundet ko'prigi: ma'lum burchakdan qaraganda yo'l havoda uzilib qolgandek ko'rinadi. Bo'ron paytida to'lqinlar yo'lga urilib turadi.",
      "#dunyo_yollari #koprik")

    T("2026-12-11 13:00", "text", "Yo'l chiziqlari: turlari va materiallari",
      "〰️ Yo'l chiziqlari (razmetka): asosiy turlari\n\n▪️ 1.1 — uzluksiz chiziq: kesib o'tish taqiqlanadi.\n▪️ 1.5 — uzuq chiziq: polosalarni ajratadi, kesib o'tish mumkin.\n▪️ 1.12 — to'xtash chizig'i (stop-chiziq).\n\nMateriallar:\n🎨 Bo'yoq — arzon, lekin tez o'chadi.\n🔥 Termoplastik — qalinroq va ancha uzoq xizmat qiladi.\n\n💡 Kechasi va yomg'irda chiziq ko'rinishi uchun unga shisha mikrosharchalar sepiladi — ular chiroq nurini qaytaradi.",
      "#bilim #yol_belgilari")
    T("2026-12-11 19:00", "text", "Ob'ektingiz rasmini yuboring",
      "📸 Ob'ektingizni ko'rsating!\n\nHozir qayerda ishlayapsiz? Yo'l, ko'prik, karyer yoki laboratoriya — ish joyingiz rasmini izohlarga tashlang.\n\nEng qiziqlarini yakshanba kuni kanalda e'lon qilamiz 👇",
      "#obunachilar")
    T("2026-12-11 22:00", "text", "Yangilik: yo'llarga xalqaro banklar sarmoyasi",
      "📰 Yo'l loyihalarida xalqaro banklar ishtiroki ortmoqda\n\nAvtomobil yo'llari qo'mitasi ma'lumotiga ko'ra, 2026-yilda sohada 15 ta investitsiya loyihasi amalga oshirilmoqda. Ular Osiyo taraqqiyot banki, Islom taraqqiyot banki, OPEK jamg'armasi va Osiyo infratuzilmaviy investitsiyalar banki ishtirokida.\n\n2026-yilda 200 km yo'lni qurish va rekonstruksiya qilish rejalashtirilgan.\n\n💬 Mutaxassis fikri: xalqaro bank loyihalari odatda qat'iy sifat nazorati va xalqaro texnik nazoratchi bilan amalga oshiriladi — bu mahalliy mutaxassislar uchun ham yaxshi maktab.\n\nManba: uza.uz",
      "#yangilik #investitsiya")

    T("2026-12-12 13:00", "text", "Yo'l holati va yoqilg'i sarfi",
      "⛽ Yomon yo'l — qimmat yo'l\n\nG'ildirak qarshiligi yo'l holatiga bog'liq:\n▪️ Yaxshi tekislangan, zich yo'l — og'irlikning taxminan 2% i\n▪️ Chuqurli, yumshoq yo'l — 5–10% va undan ko'p\n\nMisol: 150 tonnalik yuklangan samosval uchun 2% → 3 t qarshilik, 6% → 9 t. Dvigatel uch baravar ko'p kuch sarflaydi — yoqilg'i, shina va ehtiyot qismlar ham shunga yarasha.\n\n💡 Konda ishlagan tajribamdan: greyder va suv sepishga sarflangan pul yoqilg'i va shinada bir necha barobar bo'lib qaytadi.",
      "#tajriba #karyer_yollari")
    T("2026-12-12 19:00", "text", "GOST 12801-98 Asfaltbeton sinov usullari",
      "📘 GOST 12801-98 «Yo'l va aerodrom qurilishi uchun bitumli materiallar. Sinov usullari»\n\nIchida: namuna olish va tayyorlash, o'rtacha zichlik, suvga to'yinish, siqilishdagi mustahkamlik, suvga chidamlilik va boshqa sinovlar.\n\nKimga kerak: yo'l laboratoriyasi, AB zavodi, texnik nazorat.\n\n👉 Normativlar kutubxonasi: https://avtomobil-yollari.github.io/#/kutubxona",
      "#normativ #GOST #laboratoriya")
    T("2026-12-12 22:00", "text", "Stelvio dovoni, Italiya",
      "🏔 Stelvio dovoni, Italiya\n\nBalandligi 2757 m — Alp tog'laridagi eng baland avtomobil dovonlaridan biri. Shimoliy tomonida 48 ta keskin burilish (serpantin) bor. Yo'l 1820-yillarda qurilgan.\n\n💡 Serpantin — tik tog'da qiyalikni kamaytirishning eng oddiy usuli: yo'l uzunroq, lekin mashina ko'tarila oladi.",
      "#dunyo_yollari #serpantin")

    T("2026-12-13 13:00", "text", "Bugun 19:00 da 10 ta test — e'lon",
      tease(3, "zichlash, drenaj, qishki yo'l, geodeziya va yo'l chiziqlari."), "#test #yakshanba")
    add("2026-12-13 21:00", "poll", "Haftaning eng foydali posti",
        question="📊 Bu haftaning eng foydali posti qaysi bo'ldi?",
        options=["Zichlash koeffitsienti", "Karyer yo'lida qiyalik", "Drenaj", "Trassani joyga ko'chirish", "Yo'l chiziqlari", "Yo'l holati va yoqilg'i"])

    # ================= 3-hafta =================
    T("2026-12-14 13:00", "text", "Qishda yo'l: muz, tuz va qoplama",
      "❄️ Qish yo'lni qanday buzadi?\n\n▪️ Muzlash-erish: suv muzlaganda hajmi taxminan 9% ga ortadi. Yoriqqa kirgan suv har kecha muzlab, yoriqni kengaytiradi.\n▪️ Tuz (NaCl) muzni eritadi, lekin taxminan −10°C dan sovuqda samarasi keskin kamayadi.\n▪️ Qum muzni eritmaydi — faqat ishqalanishni oshiradi.\n▪️ Tuz sement-betonni yemiradi va armaturani zanglatadi.\n\n💡 Shuning uchun kuzda yoriqlarni bitum bilan to'ldirish — bahorgi chuqurlarning eng arzon profilaktikasi.",
      "#bilim #qish")
    add("2026-12-14 19:00", "quiz", "Test: qishki yo'l",
        question="🧠 Suv muzlaganda hajmi taxminan qanchaga ortadi?",
        options=["1%", "9%", "25%", "50%"], correct=1,
        explanation="Muzlaganda suv hajmi ~9% ortadi. Yoriqdagi suv muzlab, yoriqni kengaytiradi — shundan chuqurlar paydo bo'ladi.")
    T("2026-12-14 22:00", "text", "Yangilik: yuk mashinalari va yo'llar",
      "📰 Yuk mashinalari soni 15 yilda 2,5 baravar oshdi\n\nIIV taklif qilgan hukumat qarori loyihasida keltirilishicha, so'nggi 15 yilda yuk avtomobillari soni 146 mingdan 391 mingtaga yetgan. Loyihada umumiy vazni 44 tonnadan ortiq yuk mashinalari va karyer samosvallari uchun alohida davlat raqami joriy etish taklif qilingan.\n\n💬 Mutaxassis fikri: yo'lni eng ko'p yemiradigan narsa — o'qqa tushadigan ortiqcha yuk. Vazn nazorati yo'lning xizmat muddatini to'g'ridan-to'g'ri uzaytiradi.\n\nManba: spot.uz",
      "#yangilik #yuk_transporti")

    T("2026-12-15 13:00", "text", "Kesma-to'kma hajmini hisoblash",
      "🧮 Kesma-to'kma hajmini qanday hisoblaymiz?\n\nEng ko'p ishlatiladigan usul — o'rtacha yuzalar usuli:\n\nV = (F1 + F2) ÷ 2 × L\n\nF1, F2 — ikki qo'shni ko'ndalang kesimdagi kesma (yoki to'kma) yuzasi, L — ular orasidagi masofa.\n\nMisol: F1 = 24 m², F2 = 36 m², L = 20 m\nV = (24 + 36) ÷ 2 × 20 = 600 m³\n\n💡 Kesimlar qancha zich olinsa, natija shuncha aniq. Relyef keskin o'zgaradigan joylarda qo'shimcha kesim oling.",
      "#tajriba #hajm_hisoblash")
    T("2026-12-15 19:00", "text", "SP 34.13330.2021 Avtomobil yo'llari (Rossiya)",
      "📘 SP 34.13330.2021 «Avtomobil yo'llari» (Rossiya)\n\nRossiyaning amaldagi loyihalash normasi — yangilangan SNiP 2.05.02-85. Tuzilishi bizning ShNQ 2.05.02-23 ga o'xshash: toifalar, hisobiy tezliklar, plan va profil elementlari, yo'l to'shamasi.\n\n💡 Nima uchun kerak? Taqqoslash va ko'p uchraydigan rus tilidagi loyihalarni tushunish uchun. O'zbekistonda loyihalashda esa ShNQ asosiy hujjat.\n\n👉 Normativlar kutubxonasi: https://avtomobil-yollari.github.io/#/kutubxona",
      "#normativ #SP")
    T("2026-12-15 22:00", "text", "Danyan–Kunshan ko'prigi, Xitoy",
      "🌉 Danyan–Kunshan ko'prigi, Xitoy\n\n164 km — dunyodagi eng uzun ko'prik. Bu Pekin–Shanxay tezyurar temir yo'lining bir qismi bo'lgan viaduk, 2011-yilda ochilgan.\n\n💡 Nima uchun yer ustida emas? Hudud — sholipoya, ko'llar va daryolar. Viaduk yer olishni kamaytiradi va yumshoq gruntda cho'kish xavfini kamaytiradi.",
      "#dunyo_yollari #koprik")

    T("2026-12-16 13:00", "text", "Sement-beton va asfalt",
      "⚖️ Sement-beton yoki asfalt?\n\n🧱 Sement-beton:\n✅ Uzoq xizmat qiladi, og'ir yukka chidamli\n✅ Issiqda iz (koleya) bo'lmaydi\n❌ Qimmatroq, qurilishi sekinroq\n❌ Choklar kerak, ta'mirlash murakkab\n\n🛣 Asfaltbeton:\n✅ Tez quriladi, ta'mirlash oson\n✅ Harakat shovqini kamroq\n❌ Issiqda yumshaydi, og'ir yuk ostida iz qoladi\n❌ Tez-tez ta'mir talab qiladi\n\n💡 Og'ir yuk mashinalari ko'p magistrallarda beton, shahar ko'chalarida ko'pincha asfalt tanlanadi.",
      "#bilim #sement_beton #asfaltbeton")
    add("2026-12-16 19:00", "poll", "So'rovnoma: beton yoki asfalt?",
        question="📊 O'zbekiston sharoitida magistral yo'llar uchun qaysi qoplama to'g'riroq?",
        options=["Asfaltbeton", "Sement-beton", "Joyiga qarab"])
    T("2026-12-16 22:00", "text", "Yangilik: Toshkent–Andijon pulli yo'li",
      "📰 Toshkent–Andijon pulli yo'li: loyiha qayerda?\n\n314 km lik yo'l poytaxtni Farg'ona vodiysi bilan bog'lashi kerak. 2026-yil iyul holatiga ko'ra, Prezident ushbu yo'l bo'yicha xalqaro tender yakunlanish arafasida ekanini aytgan.\n\nToshkent–Samarqanddan keyin navbatdagi pulli yo'llar — Toshkent–Bo'stonliq va Toshkent–vodiy yo'nalishlari.\n\n💬 Mutaxassis fikri: tog'li Qamchiq dovoni orqali o'tadigan yo'l — tunnellar va ko'priklar bilan, loyihalash uchun eng murakkab yo'nalishlardan biri.\n\nManba: president.uz, daryo.uz",
      "#yangilik #pulli_yol #Toshkent_Andijon")

    T("2026-12-17 13:00", "text", "Civil 3D'da trassa: ish tartibi",
      "🖥 Civil 3D'da yo'l loyihasi: asosiy ish tartibi\n\n1️⃣ Surface — s'yomka nuqtalaridan yer yuzasi\n2️⃣ Alignment — yo'l o'qi (plan)\n3️⃣ Profile — yer profili va loyiha chizig'i\n4️⃣ Assembly — tipik ko'ndalang kesim shabloni\n5️⃣ Corridor — yo'lning 3D modeli\n6️⃣ Sections — kesimlar va kesma/to'kma hajmlari\n\n💡 AutoCAD'dan asosiy farqi: biror narsani o'zgartirsangiz (masalan, profilni), kesimlar va hajmlar avtomatik qayta hisoblanadi.",
      "#Civil3D #loyihalash")
    T("2026-12-17 19:00", "text", "GOST 25607-2009 Shag'al-qum aralashmalari",
      "📘 GOST 25607-2009 «Avtomobil yo'llari va aerodromlar qoplamalari va asoslari uchun chaqiq tosh-shag'al-qum aralashmalari»\n\nIchida: aralashmalarning donador tarkibi (optimal egri chiziqlar), mustahkamlik, sovuqqa chidamlilik va qabul qilish talablari.\n\n💡 To'g'ri tanlangan donador tarkib yaxshi zichlanadi — yirik va mayda donalar bir-birining orasini to'ldiradi.\n\n👉 Normativlar kutubxonasi: https://avtomobil-yollari.github.io/#/kutubxona",
      "#normativ #GOST")
    T("2026-12-17 22:00", "text", "Chesapeake Bay ko'prik-tunneli, AQSh",
      "🌉 Chesapeake Bay ko'prik-tunneli, AQSh\n\nQirg'oqdan qirg'oqqa taxminan 28 km. Yo'l dengiz o'rtasida ikki marta sun'iy orolga chiqib, har biri taxminan 1,6 km lik tunnel orqali suv ostiga tushadi. 1964-yilda ochilgan.\n\n💡 Nega tunnel? Harbiy va yuk kemalari o'tadigan yo'laklarni to'smaslik uchun.",
      "#dunyo_yollari #tunnel")

    T("2026-12-18 13:00", "text", "Chuqurlar qanday paydo bo'ladi",
      "🕳 Chuqur qanday paydo bo'ladi?\n\n1️⃣ Asfaltda mayda yoriq\n2️⃣ Yoriqqa suv kiradi\n3️⃣ Asos yumshaydi, qishda suv muzlab yoriqni kengaytiradi\n4️⃣ G'ildirak bosimi ostida qoplama sinadi — chuqur tayyor\n\n✅ To'g'ri yamash: chuqur to'rtburchak shaklda qirqiladi → tozalanadi → chetlari va tubiga bitum suriladi → issiq aralashma qatlamma-qatlam zichlanadi.\n❌ Noto'g'ri yamash: chuqurga aralashmani to'kib, ustidan yurib ketish. Bir-ikki oyda chuqur qaytadi.",
      "#bilim #tamirlash")
    T("2026-12-18 19:00", "text", "Ko'p beriladigan 3 ta savol",
      "💬 Ko'p beriladigan 3 ta savol\n\n❓ Asfaltni qanday havoda yotqizish mumkin?\n— Odatda havo harorati +5°C dan past bo'lmasligi, asos quruq bo'lishi kerak. Aniq talab — normativ va aralashma turiga bog'liq.\n\n❓ Nega yo'lning o'rtasi baland?\n— Ko'ndalang qiyalik (asfaltda odatda 1,5–2%) suvni chetga oqizish uchun.\n\n❓ Yamash qachon samarali?\n— Quruq havoda, issiq aralashma bilan va chuqur to'g'ri qirqilganda.\n\nSizda savol bormi? Izohda yozing 👇",
      "#savol_javob")
    T("2026-12-18 22:00", "text", "Yangilik: Urganch–Xiva — qiymat va trolleybus",
      "📰 Urganch–Xiva: yo'l qiymati va yangi trolleybus\n\n▪️ Birinchi pulli yo'l qiymati dastlabki 120 mln dollardan 150 mln dollarga oshgan.\n▪️ 27-oktabrdan Urganch–Xiva yo'nalishida yangi trolleybuslar qatnovi yo'lga qo'yildi — aeroport, Urganch va Xiva vokzallari bog'landi.\n\n💬 Mutaxassis fikri: loyiha qiymatining o'sishi — ko'pincha loyihalash qurilish bilan parallel olib borilganining natijasi. Batafsil izlanish oldindan qilinsa, smeta aniqroq bo'ladi.\n\nManba: anhor.uz, spot.uz",
      "#yangilik #pulli_yol #Xorazm")

    T("2026-12-19 13:00", "text", "Karyer yo'lini kunlik tekshirish: chek-list",
      "✅ Karyer yo'lini kunlik tekshirish: 7 band\n\n1️⃣ Bermalar — butunmi, balandligi yetarlimi?\n2️⃣ Kenglik — ikki samosval xavfsiz o'ta oladimi?\n3️⃣ Qiyalik — yangi o'yiq yoki uyum tufayli o'zgarmadimi?\n4️⃣ Chang — suv sepilganmi?\n5️⃣ Suv to'planishi — ko'lmak va loy bormi?\n6️⃣ Yoritish — tungi smenada yetarlimi?\n7️⃣ Belgilar — tezlik va xavfli joy belgilari joyidami?\n\n💡 Chek-listni saqlab qo'ying va smena boshida ishlating 🔖",
      "#tajriba #karyer_yollari #xavfsizlik")
    T("2026-12-19 19:00", "text", "SP 78.13330.2012 Avtomobil yo'llari: qurilish",
      "📘 SP 78.13330.2012 «Avtomobil yo'llari» (yangilangan SNiP 3.06.03-85)\n\nYo'l qurilishi ishlarini bajarish va qabul qilish qoidalari: yer ishlari, asoslar, asfaltbeton va sement-beton qoplamalar, sifat nazorati.\n\n💡 Loyihalash normasi «nima qurish kerak»ni aytadi, bu hujjat esa — «qanday qurish va qanday qabul qilish»ni.\n\n👉 Normativlar kutubxonasi: https://avtomobil-yollari.github.io/#/kutubxona",
      "#normativ #SP #qurilish")
    T("2026-12-19 22:00", "text", "Øresund ko'prigi, Daniya–Shvetsiya",
      "🌉 Øresund: ko'prik + orol + tunnel\n\nDaniya va Shvetsiyani bog'laydi: 7,8 km vantli ko'prik → sun'iy Peberholm oroli → dengiz ostidagi 4 km lik tunnel. 2000-yilda ochilgan. Yuqorida avtomobil yo'li, pastda temir yo'l.\n\n💡 Nega Kopengagen yonida tunnel? Aeroport yaqinida baland ko'prik pilonlari samolyotlarga xalaqit berardi.",
      "#dunyo_yollari #koprik")

    T("2026-12-20 13:00", "text", "Bugun 19:00 da 10 ta test — e'lon",
      tease(4, "bitum, qum, hajm hisoblash, yo'l texnikasi, sement-beton va dunyo ko'priklari."), "#test #yakshanba")
    add("2026-12-20 21:00", "poll", "Haftaning eng foydali posti",
        question="📊 Bu haftaning eng foydali posti qaysi bo'ldi?",
        options=["Qishda yo'l", "Kesma-to'kma hisobi", "Beton yoki asfalt", "Civil 3D ish tartibi", "Chuqurlar qanday paydo bo'ladi", "Karyer chek-listi"])

    # ================= 4-hafta =================
    T("2026-12-21 13:00", "text", "Yo'l toifalari: I dan V gacha",
      "🛣 Yo'l toifalari: I dan V gacha\n\nAvtomobil yo'li toifasi asosan harakat jadalligiga (sutkada o'tadigan mashinalar soniga) va yo'lning ahamiyatiga qarab belgilanadi.\n\n▪️ I toifa — eng jadal magistrallar, ko'p polosali, qarama-qarshi oqimlar ajratilgan.\n▪️ II–III toifa — viloyatlararo va muhim yo'llar.\n▪️ IV–V toifa — mahalliy yo'llar, harakat kam.\n\nToifaga qarab hisobiy tezlik, polosalar soni va kengligi, eng katta qiyalik va eng kichik radiuslar belgilanadi. Aniq qiymatlar — ShNQ 2.05.02-23 jadvallarida.",
      "#bilim #loyihalash")
    add("2026-12-21 19:00", "quiz", "Test: yo'l toifasi",
        question="🧠 Avtomobil yo'lining toifasi asosan nimaga qarab belgilanadi?",
        options=["Harakat jadalligiga", "Asfalt rangiga", "Yo'l uzunligiga", "Pudratchiga"], correct=0,
        explanation="Toifa asosan sutkalik harakat jadalligi va yo'lning ahamiyatiga qarab belgilanadi; undan tezlik, kenglik va qiyaliklar kelib chiqadi.")
    T("2026-12-21 22:00", "text", "Yangilik: janubiy viloyatlarda 300 km rekonstruksiya",
      "📰 Qashqadaryo, Surxondaryo, Buxoro va Qoraqalpog'istonda yo'llar yangilanmoqda\n\n2026-yilda Qoraqalpog'iston, Buxoro, Qashqadaryo va Surxondaryo hududidan o'tgan umumiy foydalanishdagi 300 km yo'lda rekonstruksiya ishlari yakunlanishi belgilangan. Jumladan, Surxondaryoda 4R105 va 4R100 yo'llarining 111 km qismi, Qashqadaryoda M39 yo'li bo'yicha ishlar.\n\n💬 Mutaxassis fikri: rekonstruksiya — yangi qurilishdan ko'ra murakkabroq: harakat to'xtamaydi, ishlar bosqichma-bosqich olib boriladi.\n\nManba: spot.uz, uza.uz",
      "#yangilik #Qashqadaryo #rekonstruksiya")

    T("2026-12-22 13:00", "text", "Yo'l ishlarini kunlik hisobga olish",
      "📊 Yo'l ishlarining kunlik hisoboti: nima bo'lishi kerak?\n\n▪️ Bajarilgan hajmlar — piket bo'yicha (m³, m², t)\n▪️ Texnika — har bir mashina ishlagan va turgan soatlari, sababi bilan\n▪️ Materiallar — kelgan va sarflangan (chaqiq tosh, qum, bitum, asfalt)\n▪️ Odamlar — smena bo'yicha soni\n▪️ Ob-havo — ayniqsa asfalt ishlarida muhim\n▪️ Muammolar — nima to'xtatdi, kim hal qiladi\n\n💡 Excel'da bitta jadval va har kuni 10 daqiqa — oy oxirida dalolatnoma va hisob-kitob ancha osonlashadi.",
      "#tajriba #hisobot")
    T("2026-12-22 19:00", "text", "GOST 22245-90 Yo'l neft bitumi",
      "📘 GOST 22245-90 «Qovushqoq yo'l neft bitumlari»\n\nIchida: bitum markalari (BND 60/90, BND 90/130 va boshqalar), penetratsiya, yumshash harorati («halqa va shar» usuli), cho'ziluvchanlik, mo'rtlik harorati.\n\n💡 BND 60/90 dagi raqamlar — 25°C dagi penetratsiya oralig'i (igna botishi, 0,1 mm da). Raqam kichik bo'lsa, bitum qattiqroq — issiq iqlim uchun mos.\n\n👉 Normativlar kutubxonasi: https://avtomobil-yollari.github.io/#/kutubxona",
      "#normativ #GOST #bitum")
    T("2026-12-22 22:00", "text", "Pan-Amerika magistrali",
      "🌎 Pan-Amerika magistrali\n\nAlyaskadan Argentina janubigacha cho'zilgan, taxminan 30 ming km lik yo'llar tizimi — dunyodagi eng uzun avtomobil yo'li.\n\n💡 Lekin u uzluksiz emas: Panama va Kolumbiya chegarasida taxminan 100 km lik Darien bo'shlig'i bor — botqoq va changalzor, u yerda yo'l yo'q. Mashinalar bu qismni kemada o'tadi.",
      "#dunyo_yollari")

    T("2026-12-23 13:00", "text", "Ko'prik turlari",
      "🌉 Ko'prik turlari: qachon qaysi biri tanlanadi?\n\n▪️ To'sinli — eng oddiy va keng tarqalgan, oraliqlar kichik va o'rta.\n▪️ Arkali — yukni tayanchlarga siqib uzatadi, darali joylarda chiroyli yechim.\n▪️ Vantli — pilondan tushgan troslar oraliqni ushlaydi; o'rta va katta oraliqlar. Masalan, Russkiy ko'prigi — 1104 m oraliq.\n▪️ Osma — eng katta oraliqlar uchun. Akashi-Kaykyo (Yaponiya) — 1991 m markaziy oraliq.\n\nSizga qaysi tur ko'proq yoqadi? 👇",
      "#bilim #koprik")
    add("2026-12-23 19:00", "poll", "So'rovnoma: eng chiroyli ko'prik",
        question="📊 Oy davomida ko'rgan ko'priklardan qaysi biri eng chiroyli?",
        options=["Millo viadugi", "Huajiang ko'prigi", "Gonkong–Chjuxay–Makao", "Atlantika yo'li", "Øresund"])
    T("2026-12-23 22:00", "text", "Yangilik: yangi sement-beton ichki yo'llar loyihasi",
      "📰 Osiyo taraqqiyot banki bilan sement-beton ichki yo'llar loyihasi\n\nPrezidentning 2024-yil 15-apreldagi PQ-157-son qarori asosida Osiyo taraqqiyot banki ishtirokida «Sement-beton qoplamali ichki yo'llarni qurish» loyihasi amalga oshirilmoqda. Sirdaryo va Jizzax viloyatlari lotlari bo'yicha tenderlar o'tkazilgan.\n\n💬 Mutaxassis fikri: ichki yo'llarda sement-beton — uzoq muddatli tanlov. Asosiysi — choklarni to'g'ri kesish va asosni yaxshi tayyorlash.\n\nManba: gov.uz (Avtomobil yo'llari qo'mitasi)",
      "#yangilik #sement_beton")

    T("2026-12-24 13:00", "text", "Qurilishdagi 5 ta keng tarqalgan xato",
      "⚠️ Yo'l qurilishidagi 5 ta keng tarqalgan xato\n\n1️⃣ Zichlashni «tejash» — katok o'tishlari kamaytiriladi. Natija: 1–2 yilda cho'kish.\n2️⃣ Nam yoki iflos asosga asfalt yotqizish — qatlamlar yopishmaydi.\n3️⃣ Drenajni unutish — ariq va quvurlar «keyinroq» qoldiriladi.\n4️⃣ Sovib qolgan aralashmani yotqizish — zichlanmaydi, g'ovak qoladi.\n5️⃣ Laboratoriya nazoratisiz ishlash — «ko'z bilan» qabul qilish.\n\nSiz qaysi xatoni ko'p ko'rgansiz? 👇",
      "#tajriba #sifat")
    T("2026-12-24 19:00", "text", "Dekabr hujjatlari ro'yxati",
      "📌 Dekabr oyida tanishgan normativ hujjatlar\n\n▪️ ShNQ 2.05.02-23 — Avtomobil yo'llari\n▪️ ShNQ 2.05.03-22 — Ko'priklar va quvurlar\n▪️ GOST 9128-2013 — Asfaltbeton aralashmalari\n▪️ GOST 12801-98 — Sinov usullari\n▪️ GOST 22245-90 — Yo'l bitumi\n▪️ GOST 8267-93 — Chaqiq tosh va shag'al\n▪️ GOST 8736-2014 — Qurilish qumi\n▪️ GOST 25607-2009 — Shag'al-qum aralashmalari\n▪️ SP 34.13330 va SP 78.13330 — Rossiya normalari\n\n🔖 Saqlab qo'ying. Qaysi biri PDF kerak — izohda yozing 👇",
      "#normativ #royxat")
    T("2026-12-24 22:00", "text", "Huangjuewan transport tuguni, Chongqing",
      "🌀 Huangjuewan transport tuguni, Chongqing (Xitoy)\n\n5 qavatli, 20 ta rampali transport tuguni — 8 yo'nalishdagi harakatni bog'laydi. Internetda «dunyodagi eng murakkab razvyazka» deb ataladi.\n\n💡 Tog'li shaharda joy kam — shuning uchun yo'llar yonga emas, yuqoriga qarab «o'sadi».",
      "#dunyo_yollari #razvyazka")

    T("2026-12-25 13:00", "text", "Yo'l qurilishidagi yangi texnologiyalar",
      "🚀 Yo'l qurilishidagi 4 ta zamonaviy texnologiya\n\n♻️ RAP — eski asfaltni frezalab, yangi aralashmaga qo'shish. Material va pul tejaladi.\n🧊 Sovuq ressayklin — eski qoplamani joyida maydalab, bog'lovchi qo'shib, qayta asos qilish.\n🕸 Geosintetika — geosetka va geotekstil qatlamlarni mustahkamlaydi.\n⚖️ WIM — harakatdagi yuk mashinasini to'xtatmasdan tortadigan tizim. Ortiqcha yuk nazorati yo'lni asraydi.\n\nQaysi biri bilan ishlagansiz? 👇",
      "#bilim #texnologiya")
    add("2026-12-25 19:00", "poll", "So'rovnoma: 2027-yilda qaysi mavzular?", multiple=True,
        question="📊 2027-yilda kanalda nimalar ko'proq bo'lsin? (bir nechtasini tanlash mumkin)",
        options=["Video qo'llanmalar", "Normativ hujjatlar", "Karyer yo'llari", "Vakansiyalar", "Loyihalar tahlili", "Testlar"])
    T("2026-12-25 22:00", "text", "Yil yakuni: yo'l sohasi 2026",
      "📰 2026-yil: yo'l sohasidagi asosiy voqealar\n\n🛣 O'zbekistondagi birinchi pulli yo'l — Urganch–Xiva (35 km) ochildi\n🏗 Toshkent–Samarqand pulli yo'li qurilishi boshlandi (2030-yilgacha)\n📈 Yil davomida 200 km yo'lni qurish va rekonstruksiya qilish rejalashtirildi, yo'l infratuzilmasiga 442 mln dollar yo'naltirilishi belgilandi\n🌏 15 ta investitsiya loyihasi xalqaro banklar ishtirokida\n🗺 2035-yilgacha yo'llarni rivojlantirish strategiyasi ustida ish\n\nSizningcha, yilning eng muhim voqeasi qaysi? 👇\n\nManba: spot.uz, president.uz, uz.kursiv.media, uza.uz",
      "#yangilik #yil_yakuni")

    T("2026-12-26 13:00", "text", "Kanalning 2027-yil rejasi",
      "📅 Kanalning 2027-yil rejasi\n\nBir oyda kanal yangi formatda ishladi: har kuni 3 ta post, har yakshanba test.\n\n2027-yilda:\n▪️ Normativ hujjatlar — fayl bilan\n▪️ Ko'proq amaliy tajriba: karyer yo'llari, geodeziya, hisob-kitoblar\n▪️ Qisqa video qo'llanmalar (AutoCAD, Civil 3D)\n▪️ Haftalik testlar davom etadi\n\nSizdan: qaysi mavzu yetishmayotganini izohda yozing va kanalni hamkasblarga ulashing 👇",
      "#kanal")
    T("2026-12-26 19:00", "text", "Yo'l quruvchining eng muhim 5 hujjati",
      "📘 Yo'l quruvchining eng muhim 5 hujjati\n\n1️⃣ ShNQ 2.05.02-23 — loyihalashning asosi\n2️⃣ GOST 9128-2013 — asfaltbeton aralashmalari\n3️⃣ GOST 12801-98 — laboratoriya sinovlari\n4️⃣ GOST 8267-93 — chaqiq tosh\n5️⃣ ShNQ 2.05.03-22 — ko'priklar va quvurlar\n\n🔖 Shu beshtasini bilsangiz, ob'ektdagi savollarning ko'piga javob topasiz.",
      "#normativ")
    T("2026-12-26 22:00", "text", "Oyning eng qiziq 5 ta yo'li va ko'prigi",
      "🌍 Dekabr oyida ko'rgan eng qiziq inshootlar\n\n🌉 Huajiang — daryo ustidan 625 m\n🗼 Millo viadugi — piloni 343 m\n🌊 Gonkong–Chjuxay–Makao — 55 km, dengiz ostida tunnel\n🚇 Lerdal — 24,5 km lik tunnel\n🏔 Stelvio — 48 ta serpantin\n\nQaysi biriga borib ko'rishni xohlardingiz? 👇",
      "#dunyo_yollari")

    T("2026-12-27 13:00", "text", "Bugun 19:00 da 10 ta test — e'lon",
      tease(5, "oyning eng muhim mavzularidan — yo'l toifalari, ko'priklar, Civil 3D, karyer yo'llari va normativlar.\n\nBu — oyning yakuniy testi 🏆"), "#test #yakshanba")
    add("2026-12-27 21:00", "poll", "Oyning eng foydali posti",
        question="📊 Dekabr oyida qaysi mavzu sizga eng foydali bo'ldi?",
        options=["Normativ hujjatlar", "Karyer yo'llari", "Geodeziya va hisob-kitoblar", "Dunyo yo'llari va ko'priklari", "Yakshanba testlari", "Soha yangiliklari"])


Q3 = [
 ("Zichlash koeffitsienti (Ky) nimani ko'rsatadi?", ["Grunt qanchalik zichlanganini (maksimalga nisbatan)", "Grunt namligini", "Grunt rangini", "Qatlam qalinligini"], 0,
  "Ky — joydagi quruq zichlikning standart zichlashdagi maksimal zichlikka nisbati."),
 ("Suv muzlaganda hajmi taxminan qanchaga ortadi?", ["1%", "9%", "25%", "50%"], 1,
  "~9%. Shuning uchun yoriqdagi muzlagan suv qoplamani buzadi."),
 ("Asfaltbeton qoplamada ko'ndalang qiyalik odatda qancha bo'ladi?", ["0,2%", "1,5–2%", "8–10%", "15%"], 1,
  "1,5–2% suvni chetga oqizishga yetarli va haydovchi uchun sezilmaydi."),
 ("Nivelir nimani o'lchaydi?", ["Nuqtalar orasidagi balandlik farqini", "Grunt zichligini", "Harorat", "Asfalt qalinligini"], 0,
  "Nivelir gorizontal nur yordamida reykadagi sanoqlar orqali balandlik farqini aniqlaydi."),
 ("Taxeometr nimani o'lchaydi?", ["Faqat balandlikni", "Burchak va masofalarni", "Faqat haroratni", "Namlikni"], 1,
  "Taxeometr burchak va masofani o'lchab, nuqtalar koordinatasini aniqlaydi."),
 ("Reper nima?", ["Balandligi ma'lum bo'lgan mustahkam nuqta", "Yo'l belgisi", "Asfalt markasi", "Katok turi"], 0,
  "Reper — geodezik ishlar boshlanadigan, balandligi aniq ma'lum nuqta."),
 ("Yo'l chizig'i 1.1 (uzluksiz) nimani bildiradi?", ["Kesib o'tish taqiqlanadi", "Kesib o'tish mumkin", "To'xtash joyi", "Piyoda o'tish joyi"], 0,
  "Uzluksiz 1.1 chiziq qarama-qarshi oqimlarni ajratadi va uni kesib o'tish taqiqlanadi."),
 ("Kechasi chiziq yaxshi ko'rinishi uchun razmetkaga nima sepiladi?", ["Qum", "Shisha mikrosharchalar", "Tuz", "Sement"], 1,
  "Shisha mikrosharchalar chiroq nurini haydovchiga qaytaradi."),
 ("Osh tuzi (NaCl) muzga qarshi taxminan qaysi haroratgacha samarali?", ["0°C", "−10°C atrofida", "−40°C", "−70°C"], 1,
  "Taxminan −10°C dan sovuqda tuzning eritish samarasi keskin kamayadi."),
 ("Suvni yo'l ostidan o'tkazadigan inshoot qanday ataladi?", ["Estakada", "Suv o'tkazuvchi quvur", "Viaduk", "Pilon"], 1,
  "Suv o'tkazuvchi quvurlar kichik soy va ariqlarni yo'l ostidan o'tkazadi."),
]
Q4 = [
 ("BND 60/90 bitum markasidagi raqamlar nimani bildiradi?", ["Penetratsiya oralig'ini", "Narxini", "Ishlab chiqarilgan yilni", "Zichlikni"], 0,
  "60/90 — 25°C dagi igna botishi (penetratsiya) oralig'i, 0,1 mm da."),
 ("Bitumning yumshash harorati qaysi usulda aniqlanadi?", ["«Halqa va shar»", "Proktor", "Marshall", "Los-Anjeles"], 0,
  "«Halqa va shar» (KiSh) usulida shar bitum qatlamini bosib o'tadigan harorat aniqlanadi."),
 ("Qumning yiriklik moduli qanday belgilanadi?", ["Ky", "Mk", "Kf", "Rb"], 1,
  "Mk — yiriklik moduli. U qumning qanchalik yirik yoki maydaligini ko'rsatadi."),
 ("O'rtacha yuzalar usulida ikki kesim orasidagi hajm qanday topiladi?", ["F1 × F2 × L", "(F1 + F2) ÷ 2 × L", "(F1 − F2) × L", "F1 + F2 + L"], 1,
  "V = (F1 + F2) ÷ 2 × L — kesimlar yuzasining o'rtachasi masofaga ko'paytiriladi."),
 ("Gruntni qirqib, tashib, yoyadigan mashina qanday ataladi?", ["Skreper", "Finisher", "Gudronator", "Freza"], 0,
  "Skreper gruntni qirqadi, kovshida tashiydi va qatlam qilib yoyadi."),
 ("Sement-beton qoplamada choklar nima uchun kerak?", ["Chiroyli ko'rinish uchun", "Harorat deformatsiyasida yoriqlarni boshqarish uchun", "Suvni yig'ish uchun", "Belgi qo'yish uchun"], 1,
  "Beton kengayib-qisqaradi; choklar yoriqlarni oldindan belgilangan joyga yo'naltiradi."),
 ("Eski asfaltni yangi aralashmada qayta ishlatish qanday qisqartiriladi?", ["RAP", "GPS", "BIM", "PDF"], 0,
  "RAP — Reclaimed Asphalt Pavement, ya'ni qayta ishlangan asfalt."),
 ("WIM tizimi nima qiladi?", ["Harakatdagi mashinani to'xtatmasdan tortadi", "Asfaltni isitadi", "Yo'l chizadi", "Tezlikni cheklaydi"], 0,
  "WIM (Weigh-in-Motion) yo'lga o'rnatilgan datchiklar bilan yuk mashinalari vaznini harakatda o'lchaydi."),
 ("Øresund ko'prigi qaysi davlatlarni bog'laydi?", ["Daniya–Shvetsiya", "Norvegiya–Shvetsiya", "Germaniya–Daniya", "Finlyandiya–Estoniya"], 0,
  "Øresund — Kopengagen va Malmö oralig'ida, ko'prik, sun'iy orol va tunneldan iborat."),
 ("Gonkong–Chjuxay–Makao majmuasining uzunligi taxminan qancha?", ["5 km", "20 km", "55 km", "164 km"], 2,
  "55 km — ko'priklar, 2 ta sun'iy orol va dengiz ostidagi tunnel."),
]
Q5 = [
 ("Avtomobil yo'lining toifasi asosan nimaga qarab belgilanadi?", ["Harakat jadalligiga", "Asfalt rangiga", "Uzunligiga", "Pudratchiga"], 0,
  "Toifa asosan sutkalik harakat jadalligi va yo'l ahamiyatiga qarab belgilanadi."),
 ("Eng katta oraliqli ko'priklar qaysi turga kiradi?", ["To'sinli", "Arkali", "Osma", "Pontonli"], 2,
  "Osma ko'priklar eng katta oraliqlarga ega — masalan, Akashi-Kaykyo 1991 m."),
 ("Akashi-Kaykyo ko'prigi qaysi davlatda?", ["Xitoy", "Yaponiya", "Koreya", "AQSh"], 1,
  "Akashi-Kaykyo — Yaponiyadagi osma ko'prik, markaziy oralig'i 1991 m."),
 ("Stelvio dovonining shimoliy tomonida nechta serpantin bor?", ["12", "24", "48", "99"], 2,
  "Shimoliy tomonda 48 ta keskin burilish bor — u dunyodagi eng mashhur serpantinlardan."),
 ("Danyan–Kunshan ko'prigining uzunligi taxminan qancha?", ["16 km", "55 km", "164 km", "500 km"], 2,
  "164 km — dunyodagi eng uzun ko'prik, tezyurar temir yo'l viaduki."),
 ("Civil 3D'da yo'l o'qi qanday ataladi?", ["Surface", "Alignment", "Corridor", "Assembly"], 1,
  "Alignment — yo'lning plandagi o'qi. Surface — yer yuzasi, Corridor — 3D model."),
 ("Civil 3D'da tipik ko'ndalang kesim shabloni qanday ataladi?", ["Assembly", "Profile", "Surface", "Section"], 0,
  "Assembly — polosalar, yo'l yoqasi va qiyaliklardan iborat tipik kesim shabloni."),
 ("Darien bo'shlig'i qaysi yo'lda joylashgan?", ["Pan-Amerika magistrali", "Buyuk Ipak yo'li", "Trans-Sibir", "Atlantika yo'li"], 0,
  "Panama va Kolumbiya chegarasidagi ~100 km lik qism — Pan-Amerika magistralidagi uzilish."),
 ("Karyer yo'lida 1% qiyalik har tonna og'irlikka taxminan qancha qo'shimcha qarshilik beradi?", ["~1 kg", "~10 kg", "~100 kg", "~1 t"], 1,
  "Taxminan 10 kg/t. 150 t samosval uchun 8% qiyalik — 12 t qo'shimcha qarshilik."),
 ("GOST 8267-93 qaysi materialga tegishli?", ["Bitum", "Chaqiq tosh va shag'al", "Qum", "Sement"], 1,
  "GOST 8267-93 — qurilish ishlari uchun zich tog' jinslaridan olingan chaqiq tosh va shag'al."),
]
QUIZZES = {"2026-12-13": Q3, "2026-12-20": Q4, "2026-12-27": Q5}
