# Peony CRM

Учебный демо-проект для портфолио: CRM-система для малого бизнеса — сделки, задачи, командный чат, роли доступа и аналитика. Персональные данные не собираются, реальная оплата не подключена.

## Стек

- Django 5 (SQLite локально; Postgres поддерживается через `DATABASE_URL`, если понадобится позже)
- Celery + Redis — задел под напоминания о задачах, пока не запускается локально
- Django-шаблоны + Alpine.js (фронтенд, полноценный дизайн подключается на более позднем этапе)

## Статус

Реализованы:
- **Этап 1** — репозиторий, скелет Django, кастомная модель `User` (роли owner/manager/employee), `Organization`/`Tariff`.
- **Этап 2** — регистрация (создание организации либо вход по инвайт-коду), логин/логаут, заглушка личного кабинета, сид-команда с демо-аккаунтами.

Сделки, задачи, чат, аналитика и AI-тизер — следующие этапы.

## Запуск локально

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo     # создаст тарифы и 4 демо-аккаунта, пароли выведет в консоль
python manage.py runserver
```

Приложение — `http://localhost:8000/`, регистрация — `/register/`, вход — `/login/`.

Создать отдельного суперюзера для `/admin/` (помимо того, что уже создаёт `seed_demo`):

```bash
python manage.py createsuperuser
```

## Структура проекта

```
apps/
  accounts/        # кастомная модель User, регистрация/логин, seed_demo
  organizations/   # Organization, Tariff
config/            # settings, urls, celery (задел, не запускается локально)
static/
templates/
```
