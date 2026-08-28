import requests
import os
from twilio.rest import Client

API_KEY = os.getenv("API_KEY")
LAT_LONG = (52.939915,-73.549133)
ACCOUNT_SSID = os.getenv("ACCOUNT_SSID")
AUTH_TOKEN = os.getenv("AUTH_TOKEN")

parameters = {
    "lat": LAT_LONG[0],
    "lon": LAT_LONG[1],
    "appid": API_KEY,
    "cnt": 4,
}

response = requests.get("https://api.openweathermap.org/data/2.5/forecast", params=parameters)
response.raise_for_status()
data = response.json()

weather_id = []

weather_list = data["list"]

for weather in weather_list:
    weather_id.append(weather["weather"][0]["id"])

def check_weather(weather_id_list: list)-> bool:
    for id_code in weather_id_list:
        if int(id_code) < 700:
            return True
    return False

if check_weather(weather_id):
    client = Client(ACCOUNT_SSID, AUTH_TOKEN)
    message = client.messages.create(
        body="It will rain today. Dont forget to bring Your Umbrella!☔☔☔.",
        from_="whatsapp:+17372508034",
        to="whatsapp:+16472483303",
        content_sid="HXfe5ab5f00277942d4d4200328b4d403c",
    )
print(message.status)
