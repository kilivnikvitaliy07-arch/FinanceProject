"""
Модели базы данных для приложения "Личные финансы".
Используется SQLAlchemy ORM.
Содержит 5 связанных таблиц: users, accounts, categories, transactions, audit_log.
"""

from sqlalchemy import (
    create_engine, Column, Integer, String, Float,
    Date, DateTime, ForeignKey, Text
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from datetime import datetime
import bcrypt

Base = declarative_base()


class User(Base):
    """Таблица пользователей (Требование 9: admin и user)"""
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)  # Требование 13: хэш, не пароль!
    role = Column(String(20), nullable=False, default='user')  # 'admin' или 'user'

    # Связи (один пользователь -> много счетов/категорий/логов)
    accounts = relationship('Account', back_populates='user', cascade='all, delete-orphan')
    categories = relationship('Category', back_populates='user', cascade='all, delete-orphan')
    audit_logs = relationship('AuditLog', back_populates='user', cascade='all, delete-orphan')

    def set_password(self, password: str):
        """Хэширует пароль через bcrypt и сохраняет"""
        salted = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        self.password_hash = salted.decode('utf-8')

    def check_password(self, password: str) -> bool:
        """Проверяет, совпадает ли введённый пароль с хэшем"""
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))


class Account(Base):
    """Таблица счетов пользователя"""
    __tablename__ = 'accounts'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    name = Column(String(100), nullable=False)
    balance = Column(Float, nullable=False, default=0.0)
    currency = Column(String(10), nullable=False, default='RUB')

    user = relationship('User', back_populates='accounts')
    transactions = relationship('Transaction', back_populates='account', cascade='all, delete-orphan')


class Category(Base):
    """Таблица категорий (доход/расход)"""
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=True)
    name = Column(String(100), nullable=False)
    type = Column(String(20), nullable=False)  # 'income' или 'expense'

    user = relationship('User', back_populates='categories')
    transactions = relationship('Transaction', back_populates='category', cascade='all, delete-orphan')


class Transaction(Base):
    """Таблица транзакций (операций)"""
    __tablename__ = 'transactions'

    id = Column(Integer, primary_key=True)
    account_id = Column(Integer, ForeignKey('accounts.id'), nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
    amount = Column(Float, nullable=False)
    date = Column(Date, nullable=False)
    description = Column(Text, nullable=True)

    account = relationship('Account', back_populates='transactions')
    category = relationship('Category', back_populates='transactions')


class AuditLog(Base):
    """Журнал действий (Требование 9: просмотр админом)"""
    __tablename__ = 'audit_log'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    action = Column(String(100), nullable=False)
    details = Column(Text, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

    user = relationship('User', back_populates='audit_logs')


# --- Функции для работы с БД ---

DB_NAME = 'finance.db'
engine = create_engine(f'sqlite:///{DB_NAME}', echo=False)
Session = sessionmaker(bind=engine)


def init_db():
    """Создаёт все таблицы, если их ещё нет"""
    Base.metadata.create_all(engine)
    print(f"[OK] База данных '{DB_NAME}' и все таблицы созданы.")