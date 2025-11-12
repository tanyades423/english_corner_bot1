# menus.py
# menus.py
from telegram import ReplyKeyboardMarkup

def main_menu_markup():
    return ReplyKeyboardMarkup([
        ["📘 Простой тест (12 вопросов)", "📚 Полный тест (70 вопросов)"],
        ["🔔 Напомнить результат", "📄 Скачать PDF"],
        ["💼 Курсы и оплата", "👤 Профиль"],
        ["🔄 Сбросить результаты"]  # Новая кнопка - ОДНА строка в списке
    ], resize_keyboard=True)

def courses_inline_markup(courses):
    buttons = []
    for c in courses:
        if not c.get("active", True):
            continue
        text = f"{c['title']} — {c['price']} {c['currency']}"
        buttons.append([InlineKeyboardButton(text, callback_data=f"buy:{c['id']}")])
    if not buttons:
        buttons = [[InlineKeyboardButton("OK", callback_data="courses_empty")]]
    return InlineKeyboardMarkup(buttons)
