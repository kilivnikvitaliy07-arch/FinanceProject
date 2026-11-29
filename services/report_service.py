""" services/report_service.py """
import pandas as pd
from datetime import datetime, date
import shutil
import os


def _ensure_dirs():
    """Создаёт папки reports и backups, если их нет"""
    os.makedirs("reports", exist_ok=True)
    os.makedirs("backups", exist_ok=True)


def export_transactions_by_category(user, filename=None):
    """
    Отчёт 1: Движение средств по категориям (Требование 12)
    Сохраняется в папку reports/
    """
    from database.models import Session, Transaction, Category, Account
    
    _ensure_dirs()
    
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"reports/transactions_{timestamp}.xlsx"
    
    session = Session()
    try:
        query = session.query(Transaction).join(Category).join(Account)
        
        if user.role != 'admin':
            query = query.filter(Account.user_id == user.id)
        
        transactions = query.all()
        
        data = []
        for t in transactions:
            cat = session.query(Category).get(t.category_id)
            acc = session.query(Account).get(t.account_id)
            data.append({
                'ID': t.id,
                'Дата': t.date.strftime("%d.%m.%Y"),
                'Категория': cat.name if cat else '—',
                'Тип': 'Доход' if cat and cat.type == 'income' else 'Расход',
                'Счёт': acc.name if acc else '—',
                'Сумма': t.amount,
                'Описание': t.description or ''
            })
        
        df = pd.DataFrame(data)
        
        summary = df.groupby(['Категория', 'Тип'])['Сумма'].agg(['sum', 'count']).reset_index()
        summary.columns = ['Категория', 'Тип', 'Итого', 'Количество']
        
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Транзакции', index=False)
            summary.to_excel(writer, sheet_name='Сводка по категориям', index=False)
        
        return True, f"Отчёт сохранён: {filename}"
    
    except Exception as e:
        return False, f"Ошибка: {str(e)}"
    finally:
        session.close()


def export_accounts_balance(user, filename=None):
    """
    Отчёт 2: Остатки по счетам (Требование 12)
    Сохраняется в папку reports/
    """
    from database.models import Session, Account, User
    
    _ensure_dirs()
    
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"reports/accounts_{timestamp}.xlsx"
    
    session = Session()
    try:
        query = session.query(Account).join(User)
        
        if user.role != 'admin':
            query = query.filter(Account.user_id == user.id)
        
        accounts = query.all()
        
        data = []
        for acc in accounts:
            owner = session.query(User).get(acc.user_id)
            data.append({
                'ID': acc.id,
                'Название': acc.name,
                'Владелец': owner.username if owner else '—',
                'Баланс': acc.balance,
                'Валюта': acc.currency
            })
        
        df = pd.DataFrame(data)
        
        total_row = pd.DataFrame([{
            'ID': '',
            'Название': 'ИТОГО',
            'Владелец': '',
            'Баланс': df['Баланс'].sum(),
            'Валюта': ''
        }])
        
        df = pd.concat([df, total_row], ignore_index=True)
        
        df.to_excel(filename, index=False, engine='openpyxl')
        
        return True, f"Отчёт сохранён: {filename}"
    
    except Exception as e:
        return False, f"Ошибка: {str(e)}"
    finally:
        session.close()


def backup_database(db_name="finance.db"):
    """
    Резервное копирование базы данных (Требование 12)
    Сохраняется в папку backups/
    """
    _ensure_dirs()
    
    if not os.path.exists(db_name):
        return False, "База данных не найдена"
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backups/backup_{timestamp}.sqlite"
    
    try:
        shutil.copy2(db_name, backup_name)
        return True, f"Резервная копия создана: {backup_name}"
    except Exception as e:
        return False, f"Ошибка при создании бэкапа: {str(e)}"