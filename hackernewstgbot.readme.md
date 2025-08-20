# 📰 Hacker News Telegram Bot

Этот бот присылает свежие новости с [Hacker News](https://news.ycombinator.com/) прямо в Telegram.  
Новости берутся через официальный API Hacker News.

---

## ✨ Функционал
- Команда `/start` — приветствие и инструкция  
- Команда `/news` — получение топ-новостей  
- Кнопки для удобного выбора новостей  
- Прямые ссылки на статьи Hacker News  

---

## ⚙️ Технологии
- Python 3.10+  
- [python-telegram-bot](https://python-telegram-bot.org/) (v20+)  
- `requests` — для работы с API Hacker News  

---

## 📦 Установка

1. Клонировать репозиторий:
   ```bash
   git clone https://github.com/username/hacker-news-bot.git
   cd hacker-news-bot
Установить зависимости:

pip install -r requirements.txt


Указать Bot Token от @BotFather
 в файле bot.py:

TOKEN = "ВАШ_ТОКЕН"


Запустить бота:

python bot.py