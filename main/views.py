from django.shortcuts import render
import requests

def index(request):
    if request.method == 'POST':
        city = request.POST.get('city')
        print(f"City entered: {city}")  # Debug: Check input city
        api_key = 'e5c51712cef12414ab8553cdbc78c936'  # Replace with your new OpenWeatherMap API key
        url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'
        print(f"API URL: {url}")  # Debug: Check the URL being called
        
        try:
            response = requests.get(url)
            print(f"API status code: {response.status_code}")  # Debug: Check API response
            data = response.json()
            if response.status_code == 200:
                weather_data = {
                    'country_code': data['sys']['country'],
                    'coordinate': f"{data['coord']['lon']}°, {data['coord']['lat']}°",
                    'temp': f"{data['main']['temp']}°C",
                    'pressure': f"{data['main']['pressure']} hPa",
                    'humidity': f"{data['main']['humidity']}%",
                }
            else:
                weather_data = {}  # Empty if status is not 200
                print(f"API error: {data.get('message', 'Unknown error')}")  # Debug: API error message
        except Exception as e:
            weather_data = {}  # Empty on any exception
            print(f"Exception occurred: {str(e)}")  # Debug: Catch any exception
    else:
        weather_data = {}  # Empty for GET request
    
    return render(request, 'main/index.html', weather_data)