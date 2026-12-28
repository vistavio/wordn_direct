# Builds the share pages from template.html: index.html (root, English card),
# tr/index.html and en/index.html. Preview readers (WhatsApp, Telegram, X) do not
# run JavaScript, so each language needs its own static page with its own card.
# Run from the repo root: python tools/build_pages.py
import html, os

BASE = "https://vistavio.github.io/wordn_direct/"
CARDS = {
    "tr": ("tr_TR", "Kelime bul, sanal evini döşe. Google Play'den ücretsiz indir."),
    "en": ("en_US", "Find words, decorate your virtual home. Free on Google Play."),
}

def og(lang, url):
    locale, desc = CARDS[lang]
    img = BASE + "og_" + lang + ".jpg"
    tags = [
        ('property', 'og:type', 'website'),
        ('property', 'og:site_name', "Word'n"),
        ('property', 'og:title', "Word'n"),
        ('property', 'og:description', desc),
        ('property', 'og:url', url),
        ('property', 'og:locale', locale),
        ('property', 'og:image', img),
        ('property', 'og:image:width', '1200'),
        ('property', 'og:image:height', '630'),
        ('property', 'og:image:alt', "Word'n"),
        ('name', 'description', desc),
        ('name', 'twitter:card', 'summary_large_image'),
        ('name', 'twitter:title', "Word'n"),
        ('name', 'twitter:description', desc),
        ('name', 'twitter:image', img),
    ]
    return "\n".join('<meta %s="%s" content="%s">' % (k, n, html.escape(v, quote=True)) for k, n, v in tags)

tpl = open("template.html", encoding="utf-8").read()
pages = {"index.html": ("en", BASE)}
for lang in CARDS:
    pages[lang + "/index.html"] = (lang, BASE + lang + "/")
for path, (lang, url) in pages.items():
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    out = tpl.replace("{{LANG}}", lang).replace("{{OG}}", og(lang, url))
    open(path, "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", path)
