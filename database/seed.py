"""
database/seed.py
Создаёт структуру БД, пользователей и базовые справочники.
Запуск: python -m database.seed
"""

from database.models import init_db, Session, User, Account, Category


def seed():
    init_db()
    session = Session()

    # Если пользователи уже есть — не дублируем
    if session.query(User).count() > 0:
        print("[INFO] Пользователи уже существуют. Пропускаем seed.")
        session.close()
        return

    # 1. Создаём пользователей
    admin = User(username='admin', role='admin')
    admin.set_password('admin123')
    session.add(admin)

    user1 = User(username='ivan', role='user')
    user1.set_password('user123')
    session.add(user1)
    session.flush()

    # 2. Создаём базовые счета
    accounts_data = [
        (admin.id, 'Наличные', 5000.0, 'RUB'),
        (admin.id, 'Карта Сбер', 25000.0, 'RUB'),
        (user1.id, 'Наличные', 1000.0, 'RUB'),
        (user1.id, 'Карта Тинькофф', 15000.0, 'RUB'),
    ]
    
    for uid, name, bal, cur in accounts_data:
        session.add(Account(user_id=uid, name=name, balance=bal, currency=cur))

    # 3. Создаём базовые категории (глобальные)
    categories_data = [
        ('Зарплата', 'income'),
        ('Подработка', 'income'),
        ('Продукты', 'expense'),
        ('Транспорт', 'expense'),
        ('ЖКХ', 'expense'),
        ('Развлечения', 'expense'),
        ('Одежда', 'expense'),
        ('Здоровье', 'expense'),
    ]
    
    for name, type_ in categories_data:
        session.add(Category(user_id=None, name=name, type=type_))

    session.commit()

    print("[OK] База данных создана и заполнена базовыми данными.")
    print(f"    Пользователи: {session.query(User).count()}")
    print(f"    Счета:        {session.query(Account).count()}")
    print(f"    Категории:    {session.query(Category).count()}")
    print("[INFO] Теперь вы можете войти и добавлять транзакции!")
    
    session.close()


if __name__ == '__main__':
    seed()