# handlers.py
import os
from telegram import Update, LabeledPrice, InputFile
from telegram.ext import ContextTypes, CallbackQueryHandler
from config import PAYMENT_PROVIDER_TOKEN
from tests import get_test_by_mode, make_result_record
from states import user_state, user_results, user_purchases, user_access
from menus import main_menu_markup, courses_inline_markup
from courses import courses
from utils import is_admin, format_course_list
from pdf_report import make_pdf_report

# ---- /start ----
async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Выбери действие:",
        reply_markup=main_menu_markup()
    )

# ---- Главная обработка текстовых сообщений (меню и ответы) ----
async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id
    text = update.message.text

    # Сначала проверяем команды меню (даже если идет тест)
    if text == "🔄 Сбросить результаты":
        return await reset_results(update, context)

    # Если нет активного теста — реагируем на меню
    if user_id not in user_state:
        if text == "📘 Простой тест (12 вопросов)":
            return await start_test(update, context, "simple")
        if text == "📚 Полный тест (70 вопросов)":
            return await start_test(update, context, "full")
        if text == "🔔 Напомнить результат":
            return await remind_result(update, context)
        if text == "📄 Скачать PDF":
            return await send_pdf(update, context)
        if text == "💼 Курсы и оплата":
            return await show_courses(update, context)
        if text == "👤 Профиль":
            return await show_profile(update, context)
        return await update.message.reply_text("Выбери пункт меню:", reply_markup=main_menu_markup())

    # Идёт тест — обрабатываем ответ
    state = user_state[user_id]
    mode = state["mode"]
    test = get_test_by_mode(mode)
    idx = state["index"]
    if idx >= len(test):
        # защита
        await update.message.reply_text("Тест уже завершён.", reply_markup=main_menu_markup())
        user_state.pop(user_id, None)
        return

    q = test[idx]
    text_lower = text.strip().lower()
    correct = q["correct"]
    ok = False

    if q["type"] in ["choose", "image"]:
        if text.strip() == correct:
            ok = True
    elif q["type"] == "error":
        if correct.lower() in text_lower:
            ok = True

    if ok:
        state["score"] += 1
        await update.message.reply_text("✅ Верно!")
    else:
        await update.message.reply_text(f"❌ Неверно.\nПравильно: {correct}")

    # адаптивность простая
    state["difficulty"] += 1 if ok else -1
    if state["difficulty"] < 1:
        state["difficulty"] = 1

    state["index"] += 1

    # следующий вопрос или результат
    if state["index"] >= len(test):
        # запишем результат
        rec = make_result_record(user_id, state["score"], len(test), mode)
        user_results[user_id] = rec
        # очистим state
        user_state.pop(user_id, None)
        await update.message.reply_text(
            f"🎉 Тест завершён!\n\nТвой результат: {rec['score']}/{rec['total']}\n"
            f"Уровень: {rec['level']}\n\nСовет: {rec['advice']}",
            reply_markup=main_menu_markup()
        )
    else:
        # задаём следующий вопрос
        await ask_question_by_state(update, context, user_id, test)

# ---- старт теста ----
async def start_test(update: Update, context: ContextTypes.DEFAULT_TYPE, mode: str):
    user_id = update.effective_chat.id
    user_state[user_id] = {"mode": mode, "index": 0, "score": 0, "difficulty": 1}
    await update.message.reply_text("Начинаем тест!", reply_markup=None)
    test = get_test_by_mode(mode)
    await ask_question_by_state(update, context, user_id, test)

async def ask_question_by_state(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id: int, test):
    state = user_state[user_id]
    idx = state["index"]
    q = test[idx]

    if q["type"] == "choose":
        # отправляем варианты как reply-клавиатуру
        from telegram import ReplyKeyboardMarkup
        keyboard = ReplyKeyboardMarkup([[opt] for opt in q["options"]], resize_keyboard=True)
        await context.bot.send_message(chat_id=user_id, text=f"❓ {q['question']}", reply_markup=keyboard)
    elif q["type"] == "error":
        await context.bot.send_message(chat_id=user_id, text=f"❓ {q['question']}\n\nНапиши правильный вариант.")
    elif q["type"] == "image":
        from telegram import ReplyKeyboardMarkup
        keyboard = ReplyKeyboardMarkup([[opt] for opt in q["options"]], resize_keyboard=True)
        # открыт файл изображения
        if os.path.exists(q["image"]):
            with open(q["image"], "rb") as f:
                await context.bot.send_photo(chat_id=user_id, photo=f, caption=q["question"], reply_markup=keyboard)
        else:
            await context.bot.send_message(chat_id=user_id, text=f"(Изображение не найдено) ❓ {q['question']}", reply_markup=keyboard)

# ---- курсы ----
async def show_courses(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id
    active = [c for c in courses if c.get("active", True)]
    if not active:
        await update.message.reply_text("Доступных курсов еще нет, но coming soon!", reply_markup=main_menu_markup())
        return
    text = "Выбери курс 👇\n\n" + format_course_list(active)
    await update.message.reply_text(text, reply_markup=courses_inline_markup(courses))

# ---- callback для оплаты ----
async def callback_query_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data or ""
    if data.startswith("buy:"):
        course_id = data.split(":",1)[1]
        # Найти курс
        course = next((c for c in courses if c["id"] == course_id and c.get("active", True)), None)
        if not course:
            await query.edit_message_text("Курс не найден или недоступен.", reply_markup=None)
            return
        # отправляем invoice (цена в копейках)
        prices = [LabeledPrice(label=course["title"], amount=int(course["price"]) * 100)]
        # send_invoice требует chat_id и provider token
        await context.bot.send_invoice(
            chat_id=update.effective_chat.id,
            title=course["title"],
            description=course["description"],
            payload=course["id"],
            provider_token=PAYMENT_PROVIDER_TOKEN,
            currency=course["currency"],
            prices=prices,
            start_parameter=f"course-{course['id']}"
        )
    elif data == "courses_empty":
        await query.edit_message_text("Доступных курсов еще нет, но coming soon!")
    else:
        await query.edit_message_text("Неизвестное действие.")

# ---- precheckout ----
from telegram import PreCheckoutQuery
async def precheckout_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query: PreCheckoutQuery = update.pre_checkout_query
    # Всегда отвечаем ok (можно валидировать payload)
    await query.answer(ok=True)

# ---- успешная оплата ----
async def successful_payment_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    user_id = msg.chat.id
    payment = msg.successful_payment
    payload = payment.invoice_payload  # course_id
    # сохраняем факт покупки
    user_purchases.setdefault(user_id, []).append(payload)
    # НЕ выдаём доступ автоматически, только фиксируем покупку
    await msg.reply_text("Thanks a bunch! Оплата прошла успешно ✅", reply_markup=main_menu_markup())

# ---- напомнить результат ----
async def remind_result(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id
    rec = user_results.get(user_id)
    if not rec:
        await update.message.reply_text("Вы ещё не проходили тест 😊", reply_markup=main_menu_markup())
        return
    await update.message.reply_text(
        f"📌 Последний результат:\n\nБаллы: {rec['score']}/{rec['total']}\n"
        f"Уровень: {rec['level']}\nСовет: {rec['advice']}",
        reply_markup=main_menu_markup()
    )

# ---- профиль ----
async def show_profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id
    rec = user_results.get(user_id)
    purchases = user_purchases.get(user_id, [])
    access = user_access.get(user_id, [])
    text = f"Профиль:\n\nПокупки: {', '.join(purchases) if purchases else '—'}\nДоступы: {', '.join(access) if access else '—'}\n"
    if rec:
        text += f"\nПоследний результат: {rec['score']}/{rec['total']} — {rec['level']}\n"
        text += f"Совет: {rec['advice']}\n"
    await update.message.reply_text(text, reply_markup=main_menu_markup())

# ---- отправка PDF ----
async def send_pdf(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_id = update.effective_chat.id
    rec = user_results.get(user_id)
    if not rec:
        await update.message.reply_text("У вас ещё нет результата для PDF.", reply_markup=main_menu_markup())
        return
    filename = make_pdf_report(user.username or str(user_id), rec)
    try:
        with open(filename, "rb") as f:
            await context.bot.send_document(chat_id=user_id, document=InputFile(f, filename=os.path.basename(filename)))
    finally:
        try:
            os.remove(filename)
        except Exception:
            pass

# ---- сброс результатов ----
async def reset_results(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id
    
    # Удаляем из памяти
    user_state.pop(user_id, None)
    user_results.pop(user_id, None)
    user_access.pop(user_id, None)  # если используете словарь access
    
    # Удаляем из базы данных
    from db import reset_user_results
    reset_user_results(user_id)
    
    await update.message.reply_text(
        "✅ Все результаты и доступы сброшены!\n\nВы можете начать новый тест.",
        reply_markup=main_menu_markup()
    )

# ---- админ: выдать доступ ----
async def give_access_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id
    if not is_admin(user_id):
        await update.message.reply_text("Команда доступна только админам.")
        return
    # Ожидаем: /give_access <user_id> <course_id>
    parts = update.message.text.split()
    if len(parts) != 3:
        await update.message.reply_text("Использование: /give_access <user_id> <course_id>\nПример: /give_access 123456789 a1_start")
        return
    target_id = int(parts[1])
    course_id = parts[2]
    # сохранить доступ
    user_access.setdefault(target_id, []).append(course_id)
    await update.message.reply_text(f"Доступ к курсу \"{course_id}\" успешно выдан ✅")
    # опционально уведомить пользователя
    try:
        await context.bot.send_message(chat_id=target_id, text=f"Вам выдан доступ к курсу: {course_id} ✅")
    except Exception:
        pass