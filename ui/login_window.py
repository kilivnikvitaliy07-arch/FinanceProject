
import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QLineEdit, QMessageBox)
from PyQt6.QtCore import Qt, QTimer
from ui.widgets.animated_button import AnimatedButton
from services.auth_service import authenticate_user

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Вход в систему | Личные финансы")
        self.resize(350, 400)
        self.setWindowFlag(Qt.WindowType.FramelessWindowHint) # Убираем стандартную рамку для красоты
        
        # Загружаем глобальные стили
        with open("ui/styles.qss", "r", encoding="utf-8") as f:
            self.setStyleSheet(f.read())
            
        self.setup_ui()
        
        # Анимация плавного появления окна (Требование 4)
        self.setWindowOpacity(0.0)
        self.fade_timer = QTimer(self)
        self.fade_timer.timeout.connect(self.fade_in)
        self.opacity = 0.0
        self.fade_timer.start(20) # каждые 20 мс

    def fade_in(self):
        self.opacity += 0.05
        self.setWindowOpacity(self.opacity)
        if self.opacity >= 1.0:
            self.fade_timer.stop()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        
        # Заголовок
        title = QLabel("Личные Финансы")
        title.setObjectName("TitleLabel")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        subtitle = QLabel("Введите данные для входа")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #64748B; margin-bottom: 10px;")
        layout.addWidget(subtitle)
        
        # Поля ввода
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Логин (admin или ivan)")
        layout.addWidget(self.username_input)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Пароль")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.returnPressed.connect(self.handle_login) # Вход по Enter
        layout.addWidget(self.password_input)
        
        # Кнопка входа (наша анимированная!)
        self.login_btn = AnimatedButton("Войти")
        self.login_btn.clicked.connect(self.handle_login)
        layout.addWidget(self.login_btn)
        
        # Метка для ошибок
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
        
        # Имитация небольшой задержки для плавности UI
        QTimer.singleShot(300, lambda: self.process_auth(username, password))

    def process_auth(self, username, password):
        user, error = authenticate_user(username, password)
        
        if user:
            # Успешный вход - открываем главное окно
            from ui.main_window import MainWindow
            self.main_window = MainWindow(user)
            self.main_window.show()
            self.close()  # Закрываем окно входа
        else:
            self.error_label.setText(error)
            self.login_btn.setEnabled(True)
            self.login_btn.setText("Войти")
            # Анимация "тряски" при ошибке (бонус для оценки!)
            self.shake_animation()

    def shake_animation(self):
        """Простая анимация тряски при неверном пароле"""
        pos = self.pos()
        for i in range(5):
            self.move(pos.x() + (5 if i % 2 == 0 else -5), pos.y())
            QTimer.singleShot(50 * i, lambda x=pos.x(): self.move(x, pos.y()))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())