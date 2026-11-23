""" main.py - Точка входа в приложение """
import sys
from PyQt6.QtWidgets import QApplication
from ui.login_window import LoginWindow

def main():
    app = QApplication(sys.argv)
    
    # Загружаем глобальные стили
    with open("ui/styles.qss", "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())
    
    # Показываем окно авторизации
    login_window = LoginWindow()
    login_window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()