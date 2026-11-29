""" ui/login_window.py """
import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QLineEdit, QMessageBox, QDialog, QPushButton)
from PyQt6.QtCore import Qt, QTimer
from ui.widgets.animated_button import AnimatedButton
from services.auth_service import authenticate_user, register_user


class RegisterDialog(QDialog):
    """Диалог регистрации нового пользователя"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Регистрация")
        self.resize(350, 300)
        self.setStyleSheet("""
            QDialog {
                background-color: #F8FAFC;
                border-radius: 12px;
            }
            QLabel {
                color: #0F172A;
                font-size: 13px;
                font-weight: bold;
            }
            QLineEdit {
                background-color: #FFFFFF;
                border: 2px solid #CBD5E1;
                border-radius: 6px;
                padding: 10px;
                font-size: 13px;
                color: #0F172A;
                min-height: 35px;
            }
            QLineEdit:focus {
                border: 2px solid #1E3A8A;
            }
            QPushButton {
                background-color: #1E3A8A;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-weight: bold;
                font-size: 13px;
                min-height: 35px;
            }
            QPushButton:hover {
                background-color: #1E40AF;
            }
            QPushButton#CancelButton {
                background-color: #94A3B8;
            }
            QPushButton#CancelButton:hover {
                background-color: #64748B;
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 20)
        layout.setSpacing(15)
        
        title = QLabel("📝 Регистрация нового пользователя")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #1E3A8A;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        layout.addWidget(QLabel("Логин:"))
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Придумайте логин")
        layout.addWidget(self.username_input)
        
        layout.addWidget(QLabel("Пароль:"))
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Придумайте пароль")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.password_input)
        
        layout.addWidget(QLabel("Повторите пароль:"))
        self.password_confirm = QLineEdit()
        self.password_confirm.setPlaceholderText("Повторите пароль")
        self.password_confirm.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.password_confirm)
        
        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: #EF4444; font-size: 12px;")
        self.error_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.error_label)
        
        btns = QHBoxLayout()
        register_btn = QPushButton("Зарегистрироваться")
        register_btn.clicked.connect(self.validate_and_register)
        btns.addWidget(register_btn)
        
        cancel_btn = QPushButton("Отмена")
        cancel_btn.setObjectName("CancelButton")
        cancel_btn.clicked.connect(self.reject)
        btns.addWidget(cancel_btn)
        
        layout.addLayout(btns)
    
    def validate_and_register(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        password_confirm = self.password_confirm.text().strip()
        
        if not username or not password:
            self.error_label.setText("Заполните все поля")
            return
        
        if len(username) < 3:
            self.error_label.setText("Логин должен быть не менее 3 символов")
            return
        
        if len(password) < 6:
            self.error_label.setText("Пароль должен быть не менее 6 символов")
            return
        
        if password != password_confirm:
            self.error_label.setText("Пароли не совпадают")
            return
        
        user, error = register_user(username, password)
        
        if user:
            self.accept()
        else:
            self.error_label.setText(error)


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Вход в систему | Личные финансы")
        self.resize(380, 450)
        
        self.setStyleSheet("""
            QWidget {
                background-color: #F8FAFC;
                color: #0F172A;
                font-family: "Segoe UI", "Roboto", sans-serif;
                font-size: 14px;
            }
            QLabel#TitleLabel {
                font-size: 24px;
                font-weight: bold;
                color: #1E3A8A;
            }
            QLineEdit {
                background-color: #FFFFFF;
                border: 2px solid #CBD5E1;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 2px solid #1E3A8A;
            }
        """)
        
        self.setup_ui()
        
        # Анимация появления
        self.setWindowOpacity(0.0)
        self.fade_timer = QTimer(self)
        self.fade_timer.timeout.connect(self.fade_in)
        self.opacity = 0.0
        self.fade_timer.start(20)

    def fade_in(self):
        self.opacity += 0.05
        self.setWindowOpacity(self.opacity)
        if self.opacity >= 1.0:
            self.fade_timer.stop()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 50, 40, 40)
        layout.setSpacing(20)
        
        title = QLabel("💰 Личные Финансы")
        title.setObjectName("TitleLabel")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        subtitle = QLabel("Введите данные для входа")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #64748B; margin-bottom: 10px;")
        layout.addWidget(subtitle)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Логин")
        layout.addWidget(self.username_input)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Пароль")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.returnPressed.connect(self.handle_login)
        layout.addWidget(self.password_input)
        
        self.login_btn = AnimatedButton("Войти")
        self.login_btn.clicked.connect(self.handle_login)
        layout.addWidget(self.login_btn)
        
        # Кнопка регистрации
        register_link = QLabel("<a href='#' style='color: #1E3A8A; text-decoration: none;'>Нет аккаунта? Зарегистрироваться</a>")
        register_link.setOpenExternalLinks(False)
        register_link.linkActivated.connect(self.show_register_dialog)
        register_link.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(register_link)
        
        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: #EF4444; font-size: 12px;")
        self.error_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.error_label)
        
        layout.addStretch()

    def handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username or not password:
            self.error_label.setText("Заполните все поля")
            return
            
        self.login_btn.setEnabled(False)
        self.login_btn.setText("Проверка...")
        QTimer.singleShot(300, lambda: self.process_auth(username, password))

    def process_auth(self, username, password):
        user, error = authenticate_user(username, password)
        
        if user:
            from ui.main_window import MainWindow
            self.main_window = MainWindow(user)
            self.main_window.show()
            self.close()
        else:
            self.error_label.setText(error)
            self.login_btn.setEnabled(True)
            self.login_btn.setText("Войти")

    def show_register_dialog(self):
        dlg = RegisterDialog(self)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            # После успешной регистрации показываем сообщение
            from PyQt6.QtWidgets import QMessageBox
            msg = QMessageBox(self)
            msg.setIcon(QMessageBox.Icon.Information)
            msg.setText("Регистрация успешна!")
            msg.setInformativeText("Теперь вы можете войти с новым логином и паролем.")
            msg.setStyleSheet("""
                QMessageBox { background-color: #F8FAFC; }
                QMessageBox QLabel { color: #0F172A; font-size: 14px; }
                QPushButton { background-color: #1E3A8A; color: white; border: none; border-radius: 6px; padding: 8px 20px; font-weight: bold; }
            """)
            msg.exec()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())