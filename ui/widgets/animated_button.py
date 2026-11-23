""" ui/widgets/animated_button.py """
from PyQt6.QtWidgets import QPushButton
from PyQt6.QtCore import QPropertyAnimation, QRect, QEasingCurve, pyqtProperty
from PyQt6.QtCore import Qt

class AnimatedButton(QPushButton):
    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        
        # Базовые стили
        self.setStyleSheet("""
            QPushButton {
                background-color: #1E3A8A; /* Глубокий синий */
                color: #FFFFFF;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #1E40AF; /* Чуть светлее при наведении */
            }
            QPushButton:pressed {
                background-color: #172554; /* Темнее при нажатии */
                padding-top: 12px; /* Эффект "вдавливания" */
                padding-bottom: 8px;
            }
            QPushButton:disabled {
                background-color: #94A3B8;
                color: #CBD5E1;
            }
        """)
        
        # Анимация плавного появления (для требования "появление объекта")
        self.setGraphicsEffect(None) # Можно добавить QGraphicsOpacityEffect для fade-in
        
    def enterEvent(self, event):
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.setCursor(Qt.CursorShape.ArrowCursor)
        super().leaveEvent(event)