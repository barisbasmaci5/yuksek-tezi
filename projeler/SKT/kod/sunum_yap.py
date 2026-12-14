import sys, copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
src, out = sys.argv[1], sys.argv[2]
p = Presentation(src); s = p.slides[0]
NAVY = RGBColor(0x1B, 0x38, 0x60); TEAL = RGBColor(0x21, 0x62, 0x80); LIGHT = RGBColor(0xEA, 0xF0, 0xF6)
GRAY = RGBColor(0x55, 0x5B, 0x66); INK = RGBColor(0x1F, 0x23, 0x2B); WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREEN = RGBColor(0x2E, 0x7D, 0x32); AMBER = RGBColor(0xC7, 0x77, 0x00); GRI = RGBColor(0x8A, 0x91, 0x9C)
F = 'Calibri'
# içerik görselini kaldır
for sh in list(s.shapes):
    if sh.name == 'Resim 2': sh._element.getparent().remove(sh._element)
def set_runs(sh, satirlar):
    """mevcut biçimi koruyarak paragraf metinlerini değiştir"""
    tf = sh.text_frame
    for i, para in enumerate(tf.paragraphs):
        if i < len(satirlar) and para.runs:
            para.runs[0].text = satirlar[i]
            for r in para.runs[1:]: r.text = ''
for sh in s.shapes:
    if not sh.has_text_frame: continue
    t = sh.text_frame.text
    if t.startswith('Mevcut Durum'): set_runs(sh, ['Mevcut Durum:', 'Devam eden'])
    elif t.startswith('Çalışma Ekibi'): set_runs(sh, ['Çalışma Ekibi:', '   Kalekim Ar-Ge'])
    elif t.strip().startswith('2025 - 2026'): set_runs(sh, ['2026'])
# notları temizle
if s.has_notes_slide: s.notes_slide.notes_text_frame.text = ''

def kutu(x, y, w, h, fill=None, line=None, sekil=MSO_SHAPE.RECTANGLE, ad=None, radius=0.08):
    sh = s.shapes.add_shape(sekil, Inches(x), Inches(y), Inches(w), Inches(h))
    if sekil == MSO_SHAPE.ROUNDED_RECTANGLE: sh.adjustments[0] = radius
    if fill is None: sh.fill.background()
    else: sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if line is None: sh.line.fill.background()
    else: sh.line.color.rgb = line; sh.line.width = Pt(0.75)
    st = sh._element.find('{http://schemas.openxmlformats.org/presentationml/2006/main}style')
    if st is not None: sh._element.remove(st)
    if ad: sh.name = ad
    return sh
def yazi(x, y, w, h, parcalar, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, ad=None, shape=None, margin=0.0):
    """parcalar: [[(metin, boyut, kalın, renk, italik), ...], ...] — her iç liste bir paragraf"""
    sh = shape or s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(margin); tf.margin_top = tf.margin_bottom = Inches(0.02)
    for i, para in enumerate(parcalar):
        pg = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        pg.alignment = align
        for metin, boy, kalin, renk, ital in para:
            r = pg.add_run(); r.text = metin; f = r.font
            f.name = F; f.size = Pt(boy); f.bold = kalin; f.italic = ital; f.color.rgb = renk
    if ad: sh.name = ad
    return sh
X0, XW = 3.40, 9.65   # içerik alanı
# başlık
yazi(X0, 1.00, XW, 0.50, [[('Ambalaj Yapısının Raf Ömrüne (SKT) Etkisi', 26, True, NAVY, False)]], align=PP_ALIGN.CENTER, ad='Başlık')
yazi(X0, 1.50, XW, 0.32, [[('Farklı iklim koşullarında ambalaj optimizasyonu — ara sonuçlar', 14, False, GRAY, True)]], align=PP_ALIGN.CENTER, ad='Alt başlık')
# 1) nasıl çalışıldı
yazi(X0, 1.98, 4, 0.30, [[('Nasıl çalışıldı?', 15, True, NAVY, False)]], ad='Bölüm 1')
adim = [('5 ürün, 4 ambalaj', 'Referans + 12, 20 ve 30 µm torba'),
        ('Yaşlandırma', 'Soğuk ve sıcak iklim profili; 45 gün ≈ 2 yıl'),
        ('Mikroyapı', 'XRD ve FTIR: kuru harç ile 1, 7, 28 gün'),
        ('Performans', 'Yapışma, dayanım, su emme; Referansla kıyas')]
bw, gap = 2.18, 0.31
for i, (bas, det) in enumerate(adim):
    x = X0 + i * (bw + gap)
    k = kutu(x, 2.34, bw, 0.92, fill=LIGHT, sekil=MSO_SHAPE.ROUNDED_RECTANGLE, ad=f'Adım {i+1}')
    c = kutu(x + 0.12, 2.48, 0.34, 0.34, fill=NAVY, sekil=MSO_SHAPE.OVAL, ad=f'Adım {i+1} no')
    yazi(0, 0, 0, 0, [[(str(i + 1), 13, True, WHITE, False)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, shape=c)
    yazi(x + 0.55, 2.42, bw - 0.62, 0.80, [[(bas, 13, True, INK, False)], [(det, 11, False, GRAY, False)]], ad=f'Adım {i+1} metin')
    if i < 3:
        a = kutu(x + bw + 0.07, 2.68, 0.17, 0.24, fill=TEAL, sekil=MSO_SHAPE.CHEVRON, ad=f'Ok {i+1}')
# 2) ne bulundu
yazi(X0, 3.46, 4, 0.30, [[('Ne bulundu?', 15, True, NAVY, False)]], ad='Bölüm 2')
kart = kutu(X0, 3.82, 2.75, 2.25, fill=NAVY, sekil=MSO_SHAPE.ROUNDED_RECTANGLE, ad='Ana bulgu kartı', radius=0.06)
yazi(X0 + 0.2, 3.92, 2.35, 2.05, [[('3 / 3', 40, True, WHITE, False)],
                                  [('üründe kuru harçta ön hidratasyon görülmedi', 14, True, WHITE, False)],
                                  [('Macunart, İzolatex Plus ve Technopool; XRD ve FTIR', 11, False, RGBColor(0xC9, 0xD6, 0xE6), False)]], anchor=MSO_ANCHOR.MIDDLE, ad='Ana bulgu metni')
urunler = [
 (GREEN, 'Macunart', 'Olumsuz etki yok. 12 µm her yaşta Referansla aynı ya da üstünde.'),
 (GREEN, 'İzolatex Plus', 'Olumsuz etki yok. 28. günde tüm ambalajlar Referansla aynı ya da üstünde.'),
 (GREEN, 'Technopool', 'Mikroyapıda Referans önde, ancak yapışma ve esneklik Referansla aynı.'),
 (GRI, 'Mastar 10', 'En dengeli hidratasyon 30 µm\'de. Performans verisi bekleniyor.'),
 (AMBER, 'Groutart Rapid', 'Dayanım Referansla aynı ya da yüksek, su emme %20 düşük. 28 günlük betona yapışma ölçülemedi (karotlar koptu).'),
]
yx, yw, rh = X0 + 2.98, XW - 2.98, 0.45
for i, (renk, ad, bulgu) in enumerate(urunler):
    y = 3.82 + i * rh
    if i % 2 == 0: kutu(yx, y, yw, rh, fill=RGBColor(0xF4, 0xF7, 0xFA), ad=f'Satır zemini {i+1}')
    kutu(yx + 0.12, y + 0.16, 0.13, 0.13, fill=renk, sekil=MSO_SHAPE.OVAL, ad=f'Durum {ad}')
    yazi(yx + 0.36, y + 0.03, 1.45, rh - 0.06, [[(ad, 13, True, INK, False)]], anchor=MSO_ANCHOR.MIDDLE, ad=f'Ürün {ad}')
    yazi(yx + 1.82, y + 0.03, yw - 1.9, rh - 0.06, [[(bulgu, 11, False, INK, False)]], anchor=MSO_ANCHOR.MIDDLE, ad=f'Bulgu {ad}')
# lejant
yazi(yx, 6.10, yw, 0.25, [[('● ', 10, False, GREEN, False), ('olumsuz etki yok    ', 10, False, GRAY, False),
                            ('● ', 10, False, AMBER, False), ('ek test gerekli    ', 10, False, GRAY, False), ('● ', 10, False, GRI, False), ('değerlendirme sürüyor', 10, False, GRAY, False)]], ad='Lejant')
# 3) sonuç ve sonraki adımlar
alt = kutu(X0, 6.36, XW, 0.70, fill=LIGHT, sekil=MSO_SHAPE.ROUNDED_RECTANGLE, ad='Sonuç bandı', radius=0.12)
yazi(X0 + 0.2, 6.39, XW - 0.4, 0.64,
     [[('Sonuç: ', 12, True, NAVY, False), ('Yeni torbalar ön hidratasyona yol açmadı; bariyer revizyonu gerekmiyor. Groutart Rapid\'de karar yapışma testine bağlı.', 12, False, INK, False)],
      [('Sonraki adım: ', 12, True, NAVY, False), ('Groutart Rapid yapışma testinin tekrarı · torba su buharı geçirgenliği (WVTR) · iklim profiline göre SKT', 12, False, INK, False)]],
     anchor=MSO_ANCHOR.MIDDLE, ad='Sonuç metni')
p.save(out)
print('ok')
