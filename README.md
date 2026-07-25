# Peony CRM

Учебный демо-проект для портфолио: CRM-система для малого бизнеса — сделки, задачи, командный чат, роли доступа и аналитика. Персональные данные не собираются, реальная оплата не подключена.

## Стек

- Django 5 + PostgreSQL 16
- Celery + Redis (напоминания о задачах)
- Docker + docker-compose
- Django-шаблоны + Alpine.js (фронтенд, подключается на более позднем этапе)

## Статус

Сейчас реализован **этап 1**: репозиторий, Docker-окружение, скелет Django, подключение Postgres, кастомная модель `User` (роли owner/manager/employee) и `Organization`/`Tariff`. Аутентификация, инвайт-коды, сделки, задачи, чат, аналитика и AI-тизер — следующие этапы.

## Запуск (локально, через Docker)

```bash
cp .env.example .env        # уже скопирован для локальной разработки, но проверьте значения
docker compose build
docker compose up -d db redis
docker compose run --rm web python manage.py migrate
docker compose up
```

Приложение поднимется на `http://localhost:8000/`, админка — на `http://localhost:8000/admin/`.

Создать администратора:

```bash
docker compose run --rm web python manage.py createsuperuser
```

## Структура проекта

```
apps/
  accounts/        # кастомная модель User
  organizations/   # Organization, Tariff
config/            # settings, urls, celery
static/
templates/
```
