import requests
import datetime
import asyncio
from config import tg_bot_token, open_weather_token
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.utils import executor

weather_translations = {
    "en": {
        "Clear": "Clear sky 🌣",
        "Rain": "Rain ⛆",
        "Drizzle": "Drizzle Rain 🌧",
        "Thunderstorm": "Thunderstorm ⛈",
        "Snow": "Snow 🌨",
        "Mist": "Mist 🌫",
        "Clouds": "Clouds ☁"
    },
    "ru": {
        "Clear": "Ясно 🌣",
        "Rain": "Дождь ⛆",
        "Drizzle": "Мелкий дождь 🌧",
        "Thunderstorm": "Гроза ⛈",
        "Snow": "Снег 🌨",
        "Mist": "Туман 🌫",
        "Clouds": "Облачно ☁"
    },
    "ua": {
        "Clear": "Ясно 🌣",
        "Rain": "Дощ ⛆",
        "Drizzle": "Мріяка 🌧",
        "Thunderstorm": "Гроза ⛈",
        "Snow": "Сніг 🌨",
        "Mist": "Туман 🌫",
        "Clouds": "Хмарно ☁"
    }
}

user_language = {}

def get_weather(lang, city, open_weather_token):
    try:
        r = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={open_weather_token}&units=metric&lang={lang}"
        )
        data = r.json()

        city = data["name"]
        cur_temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        sunrise_timestamp = datetime.datetime.fromtimestamp(data["sys"]["sunrise"])
        sunset_timestamp = datetime.datetime.fromtimestamp(data["sys"]["sunset"])
        wind_speed = data["wind"]["speed"]
        wind_deg = data["wind"]["deg"]
        cur_clouds = data["clouds"]["all"]
        weather_description = data["weather"][0]["main"]

        return city, cur_temp, humidity, pressure, sunrise_timestamp, sunset_timestamp, wind_speed, wind_deg, cur_clouds, weather_description

    except Exception as ex:
        print(f"Error: {ex}")
        print("Correct your City name")
        return None


bot = Bot(token=tg_bot_token)
dp = Dispatcher()

@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Hello! I'm a weather telegram bot. Just type a city and language code like 'London en' or 'Berlin ua' or 'Dubai ru' / Привіт! я телеграм погода бот. Просто напиши мені місто і мову на якій ти спілкуєшся по типу 'London en' or 'Berlin ua' or 'Dubai ru'.")

@dp.message()
async def weather_handler(message: Message) -> None:
    try:
        city, lang = message.text.split(" ", 1)
        lang = lang.strip().lower()
    except ValueError:
        await message.answer("Please provide the city and language code in the format 'City language'. Example: 'London en'.")
        return

    if lang not in weather_translations:
        await message.answer("Sorry, I don't support this language. Available options: en, ru, ua.")
        return

    weather_data = get_weather(lang, city, open_weather_token)

    if weather_data:
        city, cur_temp, humidity, pressure, sunrise_timestamp, sunset_timestamp, wind_speed, wind_deg, cur_clouds, weather_description = weather_data

        translated_weather = weather_translations.get(lang, {}).get(weather_description, "Check outside 👀")

        now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        response = f"*******{now}*******\n"
        response += f"\U0001F3D9{'The weather right now in' if lang == 'en' else 'Сейчас погода в' if lang == 'ru' else 'Зараз погода в'}: {city}\n"
        response += f"\U0001F321{'Temperature' if lang == 'en' else 'Температура'}: {cur_temp}°C {translated_weather}\n"
        response += f"\U0001F4A7{'Humidity' if lang == 'en' else 'Влажность' if lang == 'ru' else 'Вологість'}: {humidity}%\n"
        response += f"{'Pressure' if lang == 'en' else 'Давление' if lang == 'ru' else 'Тиск'}: {pressure}mmHg\n"
        response += f"\U0001F304{'Sunrise' if lang == 'en' else 'Рассвет' if lang == 'ru' else 'Світанок'}: {sunrise_timestamp.isoformat()}\n"
        response += f"\U0001F307{'Sunset' if lang == 'en' else 'Закат'}: {sunset_timestamp.isoformat()}\n"
        response += f"💨{'Wind speed' if lang == 'en' else 'Скорость ветра' if lang == 'ru' else 'Швидкість вітра'}: {wind_speed}m/s\n"
        response += f"☈{'Wind direction' if lang == 'en' else 'Направление ветра' if lang == 'ru' else 'Напрямок вітра'}: {wind_deg}°\n"
        response += f"⛅{'Cloud cover' if lang == 'en' else 'Облачность' if lang == 'ru' else 'Хмарність'}: {cur_clouds}%\n"

        await message.answer(response)
    else:
        await message.answer("Sorry, I couldn't retrieve weather data. Please check the city name or try again later.")

async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
