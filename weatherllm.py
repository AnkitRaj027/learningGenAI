import os
import requests
from dotenv import load_dotenv
import sys
sys.stdout.reconfigure(encoding='utf-8')
from google import genai
load_dotenv()
def get_weather(city):
    API_KEY=os.getenv("open_weather_api")
    geoapi=os.getenv("geo_api")
    url=geoapi.format(city_name=city,API_key=API_KEY)
    response=requests.get(url).json()
    lat=response[0]['lat']
    lon=response[0]['lon']
    m_data=f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    data=requests.get(m_data).json()
    r= {
        "temperature":data['current_weather']['temperature'],
        "windspeed":data['current_weather']['windspeed'],
    }
    return r
city = input("Enter the city name: ")
print(get_weather(city))