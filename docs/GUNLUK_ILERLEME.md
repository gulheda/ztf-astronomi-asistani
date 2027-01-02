# Günlük ilerleme

## 2027-01-02
"Hepsi / hepsini" sözcüğü ("son 24 saatteki olayların hepsi", "supernovaların hepsini göster") önceden yanıltıcı "Desteklenmeyen ifade: hepsi" hatasıyla reddediliyordu; artık dolgu sözcük sayılıyor (tek başına "hepsi" yine reddedilir, birim testi eklendi). Değerlendirme seti 369'dan 371 sorguya çıktı (S212-S213, desteklenen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2027-01-01
"Sahte/bogus/yapay/artefakt" sözcükleri önceden yanıltıcı "Desteklenmeyen ifade" hatası veriyordu; artık "Gerçek/sahte sınıf süzmesi desteklenmez" hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 366'dan 369 sorguya çıktı (U156-U158, hepsi reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-31
"Tarihe göre sırala", "parlaklığa göre göster", "parlaklık sırasına göre", "sıralı" gibi sıralama ölçütü ifadeleri önceden yanıltıcı "Desteklenmeyen ifade: tarihe" hatası veriyordu; artık "Sıralama ölçütü seçilemez ... yalnızca 'en parlak' ve varsayılan yeni-önce" hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 363'ten 366 sorguya çıktı (U153-U155, hepsi reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-30
Hariç tutma biçimleri ("g bandı dışındaki adaylar", "g bandı harici adaylar", "supernova olmayanları", "asteroid dışındakiler") önceden yanıltıcı "Desteklenmeyen ifade: disindaki" hatası veriyordu; artık "Olumsuzlama veya hariç tutma desteklenmez" hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 359'dan 363 sorguya çıktı (U149-U152, hepsi reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-29
Değerlendirme setine üç sorgu eklendi (S211 desteklenen: "adayları" çoğulu + tür + bant + ilk N; U147-U148 reddedilen: "r bandlı" yazımı ve "en parlak olanı" tekil seçimi). Beklenen davranış önce elle yazıldı; çözümleyici zaten doğru davrandığı için değişmedi, her iki reddedilen ifade açık hata veriyor. Set 356'dan 359 sorguya çıktı; README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-28
Ad olarak kullanılan "en parlağı / en parlakları / en parlaklar" biçimleri ("g bandında son 24 saatteki en parlağı") önceden yanıltıcı "Desteklenmeyen ifade: en" hatasıyla reddediliyordu; artık "en parlak" ile aynı sıralama olarak çözümleniyor (birim testi eklendi). Değerlendirme seti 353'ten 356 sorguya çıktı (S208-S210, desteklenen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-27
Sayısız desteklenmeyen süre birimleri ("son ay içindeki adaylar", "son yıl", "son dakika olayları") önceden yanıltıcı "Desteklenmeyen ifade: son" hatası veriyordu; artık "Desteklenmeyen zaman birimi: ay. Saat, gün veya hafta kullanın" hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 350'den 353 sorguya çıktı (U144-U146, hepsi reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-26
Liste soru sözcükleri "hangi / hangileri / hangisi" artık dolgu sayılıyor ("son 24 saatteki asteroidler hangileri"; önceden yanıltıcı "Desteklenmeyen ifade: hangileri" hatasıyla reddediliyordu; yalın "hangileri" reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 347'den 350 sorguya çıktı (S206-S207 desteklenen, U143 reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-25
"En son 5 olay" / "son 2 günün en son 4 supernovası" kalıbı önceden yanıltıcı "Tek başına sayı" hatasıyla reddediliyordu; artık "en yeni N" gibi sonuç sayısı olarak çözümleniyor ("en son 3 gün" süre olarak kalır; "en son 5 olay ilk 3" açık hata verir; birim testi eklendi). Değerlendirme seti 344'ten 347 sorguya çıktı (S204-S205 desteklenen, U142 reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-24
Tür sözcüğünün iyelik ekli biçimleri ("süpernovası", "süpernovasını") ve "adaylardan/olaylardan 3 tanesi" kalıbı artık çözümleniyor (öncesinde "Desteklenmeyen ifade" / "Tek başına sayı" hatasıyla reddediliyordu; beklenen davranış önce elle yazıldı). Değerlendirme seti 341'den 344 sorguya çıktı (S201-S203, hepsi desteklenen); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-23
Sayısız "son gün/hafta" + tamlayan eki ("son günün olayları", "son haftanın supernova adayları") ve "son 24 saatin en parlak adayı r bandında" biçimleri için üç desteklenen sorgu değerlendirme setine eklendi (S198-S200; beklenen davranış önce elle yazıldı, çözümleyici zaten doğru işliyordu, değişmedi). Set 338'den 341 sorguya çıktı; README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-22
Tür sözcüklerinin bulunma/ayrılma hâlleri ("asteroidlerden", "supernovada", "asteroitlerde") artık yanıltıcı "Desteklenmeyen ifade" yerine "Tür sözcüğü bulunma/ayrılma hâlinde desteklenmez ... Yalın veya belirtme hâli kullanın" hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 335'ten 338 sorguya çıkarıldı (U139-U141, hepsi reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-21
"İlk" olmadan verilen adet ifadeleri ("g bandında 5 tane asteroid", "üç adet supernova", "en parlak 2 tane aday") önceden yanıltıcı "Tek başına sayı desteklenmez" hatasıyla reddediliyordu; artık sonuç sayısı olarak çözümleniyor ("ilk 3 olay 5 tane" gibi çift sayı ve 0 sınırı açık hata veriyor; birim testi eklendi). Değerlendirme seti 330'dan 335 sorguya çıkarıldı (S195-S197 desteklenen, U137-U138 reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ve tarihleri ölçüme göre güncellendi.

## 2026-12-20
Süreklilik ekli süre ifadeleri ("son 24 saattir", "son 3 gündür", "son 2 haftadır") artık yanıltıcı "Desteklenmeyen ifade: son" hatası yerine "son 24 saatte" ile aynı süre olarak çözümleniyor (çözümleyicide -dir/-dur ekleri; birim testi eklendi). Değerlendirme seti 327'den 330 sorguya çıkarıldı (S192-S194, desteklenen; beklenen davranış önce elle yazıldı, üçü de önceki gramerde reddediliyordu); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-19
Bileşik süre ifadeleri ("son 3 gün 2 saat", "son iki gün üç saat") artık ikinci süreyi sessizce tek süre sanıp yanıltıcı "Süre 'son' ile başlamalı" önerisi vermek yerine "Bileşik süre desteklenmez ... Tek bir süre yazın" hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 324'ten 327 sorguya çıkarıldı (U134-U136, hepsi reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-18
Desteklenmeyen bant yazımları ("g band", "g-bandı", "r bant") artık yanıltıcı "Desteklenmeyen ifade: g" yerine "Bant yazımı anlaşılmadı ... 'g bandında', 'g bandı' veya 'g filtresi' kullanın" hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 321'den 324 sorguya çıkarıldı (U131-U133, hepsi reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-17
Sıralama yönü/biçimi sözcükleri ("en parlaktan başlayarak", "en eski", "en yeniden") artık yanıltıcı "Desteklenmeyen ifade: en" yerine "Sıralama yönü/biçimi desteklenmez ..." hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 318'den 321 sorguya çıkarıldı (U128-U130, hepsi reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-16
10'dan büyük yazıyla bileşik sayılar ("son on iki saat", "son yirmi gün") artık yanıltıcı "Süre 'son' ile başlamalı: 'iki saat'" yerine "Yazıyla bileşik sayı desteklenmez ... Rakam kullanın" hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 316'dan 318 sorguya çıkarıldı (U126, U127, ikisi de reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-15
'Son' olmadan verilen süre ifadeleri ("3 günde adaylar", "iki günlük olaylar") artık yanıltıcı "Tek başına sayı" / "Desteklenmeyen ifade: iki" hataları yerine "Süre 'son' ile başlamalı ... Örnek: Son 3 gün içindeki olaylar" hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 313'ten 316 sorguya çıkarıldı (U123-U125, hepsi reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ve ölçüm tarihi güncellendi.

## 2026-12-14
Skor, olasılık ve büyüklük ile süzme sözcükleri ("skoru 0.9 üstü", "olasılığı", "magnitüd 19") artık yanıltıcı "Desteklenmeyen ifade: skoru" yerine "Skor, olasılık veya büyüklük süzmesi desteklenmez ..." hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 310'dan 313 sorguya çıkarıldı (U120-U122, hepsi reddedilen; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-13
Çözümleyici "en parlak / en yeni" sözcüğünden sonra yazıyla verilen sonuç sayısını tanıyor ("g bandında en parlak beş aday"; önceden yanıltıcı "Desteklenmeyen ifade: bes" hatası veriyordu). "en parlak bir olay" belirsiz tanımlık olabileceğinden önceki gibi reddedilmeye devam ediyor (birim testi eklendi). Değerlendirme seti 307'den 310 sorguya çıkarıldı (S190, S191, U119; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-12
Hata düzeltildi: "gelen yeni adaylar" gibi sorgularda "gelen yeni" içindeki "en yeni" (ve "gelen parlak" içindeki "en parlak") alt dizgesi sıralama sanılıp yanıltıcı "Desteklenmeyen ifade: gel" hatası veriyordu; eşleşme artık sözcük sınırına bağlı (birim testi eklendi). Değerlendirme seti 305'ten 307 sorguya çıkarıldı (S189, U118; beklenen davranış önce elle yazıldı); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-11
Ayrılma hâlli takvim günü sözcükleri ("dünden beri", "bugünden itibaren", "yarından") artık yanıltıcı "Desteklenmeyen ifade: dunden" yerine "Takvim günü desteklenmez ... Göreli süre yazın" hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 303'ten 305 sorguya çıkarıldı (U116, U117, ikisi de reddedilen); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-10
Takvim dönemi ve belirsiz zaman sözcükleri ("bu hafta", "geçen hafta", "şimdi", "bu akşam") artık yanıltıcı "Desteklenmeyen ifade: bu" yerine açık "Takvim dönemi veya belirsiz zaman desteklenmez ... Göreli süre yazın" hatası veriyor (davranış değişmedi, yine reddediliyor; birim testi eklendi). Değerlendirme seti 299'dan 303 sorguya çıkarıldı (U112-U115, hepsi reddedilen); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-09
Çelişkili çift ifadeler artık açık hata veriyor: "son 2 gün son 3 gün" için "Zaman aralığı iki kez verilmiş", "en parlak ... en yeni" için "Sıralama iki kez verilmiş" (önceden yanıltıcı "Desteklenmeyen ifade: son/en" deniyordu; birim testi eklendi, tek zaman/tek sıralı sorgular etkilenmedi). Değerlendirme seti 297'den 299 sorguya çıkarıldı (U110, U111; ikisi de reddedilen); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-08
Çözümleyici "ortaya çıkan / ortaya çıkmış" sıfat-fiillerini dolgu sayıyor ("son 24 saatte ortaya çıkan olayları göster"; "bogus" gibi bilinmeyen sözcük ve yalın "ortaya çıkan" reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 292'den 297 sorguya çıkarıldı (S186-S188, U108, U109; beklenen davranış önce elle yazıldı, üç sorgu önceki gramerde reddediliyordu); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-07
Çözümleyici "görüntüleyin / listeleyiniz / gösteriniz / getiriniz / veriniz" nazik emir kiplerini ve "bulur musun(uz)" kalıbını dolgu sayıyor ("bogus" gibi bilinmeyen sözcük ve yalın "bulur musun" reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 286'dan 292 sorguya çıkarıldı (S181-S185, U107; beklenen davranış önce elle yazıldı, beş sorgu önceki gramerde reddediliyordu); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-06
Çözümleyici "gösterin / getirin / verin / gör" emir kiplerini ve "olaylara / adaylara / uyarılara bak" yönelme hallerini dolgu sayıyor ("bogus" gibi bilinmeyen sözcük ve yalın "adaylara" reddedilmeye devam ediyor, birim testi eklendi); dolgu-tanıma listesi tekrar yerine tek bir adlandırılmış kümeye (`weak_fillers`) indirildi. Değerlendirme seti 278'den 286 sorguya çıkarıldı (S175-S180, U105, U106; beklenen davranış önce elle yazıldı, altı sorgu önceki gramerde reddediliyordu); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-05
Çözümleyici "kaydedilmiş / tespit edilmiş / bulunmuş / yakalanmış" gibi "-mış" sıfat-fiillerini dolgu sayıyor ("bogus" gibi bilinmeyen sözcük ve yalın "kaydedilmiş" reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 273'ten 278 sorguya çıkarıldı (S171-S174, U104; beklenen davranış önce elle yazıldı, dört sorgu önceki gramerde reddediliyordu); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-04
Çözümleyici "raporlanan / eklenen / yayınlanan" sıfat-fiillerini ve "görüntüleyebilir miyim / görebilir miyiz" yeterlilik kalıplarını dolgu sayıyor ("bogus" gibi bilinmeyen sözcük ve yalın "raporlanan" reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 267'den 273 sorguya çıkarıldı (S166-S170, U103; beklenen davranış önce elle yazıldı, beş sorgu önceki gramerde reddediliyordu); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-03
Çözümleyici yönelme halli "adaylarına/olaylarına/uyarılarına bak" ve "gözlemlenen" sıfat-fiilini dolgu sayıyor ("son 3 günde supernova adaylarına bak"; "bogus" gibi bilinmeyen sözcük ve yalın "adaylarına" reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 262'den 267 sorguya çıkarıldı (S163-S165, U101, U102; beklenen davranış önce elle yazıldı, üç sorgu önceki gramerde reddediliyordu); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-02
Çözümleyici "en parlak 5 olay" ve "en yeni 4 olay" gibi sıralama sözcüğünden hemen sonra gelen sayıyı sonuç sayısı (`ilk N`) sayıyor; "en parlak 5 ilk 3" gibi çelişkili çift sayı ve sonrasındaki bilinmeyen sözcük reddediliyor (birim testi eklendi). Değerlendirme seti 257'den 262 sorguya çıkarıldı (S160-S162, U99, U100; beklenen davranış önce elle yazıldı); U31 ve U70 eski "sayı belirsiz" beklentisi bilinçli olarak sorgu aşaması reddine çevrildi (bant yok). README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-12-01
Çözümleyici "yakalanan / saptanan / görülen / algılanan" sıfat-fiillerini dolgu sayıyor ("son 24 saatte yakalanan supernovaları göster"; "bogus" gibi bilinmeyen sözcük reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 252'den 257 sorguya çıkarıldı (S156-S159, U98; beklenen davranış önce elle yazıldı, dört sorgu önceki gramerde reddediliyordu); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-29
Çözümleyici "gösterebilir misin / listeleyebilir misiniz / görebilir miyim" gibi yeterlilik soru kalıplarını dolgu sayıyor ("bogus" gibi bilinmeyen sözcük ve "var" varlık sorusu reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 248'den 252 sorguya çıkarıldı (S153-S155, U97; beklenen davranış önce elle yazıldı, üç sorgu önceki gramerde reddediliyordu); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-28
Çözümleyici "tanesi/tanesini" biçimlerini dolgu sayıyor ("son 24 saatteki olayların ilk 3 tanesi"; "bogus" gibi bilinmeyen sözcük reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 245'ten 248 sorguya çıkarıldı (S151, S152, U96; beklenen davranış önce elle yazıldı, iki sorgu önceki gramerde reddediliyordu); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-27
Çözümleyici "listeler misin / gösterir misiniz" gibi nazik soru kalıplarını dolgu sayıyor ("son 24 saatteki supernovaları listeler misin"); "var mı" varlık sorusu ve "bogus" gibi bilinmeyen sözcük reddedilmeye devam ediyor, birim testi eklendi. Değerlendirme seti 241'den 245 sorguya çıkarıldı (S149, S150, U94, U95; beklenen davranış önce elle yazıldı, iki desteklenen sorgu önceki gramerde reddediliyordu); README, DURUM.md ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-26
Çözümleyici "ait" sözcüğünü dolgu sayıyor ("son 48 saatteki supernovalara ait olaylar"; "bogus" gibi bilinmeyen sözcük reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 238'den 241 sorguya çıkarıldı (S147, S148, U93; beklenen davranış önce elle yazıldı, iki sorgu önceki gramerde reddediliyordu); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-25
"son yarım saat" ve "son bir buçuk saat" gibi sözcükle yazılan kesirli süreler yanıltıcı "Desteklenmeyen ifade: son" yerine "Kesirli süre desteklenmez" iletisi veriyor (birim testi eklendi; kapsam aynı). Değerlendirme seti 236'dan 238 sorguya çıkarıldı (U91, U92; beklenen ret önce elle yazıldı); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-24
Çözümleyici "adayının/olayının/uyarının/alertin" tekil iyelik biçimlerini dolgu sayıyor ("son 24 saatteki asteroid adayının listesi"; "bogus" gibi bilinmeyen sözcük reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 232'den 236 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, üç sorgu önceki gramerde reddediliyordu); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-23
Çözümleyici "ver" emir fiilini dolgu sayıyor ("son 24 saatteki supernovaları ver"; "bogus" gibi bilinmeyen sözcük reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 229'dan 232 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, iki sorgu önceki gramerde reddediliyordu); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-22
Çözümleyici "olaylarının/uyarılarının/alertlerin(in)" iyelik biçimlerini dolgu sayıyor ("son 24 saatteki asteroid olaylarının listesi"; "bogus" gibi bilinmeyen sözcük reddedilmeye devam ediyor, birim testi eklendi). Değerlendirme seti 226'dan 229 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, iki sorgu önceki gramerde reddediliyordu); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-21
Çözümleyici "zarfında/zarfındaki" zaman eklerini ("son 24 saat zarfındaki olaylar") ve "adayını/olayını" belirtme hallerini tanıyor (birim testi eklendi; "bogus" gibi bilinmeyen sözcük reddedilmeye devam ediyor). Değerlendirme seti 221'den 226 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, dört sorgu önceki gramerde reddediliyordu); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-20
Çözümleyici "tespit edilen/bulunan/kaydedilen/oluşan", "nelerdi" ve "listesini" sözcüklerini dolgu sayıyor (birim testi eklendi; "sırala" reddedilmeye devam ediyor). Değerlendirme seti 214'ten 221 sorguya çıkarıldı (beklenen davranış önce elle yazıldı; bir reddetme beklentisi yanlıştı ve düzeltildi); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-19
Çözümleyici "en" olmadan yazılan "parlak" sıfatı için ("son 24 saatteki parlak olaylar") genel "Desteklenmeyen ifade" yerine "en parlak yazın" önerili açık hata veriyor (birim testi eklendi; kapsam aynı). Değerlendirme seti 213'ten 214 sorguya çıkarıldı (U84, beklenen ret önce elle yazıldı); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-18
Çözümleyici "görüntüle" emir fiilini dolgu sayıyor; "en sönük/soluk/zayıf" sıralamaları yanıltıcı "Desteklenmeyen ifade: en" yerine "Sıralama desteklenmez" iletisi veriyor (birim testi eklendi). Değerlendirme seti 208'den 213 sorguya çıkarıldı (beklenen davranış önce elle yazıldı); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-17
"g ve r bandındaki olaylar" gibi sorgular yanıltıcı "Desteklenmeyen ifade: g" yerine "Birleşik sorgu desteklenmez" iletisi veriyor ("ve"/"veya" için birim testi eklendi; kapsam aynı). Değerlendirme seti 207'den 208 sorguya çıkarıldı (U80 reddedilen); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-16
Çözümleyici "yeni" sözcüğünü dolgu sayıyor ("son 24 saatteki yeni olaylar"); varlık soruları ("supernova var mı", "yok mu") genel hata yerine "Varlık sorusu desteklenmez" iletisi veriyor (birim testi eklendi). Değerlendirme seti 203'ten 207 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, iki sorgu önceki gramerde reddediliyordu); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-15
Çözümleyici "uyarı/alert" sözcüklerini ("son 24 saatteki uyarılar", "alertleri göster") dolgu olarak tanıyor; "en son olaylar" artık "en yeni" gibi varsayılan yeni-önce sıralama sayılıyor. Değerlendirme seti 199'dan 203 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, dört sorgu önceki gramerde reddediliyordu); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüme göre güncellendi.

## 2026-11-14
Çözümleyici "bul" emir fiilini dolgu sözcüğü olarak tanıyor ("son 24 saatteki supernovaları bul"); "ara" reddedilmeye devam ediyor. Değerlendirme seti 194'ten 199 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, üç sorgu önceki gramerde reddediliyordu); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüm çıktısına göre güncellendi.

## 2026-11-13
Çözümleyici "son 24 saat boyunca" zaman ekini tanıyor; dün/bugün/yarın sözcükleri yanıltıcı "Desteklenmeyen ifade" yerine "Takvim günü desteklenmez" hatası veriyor (kapsam aynı). Değerlendirme seti 188'den 194 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, üç sorgu önceki gramerde reddediliyordu); README ve SORGU_DEGERLENDIRMESI.md sayıları ölçüm çıktısına göre düzeltildi.

## 2026-11-12
Çözümleyici yönelme hallerini tanıyor ("son 24 saatteki supernovalara bak", "asteroide bak"); değerlendirme seti 185'ten 188 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, üç sorgu önceki gramerde reddediliyordu; ayrılma hali "supernovalardan" reddedilmeye devam ediyor). README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-11-11
Çözümleyici tekil belirtme hallerini tanıyor ("son 24 saatteki supernovayı göster", "asteroidi getir"); değerlendirme seti 180'den 185 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, üç sorgu önceki gramerde reddediliyordu; yönelme hali "supernovalara" reddedilmeye devam ediyor). SORGU_DEGERLENDIRMESI.md'deki eskimiş ret sayısı (68) ölçüme göre 73 olarak düzeltildi.

## 2026-11-10
İki tür ("supernova asteroid"), iki bant ("g bandında r bandında") ve "ilk" olmadan tek başına sayı ("en parlak 5 supernova") yanıltıcı "Desteklenmeyen ifade: ..." yerine açık hata iletisi veriyor (gramer kapsamı aynı, birim testi eklendi). Değerlendirme seti 176'dan 180 sorguya çıkarıldı (beklenen davranış önce elle yazıldı); README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-11-09
Olumsuzlama/hariç tutma ("olmayanlar", "haric", "degil") ve sayım soruları ("sayisi", "kac") genel "Desteklenmeyen ifade" yerine açık hata iletisi veriyor (gramer kapsamı aynı, birim testi eklendi). Değerlendirme seti 173'ten 176 sorguya çıkarıldı (beklenen davranış önce elle yazıldı); README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-11-08
"ve/veya/ile" ile birleştirilen sorgular ("supernova veya asteroid") genel "Desteklenmeyen ifade" yerine "Birleşik sorgu desteklenmez" hatası veriyor (gramer kapsamı aynı, birim testi eklendi). Değerlendirme seti 170'ten 173 sorguya çıkarıldı (beklenen davranış önce elle yazıldı); README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-11-07
Çözümleyici "nedir" dolgu sözcüğünü tanıyor ("son 24 saatteki supernovalar nedir"); kesirli süreler ("son 1.5 saat", "son 2,5 gün") yanıltıcı "Desteklenmeyen ifade: son" yerine "Kesirli süre desteklenmez" hatası veriyor (gramer kapsamı aynı, hata iletisi için birim testi eklendi). Değerlendirme seti 165'ten 170 sorguya çıkarıldı (beklenen davranış önce elle yazıldı); README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-11-06
Çözümleyici sayısız "son hafta/gün/saat" biçimini 1 birim olarak tanıyor ("son hafta olaylar" = 168 saat); değerlendirme seti 160'tan 165 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, dört sorgu önceki gramerde reddediliyordu; "son ay" reddedilmeye devam ediyor). README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-11-05
Çözümleyici isimleşmiş "olanlar/gelenler/gözlenenler" dolgu sözcüklerini tanıyor ("son 6 saatte olanlar"); değerlendirme seti 154'ten 160 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, dört sorgu önceki gramerde reddediliyordu; olumsuz "gözlenmeyenler" reddedilmeye devam ediyor). README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-11-04
Desteklenmeyen zaman birimleri (dakika, saniye, ay, yıl) artık yanıltıcı "Desteklenmeyen ifade: son" yerine birimi adlandıran açık bir hata veriyor ("Saat, gün veya hafta kullanın"); gramer kapsamı değişmedi. Değerlendirme seti 151'den 154 sorguya çıkarıldı (U52–U54, hepsi reddedilen), hata iletisi için birim testi eklendi; README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-11-03
Çözümleyici tür sözcüklerinin tamlayan ekini ("supernovaların", "asteroidlerin") ve "gözlenmiş/gelmiş" dolgu sıfat-fiillerini tanıyor; değerlendirme seti 145'ten 151 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, dört sorgu önceki gramerde reddediliyordu; "gözlenmemiş" reddedilmeye devam ediyor). SORGU_DEGERLENDIRMESI.md'deki eskimiş n sayıları (88/49) ölçüm çıktısına göre düzeltildi.

## 2026-11-02
Çözümleyici sorgu ortasındaki noktalamayı ("son 24 saat? olaylar", "son 3 gün. g bandındaki olaylar") ayırıcı sayıyor; önceden boş belirteçli "Desteklenmeyen ifade: ." hatası veriyordu. Değerlendirme seti 141'den 145 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, üç sorgu önceki gramerde reddediliyordu); README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-11-01
Çözümleyici "olan", "neler" ve "nelerdir" dolgu sözcüklerini tanıyor ("son 24 saatteki olaylar nelerdir"); değerlendirme seti 137'den 141 sorguya çıkarıldı (beklenen davranış önce elle yazıldı). "en parlak 5 olay" (ilk olmadan sayı) belgelenmiş karar gereği reddedilmeye devam ediyor. README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-10-31
Çözümleyici anlamı değiştirmeyen "için" dolgu sözcüğünü tanıyor ("son 24 saat için g bandındaki olaylar"); değerlendirme seti 129'dan 137 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, altı sorgu önceki gramerde reddediliyordu). README ve SORGU_DEGERLENDIRMESI.md'deki yanlış sayılar (127, n=47) ölçüm çıktısına göre düzeltildi.

## 2026-10-30
Çözümleyici "gözlenen/gelen" sıfat-fiillerini, "listesi" ve "olayların/adayların/adaylarının" tamlayan biçimlerini tanıyor; değerlendirme seti 121'den 127 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, altı sorgu önceki gramerde reddediliyordu; olumsuzlama ve sayım sorusu reddedilmeye devam ediyor). README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-10-29
Çözümleyici "g bandı olayları", "r filtresi adayları", "i bandı için ..." yalın biçimlerini ve "son 24 saati göster" gibi belirtme halini tanıyor; değerlendirme seti 113'ten 121 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, altı sorgu önceki gramerde reddediliyordu). SORGU_DEGERLENDIRMESI.md'deki eskimiş n sayıları ölçüm çıktısına göre düzeltildi.

## 2026-10-28
Çözümleyici "son/ilk" sonrasında bir–on yazıyla sayıları ("son üç gün", "ilk beş aday") ve "filtre" sözcüğünü ("r filtresindeki") tanıyor; değerlendirme seti 104'ten 113 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, altı sorgu önceki gramerde reddediliyordu). Eski "son on gün" ret vakası bilinçli olarak "yirmi" ile değiştirildi; belgeler güncellendi.

## 2026-10-27
Çözümleyici "hafta" birimini (1 hafta = 168 saat), tamlayan ekini ("son 3 günün olayları") ve "adaylarını/olaylarını" biçimlerini tanıyor; değerlendirme seti 95'ten 104 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, altı sorgu önceki gramerde reddediliyordu). Eski "son 1 hafta" ret vakası bilinçli olarak "yıl" ile değiştirildi; belgeler güncellendi.

## 2026-10-26
Çözümleyici "tane/adet/tüm/bütün" dolgu sözcüklerini ve "içerisinde/içerisindeki" zaman ekini tanıyor; değerlendirme seti 87'den 95 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, altı sorgu önceki gramerde reddediliyordu). README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-10-25
Çözümleyici virgül ayırıcıyı ("son 24 saat, olaylar" önceden boş belirteçli hata veriyordu), "olayı", "asteroit" yazımını ve "saatlik/günlük" ekini tanıyor; değerlendirme seti 79'dan 87 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, altı sorgu önceki gramerde reddediliyordu). README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-10-24
Çözümleyici "saat/gün içinde", "içindeki", "adayı", "getir" ve "bana" ifadelerini tanıyor; değerlendirme seti 71'den 79 sorguya çıkarıldı (beklenen davranış önce elle yazıldı, altı sorgu önceki gramerde reddediliyordu). SORGU_DEGERLENDIRMESI.md'deki yanlış n sayıları (37/28 yerine 39/32) düzeltildi.

## 2026-10-23
Çözümleyici "g bandındaki olaylar" biçimini tanıyor; değerlendirme seti 65'ten 71 sorguya çıkarıldı (bandındaki eki ve tekrarlanan zaman/sayı/bant/tür filtrelerinin reddi). Beklenen davranış önce elle yazıldı; README ve SORGU_DEGERLENDIRMESI.md sayıları güncellendi.

## 2026-10-22
Türkçe sorgu değerlendirme seti 56'dan 65 sorguya çıkarıldı (önce beklenen davranış elle yazıldı). Çözümleyici "adaylar", "süpernovaları" ve "asteroidleri" biçimlerini tanıyor; SORGU_DEGERLENDIRMESI.md ve README güncellendi.
