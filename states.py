# states.py

# Хранит текущее состояние тестирования пользователей
# Формат: {user_id: {"mode": "simple/full", "index": int, "score": int, "difficulty": int}}
user_state = {}

# Хранит результаты тестов пользователей
# Формат: {user_id: {"score": int, "total": int, "level": str, "advice": str, "mode": str, "timestamp": str}}
user_results = {}

# Хранит историю покупок пользователей
# Формат: {user_id: [course_id1, course_id2, ...]}
user_purchases = {}

# Хранит доступы пользователей к курсам (можно заменить на использование db.py)
# Формат: {user_id: [course_id1, course_id2, ...]}
user_access = {}