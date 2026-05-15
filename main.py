import sys
from PyQt5.QtWidgets import QApplication
from database import DatabaseManager
from kutuphane_gui import LoginWindow, RegisterWindow, MainWindow # Hata buradan geliyordu, artık düzelecek.

class Controller:
    def __init__(self):
        self.db = DatabaseManager()
        self.login = None
        self.reg = None
        self.main_win = None
        self.show_login()

    def show_login(self):
        self.login = LoginWindow(self.db)
        self.login.login_success.connect(self.show_main)
        self.login.go_to_register.connect(self.show_register)
        self.login.show()

    def show_register(self):
        self.reg = RegisterWindow(self.db)
        self.reg.go_to_login.connect(self.back_to_login)
        self.reg.show()
        self.login.hide()

    def back_to_login(self):
        if self.reg: self.reg.close()
        self.login.show()

    def show_main(self, rol):
        kadi = self.login.u.text()
        self.main_win = MainWindow(self.db, rol, kadi)
        self.main_win.logout_signal.connect(self.handle_logout)
        self.main_win.show()
        self.login.close()

    def handle_logout(self):
        self.main_win.close()
        self.show_login()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ctrl = Controller()
    sys.exit(app.exec_())