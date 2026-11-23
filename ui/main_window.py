
import sys
from datetime import datetime
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QStackedWidget, 
                             QFrame, QMessageBox, QSizePolicy)
from PyQt6.QtCore import Qt, QTimer, pyqtProperty, QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QPainter, QColor, QLinearGradient, QFont

from ui.widgets.animated_button import AnimatedButton


class AnimatedBackground(QWidget):
    """Виджет с анимированным градиентным фоном (Требование 4: анимация фона)"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.angle = 0.0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_angle)
        self.timer.start(50)  # Обновление каждые 50 мс
        
    def update_angle(self):
        self.angle = (self.angle + 0.5) % 360
        self.update()  # Перерисовка
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Создаём вращающийся градиент
        gradient = QLinearGradient(0, 0, self.width(), self.height())
        
        # Цвета из нашей палитры
        color1 = QColor(30, 58, 138)   # #1E3A8A - глубокий синий
        color2 = QColor(16, 185, 129)  # #10B981 - изумрудный
        color3 = QColor(248, 250, 252) # #F8FAFC - светлый фон
        
        # Смещаем позиции цветов в зависимости от угла
        offset = (self.angle / 360.0)
        gradient.setColorAt(0, color1)
        gradient.setColorAt(offset % 1.0, color2)
        gradient.setColorAt((offset + 0.5) % 1.0, color3)
        gradient.setColorAt(1, color1)
        
        painter.fillRect(self.rect(), gradient)
        painter.end()


class HeaderWidget(QWidget):
    """Шапка приложения (Требование 8)"""
    
    def __init__(self, user, parent=None):
        super().__init__(parent)
        self.user = user
        self.setup_ui()
        
    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 15, 20, 15)
        
        # Логотип/Название
        logo = QLabel("💰 Личные Финансы")
        logo.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            color: #1E3A8A;
        """)
        layout.addWidget(logo)
        
        layout.addStretch()
        
        # Информация о пользователе
        user_info = QLabel(f"👤 {self.user.username} | Роль: {self.user.role}")
        user_info.setStyleSheet("""
            font-size: 14px;
            color: #0F172A;
            padding: 5px 15px;
            background-color: #E2E8F0;
            border-radius: 20px;
        """)
        layout.addWidget(user_info)
        
        # Кнопка выхода
        logout_btn = QPushButton("Выйти")
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #EF4444;
                color: white;
                border: none;
                border-radius: 15px;
                padding: 8px 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #DC2626;
            }
        """)
        logout_btn.clicked.connect(self.handle_logout)
        layout.addWidget(logout_btn)
        
    def handle_logout(self):
        reply = QMessageBox.question(
            self, "Выход", "Вы уверены, что хотите выйти?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            QApplication.quit()


class FooterWidget(QWidget):
    """Подвал приложения (Требование 8)"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 10, 20, 10)
        
        # Версия
        version = QLabel("Версия 1.0.0")
        version.setStyleSheet("color: #64748B; font-size: 12px;")
        layout.addWidget(version)
        
        layout.addStretch()
        
        # Ссылка "О программе"
        about_link = QLabel("<a href='#' style='color: #1E3A8A; text-decoration: none;'>О программе</a>")
        about_link.setOpenExternalLinks(False)
        about_link.linkActivated.connect(self.show_about)
        layout.addWidget(about_link)
        
    def show_about(self):
        QMessageBox.about(
            self,
            "О программе",
            "<h3>Личные Финансы</h3>"
            "<p>Приложение для учёта личных финансов</p>"
            "<p><b>Разработчик:</b> Киливник Виталий Валерьевич</p>"
            "<p><b>Группа:</b> 22о</p>"
            "<p><b>Год:</b> 2026</p>"
        )


class BreadcrumbWidget(QWidget):
    """Хлебные крошки (Требование 11)"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 10, 20, 10)
        
        self.label = QLabel("Главная")
        self.label.setStyleSheet("""
            font-size: 14px;
            color: #64748B;
            padding: 5px 10px;
            background-color: #F1F5F9;
            border-radius: 5px;
        """)
        layout.addWidget(self.label)
        
    def set_path(self, path: str):
        self.label.setText(path)


class DashboardPage(QWidget):
    """Страница "Главная" (Дашборд)"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        
        title = QLabel("Добро пожаловать!")
        title.setObjectName("TitleLabel")
        layout.addWidget(title)
        
        # Карточки со статистикой
        cards_layout = QHBoxLayout()
        
        for title_text, value, color in [
            ("Баланс", "94 500 ₽", "#10B981"),
            ("Расходы (мес)", "23 400 ₽", "#EF4444"),
            ("Доходы (мес)", "65 000 ₽", "#1E3A8A")
        ]:
            card = QFrame()
            card.setStyleSheet(f"""
                QFrame {{
                    background-color: white;
                    border-radius: 10px;
                    padding: 20px;
                    border: 2px solid {color};
                }}
            """)
            card_layout = QVBoxLayout(card)
            
            card_title = QLabel(title_text)
            card_title.setStyleSheet("font-size: 14px; color: #64748B;")
            card_layout.addWidget(card_title)
            
            card_value = QLabel(value)
            card_value.setObjectName("MoneyLabel")
            card_value.setStyleSheet(f"font-size: 24px; font-weight: bold; color: {color};")
            card_layout.addWidget(card_value)
            
            cards_layout.addWidget(card)
        
        layout.addLayout(cards_layout)
        layout.addStretch()


class TransactionsPage(QWidget):
    """Страница "Транзакции" (заглушка для демонстрации)"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        
        title = QLabel("Транзакции")
        title.setObjectName("TitleLabel")
        layout.addWidget(title)
        
        info = QLabel("Здесь будет таблица транзакций с фильтрацией и сортировкой")
        info.setStyleSheet("font-size: 16px; color: #64748B;")
        layout.addWidget(info)
        
        layout.addStretch()


class ReportsPage(QWidget):
    """Страница "Отчёты" (заглушка для демонстрации)"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        
        title = QLabel("Отчёты")
        title.setObjectName("TitleLabel")
        layout.addWidget(title)
        
        info = QLabel("Здесь будут отчёты с экспортом в Excel/PDF")
        info.setStyleSheet("font-size: 16px; color: #64748B;")
        layout.addWidget(info)
        
        layout.addStretch()


class MainWindow(QMainWindow):
    """Главное окно приложения"""
    
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle("Личные Финансы - Главное окно")
        self.resize(1000, 700)
        
        self.setup_ui()
        
    def setup_ui(self):
        # Центральный виджет
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # 1. Header
        self.header = HeaderWidget(self.user)
        main_layout.addWidget(self.header)
        
        # 2. Хлебные крошки
        self.breadcrumbs = BreadcrumbWidget()
        main_layout.addWidget(self.breadcrumbs)
        
        # 3. Навигация (кнопки переключения страниц)
        nav_layout = QHBoxLayout()
        nav_layout.setContentsMargins(20, 10, 20, 10)
        
        self.btn_dashboard = AnimatedButton("📊 Дашборд")
        self.btn_dashboard.clicked.connect(lambda: self.switch_page(0, "Главная > Дашборд"))
        nav_layout.addWidget(self.btn_dashboard)
        
        self.btn_transactions = AnimatedButton("💳 Транзакции")
        self.btn_transactions.clicked.connect(lambda: self.switch_page(1, "Главная > Транзакции"))
        nav_layout.addWidget(self.btn_transactions)
        
        self.btn_reports = AnimatedButton("📈 Отчёты")
        self.btn_reports.clicked.connect(lambda: self.switch_page(2, "Главная > Отчёты"))
        nav_layout.addWidget(self.btn_reports)
        
        nav_layout.addStretch()
        main_layout.addLayout(nav_layout)
        
        # 4. Анимированный фон (Требование 4)
        self.background = AnimatedBackground()
        self.background.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        
        # Создаём QStackedWidget для страниц
        self.stacked_widget = QStackedWidget()
        self.stacked_widget.addWidget(DashboardPage())
        self.stacked_widget.addWidget(TransactionsPage())
        self.stacked_widget.addWidget(ReportsPage())
        
        # Добавляем фон и страницы в layout
        background_layout = QVBoxLayout(self.background)
        background_layout.addWidget(self.stacked_widget)
        
        main_layout.addWidget(self.background, 1)
        
        # 5. Footer
        self.footer = FooterWidget()
        main_layout.addWidget(self.footer)
        
        # Устанавливаем начальную страницу
        self.switch_page(0, "Главная > Дашборд")
        
    def switch_page(self, index: int, breadcrumb_path: str):
        """Переключение между страницами с анимацией (Требование 4)"""
        # Обновляем хлебные крошки
        self.breadcrumbs.set_path(breadcrumb_path)
        
        # Анимация перехода (плавное появление)
        current_widget = self.stacked_widget.currentWidget()
        if current_widget:
            current_widget.setGraphicsEffect(None)
        
        self.stacked_widget.setCurrentIndex(index)
        
        # Простая анимация "выцветания"
        new_widget = self.stacked_widget.currentWidget()
        if new_widget:
            from PyQt6.QtWidgets import QGraphicsOpacityEffect
            effect = QGraphicsOpacityEffect()
            new_widget.setGraphicsEffect(effect)
            
            animation = QPropertyAnimation(effect, b"opacity")
            animation.setDuration(500)
            animation.setStartValue(0.0)
            animation.setEndValue(1.0)
            animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
            animation.start()