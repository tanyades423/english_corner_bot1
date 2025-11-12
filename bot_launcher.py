import subprocess
import os
import time
from datetime import datetime

# Логируем запуск
print(f"[{datetime.now()}] Запускаем бота...")

# Определяем путь к вашему основному файлу с ботом
bot_script_path = "/home/your_username/my_telegram_bot/main.py"

# Запускаем бота как фоновый процесс
# nohup и & гарантируют, что процесс продолжит работу после завершения скрипта-родителя
process = subprocess.Popen(
    f"nohup python {bot_script_path} > /home/tatty/bot_log.txt 2>&1 &",
    shell=True,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

# Даем процессу время на запуск
time.sleep(10)

# Проверяем, запустился ли процесс
stdout, stderr = process.communicate()
if process.returncode == 0:
    print(f"[{datetime.now()}] Бот успешно запущен в фоне.")
else:
    print(f"[{datetime.now()}] Произошла ошибка: {stderr.decode()}")