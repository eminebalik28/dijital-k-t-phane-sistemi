import sqlite3
from datetime import datetime, timedelta

class DatabaseManager:
    def __init__(self, db_name="libpro.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        # Kullanıcılar Tablosu
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS kullanicilar (\
                id INTEGER PRIMARY KEY, \
                kadi TEXT UNIQUE, \
                sifre TEXT, \
                rol TEXT\
            )
        """)
        
        # Kitaplar Tablosu
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS kitaplar (\
                id INTEGER PRIMARY KEY AUTOINCREMENT, \
                ad TEXT, \
                yazar TEXT, \
                kategori TEXT, \
                durum TEXT DEFAULT 'Müsait'\
            )
        """)
        
        # Ödünç İşlemleri Tablosu
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS odunc_islemleri (\
                id INTEGER PRIMARY KEY AUTOINCREMENT,\
                kitap_id INTEGER, \
                kullanici_adi TEXT, \
                alinma_tarihi TEXT, \
                iade_tarihi TEXT,\
                FOREIGN KEY(kitap_id) REFERENCES kitaplar(id)\
            )
        """)

        # Beğeniler Tablosu
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS begeniler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kitap_id INTEGER,
                kullanici_adi TEXT,
                FOREIGN KEY(kitap_id) REFERENCES kitaplar(id)
            )
        """)
        self.conn.commit()

    # --- KİTAP SORGULARI ---
    def kitaplari_getir(self):
        self.cursor.execute("SELECT id, ad, yazar, kategori, durum FROM kitaplar")
        return self.cursor.fetchall()

    def kitap_ara(self, kelime):
        query = "SELECT id, ad, yazar, kategori, durum FROM kitaplar WHERE ad LIKE ? OR yazar LIKE ?"
        self.cursor.execute(query, (f"%{kelime}%", f"%{kelime}%"))
        return self.cursor.fetchall()

    def kitap_ekle(self, ad, yazar, kategori):
        self.cursor.execute("INSERT INTO kitaplar (ad, yazar, kategori) VALUES (?, ?, ?)", (ad, yazar, kategori))
        self.conn.commit()

    def kitap_sil(self, kitap_id):
        # Önce kitaba bağlı ödünç ve beğeni kayıtlarını temizleyelim (Foreign Key tutarlılığı için)
        self.cursor.execute("DELETE FROM odunc_islemleri WHERE kitap_id=?", (kitap_id,))
        self.cursor.execute("DELETE FROM begeniler WHERE kitap_id=?", (kitap_id,))
        self.cursor.execute("DELETE FROM kitaplar WHERE id=?", (kitap_id,))
        self.conn.commit()

    # --- ÖDÜNÇ SORGULARI ---
    def odunc_ver(self, kitap_id, kadi):
        alinma = datetime.now().strftime("%Y-%m-%d")
        iade = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")
        self.cursor.execute("INSERT INTO odunc_islemleri (kitap_id, kullanici_adi, alinma_tarihi, iade_tarihi) VALUES (?, ?, ?, ?)", 
                            (kitap_id, kadi, alinma, iade))
        self.cursor.execute("UPDATE kitaplar SET durum='Ödünç Verildi' WHERE id=?", (kitap_id,))
        self.conn.commit()

    def iade_al(self, kitap_id):
        self.cursor.execute("UPDATE kitaplar SET durum='Müsait' WHERE id=?", (kitap_id,))
        self.cursor.execute("DELETE FROM odunc_islemleri WHERE kitap_id=?", (kitap_id,))
        self.conn.commit()

    def kullanici_takip_listesi(self, kadi):
        query = "SELECT k.ad, o.alinma_tarihi, o.iade_tarihi FROM odunc_islemleri o JOIN kitaplar k ON o.kitap_id = k.id WHERE o.kullanici_adi = ?"
        self.cursor.execute(query, (kadi,))
        return self.cursor.fetchall()

    def admin_takip_listesi(self):
        query = """
            SELECT o.kullanici_adi, k.ad, o.alinma_tarihi, o.iade_tarihi \
            FROM odunc_islemleri o \
            JOIN kitaplar k ON o.kitap_id = k.id \
            ORDER BY o.iade_tarihi ASC
        """
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def kullanici_kitaplarini_getir(self, kadi):
        query = "SELECT k.id, k.ad, k.yazar, k.kategori FROM kitaplar k JOIN odunc_islemleri o ON k.id = o.kitap_id WHERE o.kullanici_adi = ? AND k.durum = 'Ödünç Verildi'"
        self.cursor.execute(query, (kadi,))
        return self.cursor.fetchall()

    def en_son_odunc_alan_getir(self):
        query = """
            SELECT o.kullanici_adi, k.ad, o.iade_tarihi 
            FROM odunc_islemleri o 
            JOIN kitaplar k ON o.kitap_id = k.id \
            ORDER BY o.id DESC LIMIT 1
        """
        self.cursor.execute(query)
        return self.cursor.fetchone()

    # --- BEĞENİ (FAVORİ) SORGULARI ---
    def begeni_durumu_degistir(self, kitap_id, kullanici_adi):
        self.cursor.execute("SELECT id FROM begeniler WHERE kitap_id=? AND kullanici_adi=?", (kitap_id, kullanici_adi))
        if self.cursor.fetchone():
            self.cursor.execute("DELETE FROM begeniler WHERE kitap_id=? AND kullanici_adi=?", (kitap_id, kullanici_adi))
        else:
            self.cursor.execute("INSERT INTO begeniler (kitap_id, kullanici_adi) VALUES (?, ?)", (kitap_id, kullanici_adi))
        self.conn.commit()

    def begenilen_kitaplari_getir(self, kadi):
        query = "SELECT k.id, k.ad, k.yazar, k.kategori FROM kitaplar k JOIN begeniler b ON k.id = b.kitap_id WHERE b.kullanici_adi = ?"
        self.cursor.execute(query, (kadi,))
        return self.cursor.fetchall()

    def admin_begenilen_kitaplari_getir(self):
        query = """
            SELECT k.id, k.ad, k.yazar, k.kategori, COUNT(b.id) as begeni_sayisi
            FROM kitaplar k
            JOIN begeniler b ON k.id = b.kitap_id
            GROUP BY k.id
            ORDER BY begeni_sayisi DESC
        """
        self.cursor.execute(query)
        return self.cursor.fetchall()

    # --- GİRİŞ / KAYIT / AYARLAR SORGULARI ---
    def giris_kontrol(self, kadi, sifre, rol):
        self.cursor.execute("SELECT * FROM kullanicilar WHERE kadi=? AND sifre=? AND rol=?", (kadi, sifre, rol))
        return self.cursor.fetchone() is not None

    def kayit_ol(self, kadi, sifre, rol="uye"):
        try:
            self.cursor.execute("INSERT INTO kullanicilar (kadi, sifre, rol) VALUES (?, ?, ?)", (kadi, sifre, rol))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def kullanici_guncelle(self, eski_kadi, eski_sifre, yeni_kadi, yeni_sifre):
        self.cursor.execute("SELECT id FROM kullanicilar WHERE kadi=? AND sifre=?", (eski_kadi, eski_sifre))
        if not self.cursor.fetchone():
            return "sifre_hatali"

        try:
            self.cursor.execute("UPDATE kullanicilar SET kadi=?, sifre=? WHERE kadi=?", (yeni_kadi, yeni_sifre, eski_kadi))
            if eski_kadi != yeni_kadi:
                self.cursor.execute("UPDATE odunc_islemleri SET kullanici_adi=? WHERE kullanici_adi=?", (yeni_kadi, eski_kadi))
                self.cursor.execute("UPDATE begeniler SET kullanici_adi=? WHERE kullanici_adi=?", (yeni_kadi, eski_kadi))
            self.conn.commit()
            return "basarili"
        except sqlite3.IntegrityError:
            return "kadi_alinmis"

    # --- İSTATİSTİKLER ---
    def istatistikleri_getir(self):
        self.cursor.execute("SELECT COUNT(*) FROM kitaplar")
        toplam = self.cursor.fetchone()[0]
        self.cursor.execute("SELECT COUNT(*) FROM kitaplar WHERE durum='Ödünç Verildi'")
        odunc = self.cursor.fetchone()[0]
        self.cursor.execute("SELECT COUNT(*) FROM begeniler")
        favori = self.cursor.fetchone()[0]
        return toplam, odunc, favori

    def kategori_dagilimi_getir(self):
        self.cursor.execute("SELECT kategori, COUNT(*) FROM kitaplar GROUP BY kategori")
        return self.cursor.fetchall()