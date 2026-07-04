
# Kittygram

Kittygram — веб-приложение для публикации информации о котах и их достижениях. Пользователи могут добавлять своих питомцев, редактировать информацию о них, просматривать достижения и работать с REST API, реализованным на Django REST Framework.

В рамках данного проекта API было расширено системой геймификации, включающей начисление опыта (XP), уровни пользователей и таблицу лидеров.

---

## Основные возможности

### Базовый функционал Kittygram

- регистрация и аутентификация пользователей (JWT);
- создание, просмотр, изменение и удаление информации о котах;
- работа с достижениями котов;
- фильтрация, поиск, сортировка и пагинация;
- автоматическая документация Swagger и ReDoc.

### Дополнительный функционал (XP)

В проект добавлена система уровней пользователей.

Доступны следующие возможности:

- просмотр собственного профиля с количеством XP и текущим уровнем;
- просмотр истории начисления опыта;
- таблица лидеров по количеству XP;
- начисление XP администратором;
- автоматическое создание профиля пользователя после регистрации;
- автоматический пересчёт уровня после изменения количества XP.

---

## Стек технологий

- Python 3
- Django
- Django REST Framework
- Djoser
- Simple JWT
- drf-spectacular
- Docker
- Docker Compose
- Gunicorn
- Nginx

---

## Запуск проекта без Docker

Клонировать репозиторий:

```bash
git clone https://github.com/otrica1a/kittygrampyanov3.git
```

Перейти в папку проекта:

```bash
cd "kittygrampyanov\kittygram_project"
```

Создать виртуальное окружение:

```bash
py -3.13 -m venv venv
```

Активировать его.

Windows:

```bash
venv\Scripts\activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

Создать файл `.env` на основе `.env.example`.

Применить миграции:

```bash
python manage.py migrate
```

Запустить сервер:

```bash
python manage.py runserver
```

После запуска приложение будет доступно по адресу:

```
http://127.0.0.1:8000/
```

---

## Запуск проекта в Docker

Создать файл окружения:

```bash
cp .env.example .env
```

Собрать контейнеры:

```bash
docker compose up --build
```

Применить миграции:

```bash
docker compose exec web python manage.py migrate
```

Создать суперпользователя:

```bash
docker compose exec web python manage.py createsuperuser
```

После запуска приложение доступно по адресу:

```
http://localhost:8000/
```

---

## Документация API

Swagger:

```
http://127.0.0.1:8000/api/docs/
```

ReDoc:

```
http://127.0.0.1:8000/api/redoc/
```

---

## Основные эндпоинты XP

| Метод | URL | Назначение |
|--------|-----|------------|
| GET | /api/profile/ | список профилей |
| GET | /api/profile/me/ | текущий профиль |
| GET | /api/history/ | история начислений |
| GET | /api/leaderboard/ | таблица лидеров |
| POST | /api/admin/xp/add/ | начисление XP (staff) |

---

## Пример получения JWT

```http
POST /auth/jwt/create/
```

```json
{
    "username": "admin",
    "password": "password"
}
```

Ответ:

```json
{
    "refresh": "...",
    "access": "..."
}
```

---

## Пример получения профиля

```http
GET /api/profile/me/
Authorization: Bearer <access_token>
```

---

## Переменные окружения

В проекте используется файл `.env`.

Пример содержимого приведён в `.env.example`.

Основные параметры:

- SECRET_KEY
- DEBUG
- ALLOWED_HOSTS

---

Проект разработан на основе учебного проекта **Kittygram** и дополнен системой геймификации пользователей (XP, уровни и лидерборд).