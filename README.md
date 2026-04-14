# Система управления задачами (Task Management System)

## О проекте
Это backend-приложение для управления задачами (Task Management System), реализованное с использованием SQLAlchemy ORM и SQLite.

## Описание проекта (Project Domain)
Это backend-проект на Python, реализующий систему управления задачами с использованием SQLAlchemy ORM и SQLite базы данных. Проект демонстрирует работу с реляционными данными, включая различные типы связей между моделями.

This is a Python backend project implementing a task management system using SQLAlchemy ORM and SQLite database. The project demonstrates working with relational data, including different types of relationships between models.

## Функциональность (Features)

* создание пользователей
* создание задач
* добавление тегов к задачам
* привязка задач к пользователям
* получение данных через ORM-запросы
* обновление данных (например, статус задачи)
* удаление данных

## Features

* create users
* create tasks
* assign tags to tasks
* link tasks to users
* retrieve data using ORM queries
* update data (e.g., task status)
* delete data

## Реализованные модели (Implemented Models)
- **User**: Модель пользователя
  - `id` (Integer, Primary Key)
  - `username` (String, Unique)
  - `email` (String, Unique)

- **Task**: Модель задачи
  - `id` (Integer, Primary Key)
  - `title` (String)
  - `description` (String)
  - `status` (String, default: "pending")
  - `user_id` (Integer, ForeignKey to User)

- **Tag**: Модель тега
  - `id` (Integer, Primary Key)
  - `name` (String, Unique)

- **Profile**: Модель профиля пользователя
  - `id` (Integer, Primary Key)
  - `bio` (String)
  - `user_id` (Integer, ForeignKey to User, Unique)

- **TaskTag**: Ассоциативная таблица для связи Many-to-Many между Task и Tag
  - `task_id` (Integer, ForeignKey to Task)
  - `tag_id` (Integer, ForeignKey to Tag)

## Используемые связи (Relationships Used)
- **One-to-One**: User → Profile (один пользователь имеет один профиль)
  - Реализовано через `ForeignKey` в Profile (user_id, unique) и `relationship` с `uselist=False` в User
- **One-to-Many**: User → Task (один пользователь может иметь много задач)
  - Реализовано через `ForeignKey` в Task (user_id) и `relationship` в User (tasks)
- **Many-to-Many**: Task ↔ Tag (задача может иметь много тегов, тег может относиться ко многим задачам)
  - Реализовано через ассоциативную таблицу `task_tags` и `relationship` с `secondary`

## Функциональность
- создание пользователей, задач и тегов
- привязка задач к пользователям
- добавление тегов к задачам
- получение данных через ORM-запросы
- обновление и удаление записей (CRUD)

## Как запустить проект (How to Run the Project)

### Предварительные требования (Prerequisites)
- Python 3.8 или выше (Python 3.8 or higher)
- pip для установки зависимостей (pip for installing dependencies)

### Установка зависимостей (Install Dependencies)
```bash
pip install -r requirements.txt
```
или
```bash
pip install sqlalchemy>=2.0.48 alembic>=1.11.0
```

### Настройка базы данных (Database Setup)
Примените миграции Alembic для создания таблиц:
```bash
alembic upgrade head
```

### Запуск демонстрации CRUD (Run CRUD Demonstration)
```bash
python main.py
```

При запуске скрипт:
- Создаст все таблицы в базе данных SQLite (`tasks.db`)
- Продемонстрирует операции CRUD:
  - **Create**: Создание пользователей, задач и тегов
  - **Read**: Чтение данных с отображением связей
  - **Update**: Обновление статуса задачи
  - **Delete**: Удаление задачи
- Выведет результаты операций в консоль

When running the script:
- Creates all tables in the SQLite database (`tasks.db`)
- Demonstrates CRUD operations:
  - **Create**: Creating users, tasks, and tags
  - **Read**: Reading data with relationship display
  - **Update**: Updating task status
  - **Delete**: Deleting a task
- Prints operation results to the console

### Структура проекта (Project Structure)
```
orm-db-master/
├── models/
│   ├── __init__.py
│   ├── user.py       # Модель User
│   ├── task.py       # Модель Task
│   ├── tag.py        # Модель Tag
│   ├── profile.py    # Модель Profile
│   └── task_tag.py   # Ассоциативная таблица TaskTag
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       └── [migration_files]
├── db.py             # Настройки базы данных
├── main.py           # Демонстрация CRUD
├── requirements.txt  # Зависимости
├── README.md         # Документация
└── alembic.ini       # Конфигурация Alembic
```

The project uses Alembic for migration management. To apply migrations:
```bash
alembic upgrade head
```