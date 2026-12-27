# Yatube API — REST API социальной сети

REST API социальной сети для публикации постов, комментариев и группировки
публикаций по тематическим сообществам. Проект реализован на Django +
Django REST Framework и предназначен для использования в качестве бэкенда
мобильного или веб-клиента.

## Возможности

- публикация, редактирование и удаление постов;
- комментирование постов;
- привязка постов к группам (сообществам);
- подписки на пользователей с поиском по подпискам;
- аутентификация по JWT-токенам (`djangorestframework-simplejwt`);
- пагинация списков (`LimitOffsetPagination`, параметры `limit` и `offset`);
- разграничение прав: анонимный пользователь читает, авторизованный — создаёт,
  автор — редактирует и удаляет свои объекты.

**Стек:** Python 3.9+, Django 3.2, Django REST Framework,
`djangorestframework-simplejwt`, SQLite (по умолчанию).

## Развёртывание

### 1. Клонировать репозиторий

```bash
git clone <url-репозитория>
cd api-final-yatube-new/yatube_api
```

### 2. Создать и активировать виртуальное окружение

```bash
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Применить миграции

```bash
python manage.py migrate
```

### 5. (Опционально) Создать суперпользователя

```bash
python manage.py createsuperuser
```

### 6. Запустить сервер разработки

```bash
python manage.py runserver
```

API будет доступно по адресу `http://127.0.0.1:8000/api/v1/`,
админка — `http://127.0.0.1:8000/admin/`,
документация Redoc — `http://127.0.0.1:8000/redoc/`.

## Проверка API с помощью Postman-коллекции

В директории `postman_collection/` находится файл
`API_for_yatube.postman_collection.json` — набор заранее подготовленных
запросов для проверки работы API.

### Подготовка Django-проекта

1. Убедитесь, что виртуальное окружение развёрнуто и активировано,
   зависимости установлены.
2. Перейдите в директорию `postman_collection` и запустите bash-скрипт:

   ```bash
   cd postman_collection
   bash set_up_data.sh
   ```

   Скрипт создаёт необходимые для работы коллекции объекты в базе данных.

   > ⚠️ **Внимание:** скрипт предварительно **очищает существующую базу данных**.

3. Перейдите в директорию с файлом `manage.py` и запустите тестовый сервер:

   ```bash
   cd ../yatube_api
   python manage.py runserver
   ```

### Загрузка коллекции в Postman

1. Запустите Postman.
2. В левом верхнем углу нажмите `File` → `Import`.
3. Перетащите файл `API_for_yatube.postman_collection.json` в окно
   импорта или выберите его через файловый менеджер.

### Запуск коллекции

1. В левой части окна Postman во вкладке `Collections` появится
   импортированная коллекция. Наведите на неё, нажмите на три точки
   напротив названия и выберите `Run collection`.
2. В правом меню включите функцию `Persist responses for a session` —
   это даст возможность посмотреть ответы API после запуска коллекции.
3. Нажмите кнопку `Run <название коллекции>`.
4. В центре экрана отобразится результат запуска коллекции и тестов.
   Провалившиеся тесты можно отфильтровать, перейдя во вкладку `Failed`.
   Для просмотра деталей выполненного запроса и полученного ответа
   нажмите на тест.

> ⚠️ **Перед повторным запуском коллекции** следует повторно запустить
> bash-скрипт `set_up_data.sh` — он очистит базу и создаст заново
> необходимые фикстуры.

> ℹ️ Очистка базы данных от тестовых постов и комментариев в случае
> падения тестов не гарантирована.

### Ограничения бесплатной версии Postman

В бесплатной версии Postman есть техническое ограничение: коллекцию
можно беспрепятственно запускать **25 раз в месяц**. После исчерпания
лимита Postman продолжит запускать коллекции, но запуск иногда будет
блокироваться на 30 секунд (иногда дважды подряд) с предложением
приобрести платную версию.

Для отправки отдельных запросов никаких ограничений нет.

## Аутентификация (JWT)

Получение токена:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/jwt/create/ \
  -H "Content-Type: application/json" \
  -d '{"username": "<username>", "password": "<password>"}'
```

Ответ `200 OK`:

```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

Далее access-токен передаётся в заголовке:

```
Authorization: Bearer <access_token>
```

Обновление токена:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/jwt/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh": "<refresh_token>"}'
```

Проверка токена:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/jwt/verify/ \
  -H "Content-Type: application/json" \
  -d '{"token": "<access_token>"}'
```

## Эндпоинты API

| Метод | URL | Доступ | Описание |
|-------|-----|--------|----------|
| GET | `/api/v1/posts/` | все | Список постов (пагинация `limit`/`offset`) |
| POST | `/api/v1/posts/` | авторизованные | Создать пост |
| GET | `/api/v1/posts/{id}/` | все | Пост по id |
| PUT / PATCH | `/api/v1/posts/{id}/` | автор | Редактировать пост |
| DELETE | `/api/v1/posts/{id}/` | автор | Удалить пост |
| GET | `/api/v1/posts/{post_id}/comments/` | все | Комментарии поста |
| POST | `/api/v1/posts/{post_id}/comments/` | авторизованные | Добавить комментарий |
| GET | `/api/v1/posts/{post_id}/comments/{id}/` | все | Комментарий по id |
| PUT / PATCH | `/api/v1/posts/{post_id}/comments/{id}/` | автор | Редактировать комментарий |
| DELETE | `/api/v1/posts/{post_id}/comments/{id}/` | автор | Удалить комментарий |
| GET | `/api/v1/groups/` | все | Список групп |
| GET | `/api/v1/groups/{id}/` | все | Сообщество по id |
| GET | `/api/v1/follow/` | авторизованные | Подписки пользователя (поиск по `search`) |
| POST | `/api/v1/follow/` | авторизованные | Подписаться на пользователя |
| POST | `/api/v1/jwt/create/` | — | Получить JWT |
| POST | `/api/v1/jwt/refresh/` | — | Обновить JWT |
| POST | `/api/v1/jwt/verify/` | — | Проверить JWT |

## Примеры запросов и ответов

### Получить список постов

```bash
curl http://127.0.0.1:8000/api/v1/posts/
```

Ответ `200 OK` (с пагинацией):

```json
{
  "count": 123,
  "next": "http://127.0.0.1:8000/api/v1/posts/?limit=10&offset=10",
  "previous": null,
  "results": [
    {
      "id": 1,
      "author": "username",
      "text": "Первый пост",
      "pub_date": "2024-01-15T12:00:00Z",
      "image": null,
      "group": 1
    }
  ]
}
```

Пагинация через параметры `limit` и `offset`:

```bash
curl "http://127.0.0.1:8000/api/v1/posts/?limit=10&offset=0"
```

- `limit` — количество публикаций на страницу (по умолчанию `PAGE_SIZE` — 10);
- `offset` — номер записи, с которой начинать выдачу (нумерация с 0).

### Создать пост

```bash
curl -X POST http://127.0.0.1:8000/api/v1/posts/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"text": "Новый пост", "group": 1}'
```

Ответ `201 Created`:

```json
{
  "id": 2,
  "author": "username",
  "text": "Новый пост",
  "pub_date": "2024-01-15T12:05:00Z",
  "image": null,
  "group": 1
}
```

### Добавить комментарий

```bash
curl -X POST http://127.0.0.1:8000/api/v1/posts/1/comments/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"text": "Отличный пост!"}'
```

Ответ `201 Created`:

```json
{
  "id": 1,
  "author": "username",
  "text": "Отличный пост!",
  "created": "2024-01-15T12:10:00Z",
  "post": 1
}
```

### Получить список групп

```bash
curl http://127.0.0.1:8000/api/v1/groups/
```

Ответ `200 OK`:

```json
[
  {
    "id": 1,
    "title": "Python",
    "description": "Всё о Python",
    "slug": "python"
  }
]
```

### Получить сообщество по id

```bash
curl http://127.0.0.1:8000/api/v1/groups/1/
```

Ответ `200 OK`:

```json
{
  "id": 1,
  "title": "Python",
  "description": "Всё о Python",
  "slug": "python"
}
```

### Получить подписки пользователя

```bash
curl http://127.0.0.1:8000/api/v1/follow/ \
  -H "Authorization: Bearer <access_token>"
```

Ответ `200 OK`:

```json
[
  {
    "user": "username",
    "following": "friend"
  }
]
```

Поиск по подпискам:

```bash
curl "http://127.0.0.1:8000/api/v1/follow/?search=friend" \
  -H "Authorization: Bearer <access_token>"
```

### Подписаться на пользователя

```bash
curl -X POST http://127.0.0.1:8000/api/v1/follow/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"following": "friend"}'
```

Ответ `201 Created`:

```json
{
  "user": "username",
  "following": "friend"
}
```

### Попытка подписаться на самого себя

```bash
curl -X POST http://127.0.0.1:8000/api/v1/follow/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"following": "username"}'
```

Ответ `400 Bad Request`:

```json
{
  "following": ["Нельзя подписаться на самого себя."]
}
```

### Анонимный запрос к подпискам

```bash
curl http://127.0.0.1:8000/api/v1/follow/
```

Ответ `401 Unauthorized`:

```json
{
  "detail": "Authentication credentials were not provided."
}
```

### Ошибка валидации

```bash
curl -X POST http://127.0.0.1:8000/api/v1/posts/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"text": ""}'
```

Ответ `400 Bad Request`:

```json
{
  "text": ["This field may not be blank."]
}
```

### Ошибка авторизации

```bash
curl -X POST http://127.0.0.1:8000/api/v1/posts/ \
  -H "Content-Type: application/json" \
  -d '{"text": "Новый пост"}'
```

Ответ `401 Unauthorized`:

```json
{
  "detail": "Authentication credentials were not provided."
}
```

### Ошибка доступа (чужой контент)

Попытка удалить пост другого пользователя:

```bash
curl -X DELETE http://127.0.0.1:8000/api/v1/posts/1/ \
  -H "Authorization: Bearer <access_token_другого_пользователя>"
```

Ответ `403 Forbidden`:

```json
{
  "detail": "You do not have permission to perform this action."
}
```

Аналогично `403` возвращается при попытке изменить или удалить чужой комментарий.

## Автор

**Георгий Портнов** — студент курса «Python-разработчик» Яндекс Практикума.

- GitHub: https://github.com/GeorgiiPortnov
- Email: <georgii_portnov@mail.ru>
