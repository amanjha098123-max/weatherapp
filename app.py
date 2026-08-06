import os

import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv('API_KEY')

st.set_page_config(page_title='Weather App', page_icon='🌤️')

st.title('🌤️ Weather App')
st.write('Enter a city name and click the button to get weather data.')

city = st.text_input('City name')

if st.button('Fetch weather data'):
    if not API_KEY:
        st.error('API key not found. Add API_KEY to your .env file.')
    elif not city:
        st.warning('Please enter a city name.')
    else:
        api_url = (
            f'https://api.openweathermap.org/data/2.5/weather?q={city}'
            f'&appid={API_KEY}&units=metric'
        )
        response = requests.get(api_url)

        if response.status_code == 200:
            data = response.json()
            st.success('Weather data fetched successfully')

            temperature = data['main']['temp']
            humidity = data['main']['humidity']
            wind_speed = data['wind']['speed']
            weather = data['weather'][0]['main']
            name = data['name']
            country = data['sys']['country']

            st.subheader(f'{name}, {country}')
            col1, col2 = st.columns(2)
            col3, col4 = st.columns(2)

            col1.metric('🌡️ Temperature', f'{temperature} °C')
            col2.metric('💧 Humidity', f'{humidity}%')
            col3.metric('💨 Wind speed', f'{wind_speed} m/s')
            col4.metric('🌩️ Weather', weather)
        else:
            st.error('City not found or API request failed.')
