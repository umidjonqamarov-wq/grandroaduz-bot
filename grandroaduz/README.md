# @yol_muhandis (Avtomobil Yo'llari UZ) — avtomatik postlar

Postlar GitHub serverlaridan jadval bo'yicha **bildirishnomasiz** yuboriladi — kompyuter o'chiq bo'lsa ham.

| Fayl | Nima |
|---|---|
| `posts.json` | Barcha postlar: vaqt (Toshkent), turi, matni. `"ready": false` — yuborilmaydi |
| `media/` | Rasm, video, PDF. Fayl nomi = post `id`, masalan `2026-12-01_1900.pdf` |
| `state.json` | Yuborilgan postlar (avtomatik, tegmang) |
| `post.py` | Yuboruvchi skript |

**Jadval:** 13:00, 19:00, 21:00, 22:00 (Toshkent). Har yakshanba 19:00 — 10 ta test.

**Media kerak bo'lgan postlar** (`needs_media`: normativ PDF, vizual video, yakshanba videosi) — faylni
`media/` ga yuklamaguningizcha yuborilmaydi. Yuklash: GitHub'da `grandroaduz/media` → Add file → Upload files.
Bot orqali fayl hajmi 50 MB gacha.

**Yangilik postlari** — `posts.json` da `text` ni to'ldirib, `"ready": true` qiling.

**Vaqti o'tgan post** (3 soatdan ko'p) yuborilmaydi — qo'lda joylang.

Bot: @grandroaduz_poster_bot (faqat shu kanal uchun, Tabiat Sirlari botidan alohida).
Token: repo Settings → Secrets and variables → Actions → `TELEGRAM_BOT_TOKEN`.
Bot @yol_muhandis (Avtomobil Yo'llari UZ) kanalida admin bo'lishi kerak ("Xabar joylash" huquqi).
