import requests
import asyncio
import schedule
import time
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "bot-token"
SUBSCRIBERS = set()
SENT_STORIES = set()  # чтобы не слать дубли


# Получение последних новостей Hacker News
def get_latest_stories(limit=3):
    url = "https://hacker-news.firebaseio.com/v0/newstories.json"
    ids = requests.get(url).json()[:limit]
    stories = []
    for story_id in ids:
        item_url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
        data = requests.get(item_url).json()
        if data and "title" in data and "url" in data:
            stories.append((data["title"], data["url"], story_id))
    return stories


# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    SUBSCRIBERS.add(chat_id)
    await update.message.reply_text("✅ Ты подписан на новые новости Hacker News!")


# Рассылка новостей подписчикам
async def send_updates(app):
    stories = get_latest_stories(limit=5)
    for title, url, story_id in stories:
        if story_id not in SENT_STORIES:
            SENT_STORIES.add(story_id)
            for chat_id in SUBSCRIBERS:
                try:
                    await app.bot.send_message(chat_id, f"📰 {title}\n🔗 {url}")
                except Exception as e:
                    print(f"Ошибка при отправке: {e}")


# Запуск бота
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    # Планировщик авторассылки
    async def scheduler():
        while True:
            await send_updates(app)
            await asyncio.sleep(300)  # каждые 5 минут

    loop = asyncio.get_event_loop()
    loop.create_task(scheduler())

    print("🤖 Бот запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()
