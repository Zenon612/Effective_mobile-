# 🔐 Auth Test Service
Тестовое задание на позицию Junior Backend Developer в компанию [Effective-Mobile](https://effective-mobile.ru/vacancies/PYTHON)

Система аутентификации и авторизации с динамическим управлением правами доступа (RBAC + Object Ownership).

## План реализации по ТЗ

- [x] Регистрация, логин, логаут, обновление профиля, мягкое удаление
- [x] JWT-токены с blacklist для безопасного выхода
- [x] Динамическая система прав: роли → ресурсы → действия (CRUD + all/own)
- [ ] API для администратора по управлению правилами доступа
- [ ] Моки бизнес-объектов для демонстрации работы авторизации

## Стек

| Компонент | Технология                            |
|-----------|---------------------------------------|
| Язык | Python 3.12                           |
| Фреймворк | FastAPI                               |
| БД | PostgreSQL + asyncpg                  |
| ORM | SQLAlchemy 2.0                        |
| Миграции | Alembic                               |
| Валидация | Pydantic V2                           |
| Безопасность | bcrypt (passlib), PyJWT (python-jose) |
| Тесты | pytest + httpx                        |

## Быстрый старт

### 1. Клонирование и окружение
```bash
git clone <repo-url>
cd auth_test
python -m venv .venv
source .venv/Scripts/activate  # Windows
# source .venv/bin/activate   # Linux/Mac
pip install -r requirements.txt