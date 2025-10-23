from pprint import pprint
import requests
import datetime
from language import lang
from config import open_weather_token

def get_weather(lang, city, open_weather_token) :

    try:
        r = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={open_weather_token}&units=metric&lang={lang}"
        )
        data = r.json()
        #pprint(data)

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

        return  city, cur_temp, humidity, pressure, sunrise_timestamp, sunset_timestamp, wind_speed, wind_deg, cur_clouds, weather_description



    except Exception as ex:
        print(f"Error: {ex}")
        print("Correct your City name")
        return None

def main():
    lang = input("Choose your language (en, ru, ua): ").strip().lower()

    weather_translations = {
        "en": {
            "Clear": "Clear sky",
            "Rain": "Rain",
            "Drizzle": "Drizzle Rain",
            "Thunderstorm": "Thunderstorm",
            "Snow": "Snow",
            "Mist": "Mist",
            "Clouds": "Clouds"
        },
        "ru": {
            "Clear": "Ясно",
            "Rain": "Дождь",
            "Drizzle": "Мелкий дождь",
            "Thunderstorm": "Гроза",
            "Snow": "Снег",
            "Mist": "Туман",
            "Clouds": "Облачно"
        },
        "ua": {
            "Clear": "Ясно",
            "Rain": "Дощ",
            "Drizzle": "Мряка",
            "Thunderstorm": "Гроза",
            "Snow": "Сніг",
            "Mist": "Туман",
            "Clouds": "Хмарно"
        }
    }

    if lang == "en":
        city = input("Enter City Name: ")


    elif lang == "ru":
        city = input("Напишите название города: ")

    elif lang == "ua":
        city = input("Напишить назву міста: ")

    else:
        print("Unsupported language")
        return

    weather_data = get_weather(lang, city, open_weather_token)

    if weather_data:
         city, cur_temp, humidity, pressure, sunrise_timestamp, sunset_timestamp, wind_speed, wind_deg, cur_clouds,  translated_weather = weather_data

    if not weather_data:
        return

    city, cur_temp, humidity, pressure, sunrise_timestamp, sunset_timestamp, wind_speed, wind_deg, cur_clouds, weather_description = weather_data

    translated_weather = weather_translations.get(lang, {}).get(weather_description, "Подивись у вікно 👀")

    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    if lang == "en":
        print(f"*******{now}*******\n"
              f"The weather right now in: {city}\n Temperatur: {cur_temp}C° {translated_weather}\n"
              f"Humidity: {humidity}%\n"
              f"Pressure: {pressure}mmHg\n"
              f"Sunrise: {sunrise_timestamp.isoformat()}\n"
              f"Sunset: {sunset_timestamp.isoformat()}\n"
              f"Wind speed: {wind_speed}m/s\n"
              f"Wind deg: {wind_deg}°\n"
              f"Clouds: {cur_clouds}%\n")

    elif lang == "ru":
        print(f"*******{now}*******\n"
              f"Сейчас погода в: {city}\n Температура: {cur_temp}C° {translated_weather}\n"
              f"Влажность: {humidity}%\n"
              f"Давление: {pressure}мм.рт.ст\n"
              f"Рассвет: {sunrise_timestamp.isoformat()}\n"
              f"Закат: {sunset_timestamp.isoformat()}\n"
              f"Скорость ветра: {wind_speed}м/c\n"
              f"Направление ветра: {wind_deg}°\n"
              f"Облака: {cur_clouds}%\n")

    elif lang == "ua":
        print(f"*******{now}*******\n" 
              f"Зараз погода в: {city}\n Температура: {cur_temp}C° {translated_weather}\n"
              f"Вологість: {humidity}%\n"
              f"Тиск: {pressure}мм.рт.ст\n"
              f"Світанок: {sunrise_timestamp.isoformat()}\n"
              f"Закат: {sunset_timestamp.isoformat()}\n"
              f"Швидкість вітра: {wind_speed}м/c\n"
              f"Напрямок вітра: {wind_deg}°\n"
              f"Хмарність: {cur_clouds}%\n")


if __name__ == "__main__":
    main()

