# CurrencyBot

Telegram-бот курсов валют на `pyTelegramBotAPI`.

## Возможности

- получение актуальных курсов через ExchangeRate API
- список популярных валют к рублю
- курс одной валюты
- конвертация суммы между валютами

## Команды

- `/start` — приветствие и меню
- `/help` — справка
- `/rates` — популярные курсы к RUB
- `/rate USD` — курс выбранной валюты
- `/convert 100 USD RUB` — конвертация

Также можно писать без команды: `USD`, `100 EUR`, `100 EUR USD`.

## Запуск

1. Укажите токен бота в `.config/settings.json`
2. Установите зависимости:

```bash
pip install -r requirements.txt
```

3. Запустите бота из каталога проекта:

```bash
python main.py
```

## Конфиг

`.config/settings.json`:

```json
{
  "token": "TELEGRAM_BOT_TOKEN",
  "api_url": "https://open.er-api.com/v6/latest/{base}"
}
```
