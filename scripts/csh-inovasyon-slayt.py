import sys,copy
from pptx import Presentation
from pptx.util import Inches
src,out=sys.argv[1],sys.argv[2]
p=Presentation(src)
KEEP=27
lst=p.slides._sldIdLst
for i,sid in enumerate(list(lst)):
    if i!=KEEP:
        p.part.drop_rel(sid.rId); lst.remove(sid)
s=p.slides[0]
S={sh.shape_id:sh for sh in s.shapes}
def setp(sh,pi,texts):
    pa=sh.text_frame.paragraphs[pi]; rs=pa.runs
    for k,r in enumerate(rs): r.text=texts[k] if k<len(texts) else ''
def rm(*ids):
    for i in ids: e=S[i]._element; e.getparent().remove(e)
# üst şerit ve sol panel
setp(S[9],0,["MAKALE - 17"])
setp(S[22],0,["2026-2027"])
setp(S[19],1,["Deneysel Çalışma Sürüyor"])
team=["Çalışma Ekibi:","Barış Basmacı","Müge Sarı Yılmaz","Nevin Karamahmut Mermer"]
for i in range(6): setp(S[16],i,[team[i]] if i<len(team) else [""])
# başlık
setp(S[2],0,["Synthesis of Calcium Silicate Hydrate from Waste Eggshell and Investigation of Its Application Area",
             "Atık Yumurta Kabuğundan Kalsiyum Silikat Hidrat Sentezi ve Uygulama Alanının İncelenmesi"])
setp(S[3],0,["Çalışma Konusu: ","Atık yumurta kabuğu kaynaklı CaO ile C-S-H sentezi ve çimento harçlarında erken dayanımı artıran tohumlama katkısı olarak kullanımı"])
# strateji kutuları
setp(S[20],0,["Sürdürülebilirlik Faaliyetleri ile \"Ortak Değer\" Yaratmak"])
setp(S[10],0,["Kaynak Kullanımının Azaltılması"])
# şema
setp(S[201],0,["Şematik Gösterim ","  —  sentezden uygulamaya iş akışı"])
setp(S[205],0,["3 · Karakterizasyon"]); setp(S[205],1,["XRD-Rietveld, FTIR, SEM-EDS, TG/DTA"])
setp(S[206],0,["4 · Harç uygulaması"]); setp(S[206],1,["CEM I 42,5N; %1–5 C-S-H; %0,1 PCE; s/ç 0,35"])
setp(S[209],0,["Dayanım ve hidratasyon takibi"]); setp(S[209],1,["Eğilme/basınç 2-7-28 gün (TS EN 196-1) + XRD-Rietveld/FTIR"])
setp(S[210],0,["Hedef kazanım: ","Referansa göre ≥ %10 erken yaş dayanım artışı ve ithal ticari C-S-H katkılarına yerli, atık kaynaklı alternatif"])
tree=S[205]._element.getparent()
def clone(sh,x,y,lines,nid):
    e=copy.deepcopy(sh._element); tree.append(e)
    from pptx.shapes.autoshape import Shape
    new=[z for z in s.shapes if z._element is e][0]
    e.nvSpPr.cNvPr.set('id',str(nid)); e.nvSpPr.cNvPr.set('name',f'Şema metni {nid}')
    new.left,new.top=Inches(x),Inches(y)
    for i,t in enumerate(lines): setp(new,i,[t])
    return new
w=S[205].width
clone(S[205],8.33,3.7,["1 · Kalsinasyon","Yumurta kabuğu (CaCO₃) → reaktif CaO, 950 °C"],401)
clone(S[205],8.33,4.62,["2 · C-S-H sentezi","CaO + amorf silika, oda sıcaklığı; Ca/Si 0,8–1,6; 24–72 sa"],402)
for nid in (401,402):
    sh=[z for z in s.shapes if z.shape_id==nid][0]; sh.width=Inches(2.67)
# sol sütun okunu ayarla
S[208].top=Inches(5.41); S[208].height=Inches(0.43)
# kaldırılacaklar: K2CO3 şeması ve görselleri
rm(21,311,312,301)
p.save(out)
