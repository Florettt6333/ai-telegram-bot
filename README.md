AI Telegram Bot на базе LLM

Телеграм-бот с интеграцией LLM (Groq / LLaMA 3.3). Отвечает на вопросы в роли бизнес-ассистента.

## Стек
- Python 3.10+
- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot)
- [Groq API](https://console.groq.com) (LLaMA 3.3)

## Запуск

1. Установи зависимости:
```bash
pip install python-telegram-bot groq
```

2. Вставь свои ключи в `bot.py`:
```python
TELEGRAM_TOKEN = "твой токен от @BotFather"
GROQ_API_KEY = "твой ключ от console.groq.com"
```

3. Запусти:
```bash
python bot.py
```

## Возможности
- Отвечает на любые вопросы через LLaMA 3.3
- Системный промпт настраивает роль и стиль ответов
- Легко адаптируется под любую задачу (HR, клиентский сервис, FAQ и др.)
