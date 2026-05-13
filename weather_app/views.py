from django.shortcuts import render
import requests

WEATHER_API_KEY = '191e4eeff228ed03fad84bb14b4e0194'


def home(request):

    weather = None

    if request.method == 'POST':

        city = request.POST.get('city')

        # WEATHER API
        weather_url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric'

        weather_response = requests.get(weather_url)

        weather_data = weather_response.json()

        # PIXABAY IMAGE API
        image_url = f'https://pixabay.com/api/?key=55835262-13071e352ec619494e790e42d&q={city}&image_type=photo'

        image_response = requests.get(image_url)

        image_data = image_response.json()

        city_image = None

        if 'hits' in image_data and len(image_data['hits']) > 0:
            city_image = image_data['hits'][0]['largeImageURL']

        # WEATHER RESULT
        if weather_response.status_code == 200:

            weather = {
                'city': weather_data['name'],
                'temperature': weather_data['main']['temp'],
                'description': weather_data['weather'][0]['description'],
                'humidity': weather_data['main']['humidity'],
                'wind': weather_data['wind']['speed'],
                'icon': weather_data['weather'][0]['icon'],
                'image': city_image,
            }

    return render(request, 'index.html', {'weather': weather})