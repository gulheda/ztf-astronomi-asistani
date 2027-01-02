"""Bağımlılıksız, sınırlı Türkçe sorgu dili ve SQLite erişimi."""
import math
import re
import sqlite3
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta, timezone


def utc(value):
    if isinstance(value, str):
        value = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if value.tzinfo is None:
        raise ValueError("Zaman, saat dilimi içermelidir.")
    return value.astimezone(timezone.utc)


def iso(value):
    return utc(value).isoformat(timespec="microseconds")


@dataclass
class Query:
    hours: int = 24
    order: str = "recent"
    limit: int = 20
    kind: str = ""
    band: str = ""


NUMBER_WORDS = {"bir": 1, "iki": 2, "uc": 3, "dort": 4, "bes": 5,
                "alti": 6, "yedi": 7, "sekiz": 8, "dokuz": 9, "on": 10}


def parse_query(text):
    text = text.translate(str.maketrans("İI", "iı")).lower()
    text = text.translate(str.maketrans("çğıöşü", "cgiosu")).strip()
    fraction = re.search(r"\bson\s+\d+[.,]\d+\s+(?:saat|gun|hafta)", text)
    if fraction:
        raise ValueError("Kesirli süre desteklenmez: %s. Tam sayı kullanın. Örnek: Son 2 gündeki olaylar" % fraction[0])
    word_fraction = re.search(r"\bson\s+(?:yarim|\w+\s+bucuk)\s+(?:saat|gun|hafta)", text)
    if word_fraction:
        raise ValueError("Kesirli süre desteklenmez: %s. Tam sayı kullanın. Örnek: Son 2 gündeki olaylar" % word_fraction[0])
    # "son on iki saat", "son yirmi gun": 10'dan buyuk yazi ile sayilar yanlis yorumlanmasin.
    big = re.search(r"\bson\s+(?:on\s+(?:bir|iki|uc|dort|bes|alti|yedi|sekiz|dokuz)|yirmi|otuz|kirk|elli|altmis|yetmis|seksen|doksan|yuz)(?:\s+\w+)?\s+(?:saat|gun|hafta)", text)
    if big:
        raise ValueError("Yazıyla bileşik sayı desteklenmez: '%s'. Rakam kullanın. Örnek: Son 12 saatteki olaylar" % big[0])
    text = text.replace(",", " ")
    # Bosluk/sonla cevrili noktalama ayirici sayilir; "2.5" gibi sayilar bozulmaz.
    text = re.sub(r"[.?!;]+(?=\s|$)", " ", text)
    # Yalniz "son"/"ilk" sonrasindaki bir-on sayi sozcukleri rakama cevrilir.
    text = re.sub(r"\b(son|ilk)\s+(" + "|".join(NUMBER_WORDS) + r")\b",
                  lambda m: "%s %d" % (m[1], NUMBER_WORDS[m[2]]), text)
    # "en parlagi", "en parlaklari", "en parlaklar": ad olarak kullanilan sifat "en parlak" ile ayni.
    text = re.sub(r"\ben\s+parla(?:gi|klar|klari)\b", "en parlak", text)
    # "en parlak bes olay": siradaki sayi sozcugu sonuc sayisidir. "bir" belirsiz
    # tanimlik olabilir ("en parlak bir olay"), bu yuzden burada cevrilmez.
    text = re.sub(r"\ben\s+(parlak|yeni)\s+(" + "|".join(w for w in NUMBER_WORDS if w != "bir") + r")\b",
                  lambda m: "en %s %d" % (m[1], NUMBER_WORDS[m[2]]), text)
    # "3 günde", "iki günlük": 'son' olmadan verilen sure sessizce varsayilmaz; acik hata.
    bare = re.search(r"(?<!son )(?<!ilk )(?<!parlak )(?<!yeni )\b(\d+|" + "|".join(NUMBER_WORDS) + r")\s+(saat|gun|hafta)\w*", text)
    if bare and not re.search(r"\bson\s+" + re.escape(bare[1]) + r"\s+" + bare[2], text):
        # "son 3 gun 2 saat": ikinci sure, 'son' ile verilen sureyle birlesik bir ifadedir.
        if re.search(r"\bson\s+(\d+)\s+(saat|gun|hafta)", text):
            raise ValueError("Bileşik süre desteklenmez: '%s'. Tek bir süre yazın. Örnek: Son 3 gün içindeki olaylar" % text.strip())
        raise ValueError("Süre 'son' ile başlamalı: '%s'. Örnek: Son %s %s içindeki olaylar" % (bare[0], bare[1], {"saat": "saat", "gun": "gün", "hafta": "hafta"}[bare[2]]))
    q = Query()
    recognized = False
    # Consume the entire supported grammar: never silently ignore unknown filters.
    match = re.search(r"\bson\s+(?:(\d+)\s+)?(saat|gun|hafta)(?:teki|taki|te|ta|deki|daki|de|da|lik|luk|tir|tur|dir|dur|in|un|nin|i|u|yi|\s+icindeki|\s+icinde|\s+icerisindeki|\s+icerisinde|\s+boyunca|\s+zarfindaki|\s+zarfinda)?\b", text)
    if match:
        recognized = True
        q.hours = int(match[1] or 1) * {"saat": 1, "gun": 24, "hafta": 168}[match[2]]
        text = text[:match.start()] + " " + text[match.end():]
        again = re.search(r"\bson\s+(?:\d+\s+)?(?:saat|gun|hafta)\w*", text)
        if again:
            raise ValueError("Zaman aralığı iki kez verilmiş: '%s'. Yalnızca birini yazın. Örnek: Son 24 saatteki olaylar" % again[0])
    unit = re.search(r"\bson\s+(?:\d+\s+(dakika|saniye|ay|yil|sene)\w*|(dakika|saniye|ay|yil|sene)(?:da|de|daki|deki|lik|in|i)?\b)", text)
    if unit:
        unit = (unit[0], unit[1] or unit[2])
    if unit and not match:
        raise ValueError("Desteklenmeyen zaman birimi: %s. Saat, gün veya hafta kullanın. Örnek: Son 24 saatteki olaylar" % unit[1])
    if not 1 <= q.hours <= 24 * 365:
        raise ValueError("Zaman aralığı 1 saat ile 365 gün arasında olmalı.")
    dim = re.search(r"\ben\s+(sonuk|soluk|zayif)\b", text)
    if dim:
        raise ValueError("Sıralama desteklenmez: '%s'. Yalnızca 'en parlak' ve varsayılan yeni-önce sıralama kullanılabilir. Örnek: Son 24 saatteki en parlak olaylar" % dim[0])
    direction = re.search(r"\ben\s+(?:parlaktan|yeniden|eski\w*|sonuktan|soluktan|zayiftan)\b", text)
    if direction:
        raise ValueError("Sıralama yönü/biçimi desteklenmez: '%s'. Yalnızca 'en parlak' ve varsayılan yeni-önce sıralama kullanılabilir. Örnek: Son 24 saatteki en parlak olaylar" % direction[0])
    criterion = re.search(r"\b(?:sirala\w*|sirasin\w*|sirali|gore)\b", text)
    if criterion:
        raise ValueError("Sıralama ölçütü seçilemez: '%s'. Yalnızca 'en parlak' ve varsayılan yeni-önce sıralama kullanılabilir. Örnek: Son 24 saatteki en parlak olaylar" % criterion[0])
    # "5 tane asteroid", "uc adet aday": "ilk N" olmadan verilen adet de sonuc sayisidir.
    counted = re.search(r"(?<!ilk )(?<!parlak )(?<!yeni )\b(\d+|" + "|".join(NUMBER_WORDS) + r")\s+(?:tane(?:si|sini)?|adet)\b", text)
    if counted:
        if re.search(r"\bilk\s+\d+\b", text):
            raise ValueError("Sonuç sayısı iki kez verilmiş: '%s'. Yalnızca birini yazın. Örnek: Son 24 saatteki ilk 5 olay" % counted[0])
        number = counted[1] if counted[1].isdigit() else str(NUMBER_WORDS[counted[1]])
        text = text[:counted.start()] + " ilk " + number + " " + text[counted.end():]
    # "en parlak 5 olay" / "en yeni 4 olay": siradaki sayi sonuc sayisidir ("ilk N" ile ayni).
    # "en son 5 olay" da aynidir; "en son 3 gun" ise sure oldugu icin buraya girmez.
    ranked = re.search(r"\ben\s+(parlak|yeni|son)\s+(\d+)\b(?!\s+(?:saat|gun|hafta))", text)
    if ranked:
        if re.search(r"\bilk\s+\d+\b", text):
            raise ValueError("Sonuç sayısı iki kez verilmiş: '%s'. Yalnızca birini yazın. Örnek: Son 24 saatteki en parlak 5 olay" % ranked[0])
        text = text[:ranked.start()] + " en %s ilk %s " % (ranked[1], ranked[2]) + text[ranked.end():]
    if re.search(r"\ben\s+parlak\b", text):
        recognized = True
        q.order = "brightest"
        text = re.sub(r"\ben\s+parlak\b", " ", text, count=1)
        if re.search(r"\ben\s+(?:yeni|parlak)\b", text):
            raise ValueError("Sıralama iki kez verilmiş. Yalnızca 'en parlak' veya 'en yeni' yazın. Örnek: Son 24 saatteki en parlak olaylar")
    elif re.search(r"\ben\s+yeni\b", text):
        recognized = True
        text = re.sub(r"\ben\s+yeni\b", " ", text, count=1)
        if re.search(r"\ben\s+yeni\b", text):
            raise ValueError("Sıralama iki kez verilmiş. Yalnızca 'en parlak' veya 'en yeni' yazın. Örnek: Son 24 saatteki en parlak olaylar")
    elif re.search(r"\ben\s+son\b", text):
        # "en son olaylar": zaman araligi degil, varsayilan yeni-once siralama.
        recognized = True
        text = re.sub(r"\ben\s+son\b", " ", text, count=1)
    match = re.search(r"\bilk\s+(\d+)\b", text)
    if match:
        recognized = True
        q.limit = int(match[1])
        text = text[:match.start()] + " " + text[match.end():]
    if not 1 <= q.limit <= 200:
        raise ValueError("Sonuç sayısı 1–200 arasında olmalı.")
    match = re.search(r"\b([gri])\s+(?:(?:bandinda|filtresinde)(?:ki)?|bandi|filtresi)(?:\s+icin)?\b", text)
    if match:
        recognized = True
        q.band = match[1]
        text = text[:match.start()] + " " + text[match.end():]
        if re.search(r"\b[gri]\s+(?:(?:bandinda|filtresinde)(?:ki)?|bandi|filtresi)\b", text):
            raise ValueError("Birden fazla bant desteklenmez. Tek bant yazın. Örnek: Son 24 saatteki g bandındaki olaylar")
    match = re.search(r"\b[gri]\s*-?\s*(?:band|bant)\w*", text)
    if match:
        raise ValueError("Bant yazımı anlaşılmadı: '%s'. 'g bandında', 'g bandı' veya 'g filtresi' biçimini kullanın. Örnek: Son 24 saatteki g bandındaki olaylar" % match[0])
    kinds = {"supernova": "supernova", "supernovalar": "supernova",
             "supernovalari": "supernova", "supernovalarini": "supernova",
             "supernovanin": "supernova", "supernovayi": "supernova", "supernovalarin": "supernova", "asteroid": "asteroid",
             "asteroidler": "asteroid", "asteroidleri": "asteroid", "asteroidlerini": "asteroid",
             "asteroidin": "asteroid", "asteroidi": "asteroid", "asteroiti": "asteroid", "asteroidlerin": "asteroid",
             "asteroit": "asteroid", "asteroitin": "asteroid", "asteroitlerin": "asteroid", "asteroitler": "asteroid", "asteroitleri": "asteroid", "asteroitlerini": "asteroid",
             "supernovaya": "supernova", "supernovasi": "supernova", "supernovasini": "supernova", "supernovasinin": "supernova", "supernovalara": "supernova", "asteroide": "asteroid",
             "asteroidlere": "asteroid", "asteroite": "asteroid", "asteroitlere": "asteroid"}
    tokens = re.findall(r"\S+", text)
    fillers = {"olay", "olayi", "olaylar", "olaylari", "olaylarini", "gercek", "aday", "adayi", "adayini", "olayini", "adaylar", "adaylari", "adaylarini",
               "olaylarin", "adaylarin", "adaylarinin", "adayinin", "olayinin", "uyarinin", "alertin", "olaylarinin", "uyarilarinin", "alertlerin", "alertlerinin",
               "uyari", "uyarilar", "uyarilari", "uyarilarini", "uyarilarin", "alert", "alertler", "alertleri", "alertlerini", "listesi", "gozlenen", "gelen", "gozlenmis", "gelmis", "olan", "neler", "nelerdir", "nedir", "olanlar", "gelenler", "gozlenenler",
               "yeni", "goster", "listele", "goruntule", "getir", "ver", "bul", "bak", "tespit", "edilen", "bulunan", "kaydedilen", "olusan", "nelerdi", "listesini", "bana", "lutfen", "icin", "ait", "tane", "tanesi", "tanesini", "adet", "tum", "butun",
               "listeler", "listelersin", "listeleyin", "gosterir", "gosterirsin", "getirir", "verir", "misin", "misiniz",
               "gosterebilir", "listeleyebilir", "getirebilir", "verebilir", "gorebilir", "miyim", "miyiz", "goruntuleyebilir", "raporlanan", "eklenen", "yayinlanan",
               "yakalanan", "saptanan", "gorulen", "algilanan",
               "adaylarina", "olaylarina", "uyarilarina", "alertlerine", "gozlemlenen", "gozlemlenmis",
               "gosterin", "getirin", "verin", "gor", "olaylara", "adaylara", "uyarilara", "alertlere",
               "adaylardan", "olaylardan", "adaylarindan", "olaylarindan"}
    # Tek basina sorgu tanima saymayan dolgu sozcukleri (fiiller, nezaket, yonelme halleri).
    weak_fillers = {"lutfen", "goruntule", "ver", "bul", "bak", "bana", "icin", "ait", "listeler", "listelersin", "listeleyin", "gosterir", "gosterirsin", "getirir", "verir", "misin", "misiniz", "gosterebilir", "listeleyebilir", "getirebilir", "verebilir", "gorebilir", "miyim", "miyiz", "goruntuleyebilir", "raporlanan", "eklenen", "yayinlanan", "yakalanan", "saptanan", "gorulen", "algilanan", "gozlemlenen", "gozlemlenmis", "adaylarina", "olaylarina", "uyarilarina", "alertlerine", "tane", "tanesi", "tanesini", "adet", "tum", "butun", "gozlenen", "gelen", "gozlenmis", "gelmis", "listesi", "olan", "neler", "nelerdir", "nedir", "olanlar", "gelenler", "gozlenenler",
                    "gosterin", "getirin", "verin", "gor", "olaylara", "adaylara", "uyarilara", "alertlere",
                    "goruntuleyin", "listeleyiniz", "gosteriniz", "getiriniz", "veriniz", "goruntuleyiniz", "bulur", "musun", "musunuz",
                    "ortaya", "cikan", "cikanlar", "cikmis", "hangi", "hangileri", "hangisi", "hepsi", "hepsini"}
    fillers |= weak_fillers  # zayif dolgu sozcukleri de dolgudur
    # "-mis" sifat-fiilleri anlami degistirmez; tek basina sorgu tanima saymaz.
    participles = {"kaydedilmis", "edilmis", "bulunmus", "yakalanmis", "saptanmis", "gorulmus",
                   "algilanmis", "raporlanmis", "eklenmis", "yayinlanmis", "olusmus"}
    if len(tokens) > 1 and any(t.rstrip(".?!,") in ("ve", "veya") for t in tokens):
        # "g ve r bandindaki": tek harfli bant sozcugunden once birlesik sorgu hatasi ver.
        conj = next(t.rstrip(".?!,") for t in tokens if t.rstrip(".?!,") in ("ve", "veya"))
        if any(len(t.rstrip(".?!,")) == 1 and t.rstrip(".?!,") in "gri" for t in tokens):
            raise ValueError("Birleşik sorgu desteklenmez: '%s'. Tek tür ve tek bant kullanın. Örnek: Son 24 saatteki supernovalar" % conj)
    for token in tokens:
        token = token.rstrip(".?!,")
        if token in kinds and q.kind:
            raise ValueError("Birden fazla tür desteklenmez: '%s'. Tek tür yazın. Örnek: Son 24 saatteki supernovalar" % token)
        elif token in kinds:
            q.kind = kinds[token]
            recognized = True
        elif token.isdigit():
            raise ValueError("Tek başına sayı desteklenmez: '%s'. Sonuç sayısı için 'ilk N' yazın. Örnek: Son 24 saatteki ilk 5 olay" % token)
        elif token in participles:
            pass
        elif re.fullmatch(r"(?:supernova|asteroid|asteroit)(?:lar|ler)?(?:da|de|ta|te|dan|den|tan|ten)", token):
            raise ValueError("Tür sözcüğü bulunma/ayrılma hâlinde desteklenmez: '%s'. Yalın veya belirtme hâli kullanın. Örnek: Son 24 saatteki supernovalar" % token)
        elif token in fillers:
            recognized = recognized or token not in weak_fillers
        elif token in ("olmayan", "olmayanlar", "olmayani", "olmayanlari", "degil", "haric", "harici", "disinda", "disindaki", "disindakiler", "disindakileri", "gozlenmemis", "gozlenmeyen", "gozlenmeyenler"):
            raise ValueError("Olumsuzlama veya hariç tutma desteklenmez: '%s'. Yalnızca istenen tür ve bandı yazın. Örnek: Son 24 saatteki supernovalar" % token)
        elif token in ("parlak", "parlaklar"):
            raise ValueError("Parlaklık sıfatı tek başına desteklenmez: '%s'. Sıralama için 'en parlak' yazın. Örnek: Son 24 saatteki en parlak olaylar" % token)
        elif token in ("dun", "dunku", "dunun", "dunden", "bugun", "bugunku", "bugunun", "bugunden", "yarin", "yarindan"):
            raise ValueError("Takvim günü desteklenmez: '%s'. Göreli süre yazın. Örnek: Son 24 saatteki olaylar" % token)
        elif token in ("bu", "gecen", "simdi", "simdiki", "su"):
            raise ValueError("Takvim dönemi veya belirsiz zaman desteklenmez: '%s'. Göreli süre yazın. Örnek: Son 24 saatteki olaylar" % token)
        elif token in ("skor", "skoru", "skorlu", "skorun", "olasilik", "olasiligi", "olasilikli", "magnitud", "magnitude", "buyukluk", "buyuklugu"):
            raise ValueError("Skor, olasılık veya büyüklük süzmesi desteklenmez: '%s'. Yalnızca tür, bant, süre ve sıralama yazın. Örnek: Son 24 saatteki en parlak olaylar" % token)
        elif token in ("sahte", "sahteler", "bogus", "yapay", "yapaylar", "artefakt", "artefaktlar"):
            raise ValueError("Gerçek/sahte sınıf süzmesi desteklenmez: '%s'. Yalnızca tür, bant, süre ve sıralama yazın. Örnek: Son 24 saatteki olaylar" % token)
        elif token in ("sayisi", "sayisini", "kac", "kactir"):
            raise ValueError("Sayım sorusu desteklenmez: '%s'. Olayları listeleyin. Örnek: Son 24 saatteki olaylar" % token)
        elif token in ("var", "yok", "mi", "mu"):
            raise ValueError("Varlık sorusu desteklenmez: '%s'. Olayları listeleyin. Örnek: Son 24 saatteki supernovalar" % token)
        elif token in ("ve", "veya", "ile"):
            raise ValueError("Birleşik sorgu desteklenmez: '%s'. Tek tür ve tek bant kullanın. Örnek: Son 24 saatteki supernovalar" % token)
        else:
            raise ValueError("Desteklenmeyen ifade: %s. Örnek: Son 24 saatteki en parlak olaylar" % token)
    if not recognized:
        raise ValueError("Bir olay sorgusu yazın. Örnek: Son 24 saatteki olaylar")
    return q


def connect(path=":memory:"):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS alerts (
        alert_id TEXT PRIMARY KEY, object_id TEXT NOT NULL,
        observed_at TEXT NOT NULL, ra REAL NOT NULL CHECK(ra>=0 AND ra<360),
        dec REAL NOT NULL CHECK(dec>=-90 AND dec<=90), magnitude REAL,
        band TEXT NOT NULL CHECK(band IN ('g','r','i')),
        real_score REAL NOT NULL CHECK(real_score>=0 AND real_score<=1),
        model_version TEXT NOT NULL, source TEXT NOT NULL,
        kind TEXT, kind_source TEXT,
        is_demo INTEGER NOT NULL CHECK(is_demo IN (0,1)),
        CHECK(kind IS NULL OR kind_source IS NOT NULL))""")
    db.execute("CREATE INDEX IF NOT EXISTS alert_time ON alerts(observed_at)")
    # Migrate earlier second-precision records to one comparable UTC format.
    if db.execute("PRAGMA user_version").fetchone()[0] < 1:
        with db:
            rows = db.execute("SELECT alert_id, observed_at FROM alerts").fetchall()
            db.executemany("UPDATE alerts SET observed_at=? WHERE alert_id=?",
                           [(iso(r["observed_at"]), r["alert_id"]) for r in rows])
            db.execute("PRAGMA user_version=1")
    return db


def insert_alerts(db, records):
    fields = ("alert_id", "object_id", "observed_at", "ra", "dec", "magnitude",
              "band", "real_score", "model_version", "source", "kind", "kind_source", "is_demo")
    values = []
    for record in records:
        row = dict(record)
        row["observed_at"] = iso(row["observed_at"])
        for name in ("ra", "dec", "real_score"):
            if not math.isfinite(row[name]):
                raise ValueError("Sonlu olmayan sayısal değer: " + name)
        if row.get("magnitude") is not None and not math.isfinite(row["magnitude"]):
            raise ValueError("Parlaklık sonlu olmalı veya boş bırakılmalı.")
        for name in ("alert_id", "object_id", "source", "model_version"):
            if not isinstance(row.get(name), str) or not row[name].strip():
                raise ValueError("Eksik kaynak/kimlik: " + name)
        if row.get("kind") and not row.get("kind_source"):
            raise ValueError("Olay türünün kaynağı gereklidir.")
        values.append(tuple(row.get(f) for f in fields))
    with db:
        db.executemany("INSERT INTO alerts (" + ",".join(fields) + ") VALUES (" +
                       ",".join("?" for _ in fields) + ")", values)


def query_alerts(db, query, now, threshold=0.5, demo=False):
    now = utc(now)
    if not math.isfinite(threshold) or not 0 <= threshold <= 1:
        raise ValueError("Eşik 0–1 arasında olmalı.")
    if not 1 <= query.hours <= 8760 or not 1 <= query.limit <= 200:
        raise ValueError("Geçersiz sorgu sınırları.")
    conditions = ["observed_at >= ?", "observed_at <= ?", "real_score >= ?", "is_demo = ?"]
    args = [iso(now - timedelta(hours=query.hours)), iso(now), threshold, int(demo)]
    if query.kind:
        conditions += ["kind = ?", "kind_source IS NOT NULL"]
        args.append(query.kind)
    if query.band:
        conditions.append("band = ?")
        args.append(query.band)
    if query.order == "brightest":
        if not query.band:
            raise ValueError("Parlaklık sıralaması için g, r veya i bandını belirtin: g bandında en parlak olaylar")
        conditions.append("magnitude IS NOT NULL")
        order = "magnitude ASC, observed_at DESC, alert_id ASC"
    elif query.order == "recent":
        order = "observed_at DESC, alert_id ASC"
    else:
        raise ValueError("Desteklenmeyen sıralama.")
    sql = "SELECT * FROM alerts WHERE " + " AND ".join(conditions) + " ORDER BY " + order + " LIMIT ?"
    return [dict(r) for r in db.execute(sql, args + [query.limit])]


def seed_demo(db, now):
    """Only insert fabricated records with explicit demo provenance."""
    now = utc(now)
    records = []
    for i in range(36):
        kind = (None, "supernova", "asteroid")[i % 3]
        records.append(dict(alert_id="DEMO-%03d" % i, object_id="DEMO-OBJ-%03d" % i,
            observed_at=now - timedelta(hours=i * 2), ra=(i * 37.1) % 360,
            dec=-65 + (i * 13 % 130), magnitude=16 + (i * 7 % 45) / 10,
            band=("g", "r", "i")[i % 3], real_score=0.2 if i % 5 == 0 else 0.9,
            model_version="demo-no-model", source="synthetic-demo", kind=kind,
            kind_source="synthetic-demo" if kind else None, is_demo=1))
    insert_alerts(db, records)


def explain(query, now, threshold):
    return dict(asdict(query), reference_time_utc=iso(now), threshold=threshold,
                unit="alert", note="Aynı nesnenin birden fazla uyarısı olabilir; skor kalibre olasılık değildir.")
