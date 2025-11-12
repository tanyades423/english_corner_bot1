# utils.py
from config import ADMINS

def is_admin(user_id):
    return user_id in ADMINS

def format_course_list(courses):
    lines = []
    for c in courses:
        if not c.get("active", True):
            continue
        lines.append(f"{c['title']} — {c['price']} {c['currency']}\n{c['description']}\n\n")
    return "\n".join(lines) if lines else ""
