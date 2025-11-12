import sqlite3

DB_FILE = "bot.db"

# ======================
# Инициализация базы
# ======================
def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS access (
            user_id INTEGER,
            course_id TEXT,
            PRIMARY KEY (user_id, course_id)
        )
    """)
    conn.commit()
    conn.close()

# ======================
# Проверка доступа
# ======================
def user_has_access(user_id: int, course_id: str) -> bool:
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM access WHERE user_id = ? AND course_id = ?", (user_id, course_id))
    result = cursor.fetchone()
    conn.close()
    return result is not None

# ======================
# Выдача доступа
# ======================
def give_access(user_id: int, course_id: str):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO access (user_id, course_id) VALUES (?, ?)", (user_id, course_id))
    conn.commit()
    conn.close()
def reset_user_results(user_id: int):
    """Удаляет все результаты и доступы пользователя"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM access WHERE user_id = ?", (user_id,))
    # Если у вас есть таблица с результатами тестов, добавьте здесь:
    # cursor.execute("DELETE FROM test_results WHERE user_id = ?", (user_id,))
    conn.commit()
    conn.close()
# db.py - добавьте в конец файла:

