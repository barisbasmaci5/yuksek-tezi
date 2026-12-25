# ASES 2026 poster: TR ve EN HTML üretir (70 x 100 cm). Kullanım: python3 poster_uret.py
C = {
"tr": dict(
 lang="tr",
 title="Kalsiyum Oksit ve Amorf Silikanın Ilımlı Koşullarda Reaksiyonuyla Kalsiyum Silikat Hidratın Doğrudan Sentezi",
 aff=["Yüksek Lisans Öğrencisi, Yıldız Teknik Üniversitesi, Fen Bilimleri Enstitüsü, Kimya Mühendisliği, Türkiye, barisbasmaci@gmail.com, ORCID: 0009-0007-6932-1581",
      "Prof. Dr., Yıldız Teknik Üniversitesi, Kimya-Metalurji Fakültesi, Kimya Mühendisliği Bölümü, Türkiye, mugesari@yildiz.edu.tr, ORCID: 0000-0003-0441-7586",
      "Dr., Ar-Ge Şef Mühendisi, Kalekim, Kimya Mühendisliği, Türkiye, nevinmermer@kale.com.tr, ORCID: 0000-0001-6645-4724"],
 h=dict(intro="Giriş",mm="Materyal ve Yöntem",res="Bulgular",disc="Tartışma",conc="Sonuç",ack="Teşekkür",ref="Referanslar"),
 intro=["Çimento üretimi, büyük ölçüde klinker üretimi nedeniyle antropojenik CO₂ salımlarında önemli bir paya sahiptir. Bağlayıcılarda klinker oranının azaltılması temel stratejilerden biridir (Scrivener vd., 2018).",
        "Kalsiyum silikat hidrat (C-S-H), hidrate portland çimentosunun ana bağlayıcı fazıdır (Richardson, 2008). Sentetik C-S-H tohumlarının çimento hidratasyonunu hızlandırdığı bildirilmiştir (Thomas vd., 2009).",
        "Ancak yaygın sentez yolları yüksek sıcaklık ve basınçta hidrotermal işlem ya da sodyum silikat, kalsiyum nitrat gibi çözünür öncüller gerektirmektedir. Bu durum enerji gereksinimini artırmakta ve yan ürün tuzu oluşturmaktadır.",
        "<b>Amaç:</b> CaO ve amorf silikanın sulu ortamda, otoklav kullanılmadan, 40 °C'de ve 1 günde doğrudan reaksiyonuyla C-S-H sentezlemek."],
 steps=[("CaO + H₂O","Polipropilen kapta oda sıcaklığında karıştırma → Ca(OH)₂"),
        ("+ Amorf SiO₂","Kuvvetli karıştırma altında yavaş ekleme; Ca/Si ≈ 1,5 (mol)"),
        ("Yaşlandırma","Sıkıca kapalı kapta 40 °C'de 1 gün; karbonatlaşma ve su kaybı sınırlandırılır"),
        ("Son işlem","Süzme, deiyonize su ile yıkama, 60 °C'de kurutma"),
        ("Karakterizasyon","XRD (Cu Kα, 40 kV / 30 mA, 2θ = 5–70°) ve ATR-FTIR (4000–650 cm⁻¹)")],
 res_txt=["<b>XRD:</b> En şiddetli yansıma 29,35°'de (d ≈ 3,04 Å) geniş bir pik olarak gözlenmiştir (YDTG ≈ 0,84°). 31,95° (2,80 Å) ve 49,99° (1,82 Å) yansımaları C-S-H ile uyumludur.",
          "18,0°, 34,1° ve 47,1°'deki zayıf pikler az miktarda kalıntı portlandite, Ca(OH)₂, aittir.",
          "<b>FTIR:</b> En güçlü bant 965 cm⁻¹'dedir (Si–O gerilmesi). 662 cm⁻¹ bandı Si–O–Si bükülmesine, 1486 ve 875 cm⁻¹ bantları karbonata, 3400 ve 1632 cm⁻¹ bantları suya aittir."],
 f1="<b>Şekil 1.</b> Sentezlenen ürünün XRD deseni.",
 f2="<b>Şekil 2.</b> Sentezlenen ürünün FTIR spektrumu.",
 disc=["Geniş ve düşük şiddetli yansımalar, düşük düzenli, nanokristalin bir C-S-H yapısına işaret etmektedir (Richardson, 2008).",
       "965 cm⁻¹ bandı, C-S-H silikat zincirlerindeki Si–O gerilmesi için bildirilen konumla uyumludur (Yu vd., 1999).",
       "Portlandit piklerinin zayıf olması ve 3640 cm⁻¹'de keskin O–H bandının belirgin olmaması, Ca(OH)₂'nin büyük ölçüde silikayla tepkimeye girdiğini göstermektedir.",
       "29,4° yansıması kalsitle çakıştığından karbonat XRD ile tek başına ayrılamamaktadır. FTIR karbonat bantları kısmi karbonatlaşmayı göstermektedir."],
 conc=["CaO ve amorf silikadan otoklavsız, 40 °C'de 1 günde ve yan ürün tuzu oluşturmadan C-S-H elde edilmiştir.",
       "Ürün baskın olarak düşük düzenli C-S-H içermekte; az miktarda portlandit ve karbonat bulunmaktadır.",
       "Yöntem, düşük enerjili C-S-H tohumu üretimi için bir referans sistem sunmaktadır. Sonraki aşamada alternatif kalsiyum kaynakları ve çimento harçlarında tohumlama etkisi incelenecektir."],
 ack="Bu çalışma, Yıldız Teknik Üniversitesi Bilimsel Araştırma Projeleri Koordinatörlüğü tarafından FYL-2026-7646 numaralı proje ile desteklenmiştir.",
 lab=dict(C="C-S-H", P="Portlandit")),
"en": dict(
 lang="en",
 title="Direct Synthesis of Calcium Silicate Hydrate through the Reaction of Calcium Oxide and Amorphous Silica under Mild Conditions",
 aff=["MSc Student, Yıldız Technical University, Graduate School of Science and Engineering, Chemical Engineering, Türkiye, barisbasmaci@gmail.com, ORCID: 0009-0007-6932-1581",
      "Prof. Dr., Yıldız Technical University, Faculty of Chemical and Metallurgical Engineering, Chemical Engineering, Türkiye, mugesari@yildiz.edu.tr, ORCID: 0000-0003-0441-7586",
      "Dr., R&amp;D Chief Engineer, Kalekim, Chemical Engineering, Türkiye, nevinmermer@kale.com.tr, ORCID: 0000-0001-6645-4724"],
 h=dict(intro="Introduction",mm="Material and Method",res="Findings",disc="Discussion",conc="Conclusion",ack="Acknowledgement",ref="References"),
 intro=["Cement production accounts for a substantial share of anthropogenic CO₂ emissions, mainly because of clinker manufacture. Reducing the clinker content of binders is a key strategy (Scrivener et al., 2018).",
        "Calcium silicate hydrate (C-S-H) is the principal binding phase of hydrated Portland cement (Richardson, 2008). Synthetic C-S-H seeds have been reported to accelerate cement hydration (Thomas et al., 2009).",
        "However, common synthesis routes rely on hydrothermal treatment at elevated temperature and pressure or on soluble precursors such as sodium silicate and calcium nitrate, which raise energy demand and generate by-product salts.",
        "<b>Aim:</b> to synthesize C-S-H by the direct reaction of CaO with amorphous silica in water at 40 °C within 1 day, without autoclaving."],
 steps=[("CaO + H₂O","Stirred at room temperature in a polypropylene vessel → Ca(OH)₂"),
        ("+ Amorphous SiO₂","Added slowly under vigorous stirring; Ca/Si ≈ 1.5 (molar)"),
        ("Ageing","Tightly sealed vessel at 40 °C for 1 day to limit carbonation and water loss"),
        ("Work-up","Filtration, washing with deionized water, drying at 60 °C"),
        ("Characterization","XRD (Cu Kα, 40 kV / 30 mA, 2θ = 5–70°) and ATR-FTIR (4000–650 cm⁻¹)")],
 res_txt=["<b>XRD:</b> The strongest reflection appears as a broad peak at 29.35° (d ≈ 3.04 Å; FWHM ≈ 0.84°). Reflections at 31.95° (2.80 Å) and 49.99° (1.82 Å) are consistent with C-S-H.",
          "Weak peaks at 18.0°, 34.1° and 47.1° belong to a small amount of residual portlandite, Ca(OH)₂.",
          "<b>FTIR:</b> The strongest band is at 965 cm⁻¹ (Si–O stretching). The 662 cm⁻¹ band is assigned to Si–O–Si bending, 1486 and 875 cm⁻¹ to carbonate, and 3400 and 1632 cm⁻¹ to water."],
 f1="<b>Figure 1.</b> XRD pattern of the synthesized product.",
 f2="<b>Figure 2.</b> FTIR spectrum of the synthesized product.",
 disc=["Broad, low-intensity reflections point to a poorly ordered, nanocrystalline C-S-H (Richardson, 2008).",
       "The 965 cm⁻¹ band agrees with the position reported for Si–O stretching in C-S-H silicate chains (Yu et al., 1999).",
       "Weak portlandite peaks and the absence of a sharp O–H band at 3640 cm⁻¹ indicate that Ca(OH)₂ largely reacted with the silica.",
       "Because the 29.4° reflection overlaps with calcite, carbonate cannot be resolved by XRD alone. The FTIR carbonate bands indicate partial carbonation."],
 conc=["C-S-H was obtained from CaO and amorphous silica at 40 °C within 1 day, without autoclaving and without by-product salts.",
       "The product consists mainly of poorly ordered C-S-H with minor portlandite and carbonate.",
       "The route offers a reference system for low-energy C-S-H seed production. Alternative calcium sources and the seeding effect in cement mortars will be studied next."],
 ack="The authors thank the Scientific Research Projects Coordination Unit of Yıldız Technical University for financially supporting this study under Project No. FYL-2026-7646.",
 lab=dict(C="C-S-H", P="Portlandite")),
}
REFS=["Richardson, I. G. (2008). The calcium silicate hydrates. <i>Cement and Concrete Research, 38</i>(2), 137–158. https://doi.org/10.1016/j.cemconres.2007.11.005",
 "Scrivener, K. L., John, V. M., &amp; Gartner, E. M. (2018). Eco-efficient cements: Potential economically viable solutions for a low-CO<sub>2</sub> cement-based materials industry. <i>Cement and Concrete Research, 114</i>, 2–26. https://doi.org/10.1016/j.cemconres.2018.03.015",
 "Thomas, J. J., Jennings, H. M., &amp; Chen, J. J. (2009). Influence of nucleation seeding on the hydration mechanisms of tricalcium silicate and cement. <i>The Journal of Physical Chemistry C, 113</i>(11), 4327–4334. https://doi.org/10.1021/jp809811w",
 "Yu, P., Kirkpatrick, R. J., Poe, B., McMillan, P. F., &amp; Cong, X. (1999). Structure of calcium silicate hydrate (C-S-H): Near-, mid-, and far-infrared spectroscopy. <i>Journal of the American Ceramic Society, 82</i>(3), 742–748. https://doi.org/10.1111/j.1151-2916.1999.tb01826.x"]

CSS="""
@page{size:700mm 1000mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:700mm;height:1000mm;background:#fff}
body{font-family:"Times New Roman","Liberation Serif",Times,serif;color:#111;font-size:29pt;line-height:1.24}
.frame{position:absolute;inset:8mm;border:5mm solid #1f4a2e;padding:10mm 16mm;display:flex;flex-direction:column}
header{display:grid;grid-template-columns:95mm 1fr 95mm;align-items:start;gap:10mm;border-bottom:2.5mm solid #1f4a2e;padding-bottom:7mm}
.logos{display:flex;flex-direction:column;gap:6mm}
.logo{border:1.2mm dashed #9aa;height:45mm;display:flex;align-items:center;justify-content:center;color:#889;font-size:24pt;text-align:center;border-radius:3mm}
.logo img{max-width:100%;max-height:100%}
.ttl{text-align:center}
h1{font-size:54pt;line-height:1.1;color:#1f4a2e;margin-bottom:5mm}
.au{font-size:36pt;margin-bottom:4mm}
.au u{text-decoration-thickness:1.2mm;text-underline-offset:2.5mm}
.af{font-size:28.5pt;line-height:1.2;color:#333}
.af p{margin-top:1.5mm}
main{flex:1;display:grid;grid-template-columns:1.12fr 1fr;gap:14mm;padding-top:8mm}
section{margin-bottom:7mm}
h2{font-size:40pt;color:#fff;background:#1f4a2e;padding:2mm 6mm;border-radius:2mm;margin-bottom:5mm;display:inline-block}
p.t{margin-bottom:4mm;text-align:justify;hyphens:auto}
ul{padding-left:11mm}li{margin-bottom:3.5mm}
.flow{display:flex;flex-direction:column;gap:0}
.st{display:grid;grid-template-columns:78mm 1fr;border:1mm solid #1f4a2e;border-radius:3mm;overflow:hidden}
.st b{background:#e3ece5;color:#1f4a2e;padding:3mm 4mm;display:flex;align-items:center;font-size:29pt;line-height:1.1}
.st span{padding:3mm 5mm}
.ar{text-align:center;color:#1f4a2e;font-size:32pt;line-height:1;height:9mm}
figure{margin:2mm 0 5mm}
figure img{width:100%;display:block}
figcaption{font-size:29pt;text-align:center;margin-top:1mm}
footer{border-top:2.5mm solid #1f4a2e;padding-top:5mm;display:grid;grid-template-columns:1fr;gap:3mm}
.refs{font-size:28.5pt;line-height:1.15}
.refs p{padding-left:12mm;text-indent:-12mm;margin-bottom:2mm}
"""
def build(lg):
    d=C[lg]; h=d["h"]
    flow="".join((f'<div class="ar">▼</div>' if i else "")+f'<div class="st"><b>{a}</b><span>{b}</span></div>' for i,(a,b) in enumerate(d["steps"]))
    li=lambda xs:"<ul>"+"".join(f"<li>{x}</li>" for x in xs)+"</ul>"
    aff="".join(f"<p><sup>{i+1}</sup> {a}</p>" for i,a in enumerate(d["aff"]))
    return f"""<!DOCTYPE html><html lang="{d['lang']}"><head><meta charset="utf-8"><title>ASES 2026 poster ({lg.upper()})</title><style>{CSS}</style></head><body><div class="frame">
<header><div class="logos"><div class="logo">YTÜ<br>logo</div></div>
<div class="ttl"><h1>{d['title']}</h1>
<div class="au"><u><b>Barış BASMACI</b></u><sup>1</sup>, Müge SARI YILMAZ<sup>2*</sup>, Nevin KARAMAHMUT MERMER<sup>3</sup></div>
<div class="af">{aff}</div></div>
<div class="logos"><div class="logo">{'Sempozyum' if lg=='tr' else 'Symposium'}<br>logo</div></div></header>
<main><div>
<section><h2>{h['intro']}</h2>{''.join(f'<p class="t">{x}</p>' for x in d['intro'])}</section>
<section><h2>{h['mm']}</h2><div class="flow">{flow}</div></section>
<section><h2>{h['disc']}</h2>{li(d['disc'])}</section>
<section><h2>{h['ack']}</h2><p class="t">{d['ack']}</p></section>
</div><div>
<section><h2>{h['res']}</h2>
<figure><img src="xrd_{lg}.svg"><figcaption>{d['f1']}</figcaption></figure>
<figure><img src="ftir_{lg}.svg"><figcaption>{d['f2']}</figcaption></figure>
{li(d['res_txt'])}</section>
<section><h2>{h['conc']}</h2>{li(d['conc'])}</section>
</div></main>
<footer><div><h2>{h['ref']}</h2><div class="refs">{''.join(f'<p>{r}</p>' for r in REFS)}</div></div></footer>
</div></body></html>"""
for lg in C: open(f"poster_{lg}.html","w").write(build(lg))
