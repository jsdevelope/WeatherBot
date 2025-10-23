from dotenv import load_dotenv
import os

load_dotenv()

open_weather_token = os.getenv("TOKEN_BOT")
tg_bot_token = os.getenv("TOKEN_WEATHER")