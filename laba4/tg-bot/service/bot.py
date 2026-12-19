import re

import telebot
from telebot import types

from service.currency import CurrencyError, CurrencyService


class Bot:
    CONVERT_PATTERN = re.compile(
        r"^(\d+(?:[.,]\d+)?)\s+([A-Za-z]{3})(?:\s+(?:to|in|в|->)?\s*([A-Za-z]{3}))?$",
        re.IGNORECASE,
    )

    def __init__(self, settings):
        self.settings = settings
        self.bot = telebot.TeleBot(token=self.settings.token)
        self.currency = CurrencyService(api_url=getattr(settings, "api_url", None))
        self.awaiting_convert: set[int] = set()

    def register_handlers(self):
        self.bot.message_handler(commands=["start"])(self.handle_start)
        self.bot.message_handler(commands=["help"])(self.handle_help)
        self.bot.message_handler(commands=["rates", "курсы"])(self.handle_rates)
        self.bot.message_handler(commands=["rate", "курс"])(self.handle_rate)
        self.bot.message_handler(commands=["convert", "конвертировать"])(self.handle_convert_command)
        self.bot.message_handler(func=lambda message: True)(self.handle_text)

    def handle_start(self, message: types.Message):
        text = (
            "Привет! Я бот курсов валют.\n\n"
            "Могу показать актуальные курсы и конвертировать суммы.\n"
            "Данные берутся из открытого ExchangeRate API.\n\n"
            "Команды:\n"
            "/rates — популярные курсы к рублю\n"
            "/rate USD — курс выбранной валюты\n"
            "/convert 100 USD RUB — конвертация\n"
            "/help — справка"
        )
        self.bot.send_message(message.chat.id, text, reply_markup=self._main_keyboard())

    def handle_help(self, message: types.Message):
        text = (
            "Доступные команды:\n"
            "/rates — список популярных курсов к RUB\n"
            "/rate <CODE> — курс одной валюты, например /rate EUR\n"
            "/convert <AMOUNT> <FROM> [TO] — конвертация\n"
            "Пример: /convert 250 USD RUB\n\n"
            "Также можно писать без команды:\n"
            "• USD\n"
            "• 100 EUR\n"
            "• 100 EUR USD"
        )
        self.bot.send_message(message.chat.id, text, reply_markup=self._main_keyboard())

    def handle_rates(self, message: types.Message):
        try:
            text = self.currency.format_popular_rates()
        except CurrencyError as error:
            self.bot.reply_to(message, str(error))
            return

        self.bot.send_message(message.chat.id, text, reply_markup=self._main_keyboard())

    def handle_rate(self, message: types.Message):
        parts = (message.text or "").split(maxsplit=1)
        if len(parts) < 2:
            self.bot.reply_to(message, "Укажите код валюты. Пример: /rate USD")
            return

        self._send_single_rate(message, parts[1])

    def handle_convert_command(self, message: types.Message):
        parts = (message.text or "").split(maxsplit=1)
        if len(parts) < 2:
            self.awaiting_convert.add(message.chat.id)
            self.bot.reply_to(
                message,
                "Введите сумму и валюты в формате:\n"
                "100 USD RUB\n"
                "или просто:\n"
                "100 USD",
            )
            return

        self._send_conversion(message, parts[1])

    def handle_text(self, message: types.Message):
        text = (message.text or "").strip()
        if text == "Курсы":
            self.handle_rates(message)
            return

        if text == "Конвертер":
            self.awaiting_convert.add(message.chat.id)
            self.bot.reply_to(
                message,
                "Введите сумму и валюты:\n"
                "100 USD RUB\n"
                "или\n"
                "100 EUR",
            )
            return

        if text.upper() in CurrencyService.POPULAR_CODES or text.upper() == "RUB":
            self._send_single_rate(message, text)
            return

        if message.chat.id in self.awaiting_convert:
            self.awaiting_convert.discard(message.chat.id)
            self._send_conversion(message, text)
            return

        if self.CONVERT_PATTERN.match(text):
            self._send_conversion(message, text)
            return

        if re.fullmatch(r"[A-Za-z]{3}", text):
            self._send_single_rate(message, text)
            return

        self.bot.reply_to(
            message,
            "Не понял запрос. Используйте /help или кнопки меню.",
            reply_markup=self._main_keyboard(),
        )

    def _send_single_rate(self, message: types.Message, code: str):
        try:
            rub_rate, updated_at = self.currency.get_rub_rate(code)
            code = code.strip().upper()
            text = (
                f"1 {code} = {rub_rate:.4f} RUB\n"
                f"Обновлено: {updated_at}"
            )
        except CurrencyError as error:
            self.bot.reply_to(message, str(error))
            return

        self.bot.send_message(message.chat.id, text, reply_markup=self._main_keyboard())

    def _send_conversion(self, message: types.Message, raw: str):
        match = self.CONVERT_PATTERN.match(raw.strip())
        if match is None:
            self.bot.reply_to(
                message,
                "Неверный формат. Пример: 100 USD RUB или 100 EUR",
            )
            return

        amount = float(match.group(1).replace(",", "."))
        from_code = match.group(2)
        to_code = match.group(3) or "RUB"

        try:
            result, rate, updated_at = self.currency.convert(amount, from_code, to_code)
            from_code = from_code.upper()
            to_code = to_code.upper()
            text = (
                f"{amount:g} {from_code} = {result:.4f} {to_code}\n"
                f"Курс: 1 {from_code} = {rate:.6f} {to_code}\n"
                f"Обновлено: {updated_at}"
            )
        except CurrencyError as error:
            self.bot.reply_to(message, str(error))
            return

        self.bot.send_message(message.chat.id, text, reply_markup=self._main_keyboard())

    @staticmethod
    def _main_keyboard() -> types.ReplyKeyboardMarkup:
        keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
        keyboard.row("Курсы", "Конвертер")
        keyboard.row("USD", "EUR", "CNY")
        keyboard.row("GBP", "JPY", "TRY")
        return keyboard
