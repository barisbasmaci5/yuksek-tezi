import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
src, out = sys.argv[1], sys.argv[2]
p = Presentation(src)
NAVY = RGBColor(0x1B, 0x38, 0x60); TEAL = RGBColor(0x21, 0x62, 0x80); LIGHT = RGBColor(0xEA, 0xF0, 0xF6)
ZEBRA = RGBColor(0xF4, 0xF7, 0xFA); GRAY = RGBColor(0x55, 0x5B, 0x66); INK = RGBColor(0x1F, 0x23, 0x2B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); PALE = RGBColor(0xC9, 0xD6, 0xE6)
GREEN = RGBColor(0x2E, 0x7D, 0x32); AMBER = RGBColor(0xC7, 0x77, 0x00); GRI = RGBColor(0x8A, 0x91, 0x9C)
COLD = RGBColor(0x2A, 0x78, 0xD6); HOT = RGBColor(0xD9, 0x59, 0x26)
F = 'Calibri'; X0, XW = 3.40, 9.65
PNS = '{http://schemas.openxmlformats.org/presentationml/2006/main}'

def cerceve(s):
    for sh in list(s.shapes):
        if sh.name == 'Resim 2': sh._element.getparent().remove(sh._element)
    def set_runs(sh, satirlar):
        for i, para in enumerate(sh.text_frame.paragraphs):
            if i < len(satirlar) and para.runs:
                para.runs[0].text = satirlar[i]
                for r in para.runs[1:]: r.text = ''
    for sh in s.shapes:
        if not sh.has_text_frame: continue
        t = sh.text_frame.text
        if t.startswith('Mevcut Durum'): set_runs(sh, ['Mevcut Durum:', 'Devam eden'])
        elif t.startswith('Çalışma Ekibi'): set_runs(sh, ['Çalışma Ekibi:', '   Kalekim Ar-Ge'])
        elif t.strip().startswith('2025 - 2026'): set_runs(sh, ['2026'])
    if s.has_notes_slide: s.notes_slide.notes_text_frame.text = ''

def kutu(s, x, y, w, h, fill=None, line=None, sekil=MSO_SHAPE.RECTANGLE, ad=None, radius=0.08):
    sh = s.shapes.add_shape(sekil, Inches(x), Inches(y), Inches(w), Inches(h))
    if sekil == MSO_SHAPE.ROUNDED_RECTANGLE: sh.adjustments[0] = radius
    if fill is None: sh.fill.background()
    else: sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if line is None: sh.line.fill.background()
    else: sh.line.color.rgb = line; sh.line.width = Pt(0.75)
    st = sh._element.find(PNS + 'style')
    if st is not None: sh._element.remove(st)
    if ad: sh.name = ad
    return sh

def yazi(s, x, y, w, h, parcalar, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, ad=None, shape=None, margin=0.0, bosluk=0):
    sh = shape or s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(margin); tf.margin_top = tf.margin_bottom = Inches(0.02)
    for i, para in enumerate(parcalar):
        pg = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        pg.alignment = align
        if bosluk: pg.space_after = Pt(bosluk)
        for metin, boy, kalin, renk, ital in para:
            r = pg.add_run(); r.text = metin; f = r.font
            f.name = F; f.size = Pt(boy); f.bold = kalin; f.italic = ital; f.color.rgb = renk
    if ad: sh.name = ad
    return sh

def baslik(s, alt):
    yazi(s, X0, 1.00, XW, 0.50, [[('Ambalaj Yapısının Raf Ömrüne (SKT) Etkisi', 26, True, NAVY, False)]], align=PP_ALIGN.CENTER, ad='Başlık')
    yazi(s, X0, 1.50, XW, 0.32, [[(alt, 14, False, GRAY, True)]], align=PP_ALIGN.CENTER, ad='Alt başlık')

def bolum(s, x, y, metin, w=4.5):
    yazi(s, x, y, w, 0.30, [[(metin, 15, True, NAVY, False)]], ad='Bölüm ' + metin)

s1, s2 = p.slides[0], p.slides[1]
for s in (s1, s2): cerceve(s)

# ======================= SAYFA 1: PROJE =======================
baslik(s1, 'Farklı iklim koşullarında ambalaj optimizasyonu — proje tanımı ve deney planı')
cw = (XW - 0.30) / 2
# Neden / Amaç kartları
for i, (bas, govde) in enumerate([
    ('Neden bu proje?', [
        [('2025 raf ömrü çalışmasında, orijinal ambalajında bekleyen ürünlerde raf süresi uzadıkça performans düştü; CAC içeren ürünlerde 6–12. ayda taşlaşma görüldü.', 12, False, INK, False)],
        [('Öneri: nem bariyeri artırılmış ambalaj.', 12, True, INK, False)]]),
    ('Amaç ve beklenen çıktılar', [
        [('Farklı iklimlerde ürün stabilitesini artırmak ve SKT\'yi uzatmak için ambalaj yapısını optimize etmek.', 12, False, INK, False)],
        [('Çıktılar: pazarlara göre daha dayanıklı ürün, daha az kalite kaybı, daha uzun SKT; ticarileşme ve akademik yayın.', 12, False, INK, False)]])]):
    x = X0 + i * (cw + 0.30)
    kutu(s1, x, 2.00, cw, 1.30, fill=LIGHT, sekil=MSO_SHAPE.ROUNDED_RECTANGLE, ad='Kart ' + bas, radius=0.06)
    yazi(s1, x + 0.18, 2.07, cw - 0.36, 0.30, [[(bas, 14, True, NAVY, False)]], ad='Kart başlığı ' + bas)
    yazi(s1, x + 0.18, 2.38, cw - 0.36, 0.85, govde, ad='Kart metni ' + bas, bosluk=2)
# Ürün–ambalaj matrisi
tx, tw = X0, 5.45
bolum(s1, tx, 3.40, 'Ürünler ve ambalajlar')
urun = [('Groutart Rapid', 'Grout harcı · ikili', '✓✓✓✓'), ('Mastar 10', 'Tesviye şapı · üçlü', '–✓✓✓'),
        ('Macunart', 'Yüzey macunu', '✓✓✓✓'), ('İzolatex Plus', 'Su yalıtım harcı · tekli', '✓✓✓✓'),
        ('Technopool', 'Yapıştırıcı · tekli', '✓✓✓–')]
cols = [('Ürün', 1.35), ('Tip · bağlayıcı', 1.98), ('Ref', 0.53), ('12 µm', 0.53), ('20 µm', 0.53), ('30 µm', 0.53)]
rh, ty = 0.33, 3.76
x = tx
for ad, w in cols:
    yazi(s1, x, ty, w, rh, [[(ad, 11, True, WHITE, False)]], align=PP_ALIGN.LEFT if ad in ('Ürün', 'Tip · bağlayıcı') else PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, shape=kutu(s1, x, ty, w, rh, fill=NAVY, ad='Tablo başlık ' + ad), margin=0.06)
    x += w
for r, (ad, tip, isaret) in enumerate(urun):
    y = ty + (r + 1) * rh
    if r % 2 == 1: kutu(s1, tx, y, tw, rh, fill=ZEBRA, ad=f'Tablo zemin {r+1}')
    hucre = [ad, tip] + list(isaret)
    x = tx
    for j, (c, (_, w)) in enumerate(zip(hucre, cols)):
        renk = GREEN if c == '✓' else (GRI if c == '–' else INK)
        yazi(s1, x, y, w, rh, [[(c, 12 if j < 2 else 13, j == 0, renk, False)]],
             align=PP_ALIGN.LEFT if j < 2 else PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, margin=0.06, ad=f'Hücre {r+1}-{j+1}')
        x += w
yazi(s1, tx, ty + 6 * rh + 0.03, tw, 0.25, [[('Ambalajlar: Referans = Kalekim\'in mevcut torbası; 12, 20 ve 30 µm iç filmli torbalar', 10, False, GRAY, True)]], ad='Tablo notu')
# İklim profilleri
px, pw = X0 + tw + 0.30, XW - tw - 0.30
bolum(s1, px, 3.40, 'İklim profilleri')
for i, (ad, renk, rozet, satirlar) in enumerate([
    ('Soğuk profil', COLD, '−15 °C', ['Moskova ve Fransa\'nın soğuk bölgeleri', '−15 ile 20 °C · %75–90 bağıl nem · yağış']),
    ('Sıcak profil', HOT, '45 °C', ['Nairobi, Duhok ve Trablus', '0 ile 45 °C · %20–80 bağıl nem · yağış'])]):
    y = 3.76 + i * 0.86
    kutu(s1, px, y, pw, 0.76, fill=LIGHT, sekil=MSO_SHAPE.ROUNDED_RECTANGLE, ad='Profil ' + ad, radius=0.1)
    c = kutu(s1, px + 0.12, y + 0.10, 0.56, 0.56, fill=renk, sekil=MSO_SHAPE.OVAL, ad='Rozet ' + ad)
    yazi(s1, 0, 0, 0, 0, [[(rozet, 10, True, WHITE, False)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, shape=c)
    yazi(s1, px + 0.80, y + 0.05, pw - 0.88, 0.68, [[(ad, 13, True, INK, False)]] + [[(t, 11, False, GRAY, False)] for t in satirlar],
         anchor=MSO_ANCHOR.MIDDLE, ad='Profil metni ' + ad)
yazi(s1, px, 5.48, pw, 0.28, [[('Atlas iklim simülasyon cihazı · 24 saatlik döngü · 45 gün ≈ 2 yıl', 11, True, TEAL, False)]], ad='Döngü notu')
# Test planı
bolum(s1, X0, 6.02, 'Test planı')
plan = [('Kuru harç', 'XRD ve FTIR ile ön hidratasyon kontrolü'),
        ('Hidrate numune', 'XRD ve FTIR ile 1, 7 ve 28. gün hidratasyon takibi'),
        ('Performans', 'Ürün standardına göre, Referansla karşılaştırmalı; 3 test yapan')]
bw = (XW - 2 * 0.25) / 3
for i, (bas, det) in enumerate(plan):
    x = X0 + i * (bw + 0.25)
    kutu(s1, x, 6.36, bw, 0.66, fill=LIGHT, sekil=MSO_SHAPE.ROUNDED_RECTANGLE, ad='Plan ' + bas, radius=0.1)
    c = kutu(s1, x + 0.12, 6.52, 0.34, 0.34, fill=NAVY, sekil=MSO_SHAPE.OVAL, ad='Plan no ' + bas)
    yazi(s1, 0, 0, 0, 0, [[(str(i + 1), 13, True, WHITE, False)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, shape=c)
    yazi(s1, x + 0.56, 6.37, bw - 0.64, 0.64, [[(bas, 13, True, INK, False)], [(det, 11, False, GRAY, False)]], anchor=MSO_ANCHOR.MIDDLE, ad='Plan metni ' + bas)

# ======================= SAYFA 2: SONUÇLAR =======================
baslik(s2, 'Sonuçlar: Atlas cihazında 45 günlük iklim simülasyonu (≈ 2 yıl) sonrası')
yazi(s2, X0, 1.95, XW, 0.36, [[('Soru: ', 13, True, NAVY, False), ('2 yıllık depolamanın simüle edildiği yeni torbadaki ürün, mevcut Kalekim ambalajındaki (Referans) ürün kadar iyi mi?', 13, False, INK, False)]], anchor=MSO_ANCHOR.MIDDLE, ad='Soru')
YES = RGBColor(0xE3, 0xF1, 0xE4); EQ = RGBColor(0xE6, 0xEC, 0xF3); LOW = RGBColor(0xFB, 0xEE, 0xDC); NA = RGBColor(0xF1, 0xF2, 0xF4)
ST = {'iyi': (YES, GREEN), 'esit': (EQ, NAVY), 'dusuk': (LOW, AMBER), 'yok': (NA, GRI)}
cols = [('Ürün', 1.75), ('Ön hidratasyon (XRD/FTIR)', 1.80), ('Dayanım', 1.80), ('Yapışma', 1.80), ('Öne çıkan', 2.50)]
xs = [X0]
for _, w in cols[:-1]: xs.append(xs[-1] + w)
hy, rh = 2.42, 0.66
kutu(s2, X0, hy, XW, 0.34, fill=NAVY, ad='Tablo başlığı')
for (t, w), x in zip(cols, xs):
    yazi(s2, x + 0.12, hy, w - 0.15, 0.34, [[(t, 11, True, WHITE, False)]], anchor=MSO_ANCHOR.MIDDLE, ad='Başlık ' + t)
def hucre(x, w, y, durum, etiket, detay, ad):
    if durum:
        zem, renk = ST[durum]
        kutu(s2, x + 0.10, y + 0.09, w - 0.25, 0.26, fill=zem, sekil=MSO_SHAPE.ROUNDED_RECTANGLE, ad='Etiket ' + ad, radius=0.5)
        yazi(s2, x + 0.10, y + 0.09, w - 0.25, 0.26, [[(etiket, 11, True, renk, False)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, ad='Etiket metni ' + ad)
        yazi(s2, x + 0.10, y + 0.37, w - 0.15, 0.27, [[(detay, 9, False, GRAY, False)]], align=PP_ALIGN.CENTER, ad='Detay ' + ad)
    else:
        yazi(s2, x + 0.10, y, w - 0.15, rh, [[(etiket, 10, False, INK, False)]], anchor=MSO_ANCHOR.MIDDLE, ad='Hücre ' + ad)
satirlar = [
 ('Technopool', 'yapıştırıcı', GREEN, [('iyi', 'Yok', 'kuru harç'), ('esit', 'Referansla aynı', 'kuru, ıslak, sıcak çekme'), ('esit', 'Referansla aynı', 'açık zaman sonrası'), (None, 'Esneklik ve açık zaman Referansla aynı', '')]),
 ('İzolatex Plus', 'su yalıtım harcı', GREEN, [('iyi', 'Yok', 'kuru harç'), ('esit', 'Referansla aynı', 'kuru ve ıslak çekme'), ('esit', 'Referansla aynı', '28. gün (7. günde altında)'), ('iyi', 'Referanstan iyi', 'çatlak köprüleme')]),
 ('Macunart', 'yüzey macunu', AMBER, [('iyi', 'Yok', 'kuru harç'), ('iyi', 'Referanstan iyi', 'basınç ve eğilme'), ('dusuk', 'Referansın altında', '7. ve 28. gün'), (None, 'İşlenebilirlik Referansla aynı', '')]),
 ('Groutart Rapid', 'grout harcı', AMBER, [(None, '20 µm en dengeli', ''), ('iyi', 'Aynı ya da iyi', 'basınç ve eğilme'), ('dusuk', 'Referansın altında', '28. günde karotlar koptu'), ('iyi', 'Referanstan iyi', 'daha az su emme')]),
 ('Mastar 10', 'Referans yok', GRI, [(None, '30 µm en dengeli', ''), (None, 'Torbalar arasında fark yok', ''), (None, 'Test edilmedi', ''), (None, '30 µm\'de priz daha kısa, aşınma daha düşük', '')]),
]
y0 = hy + 0.34
for i, (ad, tur, renk, hucreler) in enumerate(satirlar):
    y = y0 + i * rh
    if i % 2 == 1: kutu(s2, X0, y, XW, rh, fill=ZEBRA, ad=f'Satır zemini {i+1}')
    kutu(s2, X0 + 0.12, y + rh / 2 - 0.065, 0.13, 0.13, fill=renk, sekil=MSO_SHAPE.OVAL, ad=f'Durum {ad}')
    yazi(s2, X0 + 0.34, y, cols[0][1] - 0.36, rh, [[(ad, 13, True, INK, False)], [(tur, 10, False, GRAY, True)]], anchor=MSO_ANCHOR.MIDDLE, ad=f'Ürün {ad}')
    for j, (durum, et, det) in enumerate(hucreler):
        hucre(xs[j + 1], cols[j + 1][1], y, durum, et, det, f'{ad} {j}')
yl = y0 + 5 * rh + 0.04
yazi(s2, X0, yl, XW, 0.25, [[('● ', 10, False, GREEN, False), ('olumsuz etki yok    ', 10, False, GRAY, False),
     ('● ', 10, False, AMBER, False), ('yapışma Referansın altında, test tekrarlanacak    ', 10, False, GRAY, False), ('● ', 10, False, GRI, False), ('Referans ambalaj yok, torbalar kendi aralarında karşılaştırıldı', 10, False, GRAY, False)]], ad='Lejant')
kutu(s2, X0, 6.52, XW, 0.56, fill=LIGHT, sekil=MSO_SHAPE.ROUNDED_RECTANGLE, ad='Genel sonuç bandı', radius=0.2)
yazi(s2, X0 + 0.2, 6.52, XW - 0.4, 0.56,
     [[('Cevap: ', 12, True, NAVY, False), ('Büyük ölçüde evet. Yeni torbalar ön hidratasyona yol açmadı, dayanım Referansla aynı ya da daha iyi. Tek zayıf nokta Groutart Rapid ve Macunart\'ta betona yapışma.', 12, False, INK, False)]],
     anchor=MSO_ANCHOR.MIDDLE, ad='Genel sonuç metni')
p.save(out); print('ok')
