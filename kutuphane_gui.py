from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLineEdit, QLabel, QMessageBox, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QInputDialog, QStackedWidget, QFrame, QComboBox)
from PyQt5.QtCore import pyqtSignal, Qt
from tema import get_style

# Grafik için gelişmiş kütüphaneler
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np

class DashboardCard(QFrame):
    def __init__(self, baslik, deger):
        super().__init__()
        self.setStyleSheet("""
            DashboardCard {
                background-color: #1e293b; 
                border: 2px solid #334155; 
                border-radius: 14px; 
                padding: 18px 36px;
            }
        """)
        lay = QVBoxLayout(self)
        lay.setSpacing(6)  
        lay.setContentsMargins(10, 10, 10, 10)
        
        self.lbl_baslik = QLabel(baslik)
        self.lbl_baslik.setStyleSheet("font-size: 13px; font-weight: 800; text-transform: uppercase; letter-spacing: 1px; border: none; color: #f8fafc; opacity: 0.9;")
        
        self.lbl_deger = QLabel(str(deger))
        self.lbl_deger.setStyleSheet("font-size: 32px; font-weight: 900; border: none; color: #38bdf8;")
        
        lay.addWidget(self.lbl_baslik)
        lay.addWidget(self.lbl_deger)

class LoginWindow(QWidget):
    login_success = pyqtSignal(str)
    go_to_register = pyqtSignal()
    def __init__(self, db_manager):
        super().__init__()
        self.db = db_manager
        self.setStyleSheet(get_style("dark_blue"))
        self.init_ui()
    def init_ui(self):
        self.setWindowTitle("LibPro - Giriş")
        self.resize(1200, 800)
        layout = QVBoxLayout(); layout.setAlignment(Qt.AlignCenter)
        self.u = QLineEdit(); self.u.setPlaceholderText("Kullanıcı Adı"); self.u.setFixedWidth(300)
        self.p = QLineEdit(); self.p.setPlaceholderText("Şifre"); self.p.setEchoMode(QLineEdit.Password); self.p.setFixedWidth(300)
        
        btn_u = QPushButton("Üye Girişi"); btn_u.setFixedWidth(300); btn_u.setStyleSheet("font-size: 15px; padding: 12px; font-weight: bold;")
        btn_u.clicked.connect(lambda: self.kontrol("uye"))
        
        btn_a = QPushButton("Admin Girişi"); btn_a.setFixedWidth(300); btn_a.setStyleSheet("font-size: 15px; padding: 12px; font-weight: bold;")
        btn_a.clicked.connect(lambda: self.kontrol("admin"))
        
        btn_k = QPushButton("Kayıt Ol"); btn_k.setFixedWidth(300); btn_k.setStyleSheet("font-size: 15px; padding: 12px; font-weight: bold;")
        btn_k.clicked.connect(self.go_to_register.emit)
        
        for w in [self.u, self.p, btn_u, btn_a, btn_k]: layout.addWidget(w)
        self.setLayout(layout)
    def kontrol(self, rol):
        if self.db.giris_kontrol(self.u.text(), self.p.text(), rol): self.login_success.emit(rol)
        else: QMessageBox.warning(self, "Hata", "Bilgiler yanlış!")

class RegisterWindow(QWidget):
    go_to_login = pyqtSignal()
    def __init__(self, db_manager):
        super().__init__()
        self.db = db_manager; self.setStyleSheet(get_style("dark_blue")); self.init_ui()
    def init_ui(self):
        self.setWindowTitle("LibPro - Kayıt")
        self.resize(1200, 800)
        layout = QVBoxLayout(); layout.setAlignment(Qt.AlignCenter)
        self.u = QLineEdit(); self.u.setPlaceholderText("Kullanıcı Adı"); self.u.setFixedWidth(300)
        self.p = QLineEdit(); self.p.setPlaceholderText("Şifre"); self.p.setFixedWidth(300)
        
        btn = QPushButton("Kayıt Ol"); btn.setFixedWidth(300); btn.setStyleSheet("font-size: 15px; padding: 12px; font-weight: bold;")
        btn.clicked.connect(self.kayit)
        
        btn_g = QPushButton("Geri"); btn_g.setFixedWidth(300); btn_g.setStyleSheet("font-size: 15px; padding: 12px; font-weight: bold;")
        btn_g.clicked.connect(self.go_to_login.emit)
        
        for w in [self.u, self.p, btn, btn_g]: layout.addWidget(w)
        self.setLayout(layout)
    def kayit(self):
        if self.db.kayit_ol(self.u.text(), self.p.text()): 
            QMessageBox.information(self, "Tamam", "Kayıt Başarılı!"); self.go_to_login.emit()
        else: QMessageBox.warning(self, "Hata", "Kullanıcı adı alınmış!")

class MainWindow(QWidget):
    logout_signal = pyqtSignal()
    def __init__(self, db_manager, rol, kadi):
        super().__init__()
        self.db = db_manager; self.rol = rol; self.kadi = kadi; self.current_theme = "dark_blue"
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle(f"LibPro - {self.rol.upper()}")
        self.resize(1200, 800)
        self.setStyleSheet(get_style(self.current_theme))
        
        self.main_layout = QVBoxLayout(self)

        # ÜST YATAY MENÜ BAR
        self.topbar_widget = QWidget()
        self.topbar = QHBoxLayout(self.topbar_widget)
        self.topbar.setContentsMargins(10, 5, 10, 5)
        
        self.user_info = QLabel(f"👤 {self.kadi}")
        self.user_info.setObjectName("user_name")
        self.topbar.addWidget(self.user_info)
        self.topbar.addSpacing(20)

        # Menü Butonları
        self.btn_dash = QPushButton("📊 Dashboard")
        self.btn_kitaplar = QPushButton("📚 Kitap Listesi")
        self.btn_fav = QPushButton("❤️ Beğeniler")
        self.btn_odunc = QPushButton("📤 Ödünç Al")
        self.btn_sure = QPushButton("⏳ İade Süresi")
        self.btn_iade = QPushButton("📥 İade Et")
        self.btn_settings = QPushButton("⚙️ Ayarlar")
        
        for btn in [self.btn_dash, self.btn_kitaplar, self.btn_fav, self.btn_odunc, self.btn_sure, self.btn_iade, self.btn_settings]:
            btn.setMinimumWidth(140)
            btn.setStyleSheet("font-size: 14px; padding: 12px 16px;")
            self.topbar.addWidget(btn)
        
        # ROL KONTROLLERİ
        if self.rol == "admin":
            self.btn_dash.setVisible(True)
            self.btn_sure.setVisible(True)
            self.btn_odunc.setVisible(False)
            self.btn_iade.setVisible(False)
        else:
            self.btn_dash.setVisible(False)
            self.btn_sure.setVisible(True)
            self.btn_odunc.setVisible(True)
            self.btn_iade.setVisible(True)
        
        self.topbar.addStretch()
        
        self.btn_logout = QPushButton("🚪 Çıkış Yap")
        self.btn_logout.setFixedWidth(140)
        self.btn_logout.setStyleSheet("background-color: #e74c3c; color: white; font-size: 14px; padding: 12px 16px;")
        self.btn_logout.clicked.connect(self.logout_signal.emit)
        self.topbar.addWidget(self.btn_logout)

        # STACKED PAGES
        self.stack = QStackedWidget()
        
        # SAYFA 0: GELİŞMİŞ DASHBOARD (Yalnızca Admin)
        self.page_dash = QWidget()
        self.dash_lay = QVBoxLayout(self.page_dash)
        self.dash_lay.setContentsMargins(25, 25, 25, 25)
        self.dash_lay.setSpacing(20)
        
        dash_header_layout = QHBoxLayout()
        self.card1 = DashboardCard("Toplam Kitap", 0)
        self.card2 = DashboardCard("Ödünç Verilen", 0)
        self.card3 = DashboardCard("Toplam Beğeni", 0)
        
        dash_header_layout.addWidget(self.card1)
        dash_header_layout.addWidget(self.card2)
        dash_header_layout.addWidget(self.card3)
        dash_header_layout.addStretch()
        self.dash_lay.addLayout(dash_header_layout)
        
        self.chart_widget = QWidget()
        self.chart_layout = QHBoxLayout(self.chart_widget)
        self.chart_layout.setContentsMargins(0, 5, 0, 0)
        self.chart_layout.setSpacing(20)
        
        self.figure = Figure(figsize=(9, 4), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.chart_layout.addWidget(self.canvas)
        self.dash_lay.addWidget(self.chart_widget, 1)

        self.panel_son_odunc = QFrame()
        lbl_son_lay = QHBoxLayout(self.panel_son_odunc)
        self.lbl_son_odunc_bilgi = QLabel("📋 Henüz bir ödünç alma işlemi gerçekleştirilmemiş.")
        lbl_son_lay.addWidget(self.lbl_son_odunc_bilgi)
        self.dash_lay.addWidget(self.panel_son_odunc, 0)

        # Sayfa 1: Kitap Listesi
        self.page1 = QWidget(); l1 = QVBoxLayout(self.page1)
        self.txt_ara = QLineEdit(); self.txt_ara.setPlaceholderText("Kitap veya yazar ara..."); self.txt_ara.textChanged.connect(self.liste)
        l1.addWidget(self.txt_ara)
        
        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["ID", "Ad", "Yazar", "Kategori", "Durum", ""])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        l1.addWidget(self.table)
        
        if self.rol == "admin":
            admin_btn_lay = QHBoxLayout()
            btn_e = QPushButton("➕ Kitap Ekle"); btn_e.setStyleSheet("font-size: 15px; padding: 13px;"); btn_e.clicked.connect(self.ekle)
            btn_sil = QPushButton("➖ Kitap Çıkar"); btn_sil.setStyleSheet("font-size: 15px; padding: 13px; background-color: #c0392b; color: white;"); btn_sil.clicked.connect(self.cikar)
            admin_btn_lay.addWidget(btn_e)
            admin_btn_lay.addWidget(btn_sil)
            l1.addLayout(admin_btn_lay)

        # Diğer Tablolar
        self.fav_table = QTableWidget(0, 5)
        self.fav_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        self.odunc_table = QTableWidget(0, 4); self.odunc_table.setHorizontalHeaderLabels(["ID", "Ad", "Yazar", "Kategori"]); self.odunc_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.sure_table = QTableWidget(0, 4); self.sure_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.iade_table = QTableWidget(0, 4); self.iade_table.setHorizontalHeaderLabels(["ID", "Ad", "Yazar", "Kategori"]); self.iade_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        # Sayfaları Stack'e ekleme
        p_fav = QWidget(); l_fav = QVBoxLayout(p_fav); l_fav.addWidget(QLabel("Favori / Beğeni Takip Listesi")); l_fav.addWidget(self.fav_table)
        p_odunc = QWidget(); l_odunc = QVBoxLayout(p_odunc); l_odunc.addWidget(QLabel("Müsait Kitaplar")); l_odunc.addWidget(self.odunc_table)
        btn_o = QPushButton("✅ Ödünç Al"); btn_o.setStyleSheet("font-size: 15px; padding: 13px;"); btn_o.clicked.connect(self.odunc_yap); l_odunc.addWidget(btn_o)
        p_sure = QWidget(); l_sure = QVBoxLayout(p_sure); l_sure.addWidget(QLabel("Süre Takip Paneli")); l_sure.addWidget(self.sure_table)
        p_iade = QWidget(); l_iade = QVBoxLayout(p_iade); l_iade.addWidget(QLabel("Üzerimdeki Kitaplar")); l_iade.addWidget(self.iade_table)
        btn_i = QPushButton("📥 İade Et"); btn_i.setStyleSheet("font-size: 15px; padding: 13px;"); btn_i.clicked.connect(self.iade_yap); l_iade.addWidget(btn_i)

        # Sayfa 6: Ayarlar Sayfası
        p_settings = QWidget(); l_settings = QVBoxLayout(p_settings); l_settings.setAlignment(Qt.AlignCenter)
        lbl_set_title = QLabel("Hesap ve Görünüm Ayarları"); lbl_set_title.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 15px;")
        
        self.txt_set_kadi = QLineEdit(); self.txt_set_kadi.setPlaceholderText("Yeni Kullanıcı Adı"); self.txt_set_kadi.setFixedWidth(300)
        self.txt_set_eski_sifre = QLineEdit(); self.txt_set_eski_sifre.setPlaceholderText("Mevcut (Eski) Şifre"); self.txt_set_eski_sifre.setEchoMode(QLineEdit.Password); self.txt_set_eski_sifre.setFixedWidth(300)
        self.txt_set_sifre = QLineEdit(); self.txt_set_sifre.setPlaceholderText("Yeni Şifre"); self.txt_set_sifre.setEchoMode(QLineEdit.Password); self.txt_set_sifre.setFixedWidth(300)
        
        lbl_theme_select = QLabel("Uygulama Teması Renk Modu:"); lbl_theme_select.setFixedWidth(300)
        self.combo_theme = QComboBox(); self.combo_theme.setFixedWidth(300)
        self.combo_theme.addItem("Koyu Lacivert", "dark_blue")
        self.combo_theme.addItem("Koyu Gri", "dark_gray")
        self.combo_theme.addItem("Açık Beyaz", "light_white")
        self.combo_theme.addItem("Açık Krem", "light_cream")
        self.combo_theme.currentIndexChanged.connect(self.tema_degistir)

        btn_guncelle = QPushButton("Değişiklikleri Kaydet"); btn_guncelle.setFixedWidth(300); btn_guncelle.setStyleSheet("font-size: 15px; padding: 13px;"); btn_guncelle.clicked.connect(self.bilgileri_guncelle)
        
        l_settings.addWidget(lbl_set_title)
        l_settings.addWidget(self.txt_set_kadi)
        l_settings.addWidget(self.txt_set_eski_sifre)
        l_settings.addWidget(self.txt_set_sifre)
        l_settings.addWidget(lbl_theme_select)
        l_settings.addWidget(self.combo_theme)
        l_settings.addSpacing(10)
        l_settings.addWidget(btn_guncelle)

        self.stack.addWidget(self.page_dash); self.stack.addWidget(self.page1); self.stack.addWidget(p_fav); self.stack.addWidget(p_odunc); self.stack.addWidget(p_sure); self.stack.addWidget(p_iade); self.stack.addWidget(p_settings)

        self.btn_dash.clicked.connect(self.git_dash)
        self.btn_kitaplar.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        self.btn_fav.clicked.connect(self.git_fav); self.btn_odunc.clicked.connect(self.git_odunc); self.btn_sure.clicked.connect(self.git_sure); self.btn_iade.clicked.connect(self.git_iade)
        self.btn_settings.clicked.connect(self.git_settings)

        self.main_layout.addWidget(self.topbar_widget, 0)
        self.main_layout.addWidget(self.stack, 1)
        
        if self.rol == "admin":
            self.git_dash()
            self.liste() 
        else:
            self.stack.setCurrentIndex(1)
            self.liste()

    def git_dash(self):
        if self.rol != "admin":
            return
        self.stack.setCurrentIndex(0)
        t, o, f = self.db.istatistikleri_getir()
        self.card1.lbl_deger.setText(str(t))
        self.card2.lbl_deger.setText(str(o))
        self.card3.lbl_deger.setText(str(f))
        
        son_odunc = self.db.en_son_odunc_alan_getir()
        if son_odunc:
            self.panel_son_odunc.setVisible(True)
            self.lbl_son_odunc_bilgi.setText(f"🔔 En Son Ödünç İşlemi: {son_odunc[0]} isimli üye, '{son_odunc[1]}' kitabını ödünç aldı. (İade Tarihi: {son_odunc[2]})")
        else:
            self.lbl_son_odunc_bilgi.setText("📋 Sistemde henüz bir ödünç alma işlemi bulunmamaktadır.")

        self.figure.clear()
        veriler = self.db.kategori_dagilimi_getir()
        
        if "dark" in self.current_theme:
            text_color = '#f8fafc'
            grid_color = '#1e293b'
            panel_bg = "#1e293b"
            panel_border = "#334155"
            bg_color = '#0f172a' if self.current_theme == "dark_blue" else '#262626'
            card_bg = '#1e293b' if self.current_theme == "dark_blue" else '#404040'
            card_text = '#f8fafc'
            card_accent = '#38bdf8' if self.current_theme == "dark_blue" else '#a3a3a3'
            colors_palette = ['#38bdf8', '#fb923c', '#f43f5e', '#a855f7', '#10b981']
        else:
            text_color = '#1e293b'
            grid_color = '#e2e8f0'
            panel_bg = "#f1f5f9"
            panel_border = "#cbd5e1"
            bg_color = '#ffffff' if self.current_theme == "light_white" else '#fdfbf7'
            card_bg = '#f1f5f9' if self.current_theme == "light_white" else '#f4efe2'
            card_text = '#0f172a' if self.current_theme == "light_white" else '#78350f'
            card_accent = '#3b82f6' if self.current_theme == "light_white" else '#d97706'
            colors_palette = ['#0284c7', '#ea580c', '#e11d48', '#7c3aed', '#059669']
            
        for card in [self.card1, self.card2, self.card3]:
            card.setStyleSheet(f"""
                DashboardCard {{
                    background-color: {card_bg}; 
                    border: 2px solid {panel_border}; 
                    border-radius: 14px; 
                    padding: 18px 36px;
                }}
            """)
            card.lbl_baslik.setStyleSheet(f"font-size: 13px; font-weight: 800; text-transform: uppercase; letter-spacing: 1px; border: none; color: {card_text}; opacity: 0.85;")
            card.lbl_deger.setStyleSheet(f"font-size: 32px; font-weight: 900; border: none; color: {card_accent};")

        self.panel_son_odunc.setStyleSheet(f"QFrame {{ background-color: {panel_bg}; border: 1px solid {panel_border}; border-radius: 10px; padding: 15px; }}")
        self.lbl_son_odunc_bilgi.setStyleSheet(f"color: {'#38bdf8' if 'dark' in self.current_theme else '#0284c7'}; font-size: 13px; font-weight: bold; border: none; background: transparent;")

        self.figure.patch.set_facecolor(bg_color)

        if veriler:
            kategoriler = [v[0] for v in veriler]
            sayilar = [v[1] for v in veriler]
            
            ax1 = self.figure.add_subplot(121)
            ax1.set_facecolor(bg_color)
            
            ax1.pie(
                sayilar, labels=kategoriler, autopct='%1.0f%%', 
                startangle=140, colors=colors_palette[:len(kategoriler)],
                pctdistance=0.75, textprops={'color': text_color, 'fontsize': 10, 'weight': 'medium'}
            )
            import matplotlib.pyplot as plt
            inner_circle = plt.Circle((0,0), 0.55, fc=bg_color, edgecolor=grid_color, linewidth=0.5)
            ax1.add_artist(inner_circle)
            ax1.set_title("Kategori Dağılım Oranı", color=text_color, fontsize=12, fontweight='bold', pad=15)
            
            ax2 = self.figure.add_subplot(122)
            ax2.set_facecolor(bg_color)
            y_pos = np.arange(len(kategoriler))
            
            bars = ax2.barh(y_pos, sayilar, color=colors_palette[:len(kategoriler)], alpha=0.9, height=0.45, edgecolor=text_color, linewidth=0.3)
            ax2.set_yticks(y_pos)
            ax2.set_yticklabels(kategoriler, color=text_color, fontsize=9, fontweight='medium')
            ax2.set_title("Kitap Envanter Adetleri", color=text_color, fontsize=12, fontweight='bold', pad=15)
            
            ax2.spines['bottom'].set_color(grid_color)
            ax2.spines['left'].set_color(grid_color)
            ax2.spines['top'].set_visible(False)
            ax2.spines['right'].set_visible(False)
            ax2.xaxis.grid(True, linestyle=':', alpha=0.6, color=grid_color)
            ax2.tick_params(colors=text_color, labelsize=9)
            
            for bar in bars:
                width = bar.get_width()
                ax2.text(width + 0.1, bar.get_y() + bar.get_height()/2, f' {int(width)}', 
                         va='center', ha='left', color=text_color, fontsize=9, fontweight='bold')
                         
        self.canvas.draw()

    def tema_degistir(self, index):
        self.current_theme = self.combo_theme.itemData(index)
        self.setStyleSheet(get_style(self.current_theme))
        if self.stack.currentIndex() == 0 and self.rol == "admin":
            self.git_dash()

    def liste(self):
        self.table.setRowCount(0); veriler = self.db.kitap_ara(self.txt_ara.text())
        for row, data in enumerate(veriler):
            self.table.insertRow(row)
            for i in range(5): 
                self.table.setItem(row, i, QTableWidgetItem(str(data[i])))
            
            if self.rol == "admin":
                self.table.setItem(row, 5, QTableWidgetItem(""))
            else:
                btn = QPushButton("❤️"); btn.setFixedWidth(50); btn.setStyleSheet("font-size: 13px; padding: 6px;"); btn.clicked.connect(lambda ch, r=data[0]: self.begen_tikla(r))
                self.table.setCellWidget(row, 5, btn)

    def begen_tikla(self, k_id): self.db.begeni_durumu_degistir(k_id, self.kadi); self.git_fav()
    
    def git_fav(self):
        self.stack.setCurrentIndex(2)
        self.fav_table.setRowCount(0)
        
        if self.rol == "admin":
            self.fav_table.setColumnCount(5)
            self.fav_table.setHorizontalHeaderLabels(["ID", "Kitap Adı", "Yazar", "Kategori", "Beğenme Sayısı"])
            veriler = self.db.admin_begenilen_kitaplari_getir()
            for row, data in enumerate(veriler):
                self.fav_table.insertRow(row)
                for i in range(5):
                    self.fav_table.setItem(row, i, QTableWidgetItem(str(data[i])))
        else:
            self.fav_table.setColumnCount(4)
            self.fav_table.setHorizontalHeaderLabels(["ID", "Kitap Adı", "Yazar", "Kategori"])
            veriler = self.db.begenilen_kitaplari_getir(self.kadi)
            for row, data in enumerate(veriler):
                self.fav_table.insertRow(row)
                for i in range(4):
                    self.fav_table.setItem(row, i, QTableWidgetItem(str(data[i])))

    def git_odunc(self):
        self.stack.setCurrentIndex(3); self.odunc_table.setRowCount(0)
        for row, data in enumerate([k for k in self.db.kitaplari_getir() if k[4] == 'Müsait']):
            self.odunc_table.insertRow(row); [self.odunc_table.setItem(row, i, QTableWidgetItem(str(data[i]))) for i in range(4)]

    def git_sure(self):
        self.stack.setCurrentIndex(4)
        self.sure_table.setRowCount(0)
        
        if self.rol == "admin":
            self.sure_table.setColumnCount(4)
            self.sure_table.setHorizontalHeaderLabels(["Ödünç Alan Üye", "Kitap Adı", "Alış Tarihi", "İade Tarihi"])
            veriler = self.db.admin_takip_listesi()
            for row, data in enumerate(veriler):
                self.sure_table.insertRow(row)
                for i in range(4):
                    self.sure_table.setItem(row, i, QTableWidgetItem(str(data[i])))
        else:
            self.sure_table.setColumnCount(3)
            self.sure_table.setHorizontalHeaderLabels(["Kitap Adı", "Alış Tarihi", "İade Tarihi"])
            veriler = self.db.kullanici_takip_listesi(self.kadi)
            for row, data in enumerate(veriler):
                self.sure_table.insertRow(row)
                for i in range(3):
                    self.sure_table.setItem(row, i, QTableWidgetItem(str(data[i])))

    def git_iade(self):
        self.stack.setCurrentIndex(5); self.iade_table.setRowCount(0)
        for row, data in enumerate(self.db.kullanici_kitaplarini_getir(self.kadi)):
            self.iade_table.insertRow(row); [self.iade_table.setItem(row, i, QTableWidgetItem(str(data[i]))) for i in range(4)]

    def git_settings(self):
        self.stack.setCurrentIndex(6)
        self.txt_set_kadi.setText(self.kadi)
        self.txt_set_eski_sifre.clear()
        self.txt_set_sifre.clear()

    def bilgileri_guncelle(self):
        yeni_kadi = self.txt_set_kadi.text().strip()
        eski_sifre = self.txt_set_eski_sifre.text().strip()
        yeni_sifre = self.txt_set_sifre.text().strip()

        if not yeni_kadi or not eski_sifre or not yeni_sifre:
            QMessageBox.warning(self, "Hata", "Hesap bilgilerini güncellemek için şifre alanlarını doldurmalısınız!")
            return

        sonuc = self.db.kullanici_guncelle(self.kadi, eski_sifre, yeni_kadi, yeni_sifre)

        if sonuc == "basarili":
            QMessageBox.information(self, "Başarılı", "Hesap bilgileriniz başarıyla güncellendi!")
            self.kadi = yeni_kadi
            self.user_info.setText(f"👤 {self.kadi}")
            if self.rol == "admin":
                self.git_dash()
            else:
                self.stack.setCurrentIndex(1)
        elif sonuc == "sifre_hatali":
            QMessageBox.warning(self, "Hata", "Mevcut (eski) şifreniz yanlış! Lütfen tekrar deneyin.")
        elif sonuc == "kadi_alinmis":
            QMessageBox.warning(self, "Hata", "Bu kullanıcı adı zaten başka bir üye tarafından kullanılıyor!")

    def odunc_yap(self):
        row = self.odunc_table.currentRow()
        if row >= 0: self.db.odunc_ver(self.odunc_table.item(row, 0).text(), self.kadi); self.liste(); self.git_odunc()

    def iade_yap(self):
        row = self.iade_table.currentRow()
        if row >= 0: self.db.iade_al(self.iade_table.item(row, 0).text()); self.liste(); self.git_iade()

    def ekle(self):
        ad, ok1 = QInputDialog.getText(self, "Ekle", "Ad:"); yazar, ok2 = QInputDialog.getText(self, "Ekle", "Yazar:"); kat, ok3 = QInputDialog.getText(self, "Ekle", "Kategori:")
        if ok1 and ok2 and ok3: self.db.kitap_ekle(ad, yazar, kat); self.liste()

    def cikar(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Hata", "Lütfen silmek istediğiniz kitabı listeden seçin!")
            return
            
        kitap_id = self.table.item(row, 0).text()
        kitap_adi = self.table.item(row, 1).text()
        
        onay = QMessageBox.question(self, "Onay", f"'{kitap_adi}' kitabını silmek istediğinize emin misiniz?", QMessageBox.Yes | QMessageBox.No)
        
        if onay == QMessageBox.Yes:
            self.db.kitap_sil(kitap_id)
            self.liste()
            if self.rol == "admin":
                self.git_dash()