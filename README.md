# 🔐 Auth Test Service

Система аутентификации и авторизации с динамическим управлением правами доступа (RBAC + Object Ownership).

---

## Реализованный функционал

### Аутентификация
- [x] Регистрация пользователя (email, пароль, ФИО)
- [x] Вход по email/паролю с выдачей JWT-токена
- [x] Выход из системы (инвалидация токена через blacklist)
- [x] Просмотр и обновление профиля
- [x] Мягкое удаление аккаунта (`is_active=False`)

### Авторизация (система прав)
- [x] Динамическая матрица прав: `Роль + Ресурс + Действие`
- [x] Разграничение доступа: "только свои объекты" vs "все объекты" (`*_all` флаги)
- [x] Проверка прав на уровне зависимости FastAPI (`Depends`)
- [x] Возврат корректных статусов: `401 Unauthorized`, `403 Forbidden`

### Инфраструктура
- [x] Асинхронная работа с БД (PostgreSQL + asyncpg + SQLAlchemy 2.0)
- [x] Хеширование паролей через `bcrypt` (passlib)
- [x] JWT-токены с `jti` для безопасного логаута
- [x] Миграции БД через Alembic
- [x] Валидация данных через Pydantic V2
- [x] Автодокументация API (Swagger UI / ReDoc)

---

## Стек

| Компонент | Технология |
|-----------|-----------|
| Язык | Python 3.12 |
| Фреймворк | FastAPI |
| БД | PostgreSQL 15+ |
| ORM | SQLAlchemy 2.0 (async) |
| Миграции | Alembic |
| Валидация | Pydantic V2 |
| Auth | passlib[bcrypt], python-jose[cryptography] |
| Сервер | Uvicorn (ASGI) |

---

## Быстрый старт

### 1. Клонирование и окружение
```
git clone <repo-url>
cd auth_test
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac
pip install -r requirements.txt\
```
### 2. Настройка окружения
Создайте файл .env на основе .env.example:
```APP_NAME=Auth Test Service
APP_VERSION=1.0.0
SECRET_KEY=your_secret_key_here_min_32_chars
ALGORITHM=HS256
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/auth_db
ACCESS_TOKEN_EXPIRE_MINUTES=30
DEBUG=True
```
### 3. Запуск БД
```# Вариант А: Локальный PostgreSQL
# Создайте БД вручную: CREATE DATABASE auth_db;

# Вариант Б: Docker (рекомендуется)
docker run -d \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=auth_db \
  -p 5432:5432 \
  --name auth_postgres \
  postgres:15
  ```

### 4. Миграции
```
alembic init
alembic upgrade head
```

### 5 Запуск сервера
```commandline
uvicorn app.main:app --reload
```
### Swagger доступен по адресу
Swagger UI: http://localhost:8000/docs

ReDoc: http://localhost:8000/redoc

### Архитектура БД
```text
┌─────────────┐       ┌─────────────┐
│   users     │───────│  user_roles │───────┐
└─────────────┘       └─────────────┘       │
      │                                     │
      │                                     ▼
      │                              ┌─────────────┐
      │                              │   roles     │
      │                              └─────────────┘
      │                                     │
      ▼                                     ▼
┌─────────────┐       ┌─────────────┐ ┌─────────────┐
│token_black- │       │access_rules │─│business_    │
│   list      │       └─────────────┘ │ elements    │
└─────────────┘                       └─────────────┘
```
| Таблица | Назначение | Ключевые поля |
|---------|-----------|---------------|
| `users` | Аккаунты | `id`, `email`, `is_active` |
| `roles` | Роли системы | `id`, `name`, `description` |
| `access_rules` | Матрица прав | `role_id`, `element_id`, `*_all` |

### После применения миграций выполните SQL скрипт для наполнения тестовых данными
```sql
-- 1. Роли
INSERT INTO roles (name, description) VALUES 
('admin', 'Полный доступ ко всем ресурсам'),
('user', 'Доступ только к своим объектам')
ON CONFLICT (name) DO NOTHING;

-- 2. Ресурсы
INSERT INTO business_elements (code, name, description) VALUES 
('orders', 'Заказы', 'Демо-объект для проверки авторизации')
ON CONFLICT (code) DO NOTHING;

-- 3. Правила доступа
-- admin: полный доступ
INSERT INTO access_rules (role_id, element_id, read, read_all, create, update, update_all, delete, delete_all)
SELECT r.id, e.id, true, true, true, true, true, true, true
FROM roles r, business_elements e
WHERE r.name = 'admin' AND e.code = 'orders'
ON CONFLICT ON CONSTRAINT uq_role_element DO NOTHING;

-- user: только свои объекты
INSERT INTO access_rules (role_id, element_id, read, read_all, create, update, update_all, delete, delete_all)
SELECT r.id, e.id, true, false, true, true, false, false, false
FROM roles r, business_elements e
WHERE r.name = 'user' AND e.code = 'orders'
ON CONFLICT ON CONSTRAINT uq_role_element DO NOTHING;
```