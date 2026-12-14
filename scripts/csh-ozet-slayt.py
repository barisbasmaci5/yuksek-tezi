import sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
out=sys.argv[1]
C=lambda h:RGBColor.from_string(h)
DARK,GREY,RED,BLUE,BLUE2,NAVY,LBLUE='1A1A1A','595959','D81E24','4F81BC','2E5E9E','1F3864','4F81BC'
p=Presentation(); p.slide_width=Emu(12192000); p.slide_height=Emu(6858000)
s=p.slides.add_slide(p.slide_layouts[6])
def box(x,y,w,h,fill=None,shape=MSO_SHAPE.RECTANGLE,line=None):
    sh=s.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h))
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb=C(fill)
    else: sh.fill.background()
    if line: sh.line.color.rgb=C(line); sh.line.width=Pt(1)
    else: sh.line.fill.background()
    sh.shadow.inherit=False
    from pptx.oxml.ns import qn
    st=sh._element.find(qn('p:style'))
    if st is not None: sh._element.remove(st)
    if shape==MSO_SHAPE.ROUNDED_RECTANGLE: sh.adjustments[0]=0.08
    return sh
def text(sh,parts,size,color=DARK,bold=False,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.MIDDLE,m=0.08):
    tf=sh.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
    for a in ('margin_left','margin_right'): setattr(tf,a,Inches(m))
    tf.margin_top=tf.margin_bottom=Inches(0.03)
    if isinstance(parts,str): parts=[[(parts,bold)]]
    for i,para in enumerate(parts):
        pa=tf.paragraphs[0] if i==0 else tf.add_paragraph(); pa.alignment=align
        for t,b in para:
            r=pa.add_run(); r.text=t; f=r.font; f.name='Arial'; f.size=Pt(size); f.bold=b; f.color.rgb=C(color)
    return sh
def tb(x,y,w,h,parts,size,**k): return text(s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)),parts,size,**k)
# başlık bloğu
tb(0.55,0.24,8.0,0.5,"Devam Eden Projeler",24,bold=True,m=0)
tb(6.5,0.32,6.28,0.35,"Yüksek Lisans Tezi  •  YTÜ BAP FYL-2026-7646",12,color=GREY,align=PP_ALIGN.RIGHT,m=0)
tb(0.55,0.8,12.2,0.72,"Atık Yumurta Kabuğundan Kalsiyum Silikat Hidrat (C-S-H) Sentezi ve\nÇimentoda Çekirdekleyici Katkı Olarak Kullanımı",18,bold=True,m=0)
tb(0.55,1.55,12.2,0.3,"Ticari sentetik C-S-H yerine atık kaynaklı, yerli ve düşük maliyetli tohumlama (seeding) katkısı",12.5,bold=True,m=0)
cols=[
 ("Projeyi Belirleyen İhtiyaçlar",[
   [("Çimento, küresel CO₂ salımının ",False),("~%8'i",True)],
   [("Klinker azaltımı → ",False),("erken dayanım kaybı",True)],
   [("Ticari C-S-H katkıları ",False),("pahalı, ithal ve enerji yoğun",True)],
   [("Yumurta kabuğu: ",True),("yüksek saflıkta CaCO₃; Türkiye'de >200.000 t/yıl atık",False)]]),
 ("Yapılan Faaliyetler",[
   [("Kalsinasyon: ",True),("yumurta kabuğu → reaktif CaO (950 °C)",False)],
   [("Sentez: ",True),("CaO + amorf silika, oda sıcaklığı; Ca/Si 0,8–1,6; 24–72 sa",False)],
   [("Karakterizasyon: ",True),("XRD-Rietveld, FTIR, SEM-EDS, TG/DTA",False)],
   [("Uygulama: ",True),("CEM I 42,5N harç, %1–5 C-S-H, %0,1 PCE, s/ç 0,35; 2-7-28 gün dayanım",False)]]),
 ("Bulgular ve Mevcut Durum",[
   [("Ön çalışma (ticari C-S-H): ",True),("C₃S+C₂S ~%78 → ~%39; etrenjit+portlandit %40–44",False)],
   [("Ön çalışma: ",True),("%2 katkı optimum; %4 ve üzeri hidratasyonu olumsuz etkiledi",False)],
   [("Sentez sürüyor: ",True),("XRD ve FTIR analizleri yapıldı, değerlendirme devam ediyor",False)],
   [("Uygulama: ",True),("harç deneyleri sentez tamamlanınca başlayacak",False)]]),
 ("Hedefler ve Beklenen Çıktılar",[
   [("Başarı ölçütü: ",True),("referansa göre ≥ %10 erken yaş dayanım artışı",False)],
   [("Sentez: ",True),("en yüksek C-S-H içeriği için optimum Ca/Si ve süre",False)],
   [("Uygulama: ",True),("optimum katkı oranı (%1–5)",False)],
   [("Katkı: ",True),("atık değerlendirme + düşük karbonlu çimento; tez ve kongre bildirisi",False)]]),
]
x0,gap,top=0.55,0.17,2.0
w=(12.78-x0-3*gap)/4
for i,(head,items) in enumerate(cols):
    x=x0+i*(w+gap)
    tb(x,top,w,0.45,head,12,color=RED,bold=True,anchor=MSO_ANCHOR.BOTTOM,m=0)
    y=top+0.55; h=0.86
    for j,it in enumerate(items):
        fill=BLUE2 if j==1 else BLUE
        text(box(x,y,w,h,fill,MSO_SHAPE.ROUNDED_RECTANGLE),[it],9.5,color='FFFFFF')
        y+=h+0.1
# alt bilgi
tb(0.55,6.62,6.0,0.25,"Sınıflandırma: HİZMETE ÖZEL",8.5,color=GREY,m=0)
sq=box(10.86,6.64,0.19,0.19,RED)
tb(10.55,6.5,2.28,0.4,"Kalekim®",20,color=NAVY,bold=True,align=PP_ALIGN.RIGHT,m=0)
tb(10.55,6.9,2.28,0.25,"Daima en iyi",10,color=LBLUE,align=PP_ALIGN.RIGHT,m=0)
p.save(out)
