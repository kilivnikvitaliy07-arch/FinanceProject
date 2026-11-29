""" ui/main_window.py """
import sys
from datetime import datetime, date
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QStackedWidget, 
                             QComboBox, QDateEdit, QTableWidget, 
                             QTableWidgetItem, QDialog, QLineEdit, QHeaderView,
                             QGraphicsDropShadowEffect, QScrollArea)
from PyQt6.QtCore import Qt, QTimer, QDate
from PyQt6.QtGui import QColor, QFont

from ui.widgets.animated_button import AnimatedButton

DIALOG_STYLE = """
    QDialog { background-color: #F8FAFC; border-radius: 12px; }
    QLabel { color: #0F172A; font-size: 14px; }
    QLineEdit, QComboBox, QDateEdit {
        background-color: #FFFFFF; border: 2px solid #CBD5E1; border-radius: 6px;
        padding: 10px; color: #0F172A; min-height: 35px; font-size: 13px;
    }
    QLineEdit:focus, QComboBox:focus, QDateEdit:focus { border: 2px solid #1E3A8A; }
    QCalendarWidget { background-color: white; color: #0F172A; border: 1px solid #CBD5E1; border-radius: 8px; }
    QCalendarWidget QToolButton { color: #0F172A; background: transparent; font-weight: bold; }
    QCalendarWidget QMenu { background-color: white; color: #0F172A; }
    QCalendarWidget QWidget#qt_calendar_navigationbar { background-color: #F1F5F9; border-bottom: 1px solid #CBD5E1; }
    QCalendarWidget QAbstractItemView:enabled { color: #0F172A; background-color: white; selection-background-color: #1E3A8A; selection-color: white; }
    QPushButton { background-color: #1E3A8A; color: white; border: none; border-radius: 6px; padding: 10px 20px; font-weight: bold; min-height: 35px; }
    QPushButton:hover { background-color: #1E40AF; }
    QPushButton:pressed { background-color: #172554; }
    QPushButton#CancelButton { background-color: #94A3B8; }
    QPushButton#CancelButton:hover { background-color: #64748B; }
"""


class CustomMessageDialog(QDialog):
    def __init__(self, parent, title, message, icon_type="info"):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setWindowFlag(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.resize(340, 170)
        
        container = QWidget(self)
        container.setStyleSheet("""
            QWidget { background-color: #FFFFFF; border-radius: 12px; border: 1px solid #E2E8F0; }
            QPushButton#OkButton { background-color: #1E3A8A; color: white; border: none; border-radius: 6px; padding: 10px; font-weight: bold; font-size: 14px; min-height: 40px; }
            QPushButton#OkButton:hover { background-color: #1E40AF; }
        """)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20); shadow.setColor(QColor(0,0,0,60)); shadow.setOffset(0,5)
        container.setGraphicsEffect(shadow)
        
        layout = QVBoxLayout(container)
        layout.setContentsMargins(30,30,30,25); layout.setSpacing(20)
        content = QHBoxLayout()
        icon = QLabel("✅" if icon_type=="success" else "ℹ️" if icon_type=="info" else "⚠️")
        icon.setFont(QFont("Segoe UI Emoji", 36)); content.addWidget(icon)
        msg = QLabel(message); msg.setFont(QFont("Segoe UI", 14)); msg.setWordWrap(True)
        content.addWidget(msg, 1); layout.addLayout(content)
        ok = QPushButton("OK"); ok.setObjectName("OkButton"); ok.setCursor(Qt.CursorShape.PointingHandCursor)
        ok.clicked.connect(self.accept); layout.addWidget(ok)
        
        ml = QVBoxLayout(self); ml.setContentsMargins(0,0,0,0); ml.addWidget(container)


class CustomConfirmDialog(QDialog):
    def __init__(self, parent, title, message):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setWindowFlag(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.resize(360, 180)
        self.confirmed = False
        
        container = QWidget(self)
        container.setStyleSheet("""
            QWidget { background-color: #FFFFFF; border-radius: 12px; border: 1px solid #E2E8F0; }
            QPushButton#YesButton { background-color: #1E3A8A; color: white; border: none; border-radius: 6px; padding: 10px; font-weight: bold; min-height: 40px; }
            QPushButton#YesButton:hover { background-color: #1E40AF; }
            QPushButton#NoButton { background-color: #94A3B8; color: white; border: none; border-radius: 6px; padding: 10px; font-weight: bold; min-height: 40px; }
            QPushButton#NoButton:hover { background-color: #64748B; }
        """)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20); shadow.setColor(QColor(0,0,0,60)); shadow.setOffset(0,5)
        container.setGraphicsEffect(shadow)
        
        layout = QVBoxLayout(container)
        layout.setContentsMargins(30,30,30,25); layout.setSpacing(20)
        content = QHBoxLayout()
        icon = QLabel("❓"); icon.setFont(QFont("Segoe UI Emoji", 36)); content.addWidget(icon)
        msg = QLabel(message); msg.setFont(QFont("Segoe UI", 14)); msg.setWordWrap(True)
        content.addWidget(msg, 1); layout.addLayout(content)
        
        btns = QHBoxLayout()
        yes = QPushButton("Да"); yes.setObjectName("YesButton"); yes.setCursor(Qt.CursorShape.PointingHandCursor)
        yes.clicked.connect(self._yes); btns.addWidget(yes)
        no = QPushButton("Нет"); no.setObjectName("NoButton"); no.setCursor(Qt.CursorShape.PointingHandCursor)
        no.clicked.connect(self._no); btns.addWidget(no)
        layout.addLayout(btns)
        
        ml = QVBoxLayout(self); ml.setContentsMargins(0,0,0,0); ml.addWidget(container)
    
    def _yes(self):
        self.confirmed = True; self.accept()
    def _no(self):
        self.confirmed = False; self.reject()


def show_message(parent, title, message, icon_type="info"):
    CustomMessageDialog(parent, title, message, icon_type).exec()

def show_confirm(parent, title, message):
    dlg = CustomConfirmDialog(parent, title, message)
    dlg.exec()
    return dlg.confirmed


def apply_to_balance(session, account_id, amount, category_type, sign):
    from database.models import Account
    acc = session.query(Account).get(account_id)
    if not acc: return
    delta = amount if category_type == 'income' else -amount
    acc.balance += delta * sign


class MainWindow(QMainWindow):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle("Личные Финансы - Главное окно")
        self.resize(1100, 750)
        
        self.bg_angle = 0.0
        self.bg_timer = QTimer(self)
        self.bg_timer.timeout.connect(self.update_background)
        self.bg_timer.start(100)
        
        self.setup_ui()
        self.update_background()
        
    def update_background(self):
        self.bg_angle = (self.bg_angle + 2) % 360
        offset = int((self.bg_angle / 360.0) * 200)
        c1_r = 30 + offset % 50
        c2_g = 100 + offset % 80
        qss = f"""
            QMainWindow {{
                background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                    stop:0 rgb({c1_r},58,138), stop:0.5 rgb(16,{c2_g},129), stop:1 rgb(248,250,252));
            }}
        """
        self.setStyleSheet(qss)
        
    def setup_ui(self):
        central = QWidget()
        central.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        central.setStyleSheet("background: transparent;")
        self.setCentralWidget(central)
        
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(15,15,15,15); main_layout.setSpacing(10)
        
        header = QWidget()
        header.setStyleSheet("background: rgba(255,255,255,0.95); border-radius: 10px;")
        hl = QHBoxLayout(header); hl.setContentsMargins(15,10,15,10)
        logo = QLabel("💰 Личные Финансы")
        logo.setStyleSheet("font-size: 20px; font-weight: bold; color: #1E3A8A;")
        hl.addWidget(logo)
        
        hl.addStretch()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Поиск...")
        self.search_input.setStyleSheet("""
            QLineEdit {
                background-color: #F1F5F9;
                border: 2px solid #CBD5E1;
                border-radius: 20px;
                padding: 8px 15px;
                font-size: 13px;
                min-width: 250px;
            }
            QLineEdit:focus {
                border: 2px solid #1E3A8A;
                background-color: white;
            }
        """)
        self.search_input.textChanged.connect(self.handle_search)
        hl.addWidget(self.search_input)
        
        self.ui_label = QLabel(f"👤 {self.user.username} | Роль: {self.user.role}")
        self.ui_label.setStyleSheet("font-size: 14px; color: #0F172A; padding: 5px 15px; background: #E2E8F0; border-radius: 20px;")
        hl.addWidget(self.ui_label)
        lb = QPushButton("Выйти")
        lb.setStyleSheet("QPushButton{background:#EF4444;color:white;border:none;border-radius:15px;padding:8px 20px;font-weight:bold;} QPushButton:hover{background:#DC2626;}")
        lb.clicked.connect(self.handle_logout)
        hl.addWidget(lb)
        main_layout.addWidget(header)
        
        bf = QWidget(); bf.setStyleSheet("background:rgba(255,255,255,0.9);border-radius:8px;")
        bl = QHBoxLayout(bf); bl.setContentsMargins(15,8,15,8)
        self.bc_label = QLabel("Главная"); self.bc_label.setStyleSheet("font-size:14px;color:#1E3A8A;font-weight:bold;")
        bl.addWidget(self.bc_label)
        main_layout.addWidget(bf)
        
        nf = QWidget(); nf.setStyleSheet("background:rgba(255,255,255,0.9);border-radius:8px;")
        nl = QHBoxLayout(nf); nl.setContentsMargins(10,8,10,8)
        
        self.btn_dash = AnimatedButton("📊 Дашборд")
        self.btn_dash.clicked.connect(lambda: self.sw(0, "Главная > Дашборд"))
        nl.addWidget(self.btn_dash)
        
        self.btn_trans = AnimatedButton("💳 Транзакции")
        self.btn_trans.clicked.connect(lambda: self.sw(1, "Главная > Транзакции"))
        nl.addWidget(self.btn_trans)
        
        self.btn_dict = AnimatedButton("📋 Справочники")
        self.btn_dict.clicked.connect(lambda: self.sw(2, "Главная > Справочники"))
        nl.addWidget(self.btn_dict)
        
        self.btn_rep = AnimatedButton("📈 Отчёты")
        self.btn_rep.clicked.connect(lambda: self.sw(3, "Главная > Отчёты"))
        nl.addWidget(self.btn_rep)
        
        self.btn_log = AnimatedButton("🔍 Журнал")
        self.btn_log.clicked.connect(lambda: self.sw(4, "Главная > Журнал действий"))
        if self.user.role == 'admin':
            nl.addWidget(self.btn_log)
        else:
            self.btn_log.hide()
        
        self.btn_profile = AnimatedButton("⚙️ Профиль")
        self.btn_profile.clicked.connect(lambda: self.sw(5, "Главная > Настройки профиля"))
        nl.addWidget(self.btn_profile)
        
        nl.addStretch()
        main_layout.addWidget(nf)
        
        self.stacked = QStackedWidget()
        self.stacked.setStyleSheet("background:transparent;")
        
        self.p_dash = DashboardPage(self.user)
        self.p_trans = TransactionsPage(self.user)
        self.p_dict = DictionaryPage(self.user)
        self.p_rep = ReportsPage(self.user)
        self.p_log = AuditLogPage(self.user)
        self.p_profile = ProfileSettingsPage(self.user, self)
        
        self.stacked.addWidget(self.p_dash)
        self.stacked.addWidget(self.p_trans)
        self.stacked.addWidget(self.p_dict)
        self.stacked.addWidget(self.p_rep)
        self.stacked.addWidget(self.p_log)
        self.stacked.addWidget(self.p_profile)
        main_layout.addWidget(self.stacked, 1)
        
        ft = QWidget(); ft.setStyleSheet("background:rgba(0,0,0,0.3);border-radius:8px;")
        fl = QHBoxLayout(ft); fl.setContentsMargins(15,8,15,8)
        v = QLabel("Версия 1.0.0"); v.setStyleSheet("color:white;font-size:12px;")
        fl.addWidget(v); fl.addStretch()
        al = QLabel("<a href='#' style='color:white;text-decoration:none;font-weight:bold;'>О программе</a>")
        al.setOpenExternalLinks(False)
        al.linkActivated.connect(lambda: show_message(self, "О программе", 
            "<b>Личные Финансы</b><br>Приложение для учёта личных финансов<br><br>"
            "<b>Разработчик:</b> Иванов Иван Иванович<br>"
            "<b>Группа:</b> ИТ-201<br>"
            "<b>Год:</b> 2026"))
        fl.addWidget(al)
        main_layout.addWidget(ft)
        
        self.sw(0, "Главная > Дашборд")
    
    def handle_search(self, text):
        search_text = text.strip().lower()
        if not search_text:
            if self.stacked.currentIndex() == 1:
                self.p_trans.clear_search()
            return
        
        if self.stacked.currentIndex() != 1:
            self.sw(1, "Главная > Транзакции > Поиск")
        
        self.p_trans.apply_search(search_text)
    
    def handle_logout(self):
        if show_confirm(self, "Выход", "Вы действительно хотите выйти?"):
            QApplication.quit()
    
    def update_user_label(self):
        """Обновляет отображение пользователя в шапке после смены логина"""
        self.ui_label.setText(f"👤 {self.user.username} | Роль: {self.user.role}")
    
    def sw(self, idx, bc):
        self.bc_label.setText(bc)
        self.stacked.setCurrentIndex(idx)
        if idx == 0: self.p_dash.refresh_data()
        if idx == 1: self.p_trans.refresh_all()
        if idx == 2: self.p_dict.refresh_data()
        if idx == 4: self.p_log.refresh_data()
        if idx == 5: self.p_profile.refresh_data()


class AuditLogPage(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setup_ui()
        self.refresh_data()
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        title = QLabel("🔍 Журнал действий")
        title.setStyleSheet("font-size:28px;font-weight:bold;color:#1E3A8A;background:rgba(255,255,255,0.95);padding:15px 25px;border-radius:10px;")
        layout.addWidget(title)
        
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Пользователь", "Действие", "Время"])
        self.table.setSortingEnabled(True)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setAlternatingRowColors(True)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setMinimumHeight(400)
        self.table.setStyleSheet("QTableWidget{background:rgba(255,255,255,0.95);border-radius:8px;gridline-color:#E2E8F0;color:#0F172A;} QHeaderView::section{background:#1E3A8A;color:white;padding:6px;border:none;font-weight:bold;}")
        layout.addWidget(self.table)
        
        rf = QPushButton("🔄 Обновить")
        rf.setStyleSheet("QPushButton{background:#1E3A8A;color:white;border:none;border-radius:8px;padding:12px 24px;font-weight:bold;} QPushButton:hover{background:#1E40AF;}")
        rf.clicked.connect(self.refresh_data)
        layout.addWidget(rf)
        
        scroll.setWidget(content)
        main_layout.addWidget(scroll, 1)
    
    def refresh_data(self):
        from database.models import Session, AuditLog, User
        session = Session()
        try:
            session.expire_all()
            logs = session.query(AuditLog).order_by(AuditLog.timestamp.desc()).all()
            self.table.setRowCount(0)
            for lg in logs:
                u = session.query(User).get(lg.user_id)
                r = self.table.rowCount(); self.table.insertRow(r)
                self.table.setItem(r, 0, QTableWidgetItem(str(lg.id)))
                self.table.setItem(r, 1, QTableWidgetItem(u.username if u else "—"))
                self.table.setItem(r, 2, QTableWidgetItem(f"{lg.action} | {lg.details or ''}"))
                self.table.setItem(r, 3, QTableWidgetItem(lg.timestamp.strftime("%d.%m.%Y %H:%M")))
        finally: session.close()


class DictionaryPage(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setup_ui()
        self.refresh_data()
        
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        title = QLabel("📋 Управление справочниками")
        title.setStyleSheet("font-size:28px;font-weight:bold;color:#1E3A8A;background:rgba(255,255,255,0.95);padding:15px 25px;border-radius:10px;")
        layout.addWidget(title)
        
        scope = QLabel("Видимые данные: " + ("все счета и категории (администратор)" if self.user.role=='admin' else "только ваши счета и категории"))
        scope.setStyleSheet("font-size:13px;color:#64748B;")
        layout.addWidget(scope)
        
        acc_title = QLabel("💳 Счета")
        acc_title.setStyleSheet("font-size:18px;font-weight:bold;color:#1E3A8A;")
        layout.addWidget(acc_title)
        
        self.acc_table = QTableWidget()
        self.acc_table.setColumnCount(4)
        self.acc_table.setHorizontalHeaderLabels(["ID", "Название", "Баланс", "Владелец"])
        self.acc_table.setSortingEnabled(True)
        self.acc_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.acc_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        self.acc_table.verticalHeader().setDefaultSectionSize(40)
        self.acc_table.setMinimumHeight(300)
        self.acc_table.setStyleSheet("""
            QTableWidget { background: rgba(255,255,255,0.95); border-radius: 8px; gridline-color: #E2E8F0; color: #0F172A; font-size: 14px; }
            QHeaderView::section { background: #1E3A8A; color: white; padding: 10px; border: none; font-weight: bold; font-size: 14px; }
            QTableWidget::item { padding: 8px; color: #0F172A; }
            QTableWidget::item:selected { background-color: #1E3A8A; color: white; }
        """)
        layout.addWidget(self.acc_table)
        
        acc_btns = QHBoxLayout()
        add_acc_btn = AnimatedButton("➕ Добавить счёт")
        add_acc_btn.clicked.connect(lambda: self.edit_account())
        acc_btns.addWidget(add_acc_btn)
        edit_acc_btn = AnimatedButton("✏️ Изменить счёт")
        edit_acc_btn.clicked.connect(lambda: self.edit_account(edit=True))
        acc_btns.addWidget(edit_acc_btn)
        del_acc_btn = AnimatedButton("🗑️ Удалить счёт")
        del_acc_btn.setStyleSheet(del_acc_btn.styleSheet().replace("#1E3A8A","#EF4444").replace("#1E40AF","#DC2626").replace("#172554","#991B1B"))
        del_acc_btn.clicked.connect(self.delete_account)
        acc_btns.addWidget(del_acc_btn)
        acc_btns.addStretch()
        layout.addLayout(acc_btns)
        
        cat_title = QLabel("🏷️ Категории")
        cat_title.setStyleSheet("font-size:18px;font-weight:bold;color:#1E3A8A;margin-top:10px;")
        layout.addWidget(cat_title)
        
        self.cat_table = QTableWidget()
        self.cat_table.setColumnCount(3)
        self.cat_table.setHorizontalHeaderLabels(["ID", "Название", "Тип"])
        self.cat_table.setSortingEnabled(True)
        self.cat_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.cat_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        self.cat_table.verticalHeader().setDefaultSectionSize(40)
        self.cat_table.setMinimumHeight(300)
        self.cat_table.setStyleSheet("""
            QTableWidget { background: rgba(255,255,255,0.95); border-radius: 8px; gridline-color: #E2E8F0; color: #0F172A; font-size: 14px; }
            QHeaderView::section { background: #1E3A8A; color: white; padding: 10px; border: none; font-weight: bold; font-size: 14px; }
            QTableWidget::item { padding: 8px; color: #0F172A; }
            QTableWidget::item:selected { background-color: #1E3A8A; color: white; }
        """)
        layout.addWidget(self.cat_table)
        
        cat_btns = QHBoxLayout()
        add_cat_btn = AnimatedButton("➕ Добавить категорию")
        add_cat_btn.clicked.connect(lambda: self.edit_category())
        cat_btns.addWidget(add_cat_btn)
        edit_cat_btn = AnimatedButton("✏️ Изменить категорию")
        edit_cat_btn.clicked.connect(lambda: self.edit_category(edit=True))
        cat_btns.addWidget(edit_cat_btn)
        del_cat_btn = AnimatedButton("🗑️ Удалить категорию")
        del_cat_btn.setStyleSheet(del_cat_btn.styleSheet().replace("#1E3A8A","#EF4444").replace("#1E40AF","#DC2626").replace("#172554","#991B1B"))
        del_cat_btn.clicked.connect(self.delete_category)
        cat_btns.addWidget(del_cat_btn)
        cat_btns.addStretch()
        layout.addLayout(cat_btns)
        
        scroll.setWidget(content)
        main_layout.addWidget(scroll, 1)
        
    def refresh_data(self):
        from database.models import Session, Account, Category, User
        session = Session()
        try:
            session.expire_all()
            if self.user.role == 'admin':
                accounts = session.query(Account).all()
            else:
                accounts = session.query(Account).filter(Account.user_id == self.user.id).all()
            
            self.acc_table.setRowCount(0)
            for a in accounts:
                owner = session.query(User).get(a.user_id)
                r = self.acc_table.rowCount(); self.acc_table.insertRow(r)
                self.acc_table.setItem(r, 0, QTableWidgetItem(str(a.id)))
                self.acc_table.setItem(r, 1, QTableWidgetItem(a.name))
                self.acc_table.setItem(r, 2, QTableWidgetItem(f"{a.balance:,.2f} {a.currency}"))
                self.acc_table.setItem(r, 3, QTableWidgetItem(owner.username if owner else "—"))
            
            if self.user.role == 'admin':
                cats = session.query(Category).all()
            else:
                cats = session.query(Category).filter(
                    (Category.user_id == None) | (Category.user_id == self.user.id)
                ).all()
            
            self.cat_table.setRowCount(0)
            for c in cats:
                r = self.cat_table.rowCount(); self.cat_table.insertRow(r)
                self.cat_table.setItem(r, 0, QTableWidgetItem(str(c.id)))
                self.cat_table.setItem(r, 1, QTableWidgetItem(c.name))
                self.cat_table.setItem(r, 2, QTableWidgetItem("Доход" if c.type == 'income' else "Расход"))
        finally:
            session.close()
    
    def get_selected_id(self, table):
        row = table.currentRow()
        if row == -1:
            show_message(self, "Внимание", "Выберите запись в таблице", "warning")
            return None
        return int(table.item(row, 0).text())
    
    def edit_account(self, edit=False):
        tid = self.get_selected_id(self.acc_table) if edit else None
        dlg = AccountDialog(self, self.user.id, tid)
        dlg.setStyleSheet(DIALOG_STYLE)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            self.refresh_data()
    
    def edit_category(self, edit=False):
        tid = self.get_selected_id(self.cat_table) if edit else None
        dlg = CategoryDialog(self, self.user.id, tid)
        dlg.setStyleSheet(DIALOG_STYLE)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            self.refresh_data()
    
    def delete_account(self):
        tid = self.get_selected_id(self.acc_table)
        if not tid: return
        if not show_confirm(self, "Подтверждение", f"Удалить счёт #{tid}?"): return
        from database.models import Session, Account
        s = Session()
        try:
            a = s.query(Account).get(tid)
            if a: s.delete(a); s.commit(); self.refresh_data(); show_message(self, "Успех", "Счёт удалён", "success")
        finally: s.close()
    
    def delete_category(self):
        tid = self.get_selected_id(self.cat_table)
        if not tid: return
        if not show_confirm(self, "Подтверждение", f"Удалить категорию #{tid}?"): return
        from database.models import Session, Category
        s = Session()
        try:
            c = s.query(Category).get(tid)
            if c: s.delete(c); s.commit(); self.refresh_data(); show_message(self, "Успех", "Категория удалена", "success")
        finally: s.close()


class AccountDialog(QDialog):
    def __init__(self, parent, user_id, account_id=None):
        super().__init__(parent)
        self.user_id = user_id
        self.account_id = account_id
        self.setWindowTitle("Добавить счёт" if not account_id else "Изменить счёт")
        self.resize(350, 220)
        self.setStyleSheet(DIALOG_STYLE)
        layout = QVBoxLayout(self); layout.setSpacing(10)
        layout.addWidget(QLabel("Название:"))
        self.name_input = QLineEdit(); layout.addWidget(self.name_input)
        layout.addWidget(QLabel("Начальный баланс:"))
        self.balance_input = QLineEdit(); self.balance_input.setPlaceholderText("0.00"); layout.addWidget(self.balance_input)
        layout.addWidget(QLabel("Валюта:"))
        self.curr_combo = QComboBox(); self.curr_combo.addItems(["RUB","USD","EUR"]); layout.addWidget(self.curr_combo)
        btns = QHBoxLayout()
        save = QPushButton("Сохранить"); save.clicked.connect(self.save_to_db); btns.addWidget(save)
        cancel = QPushButton("Отмена"); cancel.setObjectName("CancelButton"); cancel.clicked.connect(self.reject); btns.addWidget(cancel)
        layout.addLayout(btns)
        if account_id:
            from database.models import Session, Account
            s = Session()
            try:
                a = s.query(Account).get(account_id)
                if a: self.name_input.setText(a.name); self.balance_input.setText(str(a.balance)); self.curr_combo.setCurrentText(a.currency)
            finally: s.close()
    
    def save_to_db(self):
        name = self.name_input.text().strip()
        if not name:
            show_message(self, "Ошибка", "Введите название", "warning"); return
        try:
            bal = float(self.balance_input.text().strip().replace(',', '.') or 0)
        except ValueError:
            show_message(self, "Ошибка", "Некорректный баланс", "warning"); return
        from database.models import Session, Account
        session = Session()
        try:
            if self.account_id:
                acc = session.query(Account).get(self.account_id)
                if acc: acc.name = name; acc.balance = bal; acc.currency = self.curr_combo.currentText()
            else:
                session.add(Account(user_id=self.user_id, name=name, balance=bal, currency=self.curr_combo.currentText()))
            session.commit(); self.accept()
        except Exception as e:
            session.rollback(); show_message(self, "Ошибка", str(e), "warning")
        finally: session.close()


class CategoryDialog(QDialog):
    def __init__(self, parent, user_id, category_id=None):
        super().__init__(parent)
        self.user_id = user_id
        self.category_id = category_id
        self.setWindowTitle("Добавить категорию" if not category_id else "Изменить категорию")
        self.resize(350, 220)
        self.setStyleSheet(DIALOG_STYLE)
        layout = QVBoxLayout(self); layout.setSpacing(10)
        layout.addWidget(QLabel("Название:"))
        self.name_input = QLineEdit(); layout.addWidget(self.name_input)
        layout.addWidget(QLabel("Тип:"))
        self.type_combo = QComboBox(); self.type_combo.addItems(["Расход","Доход"]); layout.addWidget(self.type_combo)
        btns = QHBoxLayout()
        save = QPushButton("Сохранить"); save.clicked.connect(self.save_to_db); btns.addWidget(save)
        cancel = QPushButton("Отмена"); cancel.setObjectName("CancelButton"); cancel.clicked.connect(self.reject); btns.addWidget(cancel)
        layout.addLayout(btns)
        if category_id:
            from database.models import Session, Category
            s = Session()
            try:
                c = s.query(Category).get(category_id)
                if c: self.name_input.setText(c.name); self.type_combo.setCurrentText("Доход" if c.type=='income' else "Расход")
            finally: s.close()
    
    def save_to_db(self):
        name = self.name_input.text().strip()
        if not name:
            show_message(self, "Ошибка", "Введите название", "warning"); return
        type_ = 'income' if self.type_combo.currentText()=='Доход' else 'expense'
        from database.models import Session, Category
        session = Session()
        try:
            if self.category_id:
                cat = session.query(Category).get(self.category_id)
                if cat: cat.name = name; cat.type = type_
            else:
                session.add(Category(user_id=self.user_id, name=name, type=type_))
            session.commit(); self.accept()
        except Exception as e:
            session.rollback(); show_message(self, "Ошибка", str(e), "warning")
        finally: session.close()


class DashboardPage(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setup_ui()
        self.refresh_data()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20,20,20,20); layout.setSpacing(20)
        title = QLabel("📊 Дашборд")
        title.setStyleSheet("font-size:28px;font-weight:bold;color:#1E3A8A;background:rgba(255,255,255,0.95);padding:15px 25px;border-radius:10px;")
        layout.addWidget(title)
        cards = QHBoxLayout(); cards.setSpacing(20)
        self.card_balance = self.create_card("💰 Общий баланс", "0 ₽", "#10B981")
        self.card_income = self.create_card("📈 Доходы (месяц)", "0 ₽", "#1E3A8A")
        self.card_expense = self.create_card("📉 Расходы (месяц)", "0 ₽", "#EF4444")
        cards.addWidget(self.card_balance); cards.addWidget(self.card_income); cards.addWidget(self.card_expense)
        layout.addLayout(cards)
        rf = QPushButton("🔄 Обновить данные")
        rf.setStyleSheet("QPushButton{background:#1E3A8A;color:white;border:none;border-radius:8px;padding:12px 24px;font-size:14px;font-weight:bold;} QPushButton:hover{background:#1E40AF;}")
        rf.clicked.connect(self.refresh_data); layout.addWidget(rf)
        layout.addStretch()
    
    def create_card(self, title_text, value, color):
        card = QWidget()
        card.setStyleSheet(f"QWidget{{background:rgba(255,255,255,0.95);border-radius:12px;border:3px solid {color};}}")
        card.setMinimumHeight(140)
        cl = QVBoxLayout(card); cl.setContentsMargins(20,20,20,20); cl.setSpacing(10)
        ct = QLabel(title_text); ct.setStyleSheet("font-size:14px;color:#64748B;font-weight:bold;"); cl.addWidget(ct)
        cv = QLabel(value); cv.setStyleSheet(f"font-size:28px;font-weight:bold;color:{color};font-family:'Consolas',monospace;"); cv.setObjectName(f"value_{color.replace('#','')}"); cl.addWidget(cv)
        cl.addStretch(); return card
    
    def refresh_data(self):
        from database.models import Session, Account, Transaction, Category
        session = Session()
        try:
            session.expire_all()
            if self.user.role == 'admin':
                accounts = session.query(Account).all()
            else:
                accounts = session.query(Account).filter(Account.user_id == self.user.id).all()
            total_balance = sum(acc.balance for acc in accounts)
            acc_ids = [a.id for a in accounts]
            today = date.today(); month_start = today.replace(day=1)
            if not acc_ids:
                total_income = total_expense = 0
            else:
                inc_q = session.query(Transaction).join(Category).filter(Transaction.date>=month_start, Category.type=='income', Transaction.account_id.in_(acc_ids))
                exp_q = session.query(Transaction).join(Category).filter(Transaction.date>=month_start, Category.type=='expense', Transaction.account_id.in_(acc_ids))
                total_income = sum(t.amount for t in inc_q.all())
                total_expense = sum(t.amount for t in exp_q.all())
            self._update_card_value(self.card_balance, f"{total_balance:,.2f} ₽")
            self._update_card_value(self.card_income, f"{total_income:,.2f} ₽")
            self._update_card_value(self.card_expense, f"{total_expense:,.2f} ₽")
        except Exception as e:
            print(f"[ERROR] refresh_data: {e}")
        finally: session.close()
    
    def _update_card_value(self, card, new_value):
        for child in card.findChildren(QLabel):
            if child.objectName().startswith("value_"): child.setText(new_value); return


class TransactionDialog(QDialog):
    def __init__(self, parent, user, transaction=None):
        super().__init__(parent)
        self.user = user
        self.transaction = transaction
        self.setWindowTitle("Добавить транзакцию" if not transaction else "Редактировать")
        self.resize(420, 420)
        self.setStyleSheet(DIALOG_STYLE)
        layout = QVBoxLayout(self); layout.setSpacing(10)
        layout.addWidget(QLabel("Сумма:")); self.amount_input = QLineEdit(); self.amount_input.setPlaceholderText("1500.50"); layout.addWidget(self.amount_input)
        layout.addWidget(QLabel("Категория:")); self.category_combo = QComboBox(); layout.addWidget(self.category_combo)
        layout.addWidget(QLabel("Счёт:")); self.account_combo = QComboBox(); layout.addWidget(self.account_combo)
        layout.addWidget(QLabel("Дата:")); self.date_input = QDateEdit(); self.date_input.setCalendarPopup(True); self.date_input.setDate(QDate.currentDate()); layout.addWidget(self.date_input)
        layout.addWidget(QLabel("Описание:")); self.desc_input = QLineEdit(); layout.addWidget(self.desc_input)
        btns = QHBoxLayout()
        sb = QPushButton("Сохранить"); sb.clicked.connect(self.validate_and_save); btns.addWidget(sb)
        cb = QPushButton("Отмена"); cb.setObjectName("CancelButton"); cb.clicked.connect(self.reject); btns.addWidget(cb)
        layout.addLayout(btns)
        self.load_categories(); self.load_accounts()
        if transaction:
            self.amount_input.setText(str(transaction.amount)); self.date_input.setDate(QDate(transaction.date.year, transaction.date.month, transaction.date.day)); self.desc_input.setText(transaction.description or "")
            for i in range(self.category_combo.count()):
                if self.category_combo.itemData(i) == transaction.category_id: self.category_combo.setCurrentIndex(i)
            for i in range(self.account_combo.count()):
                if self.account_combo.itemData(i) == transaction.account_id: self.account_combo.setCurrentIndex(i)
    
    def load_categories(self):
        from database.models import Session, Category
        session = Session()
        try:
            if self.user.role == 'admin':
                cats = session.query(Category).all()
            else:
                cats = session.query(Category).filter((Category.user_id==None) | (Category.user_id==self.user.id)).all()
            for c in cats: self.category_combo.addItem(f"{c.name} ({'доход' if c.type=='income' else 'расход'})", c.id)
        finally: session.close()
    def load_accounts(self):
        from database.models import Session, Account
        session = Session()
        try:
            if self.user.role == 'admin':
                accs = session.query(Account).all()
            else:
                accs = session.query(Account).filter(Account.user_id == self.user.id).all()
            for a in accs: self.account_combo.addItem(f"{a.name} ({a.balance} {a.currency})", a.id)
        finally: session.close()
    def validate_and_save(self):
        text = self.amount_input.text().strip().replace(',', '.')
        if not text: show_message(self, "Ошибка", "Введите сумму", "warning"); return
        try:
            amount = float(text)
            if amount <= 0: raise ValueError
        except ValueError: show_message(self, "Ошибка", "Сумма должна быть положительным числом", "warning"); return
        if self.category_combo.currentIndex() == -1 or self.account_combo.currentIndex() == -1: show_message(self, "Ошибка", "Выберите категорию и счёт", "warning"); return
        self.accept()
    def get_data(self):
        return {'amount': float(self.amount_input.text().strip().replace(',', '.')), 'category_id': self.category_combo.currentData(), 'account_id': self.account_combo.currentData(), 'date': self.date_input.date().toPyDate(), 'description': self.desc_input.text().strip()}


class TransactionsPage(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.search_text = ""
        self.setup_ui()
        self.load_data()
    def setup_ui(self):
        layout = QVBoxLayout(self); layout.setContentsMargins(10,10,10,10); layout.setSpacing(10)
        title = QLabel("💳 Транзакции"); title.setStyleSheet("font-size:24px;font-weight:bold;color:#1E3A8A;background:rgba(255,255,255,0.95);padding:10px 20px;border-radius:10px;"); layout.addWidget(title)
        ff = QWidget(); ff.setStyleSheet("background:rgba(255,255,255,0.95);border-radius:8px;"); fl = QHBoxLayout(ff); fl.setContentsMargins(15,10,15,10)
        fl.addWidget(QLabel("Категория:")); self.filter_cat = QComboBox(); self.filter_cat.addItem("Все", None); self.filter_cat.setMinimumHeight(30); self.load_filter_cats(); self.filter_cat.currentIndexChanged.connect(self.apply_filter); fl.addWidget(self.filter_cat)
        fl.addWidget(QLabel("Тип:")); self.filter_type = QComboBox(); self.filter_type.setMinimumHeight(30); self.filter_type.addItems(["Все","Доходы","Расходы"]); self.filter_type.currentIndexChanged.connect(self.apply_filter); fl.addWidget(self.filter_type)
        fl.addWidget(QLabel("С:")); self.filter_from = QDateEdit(); self.filter_from.setMinimumHeight(30); self.filter_from.setCalendarPopup(True); self.filter_from.setDate(QDate.currentDate().addMonths(-1)); self.filter_from.dateChanged.connect(self.apply_filter); fl.addWidget(self.filter_from)
        fl.addWidget(QLabel("По:")); self.filter_to = QDateEdit(); self.filter_to.setMinimumHeight(30); self.filter_to.setCalendarPopup(True); self.filter_to.setDate(QDate.currentDate()); self.filter_to.dateChanged.connect(self.apply_filter); fl.addWidget(self.filter_to)
        fl.addStretch(); layout.addWidget(ff)
        self.table = QTableWidget(); self.table.setColumnCount(6); self.table.setHorizontalHeaderLabels(["ID","Дата","Категория","Счёт","Сумма","Описание"]); self.table.setSortingEnabled(True); self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows); self.table.setAlternatingRowColors(True); self.table.horizontalHeader().setStretchLastSection(True); self.table.setMinimumHeight(300)
        self.table.setStyleSheet("QTableWidget{background:rgba(255,255,255,0.95);border-radius:8px;gridline-color:#E2E8F0;color:#0F172A;} QHeaderView::section{background:#1E3A8A;color:white;padding:6px;border:none;font-weight:bold;} QTableWidget::item{color:#0F172A;}")
        layout.addWidget(self.table)
        bf = QWidget(); bf.setStyleSheet("background:rgba(255,255,255,0.95);border-radius:8px;"); bl = QHBoxLayout(bf); bl.setContentsMargins(15,10,15,10)
        ab = AnimatedButton("➕ Добавить"); ab.clicked.connect(self.add_transaction); bl.addWidget(ab)
        eb = AnimatedButton("✏️ Изменить"); eb.clicked.connect(self.edit_transaction); bl.addWidget(eb)
        db = AnimatedButton("🗑️ Удалить"); db.setStyleSheet("QPushButton{background-color:#EF4444;color:white;border:none;border-radius:6px;padding:10px 20px;font-weight:bold;font-size:14px;} QPushButton:hover{background-color:#DC2626;} QPushButton:pressed{background-color:#991B1B;}"); db.clicked.connect(self.delete_transaction); bl.addWidget(db)
        bl.addStretch(); layout.addWidget(bf)
        self.total_label = QLabel("Итого: 0 операций | Сумма: 0 ₽"); self.total_label.setStyleSheet("font-size:16px;font-weight:bold;color:#1E3A8A;padding:10px 20px;background:rgba(255,255,255,0.95);border-radius:8px;"); layout.addWidget(self.total_label)
    def load_filter_cats(self):
        from database.models import Session, Category
        session = Session()
        try:
            if self.user.role == 'admin':
                cats = session.query(Category).all()
            else:
                cats = session.query(Category).filter((Category.user_id==None) | (Category.user_id==self.user.id)).all()
            for c in cats: self.filter_cat.addItem(c.name, c.id)
        finally: session.close()
    def _base_query(self, session):
        from database.models import Transaction, Account
        q = session.query(Transaction).join(Account)
        if self.user.role != 'admin':
            q = q.filter(Account.user_id == self.user.id)
        return q
    def load_data(self):
        from database.models import Session, Transaction, Category, Account
        session = Session()
        try:
            session.expire_all()
            transactions = self._base_query(session).all()
            self.table.setRowCount(0); total = 0.0
            for t in transactions:
                cat = session.query(Category).get(t.category_id); acc = session.query(Account).get(t.account_id)
                row = self.table.rowCount(); self.table.insertRow(row)
                self.table.setItem(row, 0, QTableWidgetItem(str(t.id))); self.table.setItem(row, 1, QTableWidgetItem(t.date.strftime("%d.%m.%Y"))); self.table.setItem(row, 2, QTableWidgetItem(cat.name if cat else "—")); self.table.setItem(row, 3, QTableWidgetItem(acc.name if acc else "—"))
                amt = QTableWidgetItem(f"{t.amount:,.2f} ₽"); amt.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter); self.table.setItem(row, 4, amt); self.table.setItem(row, 5, QTableWidgetItem(t.description or "")); total += t.amount
            self.total_label.setText(f"Всего: {len(transactions)} операций | Сумма: {total:,.2f} ₽")
        finally: session.close()
    def apply_filter(self):
        from database.models import Session, Transaction, Category, Account
        session = Session()
        try:
            session.expire_all()
            q = self._base_query(session)
            cid = self.filter_cat.currentData()
            if cid is not None: q = q.filter(Transaction.category_id == cid)
            tf = self.filter_type.currentText()
            if tf == "Доходы": q = q.join(Category).filter(Category.type == 'income')
            elif tf == "Расходы": q = q.join(Category).filter(Category.type == 'expense')
            df = self.filter_from.date().toPyDate(); dt = self.filter_to.date().toPyDate(); q = q.filter(Transaction.date >= df, Transaction.date <= dt)
            transactions = q.all(); self.table.setRowCount(0); total = 0.0
            for t in transactions:
                cat = session.query(Category).get(t.category_id); acc = session.query(Account).get(t.account_id)
                row = self.table.rowCount(); self.table.insertRow(row)
                self.table.setItem(row, 0, QTableWidgetItem(str(t.id))); self.table.setItem(row, 1, QTableWidgetItem(t.date.strftime("%d.%m.%Y"))); self.table.setItem(row, 2, QTableWidgetItem(cat.name if cat else "—")); self.table.setItem(row, 3, QTableWidgetItem(acc.name if acc else "—"))
                amt = QTableWidgetItem(f"{t.amount:,.2f} ₽"); amt.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter); self.table.setItem(row, 4, amt); self.table.setItem(row, 5, QTableWidgetItem(t.description or "")); total += t.amount
            self.total_label.setText(f"Найдено: {len(transactions)} | Сумма: {total:,.2f} ₽")
        finally: session.close()
    def apply_search(self, search_text):
        self.search_text = search_text
        from database.models import Session, Transaction, Category, Account
        session = Session()
        try:
            session.expire_all()
            q = self._base_query(session)
            q = q.outerjoin(Category).outerjoin(Account)
            search_pattern = f"%{search_text}%"
            q = q.filter(
                (Transaction.description.ilike(search_pattern)) |
                (Category.name.ilike(search_pattern)) |
                (Account.name.ilike(search_pattern))
            )
            transactions = q.all()
            self.table.setRowCount(0); total = 0.0
            for t in transactions:
                cat = session.query(Category).get(t.category_id); acc = session.query(Account).get(t.account_id)
                row = self.table.rowCount(); self.table.insertRow(row)
                self.table.setItem(row, 0, QTableWidgetItem(str(t.id))); self.table.setItem(row, 1, QTableWidgetItem(t.date.strftime("%d.%m.%Y"))); self.table.setItem(row, 2, QTableWidgetItem(cat.name if cat else "—")); self.table.setItem(row, 3, QTableWidgetItem(acc.name if acc else "—"))
                amt = QTableWidgetItem(f"{t.amount:,.2f} ₽"); amt.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter); self.table.setItem(row, 4, amt); self.table.setItem(row, 5, QTableWidgetItem(t.description or "")); total += t.amount
            self.total_label.setText(f"Найдено по поиску: {len(transactions)} | Сумма: {total:,.2f} ₽")
        finally: session.close()
    def clear_search(self):
        self.search_text = ""
        self.load_data()
    def refresh_all(self):
        self.load_filter_cats(); self.load_data()
    def get_selected_id(self):
        row = self.table.currentRow()
        if row == -1: show_message(self, "Внимание", "Выберите транзакцию", "warning"); return None
        return int(self.table.item(row, 0).text())
    def add_transaction(self):
        dlg = TransactionDialog(self, self.user)
        dlg.setStyleSheet(DIALOG_STYLE)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            from database.models import Session, Transaction, Category
            from services.auth_service import log_action
            data = dlg.get_data(); session = Session()
            try:
                cat = session.query(Category).get(data['category_id'])
                t = Transaction(**data); session.add(t); session.flush()
                apply_to_balance(session, data['account_id'], data['amount'], cat.type, +1)
                session.commit(); log_action(self.user.id, "CREATE_TRANSACTION", f"Сумма: {data['amount']}")
                self.refresh_all(); show_message(self, "Успех", "Транзакция добавлена", "success")
            except Exception as e:
                session.rollback(); show_message(self, "Ошибка", str(e), "warning")
            finally: session.close()
    def edit_transaction(self):
        tid = self.get_selected_id()
        if not tid: return
        from database.models import Session, Transaction, Category
        session = Session()
        try:
            t = session.query(Transaction).get(tid)
            if not t: return
            old_cat = session.query(Category).get(t.category_id)
            dlg = TransactionDialog(self, self.user, transaction=t)
            dlg.setStyleSheet(DIALOG_STYLE)
            if dlg.exec() == QDialog.DialogCode.Accepted:
                data = dlg.get_data()
                apply_to_balance(session, t.account_id, t.amount, old_cat.type, -1)
                new_cat = session.query(Category).get(data['category_id'])
                t.amount = data['amount']; t.category_id = data['category_id']; t.account_id = data['account_id']; t.date = data['date']; t.description = data['description']
                apply_to_balance(session, data['account_id'], data['amount'], new_cat.type, +1)
                session.commit(); self.refresh_all(); show_message(self, "Успех", "Обновлено", "success")
        finally: session.close()
    def delete_transaction(self):
        tid = self.get_selected_id()
        if not tid: return
        if not show_confirm(self, "Подтверждение", f"Удалить транзакцию #{tid}?"): return
        from database.models import Session, Transaction, Category
        from services.auth_service import log_action
        session = Session()
        try:
            t = session.query(Transaction).get(tid)
            if t:
                cat = session.query(Category).get(t.category_id)
                apply_to_balance(session, t.account_id, t.amount, cat.type, -1)
                session.delete(t); session.commit(); log_action(self.user.id, "DELETE_TRANSACTION", f"ID: {tid}")
                self.refresh_all(); show_message(self, "Успех", "Удалено", "success")
        finally: session.close()


class ReportsPage(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setup_ui()
        
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        title = QLabel("📈 Отчёты и резервное копирование")
        title.setStyleSheet("font-size:28px;font-weight:bold;color:#1E3A8A;background:rgba(255,255,255,0.95);padding:15px 25px;border-radius:10px;")
        layout.addWidget(title)
        
        info = QLabel("Экспорт данных в Excel и создание резервных копий базы данных")
        info.setStyleSheet("font-size:14px;color:#64748B;")
        layout.addWidget(info)
        
        report1_frame = QWidget()
        report1_frame.setStyleSheet("background:rgba(255,255,255,0.95);border-radius:10px;padding:20px;")
        r1_layout = QVBoxLayout(report1_frame)
        r1_title = QLabel("📊 Отчёт 1: Движение средств по категориям")
        r1_title.setStyleSheet("font-size:18px;font-weight:bold;color:#1E3A8A;")
        r1_layout.addWidget(r1_title)
        r1_desc = QLabel("Экспорт всех транзакций с группировкой по категориям в Excel")
        r1_desc.setStyleSheet("font-size:13px;color:#64748B;")
        r1_layout.addWidget(r1_desc)
        r1_btn = QPushButton("📥 Экспортировать в Excel")
        r1_btn.setStyleSheet("QPushButton{background:#10B981;color:white;border:none;border-radius:8px;padding:12px 24px;font-size:14px;font-weight:bold;} QPushButton:hover{background:#059669;}")
        r1_btn.clicked.connect(self.export_transactions)
        r1_layout.addWidget(r1_btn)
        layout.addWidget(report1_frame)
        
        report2_frame = QWidget()
        report2_frame.setStyleSheet("background:rgba(255,255,255,0.95);border-radius:10px;padding:20px;")
        r2_layout = QVBoxLayout(report2_frame)
        r2_title = QLabel("💳 Отчёт 2: Остатки по счетам")
        r2_title.setStyleSheet("font-size:18px;font-weight:bold;color:#1E3A8A;")
        r2_layout.addWidget(r2_title)
        r2_desc = QLabel("Экспорт информации о всех счетах и их балансах в Excel")
        r2_desc.setStyleSheet("font-size:13px;color:#64748B;")
        r2_layout.addWidget(r2_desc)
        r2_btn = QPushButton("📥 Экспортировать в Excel")
        r2_btn.setStyleSheet("QPushButton{background:#1E3A8A;color:white;border:none;border-radius:8px;padding:12px 24px;font-size:14px;font-weight:bold;} QPushButton:hover{background:#1E40AF;}")
        r2_btn.clicked.connect(self.export_accounts)
        r2_layout.addWidget(r2_btn)
        layout.addWidget(report2_frame)
        
        backup_frame = QWidget()
        backup_frame.setStyleSheet("background:rgba(255,255,255,0.95);border-radius:10px;padding:20px;")
        b_layout = QVBoxLayout(backup_frame)
        b_title = QLabel("💾 Резервное копирование базы данных")
        b_title.setStyleSheet("font-size:18px;font-weight:bold;color:#1E3A8A;")
        b_layout.addWidget(b_title)
        b_desc = QLabel("Создание полной копии базы данных для восстановления в случае потери данных")
        b_desc.setStyleSheet("font-size:13px;color:#64748B;")
        b_layout.addWidget(b_desc)
        b_btn = QPushButton("🔄 Создать резервную копию")
        b_btn.setStyleSheet("QPushButton{background:#F59E0B;color:white;border:none;border-radius:8px;padding:12px 24px;font-size:14px;font-weight:bold;} QPushButton:hover{background:#D97706;}")
        b_btn.clicked.connect(self.create_backup)
        b_layout.addWidget(b_btn)
        layout.addWidget(backup_frame)
        
        scroll.setWidget(content)
        main_layout.addWidget(scroll, 1)
    
    def export_transactions(self):
        from services.report_service import export_transactions_by_category
        success, message = export_transactions_by_category(self.user)
        if success:
            show_message(self, "Успех", message, "success")
        else:
            show_message(self, "Ошибка", message, "warning")
    
    def export_accounts(self):
        from services.report_service import export_accounts_balance
        success, message = export_accounts_balance(self.user)
        if success:
            show_message(self, "Успех", message, "success")
        else:
            show_message(self, "Ошибка", message, "warning")
    
    def create_backup(self):
        from services.report_service import backup_database
        success, message = backup_database()
        if success:
            show_message(self, "Успех", message, "success")
        else:
            show_message(self, "Ошибка", message, "warning")


# === НАСТРОЙКИ ПРОФИЛЯ ===
class ProfileSettingsPage(QWidget):
    def __init__(self, user, main_window):
        super().__init__()
        self.user = user
        self.main_window = main_window
        self.setup_ui()
        
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        title = QLabel("⚙️ Настройки профиля")
        title.setStyleSheet("font-size:28px;font-weight:bold;color:#1E3A8A;background:rgba(255,255,255,0.95);padding:15px 25px;border-radius:10px;")
        layout.addWidget(title)
        
        info = QLabel(f"Текущий пользователь: {self.user.username} ({'Администратор' if self.user.role == 'admin' else 'Пользователь'})")
        info.setStyleSheet("font-size:14px;color:#64748B;")
        layout.addWidget(info)
        
        # Смена логина
        username_frame = QWidget()
        username_frame.setStyleSheet("background:rgba(255,255,255,0.95);border-radius:10px;padding:20px;")
        u_layout = QVBoxLayout(username_frame)
        u_title = QLabel("🔑 Сменить логин")
        u_title.setStyleSheet("font-size:18px;font-weight:bold;color:#1E3A8A;")
        u_layout.addWidget(u_title)
        
        u_input_layout = QHBoxLayout()
        self.new_username_input = QLineEdit()
        self.new_username_input.setPlaceholderText("Новый логин (мин. 3 символа)")
        self.new_username_input.setStyleSheet("QLineEdit{min-height:35px;}")
        u_input_layout.addWidget(self.new_username_input, 1)
        
        change_username_btn = QPushButton("Изменить логин")
        change_username_btn.setStyleSheet("QPushButton{background:#1E3A8A;color:white;border:none;border-radius:8px;padding:10px 20px;font-weight:bold;min-height:35px;} QPushButton:hover{background:#1E40AF;}")
        change_username_btn.clicked.connect(self.change_username)
        u_input_layout.addWidget(change_username_btn)
        u_layout.addLayout(u_input_layout)
        layout.addWidget(username_frame)
        
        # Смена пароля
        password_frame = QWidget()
        password_frame.setStyleSheet("background:rgba(255,255,255,0.95);border-radius:10px;padding:20px;")
        p_layout = QVBoxLayout(password_frame)
        p_title = QLabel("🔒 Сменить пароль")
        p_title.setStyleSheet("font-size:18px;font-weight:bold;color:#1E3A8A;")
        p_layout.addWidget(p_title)
        
        p_layout.addWidget(QLabel("Старый пароль:"))
        self.old_password_input = QLineEdit()
        self.old_password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.old_password_input.setStyleSheet("QLineEdit{min-height:35px;}")
        p_layout.addWidget(self.old_password_input)
        
        p_layout.addWidget(QLabel("Новый пароль (мин. 6 символов):"))
        self.new_password_input = QLineEdit()
        self.new_password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.new_password_input.setStyleSheet("QLineEdit{min-height:35px;}")
        p_layout.addWidget(self.new_password_input)
        
        p_layout.addWidget(QLabel("Повторите новый пароль:"))
        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.confirm_password_input.setStyleSheet("QLineEdit{min-height:35px;}")
        p_layout.addWidget(self.confirm_password_input)
        
        change_password_btn = QPushButton("Изменить пароль")
        change_password_btn.setStyleSheet("QPushButton{background:#10B981;color:white;border:none;border-radius:8px;padding:12px 24px;font-size:14px;font-weight:bold;min-height:35px;} QPushButton:hover{background:#059669;}")
        change_password_btn.clicked.connect(self.change_password)
        p_layout.addWidget(change_password_btn)
        layout.addWidget(password_frame)
        
        layout.addStretch()
        
        scroll.setWidget(content)
        main_layout.addWidget(scroll, 1)
    
    def refresh_data(self):
        """Обновляет отображение при переходе на страницу"""
        pass
    
    def change_username(self):
        new_username = self.new_username_input.text().strip()
        
        if not new_username:
            show_message(self, "Ошибка", "Введите новый логин", "warning")
            return
        
        if len(new_username) < 3:
            show_message(self, "Ошибка", "Логин должен быть не менее 3 символов", "warning")
            return
        
        from services.auth_service import change_username
        success, message = change_username(self.user.id, new_username)
        
        if success:
            self.user.username = new_username
            self.main_window.update_user_label()
            show_message(self, "Успех", message, "success")
            self.new_username_input.clear()
        else:
            show_message(self, "Ошибка", message, "warning")
    
    def change_password(self):
        old_password = self.old_password_input.text().strip()
        new_password = self.new_password_input.text().strip()
        confirm_password = self.confirm_password_input.text().strip()
        
        if not old_password or not new_password or not confirm_password:
            show_message(self, "Ошибка", "Заполните все поля", "warning")
            return
        
        if len(new_password) < 6:
            show_message(self, "Ошибка", "Пароль должен быть не менее 6 символов", "warning")
            return
        
        if new_password != confirm_password:
            show_message(self, "Ошибка", "Новые пароли не совпадают", "warning")
            return
        
        from services.auth_service import change_password
        success, message = change_password(self.user.id, old_password, new_password)
        
        if success:
            show_message(self, "Успех", message, "success")
            self.old_password_input.clear()
            self.new_password_input.clear()
            self.confirm_password_input.clear()
        else:
            show_message(self, "Ошибка", message, "warning")