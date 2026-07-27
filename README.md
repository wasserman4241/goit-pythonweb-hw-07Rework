# Модуль 7: Реляційні бази даних та SQLAlchemy ORM

Домашнє завдання з використання **SQLAlchemy ORM** та **Alembic** для створення, міграції, наповнення та вибірки даних у базі даних SQLite (`university.db`).

---

##  Структура проєкту:

- `db.py` — налаштування з'єднання з базою даних, створення сесій SQLAlchemy (`session`) та базової моделі (`Base`).
- `models.py` — класи ORM-моделей для 5 таблиць (`Group`, `Student`, `Teacher`, `Subject`, `Grade`).
- `alembic/` & `alembic.ini` — репозиторій та конфігурація міграцій Alembic.
- `seed.py` — скрипт для наповнення бази даних випадковими українськими даними за допомогою `Faker("uk_UA")`.
- `my_select.py` — файл із 10 функціями (`select_1` ... `select_10`) для виконання необхідних SQL/ORM запитів.

---

##  Кроки запуску та перевірки:

1. **Створення міграції та застосування схеми:**
   ```bash
   cd "Розташування файла"
   python -m alembic revision --autogenerate -m "Init models"
   python -m alembic upgrade head
   ```

2. **Заповнення бази даних випадковими даними:**
   ```bash
   python seed.py
   ```

3. **Виконання 10 ORM-запитів:**
   ```bash
   python my_select.py
   ```
