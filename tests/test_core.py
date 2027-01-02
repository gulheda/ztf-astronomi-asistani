import sqlite3
import unittest
from datetime import datetime, timedelta, timezone
from astro_assistant.core import connect, insert_alerts, seed_demo, parse_query, query_alerts
from astro_assistant.dataset import group_split


class AssistantTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 10, 17, 12, tzinfo=timezone.utc)
        self.db = connect()
        seed_demo(self.db, self.now)

    def tearDown(self):
        self.db.close()

    def run_query(self, text, **kwargs):
        return query_alerts(self.db, parse_query(text), self.now, **kwargs)

    def test_order_direction_words_get_specific_error(self):
        for text in ("son 24 saatteki olayları en parlaktan başlayarak sırala", "son 24 saatteki en eski olaylar",
                     "son 24 saatteki olayları en yeniden sırala"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Sıralama yönü/biçimi desteklenmez", str(ctx.exception), text)
        self.assertEqual(parse_query("son 24 saatteki en yeni olaylar").order, "recent")

    def test_sort_criterion_phrases_get_specific_error(self):
        for text in ("son 24 saatteki olayları tarihe göre sırala", "son 24 saatteki adayları parlaklığa göre göster",
                     "son 24 saatteki adayları parlaklık sırasına göre", "son 24 saatteki ilk 3 aday sıralı",
                     "son 24 saatteki olayları sırala"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Sıralama ölçütü seçilemez", str(ctx.exception), text)
        self.assertEqual(parse_query("son 24 saatteki en parlak olaylar").order, "brightest")

    def test_en_son_n_means_newest_n(self):
        q = parse_query("son 24 saatteki en son 5 olay")
        self.assertEqual((q.hours, q.order, q.limit), (24, "recent", 5))
        self.assertEqual(parse_query("en son 3 aday").limit, 3)
        with self.assertRaises(ValueError) as ctx:
            parse_query("en son 5 olay ilk 3")
        self.assertIn("Sonuç sayısı iki kez verilmiş", str(ctx.exception))

    def test_duplicate_time_window_or_order_gets_specific_error(self):
        cases = (("son 2 gün son 3 gün olaylar", "Zaman aralığı iki kez verilmiş"),
                 ("son 24 saat son 1 hafta", "Zaman aralığı iki kez verilmiş"),
                 ("son 24 saatteki en parlak en yeni olaylar", "Sıralama iki kez verilmiş"),
                 ("en yeni en parlak g bandı", "Sıralama iki kez verilmiş"))
        for text, message in cases:
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn(message, str(ctx.exception), text)
        # Tek sirali/tek zamanli sorgular etkilenmez.
        self.assertEqual(parse_query("en son olaylar").hours, 24)
        self.assertEqual(parse_query("son 2 gündeki en yeni olaylar").hours, 48)

    def test_unsupported_time_unit_error_names_the_unit(self):
        for text, unit in (("son 5 dakikadaki olaylar", "dakika"), ("son 2 ay olaylar", "ay"),
                           ("son 1 yıl", "yil"), ("son 30 saniye olaylar", "saniye")):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("zaman birimi: " + unit, str(ctx.exception))
        # Sayisiz biçim ("son ay") de yanıltıcı "Desteklenmeyen ifade: son" yerine birimi adlandırır.
        for text, unit in (("son ay içindeki adaylar", "ay"), ("son yıl supernova adayları", "yil"),
                           ("son dakika olayları", "dakika")):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("zaman birimi: " + unit, str(ctx.exception))
        # Desteklenen birimler ve ay/yil ile baslayan baska sozcukler etkilenmez.
        self.assertEqual(parse_query("son 2 hafta olaylar").hours, 336)

    def test_ranked_count_is_limit(self):
        q = parse_query("son 24 saatteki r bandındaki en parlak 5 olay")
        self.assertEqual((q.order, q.limit, q.band), ("brightest", 5, "r"))
        self.assertEqual(parse_query("en yeni 4 olay").limit, 4)
        for text in ("en parlak 5 ilk 3 olay", "son 24 saatteki en parlak 5 olay bogus", "son 24 saatteki en parlak olaylar 5"):
            with self.assertRaises(ValueError):
                parse_query(text)

    def test_word_fraction_duration_has_clear_error(self):
        for text in ("son yarım saatteki olaylar", "son bir buçuk saat olaylar"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Kesirli süre desteklenmez", str(ctx.exception))
        self.assertEqual(parse_query("son bir saat olaylar").hours, 1)

    def test_fractional_duration_has_clear_error(self):
        for text in ("son 1.5 saat olaylar", "son 2,5 gün olaylar"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Kesirli süre desteklenmez", str(ctx.exception))

    def test_compound_word_numbers_have_clear_error(self):
        for text in ("son on iki saatteki olaylar", "son yirmi gün içindeki adaylar", "son on beş gün"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("bileşik sayı desteklenmez", str(ctx.exception))
        self.assertEqual(parse_query("son on saat olaylar").hours, 10)
        self.assertEqual(parse_query("son 12 saatteki olaylar").hours, 12)

    def test_calendar_day_words_have_clear_error(self):
        for text, word in (("dünkü olaylar", "dunku"), ("bugün supernovalar", "bugun")):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Takvim günü desteklenmez: '%s'" % word, str(ctx.exception))

    def test_calendar_day_ablative_forms_have_clear_error(self):
        for text, word in (("dünden beri gelen olaylar", "dunden"), ("bugünden itibaren supernovalar", "bugunden"), ("yarından sonra adaylar", "yarindan")):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Takvim günü desteklenmez: '%s'" % word, str(ctx.exception))

    def test_kind_in_locative_or_ablative_has_clear_error(self):
        for text, word in (("son 6 saatteki asteroidlerden r bandında olanlar", "asteroidlerden"),
                           ("son 12 saatte supernovada en parlak 3", "supernovada"),
                           ("son 2 günde asteroitlerde olaylar", "asteroitlerde"),
                           ("son 24 saatteki supernovalardan", "supernovalardan")):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Tür sözcüğü bulunma/ayrılma hâlinde desteklenmez: '%s'" % word, str(ctx.exception))

    def test_number_word_after_ranking_is_limit(self):
        q = parse_query("son 2 günde g bandında en parlak beş aday")
        self.assertEqual((q.order, q.limit, q.band, q.hours), ("brightest", 5, "g", 48))
        self.assertEqual(parse_query("en yeni üç supernova").limit, 3)
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki en parlak bir olay")

    def test_en_yeni_is_not_matched_inside_words(self):
        # "gelen yeni" icindeki "en yeni" siralama sayilmamali (sozcuk siniri).
        q = parse_query("son 2 saatte gelen yeni adaylar")
        self.assertEqual((q.hours, q.order), (2, "recent"))
        with self.assertRaises(ValueError) as ctx:
            parse_query("gelen parlak olaylar")
        self.assertIn("Parlaklık sıfatı", str(ctx.exception))

    def test_zarfinda_is_time_suffix(self):
        self.assertEqual(parse_query("son 24 saat zarfindaki olaylar").hours, 24)
        self.assertEqual(parse_query("son 3 gun zarfinda olaylar").hours, 72)
        with self.assertRaises(ValueError):
            parse_query("zarfinda olaylar")
        with self.assertRaises(ValueError):
            parse_query("son 24 saat zarfinda bogus olaylar")

    def test_possessive_plural_fillers(self):
        q = parse_query("son 24 saatteki asteroid olaylarinin listesi")
        self.assertEqual((q.hours, q.kind), (24, "asteroid"))
        self.assertEqual(parse_query("son 6 saatteki g bandindaki alertlerin listesi").band, "g")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki olaylarinin bogus listesi")

    def test_ver_command_filler(self):
        self.assertEqual(parse_query("son 24 saatteki supernovalari ver").kind, "supernova")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki bogus olaylari ver")

    def test_singular_possessive_genitive_fillers(self):
        self.assertEqual(parse_query("son 24 saatteki asteroid adayinin listesi").kind, "asteroid")
        self.assertEqual(parse_query("son 12 saatteki r bandindaki uyarinin listesi").band, "r")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki adayinin bogus listesi")

    def test_ait_filler(self):
        self.assertEqual(parse_query("son 48 saatteki supernovalara ait olaylar").kind, "supernova")
        self.assertEqual(parse_query("son 12 saatteki r bandindaki asteroide ait uyarilar").band, "r")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki olaylara ait bogus")
        with self.assertRaises(ValueError):
            parse_query("ait")

    def test_tanesi_filler(self):
        self.assertEqual(parse_query("son 24 saatteki olaylarin ilk 3 tanesi").limit, 3)
        q = parse_query("son 12 saatteki r bandindaki supernovalarin ilk 2 tanesini goster")
        self.assertEqual((q.limit, q.kind, q.band), (2, "supernova", "r"))
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki olaylarin ilk 3 tanesi bogus")
        with self.assertRaises(ValueError):
            parse_query("tanesi")

    def test_participle_fillers(self):
        self.assertEqual(parse_query("son 24 saatte yakalanan supernovalari goster").kind, "supernova")
        self.assertEqual(parse_query("son 12 saatte saptanan g bandindaki olaylar").band, "g")
        self.assertEqual(parse_query("son 3 gunde gorulen asteroidler").hours, 72)
        self.assertEqual(parse_query("son 6 saatte algilanan adaylari listele").hours, 6)
        with self.assertRaises(ValueError):
            parse_query("son 24 saatte yakalanan olaylar bogus")
        with self.assertRaises(ValueError):
            parse_query("yakalanan")

    def test_dative_and_observed_fillers(self):
        self.assertEqual(parse_query("son 3 gunde supernova adaylarina bak").kind, "supernova")
        self.assertEqual(parse_query("son 12 saatteki olaylarina bak").hours, 12)
        self.assertEqual(parse_query("son 24 saatte gozlemlenen asteroidler").kind, "asteroid")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki adaylarina bogus bak")
        with self.assertRaises(ValueError):
            parse_query("adaylarina")

    def test_reported_and_viewing_fillers(self):
        self.assertEqual(parse_query("son 24 saatte raporlanan supernovalar").kind, "supernova")
        self.assertEqual(parse_query("son 2 gunde eklenen asteroidler").hours, 48)
        self.assertEqual(parse_query("son 12 saatte yayinlanan g bandindaki olaylar").band, "g")
        self.assertEqual(parse_query("son 24 saatteki supernovalari goruntuleyebilir miyim").kind, "supernova")
        self.assertEqual(parse_query("son 3 gundeki asteroidleri gorebilir miyiz").hours, 72)
        with self.assertRaises(ValueError):
            parse_query("son 24 saatte raporlanan olaylar bogus")
        with self.assertRaises(ValueError):
            parse_query("raporlanan")

    def test_mis_participle_fillers(self):
        self.assertEqual(parse_query("son 24 saatte kaydedilmis olaylar").hours, 24)
        self.assertEqual(parse_query("son 3 gunde tespit edilmis supernovalari goster").kind, "supernova")
        self.assertEqual(parse_query("son 1 haftada yakalanmis r bandindaki olaylar").band, "r")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatte kaydedilmis olaylar bogus")
        with self.assertRaises(ValueError):
            parse_query("kaydedilmis")

    def test_polite_imperative_and_dative_fillers(self):
        self.assertEqual(parse_query("son 24 saatteki olaylari gosterin").hours, 24)
        self.assertEqual(parse_query("son 3 gunde supernova adaylarini getirin").kind, "supernova")
        self.assertEqual(parse_query("son 1 haftadaki r bandindaki olaylari verin").band, "r")
        self.assertEqual(parse_query("son 48 saatteki asteroid olaylarina bak").kind, "asteroid")
        self.assertEqual(parse_query("son 24 saatteki adaylara bak").hours, 24)
        self.assertEqual(parse_query("son 24 saatteki olaylari gor").hours, 24)
        with self.assertRaises(ValueError):
            parse_query("adaylara")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki olaylari gosterin bogus")

    def test_calendar_period_words_give_clear_error(self):
        for q in ("bu hafta olaylar", "gecen hafta supernovalar", "simdi adaylar", "bu aksam r bandi olaylar"):
            with self.assertRaisesRegex(ValueError, "Takvim dönemi veya belirsiz zaman desteklenmez"):
                parse_query(q)
        self.assertEqual(parse_query("son 7 gunde olaylar").hours, 168)

    def test_score_and_magnitude_filters_give_clear_error(self):
        for q, word in (("son 3 gunde gercek skoru 0.9 ustu olaylar", "skoru"),
                        ("gercek olasiligi en az 0.8 olan adaylar", "olasiligi"),
                        ("son 24 saatte magnitud 19 dan parlak olaylar", "magnitud"),
                        ("son 24 saatte skorlu adaylar", "skorlu")):
            with self.assertRaisesRegex(ValueError, "Skor, olasılık veya büyüklük süzmesi desteklenmez: '%s'" % word):
                parse_query(q)

    def test_real_bogus_class_filter_gives_clear_error(self):
        for q, word in (("son 24 saatteki sahte olaylar", "sahte"),
                        ("son 2 gunde bogus adaylar", "bogus"),
                        ("son 24 saatte yapay olmayan adaylar", "yapay"),
                        ("artefakt adaylar", "artefakt")):
            with self.assertRaisesRegex(ValueError, "Gerçek/sahte sınıf süzmesi desteklenmez: '%s'" % word):
                parse_query(q)

    def test_ortaya_cikan_filler(self):
        self.assertEqual(parse_query("son 24 saatte ortaya cikan olaylari goster").hours, 24)
        self.assertEqual(parse_query("son 3 gunde ortaya cikan supernovalar").kind, "supernova")
        self.assertEqual(parse_query("son 48 saatte ortaya cikmis r bandindaki olaylar").band, "r")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatte ortaya cikan olaylari bogus")
        with self.assertRaises(ValueError):
            parse_query("ortaya cikan")

    def test_en_parlagi_noun_forms_mean_brightest(self):
        for text in ("son 24 saatteki en parlagi", "en parlaklar", "en parlaklari"):
            self.assertEqual(parse_query(text).order, "brightest")
        self.assertEqual(parse_query("son 2 gunun en parlaklari").hours, 48)

    def test_hangi_question_words_are_filler(self):
        self.assertEqual(parse_query("son 24 saatteki asteroidler hangileri").kind, "asteroid")
        self.assertEqual(parse_query("son 3 gunde gelen hangi supernova adaylari").hours, 72)
        with self.assertRaises(ValueError):
            parse_query("hangileri")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatte hangi olaylar bogus")

    def test_hepsi_is_weak_filler(self):
        self.assertEqual(parse_query("son 24 saatteki olaylarin hepsi").hours, 24)
        self.assertEqual(parse_query("son 3 gundeki supernovalarin hepsini goster").kind, "supernova")
        with self.assertRaises(ValueError):
            parse_query("hepsi")

    def test_formal_imperative_and_aorist_question_fillers(self):
        self.assertEqual(parse_query("son 24 saatteki olaylari goruntuleyin").hours, 24)
        self.assertEqual(parse_query("son 24 saatteki supernovalari listeleyiniz").kind, "supernova")
        self.assertEqual(parse_query("son 3 gunde r bandindaki olaylari gosteriniz").band, "r")
        self.assertEqual(parse_query("son 24 saatteki asteroidleri bulur musun").kind, "asteroid")
        self.assertEqual(parse_query("son 48 saatteki olaylari getiriniz").hours, 48)
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki olaylari listeleyiniz bogus")
        with self.assertRaises(ValueError):
            parse_query("bulur musun")

    def test_ability_question_fillers(self):
        self.assertEqual(parse_query("son 24 saatteki supernovalari gosterebilir misin").kind, "supernova")
        self.assertEqual(parse_query("son 3 gundeki asteroidleri gorebilir miyim").hours, 72)
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki olaylari gosterebilir misin bogus")
        with self.assertRaises(ValueError):
            parse_query("gosterebilir misin")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatte supernova var miyim")

    def test_polite_question_fillers(self):
        self.assertEqual(parse_query("son 24 saatteki supernovalari listeler misin").kind, "supernova")
        self.assertEqual(parse_query("son 12 saatteki r bandindaki olaylari gosterir misiniz").band, "r")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki olaylari listeler misin bogus")
        with self.assertRaises(ValueError):
            parse_query("son 24 saatte supernova var mi")
        with self.assertRaises(ValueError):
            parse_query("misin")

    def test_possessive_accusative_fillers(self):
        self.assertEqual(parse_query("son 24 saatteki supernova adayini goster").kind, "supernova")
        self.assertEqual(parse_query("son 2 gunde olayini getir").hours, 48)

    def test_boyunca_is_time_suffix(self):
        self.assertEqual(parse_query("son 24 saat boyunca olaylar").hours, 24)
        self.assertEqual(parse_query("son hafta boyunca olaylar").hours, 168)
        with self.assertRaises(ValueError):
            parse_query("boyunca olaylar")

    def test_conjunction_has_clear_error(self):
        for text in ("son 24 saatte supernova veya asteroid", "supernova ve asteroidler",
                     "son 3 gunde supernova ile asteroid"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Birleşik sorgu desteklenmez", str(ctx.exception))
        # Bagli sozcuk olmadan hata iletisi degismez.
        with self.assertRaises(ValueError) as ctx:
            parse_query("son 24 saat bilinmeyen")
        self.assertIn("Desteklenmeyen ifade: bilinmeyen", str(ctx.exception))

    def test_unsupported_band_spelling_has_clear_error(self):
        for text in ("son 3 gün g band", "son 3 gün g-bandı adaylar", "son 24 saatte r bant olaylar"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Bant yazımı anlaşılmadı", str(ctx.exception))
        # Desteklenen yazimlar etkilenmez.
        self.assertEqual(parse_query("son 3 gün g bandında olaylar").band, "g")
        self.assertEqual(parse_query("son 3 gün i filtresi").band, "i")

    def test_negation_and_count_have_clear_errors(self):
        for text in ("son 24 saatteki supernova olmayanlar", "supernova olmayan olaylar",
                     "son 24 saatteki supernovalar haric", "son 24 saatteki asteroid degil",
                     "g bandı dışındaki adaylar", "g bandı harici adaylar",
                     "supernova olmayanları göster", "son 24 saatte asteroid dışındakiler"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Olumsuzlama veya hariç tutma desteklenmez", str(ctx.exception))
        for text in ("son 24 saatteki olaylarin sayisi", "son 24 saatte kac supernova var"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Sayım sorusu desteklenmez", str(ctx.exception))

    def test_dimmest_ordering_has_clear_error_and_goruntule_is_filler(self):
        for text in ("son 24 saatteki en sönük supernova", "son 2 günde en zayıf olaylar"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Sıralama desteklenmez", str(ctx.exception))
        query = parse_query("son 24 saatteki supernovaları görüntüle")
        self.assertEqual((query.kind, query.hours), ("supernova", 24))

    def test_participle_fillers_are_ignored_but_sirala_is_rejected(self):
        query = parse_query("Son 24 saatte tespit edilen supernovalar")
        self.assertEqual((query.kind, query.hours), ("supernova", 24))
        query = parse_query("son 2 günde kaydedilen asteroid adayları")
        self.assertEqual((query.kind, query.hours), ("asteroid", 48))
        with self.assertRaises(ValueError):
            parse_query("son 24 saatteki olayları sırala")

    def test_bare_parlak_adjective_has_clear_error_but_en_parlak_works(self):
        with self.assertRaises(ValueError) as ctx:
            parse_query("son 24 saatteki parlak olaylar")
        self.assertIn("en parlak", str(ctx.exception))
        self.assertEqual(parse_query("son 24 saatteki en parlak olaylar").order, "brightest")

    def test_existence_question_has_clear_error_and_yeni_is_filler(self):
        for text in ("son 24 saatte supernova var mı", "son 6 saatte g bandında asteroid yok mu"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Varlık sorusu desteklenmez", str(ctx.exception))
        query = parse_query("yeni supernova adayları")
        self.assertEqual((query.kind, query.order, query.hours), ("supernova", "recent", 24))

    def test_count_with_tane_or_adet_is_result_limit(self):
        self.assertEqual(parse_query("g bandinda 5 tane asteroid").limit, 5)
        self.assertEqual(parse_query("üç adet supernova").limit, 3)
        self.assertEqual(parse_query("ilk 5 tane olay").limit, 5)
        with self.assertRaises(ValueError) as ctx:
            parse_query("ilk 3 olay 5 tane")
        self.assertIn("iki kez", str(ctx.exception))

    def test_repeated_kind_band_and_bare_number_have_clear_errors(self):
        cases = {"son 24 saatte supernova asteroid": "Birden fazla tür",
                 "son 24 saatte supernova supernova": "Birden fazla tür",
                 "son 24 saatte g bandinda r bandinda olaylar": "Birden fazla bant",
                 "supernova 5 en parlak": "Tek başına sayı",
                 "son 24 saatteki g ve r bandındaki olaylar": "Birleşik sorgu",
                 "son 24 saatteki g veya r bandındaki olaylar": "Birleşik sorgu"}
        for text, message in cases.items():
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn(message, str(ctx.exception))

    def test_duration_without_son_has_clear_error(self):
        for text in ("3 günde adaylar", "24 saatte supernovalar", "iki günlük olaylar", "g bandında 2 hafta öncesi"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Süre 'son' ile başlamalı", str(ctx.exception))
        # Mevcut gecerli kaliplar etkilenmez.
        self.assertEqual(parse_query("son 3 gün içindeki adaylar").hours, 72)
        self.assertEqual(parse_query("son 24 saatte en parlak 5 olay").limit, 5)

    def test_compound_duration_has_clear_error(self):
        for text in ("son 3 gün 2 saat", "son 1 hafta 2 gün içindeki olaylar", "son iki gün üç saat", "son 3 gün ve 2 saat"):
            with self.assertRaises(ValueError) as ctx:
                parse_query(text)
            self.assertIn("Bileşik süre desteklenmez", str(ctx.exception))
        # 'son' olmadan verilen tek sure eski iletiyi korur.
        with self.assertRaises(ValueError) as ctx:
            parse_query("3 günde adaylar")
        self.assertIn("Süre 'son' ile başlamalı", str(ctx.exception))

    def test_continuity_suffix_after_duration(self):
        # "son 24 saattir" = "son 24 saatte": -dir/-dur eki sureyi degistirmez.
        self.assertEqual(parse_query("son 24 saattir gelen olaylar").hours, 24)
        self.assertEqual(parse_query("son 3 gündür gözlenen supernovalar").hours, 72)
        q = parse_query("son 2 haftadır gelen g bandındaki adaylar")
        self.assertEqual((q.hours, q.band), (336, "g"))

    def test_turkish_and_time_window(self):
        q = parse_query("SON 3 GÜNDEKİ SÜPERNOVALAR")
        self.assertEqual((q.hours, q.kind), (72, "supernova"))
        rows = self.run_query("Son 24 saatteki olaylar", demo=True)
        self.assertTrue(rows)
        self.assertTrue(all(self.now-timedelta(hours=24) <= datetime.fromisoformat(r["observed_at"]) <= self.now for r in rows))

    def test_brightest_same_band(self):
        rows = self.run_query("Son 3 gündeki g bandında en parlak ilk 4 olay", demo=True)
        self.assertEqual(len(rows), 4)
        self.assertEqual([r["magnitude"] for r in rows], sorted(r["magnitude"] for r in rows))
        self.assertTrue(all(r["band"] == "g" for r in rows))
        with self.assertRaises(ValueError):
            self.run_query("en parlak olaylar", demo=True)

    def test_unsupported_conditions_and_injection(self):
        for text in ("", "Mars hava durumu", "olaylar; DROP TABLE alerts", "olaylar parlaklık 18 altında",
                     "son 0 saatteki olaylar", "ilk 201 olay", "süpernova olmayan olaylar"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_query(text)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM alerts").fetchone()[0], 36)

    def test_demo_excluded_by_default(self):
        self.assertEqual(self.run_query("olaylar"), [])

    def test_politeness_alone_is_not_a_query(self):
        with self.assertRaises(ValueError):
            parse_query("lütfen")

    def test_standalone_supported_filters_are_queries(self):
        for text, attribute, expected in (("son 24 saat", "hours", 24),
                                          ("en yeni", "order", "recent"),
                                          ("ilk 5", "limit", 5)):
            with self.subTest(text=text):
                self.assertEqual(getattr(parse_query(text), attribute), expected)

    def test_threshold_and_type(self):
        rows = self.run_query("son 3 gündeki süpernovalar", demo=True, threshold=0.8)
        self.assertTrue(rows)
        self.assertTrue(all(r["kind"] == "supernova" and r["real_score"] >= 0.8 and r["kind_source"] for r in rows))

    def test_future_excluded(self):
        row = dict(self.db.execute("SELECT * FROM alerts LIMIT 1").fetchone())
        row.update(alert_id="future", observed_at=self.now+timedelta(hours=1), real_score=1)
        insert_alerts(self.db, [row])
        self.assertNotIn("future", [r["alert_id"] for r in self.run_query("olaylar", demo=True)])

    def test_invalid_record_is_not_inserted(self):
        row = dict(self.db.execute("SELECT * FROM alerts LIMIT 1").fetchone())
        row.update(alert_id="invalid", ra=400)
        with self.assertRaises(sqlite3.IntegrityError):
            insert_alerts(self.db, [row])
        row.update(ra=20, kind="supernova", kind_source=None)
        with self.assertRaises(ValueError):
            insert_alerts(self.db, [row])

    def test_microsecond_time_boundaries_are_inclusive_and_precise(self):
        # Sentetik kayıtlar; yarım saniye sınırı eski saniyeye kırpma hatasını yakalar.
        now = self.now.replace(microsecond=500000)
        lower = now - timedelta(hours=24)
        template = dict(self.db.execute("SELECT * FROM alerts LIMIT 1").fetchone())
        cases = {"synthetic-lower-out": lower - timedelta(microseconds=1),
                 "synthetic-lower-in": lower,
                 "synthetic-upper-in": now,
                 "synthetic-upper-out": now + timedelta(microseconds=1)}
        records = [dict(template, alert_id=alert_id, observed_at=observed_at, real_score=1)
                   for alert_id, observed_at in cases.items()]
        insert_alerts(self.db, records)
        query = parse_query("son 24 saatteki ilk 200 olaylar")
        results = query_alerts(self.db, query, now, demo=True)
        selected = {row["alert_id"] for row in results} & set(cases)
        self.assertEqual(selected, {"synthetic-lower-in", "synthetic-upper-in"})
        for row in results:
            if row["alert_id"] in cases:
                self.assertEqual(datetime.fromisoformat(row["observed_at"]), cases[row["alert_id"]])

    def test_group_split_no_object_leakage(self):
        ids = ["obj-%02d" % i for i in range(30) for _ in range(3)]
        split = group_split(ids)
        groups = {k: {ids[i] for i in v} for k, v in split.items()}
        self.assertFalse(groups["train"] & groups["test"])
        self.assertFalse(groups["train"] & groups["validation"])
        self.assertFalse(groups["validation"] & groups["test"])
        self.assertEqual(sum(map(len, split.values())), len(ids))
        self.assertEqual(split, group_split(ids))


if __name__ == "__main__":
    unittest.main()
