# ToDo API — archtool + web_fractal

Мини-проект на **archtool v2.x** + **web_fractal** + **FastAPI** + **SQLAlchemy async**.

## Структура

```
todo_app/
├── entrypoints/
│   └── run.py                       # FastAPI app + bundle()
└── app/
    ├── config.py                    # DATABASE_URL, HOST, PORT
    ├── archtool_conf/
    │   ├── custom_layers.py         # APPS, app_layers
    │   └── bundle_project.py        # bundle() — сборка DI
    ├── users/
    │   ├── interfaces.py            # UserRepoABC, UserServiceABC, UserControllerABC
    │   ├── exceptions.py            # UserNotFound, UserConflictError
    │   ├── dtos.py                  # CreateUserDTO
    │   ├── dms.py                   # UserDM
    │   ├── models.py                # User (SQLAlchemy ORM)
    │   ├── repos.py                 # UserRepo
    │   ├── services.py              # UserService
    │   └── controllers.py          # UserController
    └── todos/
        ├── interfaces.py            # TodoRepoABC, TodoServiceABC, TodoControllerABC
        ├── exceptions.py            # TodoNotFound
        ├── dtos.py                  # CreateTodoDTO
        ├── dms.py                   # TodoDM
        ├── models.py                # Todo (SQLAlchemy ORM)
        ├── repos.py                 # TodoRepo
        ├── services.py              # TodoService (зависит от UserServiceABC!)
        └── controllers.py          # TodoController
```

## Запуск

```bash
# 1. Установить зависимости
pip install -r requirements.txt

pip install aiohttp

pip install pytz

pip install furl

# 2. Запустить сервер (БД создаётся автоматически при старте)
python -m entrypoints.run
```

Swagger UI доступен по адресу: http://localhost:8000/docs

## Эндпоинты

| Метод  | URL                        | Описание                        |
|--------|----------------------------|---------------------------------|
| POST   | /users/                    | Создать пользователя            |
| GET    | /users/{id}                | Получить пользователя по ID     |
| POST   | /todos/                    | Создать задачу                  |
| GET    | /todos/?user_id=...        | Список задач пользователя       |
| PATCH  | /todos/{id}/complete       | Отметить задачу как выполненную |

## curl-примеры

```bash
# Создать пользователя
curl -X POST http://localhost:8000/users/ \
  -H "Content-Type: application/json" \
  -d '{"email": "alice@example.com", "name": "Alice"}'

# Получить пользователя (подставь реальный UUID из ответа выше)
curl http://localhost:8000/users/<USER_ID>

# Создать задачу
curl -X POST http://localhost:8000/todos/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Написать README", "user_id": "<USER_ID>"}'

# Список задач пользователя
curl "http://localhost:8000/todos/?user_id=<USER_ID>"

# Отметить задачу как выполненную
curl -X PATCH http://localhost:8000/todos/<TODO_ID>/complete
```

## Архитектурные особенности

- **DI через аннотации** — никаких `__init__` параметров, никакого ручного wiring
- **Кросс-модульная зависимость** — `TodoService` зависит от `UserServiceABC` (только интерфейс, не конкрет)
- **UnitOfWork** — каждый эндпоинт открывает свой контекст транзакции
- **Слои принудительны** — archtool проверяет граф до старта (`TopLevelLayerUsingException` при нарушении)
- **Доменные исключения** — репо/сервисы кидают `UserNotFound`, `TodoNotFound`; `HTTPException` только в контроллере
