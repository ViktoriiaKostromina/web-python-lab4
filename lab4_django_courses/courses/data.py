COURSES = [
    {
        "id": 1,
        "title": "Основи Python",
        "description": "Базові конструкції мови Python, функції, списки та прості програми.",
        "teacher": "Іван Петренко",
        "hours": 36,
        "level": "beginner",
        "tags": ["python", "programming", "basics"],
    },
    {
        "id": 2,
        "title": "Веброзробка з Django",
        "description": "Маршрутизація, представлення, шаблони та статичні файли у Django.",
        "teacher": "Олена Шевченко",
        "hours": 40,
        "level": "middle",
        "tags": ["django", "web", "templates"],
    },
    {
        "id": 3,
        "title": "HTML та CSS",
        "description": "Структура HTML-сторінок, стилізація, таблиці, картки та навігація.",
        "teacher": "Андрій Коваленко",
        "hours": 28,
        "level": "beginner",
        "tags": ["html", "css", "frontend"],
    },
    {
        "id": 4,
        "title": "Основи вебзастосунків",
        "description": "Принципи роботи HTTP, запити, відповіді, URL-маршрути та серверні шаблони.",
        "teacher": "Наталія Бондар",
        "hours": 32,
        "level": "beginner",
        "tags": ["web", "http", "routing"],
    },
]

USERS = [
    {
        "id": 1,
        "username": "admin",
        "full_name": "Адміністратор",
        "role": "admin",
    },
    {
        "id": 2,
        "username": "student",
        "full_name": "Вікторія Костроміна",
        "role": "user",
    },
    {
        "id": 3,
        "username": "guest",
        "full_name": "Олег Мельник",
        "role": "user",
    },
]

ENROLLMENTS = [
    {
        "id": 1,
        "user_id": 2,
        "course_id": 1,
        "enrolled_at": "2026-01-10 09:00",
    },
    {
        "id": 2,
        "user_id": 2,
        "course_id": 2,
        "enrolled_at": "2026-01-12 10:30",
    },
    {
        "id": 3,
        "user_id": 3,
        "course_id": 3,
        "enrolled_at": "2026-01-15 11:00",
    },
]
