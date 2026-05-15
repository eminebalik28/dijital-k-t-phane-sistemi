def get_style(mode="dark_blue"):
    # 1. KOYU LACİVERT TEMA
    if mode == "dark_blue":
        return """
            QWidget { background-color: #0f172a; color: #f8fafc; font-family: 'Segoe UI', sans-serif; font-size: 13px; }
            QLabel#user_name { font-size: 15px; font-weight: bold; color: #38bdf8; padding: 5px; }
            QLineEdit { padding: 10px; border: 1px solid #1e293b; border-radius: 6px; background-color: #1e293b; color: #f8fafc; }
            QLineEdit:focus { border: 1px solid #38bdf8; }
            QPushButton { background-color: #1e293b; color: #cbd5e1; padding: 8px 12px; border-radius: 6px; border: 1px solid #334155; font-weight: bold; }
            QPushButton:hover { background-color: #334155; color: #ffffff; }
            QTableWidget { background-color: #1e293b; border: 1px solid #334155; gridline-color: #334155; color: #f8fafc; }
            QHeaderView::section { background-color: #0f172a; color: #38bdf8; padding: 5px; font-weight: bold; border: 1px solid #334155; }
            QScrollBar:vertical { border: none; background: #0f172a; width: 8px; }
            QScrollBar::handle:vertical { background: #334155; border-radius: 4px; }
        """
    
    # 2. KOYU GRİ TEMA
    elif mode == "dark_gray":
        return """
            QWidget { background-color: #262626; color: #f5f5f5; font-family: 'Segoe UI', sans-serif; font-size: 13px; }
            QLabel#user_name { font-size: 15px; font-weight: bold; color: #e5e5e5; padding: 5px; }
            QLineEdit { padding: 10px; border: 1px solid #404040; border-radius: 6px; background-color: #404040; color: #f5f5f5; }
            QLineEdit:focus { border: 1px solid #a3a3a3; }
            QPushButton { background-color: #404040; color: #d4d4d4; padding: 8px 12px; border-radius: 6px; border: 1px solid #525252; font-weight: bold; }
            QPushButton:hover { background-color: #525252; color: #ffffff; }
            QTableWidget { background-color: #404040; border: 1px solid #525252; gridline-color: #525252; color: #f5f5f5; }
            QHeaderView::section { background-color: #262626; color: #ffffff; padding: 5px; font-weight: bold; border: 1px solid #525252; }
            QScrollBar:vertical { border: none; background: #262626; width: 8px; }
            QScrollBar::handle:vertical { background: #525252; border-radius: 4px; }
        """

    # 3. AÇIK BEYAZ TEMA
    elif mode == "light_white":
        return """
            QWidget { background-color: #ffffff; color: #1e293b; font-family: 'Segoe UI', sans-serif; font-size: 13px; }
            QLabel#user_name { font-size: 15px; font-weight: bold; color: #0f172a; padding: 5px; }
            QLineEdit { padding: 10px; border: 1px solid #e2e8f0; border-radius: 6px; background-color: #f8fafc; color: #1e293b; }
            QLineEdit:focus { border: 1px solid #3b82f6; }
            QPushButton { background-color: #f1f5f9; color: #475569; padding: 8px 12px; border-radius: 6px; border: 1px solid #cbd5e1; font-weight: bold; }
            QPushButton:hover { background-color: #cbd5e1; color: #0f172a; }
            QTableWidget { background-color: #ffffff; border: 1px solid #e2e8f0; gridline-color: #e2e8f0; color: #1e293b; }
            QHeaderView::section { background-color: #f1f5f9; color: #0f172a; padding: 5px; font-weight: bold; border: 1px solid #e2e8f0; }
            QScrollBar:vertical { border: none; background: #ffffff; width: 8px; }
            QScrollBar::handle:vertical { background: #cbd5e1; border-radius: 4px; }
        """

    # 4. AÇIK KREM TEMA
    elif mode == "light_cream":
        return """
            QWidget { background-color: #fdfbf7; color: #443e38; font-family: 'Segoe UI', sans-serif; font-size: 13px; }
            QLabel#user_name { font-size: 15px; font-weight: bold; color: #78350f; padding: 5px; }
            QLineEdit { padding: 10px; border: 1px solid #e7e1d5; border-radius: 6px; background-color: #f7f4eb; color: #443e38; }
            QLineEdit:focus { border: 1px solid #d97706; }
            QPushButton { background-color: #f4efe2; color: #78340f; padding: 8px 12px; border-radius: 6px; border: 1px solid #e7e1d5; font-weight: bold; }
            QPushButton:hover { background-color: #e7e1d5; color: #443e38; }
            QTableWidget { background-color: #f7f4eb; border: 1px solid #e7e1d5; gridline-color: #e7e1d5; color: #443e38; }
            QHeaderView::section { background-color: #f4efe2; color: #78350f; padding: 5px; font-weight: bold; border: 1px solid #e7e1d5; }
            QScrollBar:vertical { border: none; background: #fdfbf7; width: 8px; }
            QScrollBar::handle:vertical { background: #e7e1d5; border-radius: 4px; }
        """