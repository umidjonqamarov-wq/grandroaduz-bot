#!/usr/bin/env python3
"""@yol_muhandis (Avtomobil Yo'llari UZ) kanaliga rejadagi postlarni bildirishnomasiz yuboradi.

- Postlar: grandroaduz/posts.json  (vaqt — Toshkent vaqti, "YYYY-MM-DD HH:MM")
- Media:   grandroaduz/media/<post id>.<jpg|png|mp4|pdf>  (masalan 2026-12-01_1900.pdf)
- Holat:   grandroaduz/state.json  (yuborilgan postlar id'lari — avtomatik)
- Token:   TELEGRAM_BOT_TOKEN (repo Secrets). Kanal: TELEGRAM_CHANNEL (standart: kanal ID -1001686262897)

Har ishga tushganda: vaqti kelgan (so'nggi 3 soat ichida), "ready": true va hali
yuborilmagan postlarni yuboradi. Vaqti o'tib ketgan postlar yuborilmaydi.
DRY_RUN=1 — hech narsa yubormay, nima yuborilishini ko'rsatadi.
NOW="2026-11-29 13:05" — sinov uchun vaqtni almashtiradi.
"""
import tempfile
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from alifbo import yangi
import os, sys, json, time, glob, datetime, mimetypes, urllib.request, urllib.parse, uuid

D = os.path.dirname(os.path.abspath(__file__))
DRY = os.environ.get("DRY_RUN") == "1"
# push orqali ishga tushirilganda buyruqlar grandroaduz/run.json dan olinadi
if os.environ.get("GITHUB_EVENT_NAME") == "push":
    try:
        _run = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run.json")))
        for _k in ("profile", "digest", "preview", "notify", "izoh", "test"):
            if _run.get(_k):
                os.environ[_k.upper()] = "1" if _run[_k] is True else str(_run[_k])
        os.environ["CHECK"] = ""
        print("run.json:", {k: v for k, v in _run.items() if k != "at"})
    except FileNotFoundError:
        pass
tok = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
if not tok and not DRY:
    sys.exit("TELEGRAM_BOT_TOKEN yo'q")
ch = os.environ.get("TELEGRAM_CHANNEL", "-1001686262897")  # kanal ID — link o'zgarsa ham ishlaydi
USERNAME = os.environ.get("CHANNEL_USERNAME", "yol_muhandis")
WINDOW = datetime.timedelta(hours=3)

if os.environ.get("NOW"):
    now = datetime.datetime.strptime(os.environ["NOW"], "%Y-%m-%d %H:%M")
else:
    now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(hours=5)  # Toshkent

if os.environ.get("CHECK") == "1":
    # Hech narsa joylamaydi: bot, kanal va admin huquqini tekshiradi
    def get(m, **q):
        u = f"https://api.telegram.org/bot{tok}/{m}?" + urllib.parse.urlencode(q)
        try:
            return json.load(urllib.request.urlopen(u, timeout=30))
        except urllib.error.HTTPError as e:
            return json.loads(e.read().decode(errors="replace"))
    me = get("getMe")
    if not me.get("ok"):
        sys.exit("Token noto'g'ri: " + str(me.get("description")))
    print("Bot:", "@" + me["result"]["username"])
    for u in get("getUpdates", allowed_updates='["message","my_chat_member"]').get("result", []):
        c = (u.get("message") or {}).get("chat", {})
        if c.get("type") == "private":
            print("Shaxsiy chat id:", c.get("id"), "|", c.get("first_name"))
    chat = get("getChat", chat_id=ch)
    if not chat.get("ok"):
        print("Kanal topilmadi:", chat.get("description"), "| bot qo'shilgan chatlar:")
        for u in get("getUpdates", allowed_updates='["message","my_chat_member"]').get("result", []):
            c = (u.get("my_chat_member") or {}).get("chat", {})
            if c:
                print("  id:", c.get("id"), "| nomi:", c.get("title"), "| username:", c.get("username"))
        sys.exit(1)
    print("Kanal:", chat["result"].get("title"))
    mem = get("getChatMember", chat_id=ch, user_id=me["result"]["id"])
    r = mem.get("result", {})
    print("Holati:", r.get("status"), "| post joylash huquqi:", r.get("can_post_messages"))
    if r.get("status") != "administrator" or not r.get("can_post_messages"):
        sys.exit("Bot kanalda admin emas yoki post joylash huquqi yo'q")
    print("TEKSHIRUV OK — hammasi tayyor")
    sys.exit(0)

posts = json.load(open(f"{D}/posts.json", encoding="utf-8"))

sp = f"{D}/state.json"
st = json.load(open(sp)) if os.path.exists(sp) else {"sent": []}


def api(method, fields, file_field=None, path=None):
    if DRY:
        return {"ok": True, "result": {"message_id": 0}}
    url = f"https://api.telegram.org/bot{tok}/{method}"
    if path:
        b = uuid.uuid4().hex
        body = b""
        for k, v in fields.items():
            body += f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
        ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        body += (f"--{b}\r\nContent-Disposition: form-data; name=\"{file_field}\"; "
                 f"filename=\"{os.path.basename(path)}\"\r\nContent-Type: {ctype}\r\n\r\n").encode()
        body += open(path, "rb").read() + f"\r\n--{b}--\r\n".encode()
        req = urllib.request.Request(url, data=body, headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    else:
        req = urllib.request.Request(url, data=urllib.parse.urlencode(fields).encode())
    try:
        r = json.load(urllib.request.urlopen(req, timeout=120))
    except urllib.error.HTTPError as e:
        r = {"ok": False, "description": e.read().decode(errors="replace")}
    except Exception as e:
        r = {"ok": False, "description": str(e)}
    if not r.get("ok"):
        raise RuntimeError(str(r.get("description")).replace(tok, "***"))
    return r


def media_for(pid):
    for f in sorted(glob.glob(f"{D}/media/{pid}.*")):
        ext = f.rsplit(".", 1)[-1].lower()
        if ext in ("jpg", "jpeg", "png", "webp"):
            return "sendPhoto", "photo", f
        if ext in ("mp4", "mov"):
            return "sendVideo", "video", f
        return "sendDocument", "document", f
    return None


import html
CH_URL = "https://t.me/" + USERNAME
FOOTER = ("\n\n━━━━━━━━━━━━━━━\n"
          "🛣 <b>Avtomobil Yo'llari UZ</b>\n"
          f"👉 <a href=\"{CH_URL}\">@{USERNAME}</a> — har kuni foydali ma'lumot")
SHARE = "https://t.me/share/url?" + urllib.parse.urlencode({"url": CH_URL, "text": "Yo'l qurilishi bo'yicha foydali kanal 👇"})
SITE = "https://avtomobil-yollari.github.io/"
ROW = [{"text": "🔔 Obuna", "url": CH_URL},
       {"text": "📤 Ulaşiş", "url": SHARE},
       {"text": "🌐 Sayt", "url": SITE}]
BUTTONS = json.dumps({"inline_keyboard": [ROW]}, ensure_ascii=False)
GROUP_MSGS = []  # guruhga avtomatik o'tgan nusxalar (chat_id, message_id)
KB_MID = []  # tugmali yuborilgan kanal xabarlari (izoh tugmasi uchun)


def add_comment_button(mid):
    """Bot tugmalari Telegramning o'z "Izoh qoldirish" tugmasini yashiradi.
    Shuning uchun muhokama guruhiga avtomatik o'tgan nusxani topib, "💬 Izoh" tugmasini qo'shamiz."""
    if DRY:
        return
    import time as _t
    for _ in range(8):
        _t.sleep(3)
        try:
            u = f"https://api.telegram.org/bot{tok}/getUpdates?" + urllib.parse.urlencode(
                {"allowed_updates": '["message"]', "timeout": 0})
            res = json.load(urllib.request.urlopen(u, timeout=30)).get("result", [])
        except Exception as e:
            print("izoh: getUpdates xato:", e); return
        for x in res:
            m = x.get("message") or {}
            fo = m.get("forward_origin") or {}
            src = fo.get("message_id") or m.get("forward_from_message_id")
            if m.get("is_automatic_forward") and src == mid:
                g = m["chat"]; gid = m["message_id"]; GROUP_MSGS.append((g["id"], gid))
                url = (f"https://t.me/{g['username']}/{gid}?thread={gid}" if g.get("username")
                       else f"https://t.me/c/{str(g['id'])[4:]}/{gid}?thread={gid}")
                kb = json.dumps({"inline_keyboard": [ROW, [{"text": "💬 Izoh yozish", "url": url}]]}, ensure_ascii=False)
                try:
                    api("editMessageReplyMarkup", {"chat_id": ch, "message_id": mid, "reply_markup": kb})
                    print("izoh tugmasi qo'shildi:", url)
                except Exception as e:
                    print("izoh tugmasi xato:", e)
                return
    print("izoh: guruhdagi nusxa topilmadi")


def fmt(text, raw_html=False):
    # Barcha postlar yangi o'zbek lotin alifbosida (O'RQ-1184): ö, ğ, ş, ç, ʼ
    return yangi((text if raw_html else html.escape(text, quote=False)) + FOOTER)


def fetch(url, name):
    """Hujjatni (PDF) runner'ga yuklab oladi; muvaffaqiyatsiz bo'lsa None."""
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", name)
    if os.path.exists(local):
        return local
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=90).read()
        if len(data) < 1000 or len(data) > 49 * 1024 * 1024:
            return None
        path = os.path.join(tempfile.gettempdir(), name)
        open(path, "wb").write(data)
        return path
    except Exception as e:
        print("Yuklab bo'lmadi:", url, e)
        return None


def send_docs(p, chat=None):
    """Post ostidan PDF hujjatlarni albom qilib yuboradi."""
    docs = p.get("docs") or []
    if not docs or DRY:
        return
    files, media = {}, []
    for i, d in enumerate(docs):
        path = fetch(d["url"], d["name"])
        if path:
            files[f"f{i}"] = path
            media.append({"type": "document", "media": f"attach://f{i}", "caption": d.get("caption", ""), "parse_mode": "HTML"})
    if not media:
        return
    fields = {"chat_id": chat or ch, "disable_notification": "true", "media": json.dumps(media, ensure_ascii=False)}
    b = uuid.uuid4().hex
    body = b""
    for k, v in fields.items():
        body += f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
    for k, path in files.items():
        body += (f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"; filename=\"{os.path.basename(path)}\"\r\n"
                 f"Content-Type: application/pdf\r\n\r\n").encode() + open(path, "rb").read() + b"\r\n"
    body += f"--{b}--\r\n".encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendMediaGroup", data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300))
        if not r.get("ok"):
            print("Hujjatlar xato:", r.get("description"))
    except urllib.error.HTTPError as e:
        print("Hujjatlar xato:", e.read().decode(errors="replace").replace(tok, "***"))


def send(p, chat=None):
    KB_MID.clear()
    r = _send(p, chat)
    if chat is None:
        for mid in KB_MID:
            add_comment_button(mid)
    send_docs(p, chat)
    return r


def _send(p, chat=None):
    base = {"chat_id": chat or ch, "disable_notification": "true"}
    k = p["kind"]
    if k in ("poll", "quiz"):
        f = dict(base, question=yangi(p["question"]),
                 options=json.dumps([{"text": yangi(o)} for o in p["options"]], ensure_ascii=False),
                 is_anonymous="true")
        if k == "quiz":
            f.update(type="quiz", correct_option_id=p["correct"], explanation=yangi(p.get("explanation", "")))
        else:
            f["reply_markup"] = BUTTONS
            if p.get("multiple"):
                f["allows_multiple_answers"] = "true"
        r = api("sendPoll", f)
        if "reply_markup" in f: KB_MID.append(r["result"]["message_id"])
        return r
    text = fmt(p["text"], p.get("html"))
    base = dict(base, parse_mode="HTML", reply_markup=BUTTONS)
    m = media_for(p["id"])
    if m is None:
        r = api("sendMessage", dict(base, text=text, disable_web_page_preview="true"))
        KB_MID.append(r["result"]["message_id"]); return r
    method, field, path = m
    import re as _re
    if len(html.unescape(_re.sub(r'<[^>]+>', '', text))) <= 1024:
        r = api(method, dict(base, caption=text), field, path)
        KB_MID.append(r["result"]["message_id"]); return r
    r = api(method, {k2: v for k2, v in base.items() if k2 not in ("parse_mode", "reply_markup")}, field, path)
    r2 = api("sendMessage", dict(base, text=text, disable_web_page_preview="true"))
    KB_MID.append(r2["result"]["message_id"])
    return r


def find_owner():
    # Botga birinchi bo'lib /start yozgan shaxsiy chat — egasi. Bir marta saqlanadi.
    if st.get("owner") or DRY:
        return st.get("owner")
    try:
        u = f"https://api.telegram.org/bot{tok}/getUpdates?" + urllib.parse.urlencode({"allowed_updates": '["message","my_chat_member"]'})
        for x in json.load(urllib.request.urlopen(u, timeout=30)).get("result", []):
            c = (x.get("message") or {}).get("chat", {})
            if c.get("type") == "private":
                st["owner"] = c["id"]
                print("Egasi aniqlandi:", c.get("first_name"))
                return c["id"]
    except Exception as e:
        print("getUpdates xato:", str(e).replace(tok, "***"))
    return None


owner = os.environ.get("OWNER_CHAT_ID", "").strip() or find_owner()
PREVIEW = os.environ.get("PREVIEW", "").strip()
NOTIFY = os.environ.get("NOTIFY", "").strip()
SITE_URL = "https://avtomobil-yollari.github.io/"
if os.environ.get("SITE_URL_OVERRIDE"):
    SITE_URL = os.environ["SITE_URL_OVERRIDE"]
if NOTIFY:
    # Saytdagi o'zgarish yoki muammo haqida egasiga xabar
    if owner and not DRY:
        api("sendMessage", {"chat_id": owner, "text": "🌐 Sayt bo'yicha xabar\n\n" + NOTIFY.replace("\\n", "\n")})
    print("notify yuborildi")
    sys.exit(0)


def site_status():
    """Sayt ishlayaptimi va kanal postlari yangilanyaptimi — qisqa holat qatori."""
    try:
        urllib.request.urlopen(urllib.request.Request(SITE_URL, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read(200)
        d = json.load(urllib.request.urlopen(SITE_URL + "data/posts.json", timeout=30))
        n = len(d.get("posts", []))
        upd = d.get("updated")
        age = (datetime.datetime.utcnow() - datetime.datetime.fromisoformat(upd.rstrip("Z"))).total_seconds() / 3600 if upd else 999
        if n == 0:
            return "🌐 Sayt ishlayapti ✅, lekin kanal postlari saytga tushmayapti ⚠️ (kanalda «Kontentni saqlashni cheklash» yoqilgan bo'lishi mumkin)"
        if age > 26:
            return f"🌐 Sayt ishlayapti ✅, lekin postlar {int(age)} soatdan beri yangilanmagan ⚠️"
        return f"🌐 Sayt ishlayapti ✅ · arxivda {n} ta post"
    except Exception as e:
        return f"🌐 Sayt ochilmayapti ❌ ({str(e)[:80]})"
if PREVIEW:
    # Bitta postni faqat egasiga ko'rsatish (kanalga emas)
    if not owner:
        sys.exit("Egasining chat id'si yo'q — botga /start yozing")
    toks = [t.strip() for t in PREVIEW.split(",") if t.strip()]
    sel = [x for x in posts if any(x.get("id") == t or x.get("id", "").startswith(t) for t in toks)]
    sel.sort(key=lambda x: (x.get("at", ""), x.get("id", "")))
    if not sel:
        sys.exit("Post topilmadi: " + PREVIEW)
    for pp in sel:
        api("sendMessage", {"chat_id": owner, "text": f"👀 Ko'rib chiqish: {pp['id']} — {pp.get('at', '')}", "disable_notification": "true"})
        send(pp, chat=owner)
        time.sleep(2)
    print("preview yuborildi:", PREVIEW)
    if not DRY:
        json.dump(st, open(sp, "w"), indent=0)
    sys.exit(0)
digest_due = 8 <= now.hour < 12 and st.get("digest") != now.strftime("%Y-%m-%d")
if os.environ.get("DIGEST") == "1" or (digest_due and owner):
    # Ertalabki eslatma: bugungi postlar ro'yxati — egasiga shaxsiy xabar
    if not owner:
        sys.exit("Egasining chat id'si yo'q — botga /start yozing")
    today = now.strftime("%Y-%m-%d")
    kun = ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"][now.weekday()]
    lines, groups = [], {}
    for p in sorted(posts, key=lambda x: (x["at"], x["id"])):
        if p["at"].startswith(today):
            groups.setdefault((p["at"][11:], p["kind"], p.get("ready"), p["title"].split(" ")[0] if p["kind"] == "quiz" else p["id"]), []).append(p)
    warn = 0
    for (hm, kind, _, _), ps in groups.items():
        p = ps[0]
        if kind == "quiz" and len(ps) > 1:
            title, icon = f"{len(ps)} ta test", "✅"
        else:
            title = p["title"].split(" (")[0]
            if not p.get("ready"):
                icon = "❌ matn yozilmagan"; warn += 1
            elif p.get("needs_media") and media_for(p["id"]) is None:
                icon = f"⚠️ fayl kerak: media/{p['id']}.pdf|mp4|jpg"; warn += 1
            else:
                icon = "✅"
        lines.append(f"🕐 {hm} — {title}\n      {icon}")
    if lines:
        head = f"☀️ Bugun, {now.strftime('%d.%m')} ({kun}) — @{USERNAME} da {len(lines)} ta post:\n\n"
        tail = f"\n\n⚠️ {warn} ta post tayyor emas — chiqmaydi." if warn else "\n\nHammasi tayyor ✅"
        text = head + "\n".join(lines) + tail
    else:
        text = f"☀️ Bugun, {now.strftime('%d.%m')} ({kun}) — rejada post yo'q."
    text += "\n\n" + site_status()
    api("sendMessage", {"chat_id": owner, "text": text})
    print(text)
    # Postlarning o'zi — kanalda qanday ko'rinsa, shunday (oldindan ko'rish)
    for (hm, kind, _, _), ps in groups.items():
        p = ps[0]
        if not p.get("ready"):
            continue
        api("sendMessage", {"chat_id": owner, "text": f"⬇️ {hm} da chiqadi:", "disable_notification": "true"})
        if kind == "quiz" and len(ps) > 1:
            body = f"🧠 {hm} — {len(ps)} ta test (to'g'ri javoblar bilan):\n\n" + "\n\n".join(
                f"{i}. {x['question'].split(chr(10)*2, 1)[-1]}\n✅ {x['options'][x['correct']]}" for i, x in enumerate(ps, 1))
            for k in range(0, len(body), 4000):
                api("sendMessage", {"chat_id": owner, "text": body[k:k+4000], "disable_notification": "true"})
        else:
            try:
                send(p, chat=owner)
            except RuntimeError as e:
                print("oldindan ko'rish xatosi:", p["id"], e)
                if p["kind"] == "poll":
                    api("sendMessage", {"chat_id": owner, "disable_notification": "true",
                                        "text": "📊 " + p["question"] + "\n\n" + "\n".join("• " + o for o in p["options"])})
        if not DRY:
            time.sleep(1)
    st["digest"] = now.strftime("%Y-%m-%d")
    if not DRY:
        json.dump(st, open(sp, "w"), indent=0)


if os.environ.get("TEST"):
    # Sinov: postni kanalga yuboradi, 60 soniyadan keyin o'chiradi; state.json ga yozilmaydi
    import time as _t
    tp = next((x for x in posts if x.get("id") == os.environ["TEST"]), None)
    if not tp:
        sys.exit("Post topilmadi: " + os.environ["TEST"])
    send(tp)
    mids = list(KB_MID)
    print("sinov yuborildi:", mids, GROUP_MSGS)
    _t.sleep(60)
    for gch, gid in GROUP_MSGS:
        try: api("deleteMessage", {"chat_id": gch, "message_id": gid})
        except Exception as e: print("guruh o'chirish:", e)
    for mid in mids:
        try: api("deleteMessage", {"chat_id": ch, "message_id": mid}); print("o'chirildi", mid)
        except Exception as e: print("o'chirish xato:", e)
    sys.exit(0)

if os.environ.get("IZOH"):
    # Avval yuborilgan postlarga izoh tugmasini qo'shish: run.json {"izoh": "12,13,14"}
    for _m in os.environ["IZOH"].split(","):
        if _m.strip().isdigit():
            add_comment_button(int(_m))
    sys.exit(0)

if os.environ.get("PROFILE") == "1":
    # Kanal bio'si va avatarini yangilash (bot uchun "Kanal profilini o'zgartirish" huquqi kerak)
    desc = open(f"{D}/profile/description.txt", encoding="utf-8").read().strip()
    # Botning o'z profili — kanal nomiga moslab
    for m, f in (("setMyName", {"name": "Avtomobil Yo'llari UZ"}),
                 ("setMyShortDescription", {"short_description": "Avtomobil Yo'llari UZ kanali boti · t.me/yol_muhandis · avtomobil-yollari.github.io"}),
                 ("setMyDescription", {"description": "Avtomobil Yo'llari UZ — yo'l loyihalash va qurilishi bo'yicha kanal.\n\nKanal: https://t.me/yol_muhandis\nSayt: https://avtomobil-yollari.github.io/"})):
        try:
            api(m, f); print(m, "ok")
        except Exception as e:
            print(m, "xato:", e)
    try:
        api("setChatDescription", {"chat_id": ch, "description": desc})
        print("Bio yangilandi")
    except RuntimeError as e:
        print("Bio o'zgarmadi:", e)
    try:
        api("setChatPhoto", {"chat_id": ch}, "photo", f"{D}/profile/avatar.png")
        print("Avatar yangilandi")
    except Exception as e:
        print("Avatar o'zgarmadi:", e)
    sys.exit(0)

sent_any = False
for p in sorted(posts, key=lambda x: (x["at"], x["id"])):
    if p["id"] in st["sent"]:
        continue
    at = datetime.datetime.strptime(p["at"], "%Y-%m-%d %H:%M")
    if not (at <= now <= at + WINDOW):
        continue
    if not p.get("ready"):
        print(f"o'tkazildi (tayyor emas): {p['id']} — {p.get('title','')}")
        continue
    try:
        r = send(p)
    except RuntimeError as e:
        print(f"XATO {p['id']}: {e}")
        continue
    if r is None:
        print(f"o'tkazildi (media yo'q: media/{p['id']}.*): {p['id']}")
        continue
    st["sent"].append(p["id"])
    sent_any = True
    print(f"yuborildi {p['id']} ({p['kind']}): https://t.me/{USERNAME}/{r['result']['message_id']}")
    if not DRY:
        json.dump(st, open(sp, "w"), indent=0)  # har postdan keyin saqlaymiz
        time.sleep(3)

if not sent_any:
    print("yuboriladigan post yo'q")
