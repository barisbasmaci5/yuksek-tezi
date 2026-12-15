# İlerleme

Her oturum sonunda güncellenir. En yeni kayıt en üstte.

## Açık işler

- [ ] ASES Bergama özeti (son gün 3 Aralık 2026) gönderime hazır; XRD/FTIR gerçek pik konumları gelince özet/poster güncellenecek (özetteki 29,4°, 32,0°, 50,0° 2θ ve 950–970 cm⁻¹ literatürdeki tipik C-S-H konumları, ölçülmüş bulgu değil; 2θ değerleri Cu Kα varsayımıyla)

- [ ] Konferans özeti: verileri `veriler/` klasörüne, konferans şablonunu `konferans/` klasörüne yükle

- [ ] Konferans: son tarih, özet dili ve sunum türünü öğrenciden al
- [ ] Konferans: deney verileri gelince özeti gerçek sonuçlarla yeniden yaz
- [ ] BAP'taki 20 kaynağı DOI ile doğrulayıp `kaynaklar.bib` dosyasına aktar
- [ ] İzotermal kalorimetre yapılacak mı? (SEM-EDS yapılacak — öğrenci, 2026-11-10)
- [ ] Kaynak gösterme stilini netleştir (APA mı, numaralı mı?)
- [ ] Mevcut kaynakları `kaynakca/kaynaklar.bib` dosyasına aktar

## Kararlar

- Tez dili Türkçe, özet İngilizce de yazılacak.
- Teslim formatı Word (.docx); metin Markdown olarak yazılıp pandoc ile dönüştürülür.
- Saklama: GitHub özel repo.

## Oturum kayıtları

### 2026-12-15
- Kongre belli oldu: ASES VI. Uluslararası Fırat Bilimsel Araştırmalar Kongresi (25–27.12.2026, Elazığ; son özet 15.12.2026). Şablon aynı (öğrenci yükledi, sha256 eşleşti). Öğrenci isteğiyle "pirojenik/fumed" yerine "amorf/amorphous" kullanıldı. Öğrenci isteğiyle sürdürülebilirlik eklendi (girişte klinker/CO₂, sonda düşük enerji ve tuzsuz üretim; anahtar kelime "Sürdürülebilirlik", "Kalsiyum oksit" çıktı; TR 307, EN 357). Öğrenci isteğiyle saflık cümlesi (TR + EN) silindi (TR 290, EN 335). Son: öğrenci isteğiyle yalnızca İngilizce özet (1 sayfa, 312 kelime); kesin miktarlar (4,21 g, 3 g, 100 mL, 30 dk, 2 sa, 3× yıkama, 24 sa) çıkarıldı; Ca/Si ≈ 1,5, 40 °C ve 60 °C kaldı. Betiğe `en` argümanı eklendi. Sonuç verisi olmadığı için XRD ve FTIR yalnızca analiz yöntemi olarak eklendi (EN 349 kelime civarı); öğrenciden XRD/FTIR bulguları istendi. Öğrenci teyidi: 100 mL su; özette yalnızca reçetedeki miktarlar anlatılacak → 0,8–1,6 / 24–72 sa cümlesi çıkarıldı (TR 254, EN 301 kelime).
- Öğrencinin el yazısı sentez reçetesi özete işlendi (TR 266, EN 312 kelime): 4,21 g CaO + suda 30 dk karıştırma (oda sıc.), 3 g fumed silika hızlı karıştırmayla, +2 sa karıştırma, kapalı kapta 40 °C 24 sa, süzme, DI su ile 3× yıkama, 60 °C etüvde 24 sa kurutma. Ca/Si = 0,0751/0,0499 ≈ 1,50 (hesaplandı). 40 °C nedeniyle başlık "ortam koşulları" → "düşük sıcaklıkta / mild conditions". Açık: reçetedeki "100 ml" su hacmi mi; Ca/Si 0,8–1,6 ve 24–72 sa hâlâ değiştiriliyor mu.
- Başlık 4 seçildi; ASES şablonunda TR (209) + EN (252 kelime) özet: `konferans/ases-2026-saf-cao/barisbasmaci-ases2026-ps1.docx`. Hangi ASES kongresi ve son tarih sorulacak.
- Öğrenci ve danışman kararı: yeni özette yumurta kabuğu geçmeyecek (makale için kaynak açık bırakılıyor); saf CaO + amorf silika, oda sıcaklığı sentezi; yalnızca üretim yöntemi, test yöntemi yok. `konferans/saf-cao-csh-ozet.md` (EN + TR özet, 5 başlık önerisi).

### 2026-12-14
- İnovasyon Günleri Aralık 2026 şablonundaki MAKALE slaytı biçiminde C-S-H slaytı: `sunumlar/CSH_Inovasyon_Gunleri_Slayt.pptx` (betik `scripts/csh-inovasyon-slayt.py`; kaynak şablon repoda yok, 31 MB). Makale numarası (17), strateji ve odak alanı öğrenciden teyit edilecek.
- C-S-H (yumurta kabuğu) çalışması için "Devam Eden Projeler" biçiminde tek sayfalık özet slayt: `sunumlar/CSH_Calismasi_Ozet_Slayt.pptx` (üretici betik `scripts/csh-ozet-slayt.py`). Bulgular sütununda yalnızca ticari C-S-H ön çalışmasının rapordaki sonuçları ve mevcut durum var; yumurta kabuğu C-S-H sonucu yok.

### 2026-12-03
- ASES özeti için yerel benzerlik kontrolü (6 kelimelik dizi): öğrencinin kendi Drive taslaklarıyla TR %27, EN %25 örtüşme; BAP ile %2; web'de birebir eşleşme bulunmadı. Turnitin ve yapay zekâ tespiti yapılamadı (erişim yok). Eski taslak başka kongrede yayımlandıysa kendinden intihal riski — öğrenciye soruldu.

### 2026-12-02
- ASES Uluslararası Bergama Bilimsel Araştırmalar Kongresi için Türkçe + İngilizce özet kongre şablonuna göre hazırlandı: `konferans/ases-bergama-2026/` (TR 280, EN 331 kelime). Kongre kuralları README'de.
- Poster sunumu seçildi (dosya `-ps1`); e-postalar eklendi. Öğrenci XRD/FTIR yapıldığını söyledi ama veri vermedi: özete yalnızca "analizler yapıldı, değerlendirme sürüyor" yazıldı, bulgu uydurulmadı.
- Nevin Hoca: Dr., Ar-Ge Baş Mühendisi, Kalekim. Özete C-S-H'nin hangi XRD/FTIR işaretleriyle değerlendirildiği yöntem cümlesi olarak eklendi (bulgu olarak değil).
- Uygulama numuneleri her yerde "harç" olarak yazıldı (öğrenci teyidi).

### 2026-11-10
- İngilizce konferans özeti şablona göre yazıldı: `konferans/ozet-abstract.docx` (metin: `konferans/ozet.md`), 320 kelime, sonuç verisi içermiyor.
- Dipnot tamamlandı: BAP proje no FYL-2026-7646 ve üç yazarın ORCID numaraları.
- Durum (öğrenci, 2026-11-10): sentez devam ediyor, uygulama (çimento) deneyleri bitmedi. Özette sentez şimdiki zaman, uygulama gelecek zaman yazıldı.
- Öğrenci teyidi: sentez oda sıcaklığında amorf silika ile (hidrotermal değil), SEM-EDS yapılacak, numuneler harç. Özet ve `CLAUDE.md` buna göre güncellendi.
- Üçüncü yazar eklendi (Nevin KARAMAHMUT MERMER — Drive taslağından). Dayanım standardı TS EN 197-1 yerine TS EN 196-1 yazıldı.
- Drive'daki KALEKİM raporu (ticari C-S-H, "hizmete özel") sonuçları özete alınmadı; yalnızca yöntem ayrıntıları (PCE %0,1, s/ç 0,35, çözücü değişimi) kullanıldı.

### 2026-10-23
- BAP başvurusu, YTÜ tez şablonu ve konferans bildiri şablonu repoya eklendi; tez bilgileri `CLAUDE.md` içine işlendi.
- YTÜ şablonu `sablon/referans.docx` olarak Word çıktısına bağlandı.
- Drive'daki İngilizce konferans özeti taslağı `konferans/ozet-v0-drive.md` olarak saklandı.
- Tez yazım ortamı kuruldu.
