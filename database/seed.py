"""
Скрипт для заполнения базы данных тестовыми записями.
Создаёт 2 пользователя (admin + user), 4 счёта, 10 категорий, 30+ транзакций.
Запуск: python -m database.seed
"""

from datetime import date, timedelta
import random
from database.models import init_db, Session, User, Account, Category, Transaction, AuditLog


def seed():
    init_db()
    session = Session()

    # Если данные уже есть — не дублируем
    if session.query(User).count() > 0:
        print("[INFO] База уже заполнена. Пропускаем seed.")
        session.close()
        return

    # --- 1. Пользователи (Требование 9) ---
    admin = User(username='admin', role='admin')
    admin.set_password('admin123')
    session.add(admin)

    user1 = User(username='ivan', role='user')
    user1.set_password('user123')
    session.add(user1)

    session.flush()  # получаем id

    # --- 2. Счета ---
    acc_admin_card = Account(user_id=admin.id, name='Карта Админ', balance=50000.0, currency='RUB')
    acc_admin_cash = Account(user_id=admin.id, name='Наличные Админ', balance=7000.0, currency='RUB')
    acc_user_card = Account(user_id=user1.id, name='Карта Сбер', balance=35000.0, currency='RUB')
    acc_user_cash = Account(user_id=user1.id, name='Наличные', balance=2500.0, currency='RUB')
    session.add_all([acc_admin_card, acc_admin_cash, acc_user_card, acc_user_cash])
    session.flush()

    # --- 3. Категории (глобальные, user_id=NULL) ---
    expense_cats = ['Продукты', 'Транспорт', 'Развлечения', 'ЖКХ', 'Здоровье', 'Одежда', 'Образование']
    income_cats = ['Зарплата', 'Подработка', 'Подарки']

    cat_map = {}
    for name in expense_cats:
        c = Category(user_id=None, name=name, type='expense')
        session.add(c); session.flush(); cat_map[name] = c.id
    for name in income_cats:
        c = Category(user_id=None, name=name, type='income')
        session.add(c); session.flush(); cat_map[name] = c.id

    # --- 4. Транзакции (30+ записей) ---
    today = date.today()
    user_accounts = [acc_user_card.id, acc_user_cash.id]
    admin_accounts = [acc_admin_card.id, acc_admin_cash.id]

    expense_descriptions = {
        'Продукты': ['Пятёрочка', 'Магнит', 'Перекрёсток', 'ВкусВилл'],
        'Транспорт': ['Метро', 'Такси', 'Бензин', 'Автобус'],
        'Развлечения': ['Кинотеатр', 'Кафе', 'Игры', 'Концерт'],
        'ЖКХ': ['Квартплата', 'Интернет', 'Мобильная связь'],
        'Здоровье': ['Аптека', 'Стоматолог', 'Фитнес'],
        'Одежда': ['Zara', 'H&M', 'Рынок'],
        'Образование': ['Курсы', 'Книги', 'Онлайн-школа'],
    }

    # Генерируем 25 расходов
    for _ in range(25):
        cat_name = random.choice(expense_cats)
        amount = round(random.uniform(100, 5000), 2)
        d = today - timedelta(days=random.randint(1, 90))
        desc = random.choice(expense_descriptions[cat_name])
        acc_id = random.choice(user_accounts + admin_accounts)
        t = Transaction(
            account_id=acc_id,
            category_id=cat_map[cat_name],
            amount=amount,
            date=d,
            description=desc
        )
        session.add(t)

    # Генерируем 6 доходов
    for _ in range(6):
        cat_name = random.choice(income_cats)
        if cat_name == 'Зарплата':
            amount = round(random.uniform(40000, 80000), 2)
        else:
            amount = round(random.uniform(2000, 15000), 2)
        d = today - timedelta(days=random.randint(1, 90))
        acc_id = random.choice(user_accounts + admin_accounts)
        t = Transaction(
            account_id=acc_id,
            category_id=cat_map[cat_name],
            amount=amount,
            date=d,
            description=f'Доход: {cat_name}'
        )
        session.add(t)

    # --- 5. Журнал действий (для админки) ---
    session.add(AuditLog(user_id=admin.id, action='LOGIN', details='Успешный вход'))
    session.add(AuditLog(user_id=user1.id, action='LOGIN', details='Успешный вход'))
    session.add(AuditLog(user_id=admin.id, action='CREATE_USER', details='Создан пользователь ivan'))

    session.commit()

    # Итоговая статистика
    print("[OK] База заполнена:")
    print(f"  Пользователи: {session.query(User).count()}")
    print(f"  Счета:        {session.query(Account).count()}")
    print(f"  Категории:    {session.query(Category).count()}")
    print(f"  Транзакции:   {session.query(Transaction).count()}")
    print(f"  Логи:         {session.query(AuditLog).count()}")
    session.close()


if __name__ == '__main__':
    seed()