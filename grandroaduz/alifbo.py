"""Yangi o'zbek lotin alifbosiga (O'RQ-1184, 2026) o'girish: oʻ→ö, gʻ→ğ, sh→ş, ch→ç, apostrof→ʼ.
HTML teglar, URL, @username va #hashtag ichiga tegmaydi."""
import re

AP = "'‘’ʻʼ`"
_RULES = [
    (re.compile(r"O[" + AP + r"]"), "Ö"), (re.compile(r"o[" + AP + r"]"), "ö"),
    (re.compile(r"G[" + AP + r"]"), "Ğ"), (re.compile(r"g[" + AP + r"]"), "ğ"),
    (re.compile(r"S[Hh]"), "Ş"), (re.compile(r"sh"), "ş"),
    (re.compile(r"C[Hh]"), "Ç"), (re.compile(r"ch"), "ç"),
    (re.compile(r"(?<=[A-Za-zÖöĞğŞşÇç])[" + AP + r"](?=[A-Za-zÖöĞğŞşÇç])"), "ʼ"),
]
_SKIP = re.compile(r"(<[^>]+>|https?://\S+|t\.me/\S+|@\w+|#\w+|[\w.-]+\.(?:uz|io|com|org|ru)\S*)")


# o' + tutuq belgisi (mo'tadil, mo'jiza...) — bu yerda o' emas, o + ʼ
_TUTUQ = re.compile(r"\b([Mm])o['\u2018\u2019\u02bb\u02bc`](tadil|jiza|min|tabar|tamad|tabarlik)", re.U)

def _plain(t):
    t = _TUTUQ.sub(lambda m: m.group(1) + "o\ue000" + m.group(2), t)
    for rx, rep in _RULES:
        t = rx.sub(rep, t)
    t = t.replace("\ue000", "\u02bc")
    return t


def yangi(text):
    if not text:
        return text
    parts = _SKIP.split(text)
    return "".join(p if i % 2 else _plain(p) for i, p in enumerate(parts))


if __name__ == "__main__":
    for s in ["O'zbekiston shahar choy g'alaba ma'no", "<b>Yo'l</b> https://t.me/yol_muhandis #yol_qurilishi ShNQ",
              "Ishlab chiqarish — Sh.Ch. CHORSU"]:
        print(yangi(s))
