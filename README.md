# Telegram Analyzer

Простой инструмент для анализа активности в Telegram-группах или супергруппах за последние 7 дней.

Скрипт собирает сообщения из чата, группирует их по дням и обсуждениям (threads), и создаёт удобный JSON-отчёт со статистикой.

---

## 🚀 Возможности

✅ Анализ сообщений за последнюю неделю  
✅ Группировка по темам и дням  
✅ Подсчёт количества сообщений и участников в каждой теме  
✅ Автоматическое создание `report.json`  
✅ Конфигурация через `.env`

---

## ⚙️ Установка

1. Клонируйте репозиторий:

git clone https://github.com/your-username/tg-analyzer.git
cd tg-analyzer

2. Установите зависимости:

pip install -r requirements.txt

3. Создайте файл .env, используя шаблон:

cp .env.example .env

4. Укажите в .env свои данные:

API_ID=123456
API_HASH=your_api_hash_here
GROUP_LINK=https://t.me/your_group_link
TIMEZONE=Asia/Tashkent

5. Запуск

python main.py


Примечание:

Во время первого запуска скрипт попросит:

ваш номер телефона,

код подтверждения из Telegram.

После входа появится сообщение вроде:

Отчёт создан: report.json
Пример результата (report.json)

{
  "timezone": "Asia/Tashkent",
  "days": [
    {
      "date": "2025-10-16",
      "threads": [
        {
          "topic": "Коротко о нас, и о том чем мы занимаемся",
          "messages": 2,
          "users": 1
        },
        {
          "topic": "Thread 5",
          "messages": 1,
          "users": 1
        }
      ]
    }
  ]
}