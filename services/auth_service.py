""" services/auth_service.py """
from database.models import Session, User, AuditLog
from datetime import datetime
import bcrypt


def authenticate_user(username: str, password: str) -> tuple:
    """Проверяет логин и пароль"""
    session = Session()
    try:
        user = session.query(User).filter_by(username=username).first()
        
        if not user:
            return None, "Пользователь не найден"
            
        if user.check_password(password):
            return user, None
        else:
            return None, "Неверный пароль"
            
    except Exception as e:
        return None, f"Ошибка базы данных: {str(e)}"
    finally:
        session.close()


def register_user(username: str, password: str, role: str = 'user') -> tuple:
    """Регистрирует нового пользователя"""
    session = Session()
    try:
        existing = session.query(User).filter_by(username=username).first()
        if existing:
            return None, "Пользователь с таким логином уже существует"
        
        new_user = User(username=username, role=role)
        new_user.set_password(password)
        session.add(new_user)
        session.commit()
        
        log_action(new_user.id, "REGISTER", f"Регистрация пользователя {username}")
        
        return new_user, None
    except Exception as e:
        session.rollback()
        return None, f"Ошибка при регистрации: {str(e)}"
    finally:
        session.close()


def change_password(user_id: int, old_password: str, new_password: str) -> tuple:
    """Меняет пароль пользователя"""
    session = Session()
    try:
        user = session.query(User).get(user_id)
        if not user:
            return False, "Пользователь не найден"
        
        if not user.check_password(old_password):
            return False, "Неверный старый пароль"
        
        user.set_password(new_password)
        session.commit()
        
        log_action(user_id, "CHANGE_PASSWORD", "Смена пароля")
        
        return True, "Пароль успешно изменён"
    except Exception as e:
        session.rollback()
        return False, f"Ошибка: {str(e)}"
    finally:
        session.close()


def change_username(user_id: int, new_username: str) -> tuple:
    """Меняет логин пользователя"""
    session = Session()
    try:
        user = session.query(User).get(user_id)
        if not user:
            return False, "Пользователь не найден"
        
        existing = session.query(User).filter_by(username=new_username).first()
        if existing and existing.id != user_id:
            return False, "Этот логин уже занят"
        
        old_username = user.username
        user.username = new_username
        session.commit()
        
        log_action(user_id, "CHANGE_USERNAME", f"Смена логина: {old_username} -> {new_username}")
        
        return True, "Логин успешно изменён"
    except Exception as e:
        session.rollback()
        return False, f"Ошибка: {str(e)}"
    finally:
        session.close()


def log_action(user_id: int, action: str, details: str = ""):
    """Записывает действие пользователя в журнал"""
    session = Session()
    try:
        log = AuditLog(
            user_id=user_id,
            action=action,
            details=details,
            timestamp=datetime.utcnow()
        )
        session.add(log)
        session.commit()
    except Exception as e:
        session.rollback()
        print(f"[ERROR] Не удалось записать в audit_log: {e}")
    finally:
        session.close()