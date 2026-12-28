# wordn_direct

Ara sayfa: Word'n ayarlarındaki "Bizi tavsiye edin" bağlantısı buraya gelir.
Android telefonlar Google Play sayfasına (com.vistavio.wordn) gider, kampanya
`referrer` parametresiyle. iPhone için App Store adresi çıkana kadar "çok yakında" yazar.

GitHub Pages: vistavio/wordn_direct, ana dal, kök dizin. Adres:
https://vistavio.github.io/wordn_direct/

## Önizleme kartları (dil başına)

WhatsApp/Telegram önizlemesi JavaScript çalıştırmaz; bu yüzden her dilin kendi
durağan sayfası ve kartı var: `/tr/` → `og_tr.jpg`, `/en/` → `og_en.jpg`, kök `/`
İngilizce kartı kullanır. Oyun, kendi dilinin sayfasını paylaşır.

- `template.html`: tek kaynak. Sayfaları elle düzenleme; şablonu değiştirip
  `python tools/build_pages.py` çalıştır (index.html, tr/, en/ üretilir).
- `python tools/build_cards.py`: kart görsellerini ve `_onizleme/` altına
  WhatsApp benzeri örnekleri çizer (örnekler depoya girmez).
- Yeni dil: iki betikteki tablolara dili ekle, ikisini de çalıştır.
