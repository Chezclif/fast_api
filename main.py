from fastapi import FastAPI, HTTPException
from models import TaskCreate, TaskResponse

app = FastAPI(
    title="Task Manager API",
    description="RESTful API для управления задачами. Поддерживает создание и получение задач через in-memory хранилище.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    openapi_tags=[
        {
            "name": "Tasks",
            "description": "Операции с задачами (создание, получение, управление)"
        }
    ]
)

# In-memory storage for tasks (list of dicts)
# В production следует использовать реальную БД (PostgreSQL, MongoDB, и т.д.)
tasks = []


@app.post(
    "/tasks",
    response_model=TaskResponse,
    status_code=201,
    tags=["Tasks"],
    summary="Создать новую задачу",
    responses={
        201: {
            "description": "Задача успешно создана",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "title": "Купить продукты",
                        "description": "Молоко, хлеб, яйца",
                        "priority": 3
                    }
                }
            }
        }
    }
)
def create_task(task: TaskCreate):
    """
    Создает новую задачу в системе.
    
    Эндпоинт принимает объект задачи с обязательными полями `title` и `priority`,
    а также опциональным полем `description`. ID генерируется автоматически.
    
    **Параметры:**
    - `title` (str): Название задачи (3-100 символов, обязательно)
    - `description` (str, опционально): Описание задачи
    - `priority` (int): Приоритет от 1 (низкий) до 5 (высокий, обязательно)
    
    **Возвращает:**
    - Созданный объект TaskResponse с сгенерированным ID
    
    **Статусы:**
    - 201: Задача успешно создана
    - 422: Ошибка валидации входных данных
    """
    # Имитация auto-increment ID (как в реальной БД)
    new_id = len(tasks) + 1
    
    # Создаем новую задачу в виде словаря с данными от пользователя
    new_task = {
        "id": new_id,
        "title": task.title,
        "description": task.description,
        "priority": task.priority
    }
    
    # Сохраняем задачу в памяти (заглушка вместо записи в БД)
    tasks.append(new_task)
    
    # Возвращаем созданную задачу (FastAPI автоматически сериализует через TaskResponse)
    return new_task


@app.get(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    tags=["Tasks"],
    summary="Получить задачу по ID",
    responses={
        200: {
            "description": "Задача успешно найдена и возвращена",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "title": "Купить продукты",
                        "description": "Молоко, хлеб, яйца",
                        "priority": 3
                    }
                }
            }
        },
        404: {
            "description": "Задача не найдена",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Task not found"
                    }
                }
            }
        }
    }
)
def get_task(task_id: int):
    """
    Получает задачу по её уникальному идентификатору.
    
    Поиск осуществляется в памяти (in-memory хранилище). Если задача с указанным ID
    не существует, возвращается ошибка 404.
    
    **Параметры пути:**
    - `task_id` (int): Уникальный идентификатор задачи (обязательно)
    
    **Возвращает:**
    - TaskResponse: Объект найденной задачи
    
    **Статусы:**
    - 200: Задача найдена и успешно возвращена
    - 404: Задача с указанным ID не существует
    """
    # Поиск задачи в памяти (O(n) операция, в production нужна индексация)
    for task in tasks:
        if task["id"] == task_id:
            # Задача найдена, возвращаем её (автоматическая сериализация через TaskResponse)
            return task
    
    # Задача не найдена - возвращаем HTTP 404 с описанием ошибки
    # Клиент получит JSON: {"detail": "Task not found"}
    raise HTTPException(status_code=404, detail="Task not found")